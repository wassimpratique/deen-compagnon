/* Deen Compagnon — réception des suggestions envoyées depuis l'app.
   Les identifiants SMTP viennent des variables d'environnement Vercel,
   JAMAIS du code (SMTP_USER / SMTP_PASS / SUGGESTION_TO). */
const nodemailer = require("nodemailer");

const MAX_MESSAGE = 4000;
const MAX_NOM = 80;

/* Anti-abus. L'URL de cette fonction est lisible dans l'APK : sans limite,
   n'importe qui peut la boucler et faire partir des milliers d'e-mails depuis
   le compte Gmail, qui serait alors bloqué pour envoi massif.
   Le compteur vit dans la mémoire de l'instance : imparfait en serverless,
   mais il casse net la boucle simple, qui est le cas réel. */
const MAX_PAR_IP = 3;
const MAX_GLOBAL = 60;
const FENETRE_MS = 60 * 60 * 1000;
const envoisParIp = new Map();
let envoisGlobaux = [];

/* 28/11 (audit) : x-forwarded-for peut être rempli par le client (une fausse IP par
   requête = limite contournée). Vercel ÉCRASE x-vercel-forwarded-for et x-real-ip
   avec la vraie IP : on lit ceux-là. La vraie barrière partagée entre instances est
   la règle de limitation du Firewall Vercel sur /api/suggestion. */
function ipDe(req) {
  const h = req.headers || {};
  const v = h["x-vercel-forwarded-for"] || h["x-real-ip"] || "";
  if (typeof v === "string" && v.trim()) return v.split(",")[0].trim();
  return (req.socket && req.socket.remoteAddress) || "inconnue";
}

/* Origines autorisées : le site web et les applis (Capacitor Android = https://localhost,
   iOS = capacitor://localhost). Un autre site ne peut plus faire envoyer une suggestion
   depuis le navigateur de ses visiteurs. Sans en-tête Origin (outil, script), la limite
   de débit s'applique. */
const ORIGINES = new Set([
  "https://deen-compagnon.vercel.app",
  "https://localhost",
  "http://localhost",
  "capacitor://localhost",
  "ionic://localhost",
]);
const MAX_CORPS = 20000; // octets

/* D'où vient la suggestion, déduit de l'en-tête Origin (posé par le navigateur / la WebView,
   pas par l'utilisateur) : appli iPhone, appli Android ou site web. */
function provenance(req) {
  const h = req.headers || {};
  const origine = String(h.origin || "");
  const ua = String(h["user-agent"] || "");
  if (origine === "capacitor://localhost" || origine === "ionic://localhost") return "appli iPhone";
  if (origine === "https://localhost" || origine === "http://localhost") return "appli Android";
  if (origine === "https://deen-compagnon.vercel.app") {
    const appareil = /iPhone|iPad/i.test(ua) ? "iPhone" : /Android/i.test(ua) ? "Android" : "ordinateur";
    return "site web (" + appareil + ")";
  }
  return "inconnue";
}

/* Renvoie le nombre de secondes à attendre, ou 0 si l'envoi est autorisé. */
function attenteRequise(ip) {
  const maintenant = Date.now();
  const limite = maintenant - FENETRE_MS;

  envoisGlobaux = envoisGlobaux.filter((t) => t > limite);
  for (const [k, v] of envoisParIp) {
    const restants = v.filter((t) => t > limite);
    if (restants.length) envoisParIp.set(k, restants);
    else envoisParIp.delete(k);
  }

  const siens = envoisParIp.get(ip) || [];
  if (siens.length >= MAX_PAR_IP) {
    return Math.ceil((siens[0] + FENETRE_MS - maintenant) / 1000);
  }
  /* Garde-fou global : protège aussi contre un envoi réparti sur plusieurs IP. */
  if (envoisGlobaux.length >= MAX_GLOBAL) {
    return Math.ceil((envoisGlobaux[0] + FENETRE_MS - maintenant) / 1000);
  }
  return 0;
}

function noterEnvoi(ip) {
  const maintenant = Date.now();
  envoisParIp.set(ip, (envoisParIp.get(ip) || []).concat(maintenant));
  envoisGlobaux.push(maintenant);
}

/* Retire tout retour à la ligne : sans ça, une valeur du type
   "x\r\nBcc: victime@ailleurs" peut ajouter des en-têtes à l'e-mail. */
function sansSautDeLigne(v) {
  return String(v == null ? "" : v).replace(/[\r\n\t]+/g, " ").trim();
}

/* Une adresse simple, une seule, sans virgule ni chevron : tout le reste est
   refusé plutôt que nettoyé. */
function adresseValide(v) {
  return /^[^\s@<>,;:"]+@[^\s@<>,;:"]+\.[A-Za-z]{2,}$/.test(v);
}

module.exports = async (req, res) => {
  const origine = (req.headers && req.headers.origin) || "";
  if (origine && !ORIGINES.has(origine)) {
    return res.status(403).json({ erreur: "Origine non autorisée" });
  }
  if (origine) {
    res.setHeader("Access-Control-Allow-Origin", origine);
    res.setHeader("Vary", "Origin");
  }
  res.setHeader("Access-Control-Allow-Headers", "Content-Type");
  res.setHeader("Access-Control-Allow-Methods", "POST, OPTIONS");
  if (req.method === "OPTIONS") return res.status(204).end();
  if (req.method !== "POST") return res.status(405).json({ erreur: "POST attendu" });
  if (Number((req.headers && req.headers["content-length"]) || 0) > MAX_CORPS) {
    return res.status(413).json({ erreur: "Message trop long." });
  }

  let corps = req.body;
  if (typeof corps === "string") {
    try { corps = JSON.parse(corps); } catch (e) { corps = {}; }
  }
  corps = corps || {};

  /* Champ leurre : invisible pour un humain, rempli par les bots. */
  if (corps.site) return res.status(200).json({ ok: true });

  const nom = sansSautDeLigne(corps.nom).slice(0, MAX_NOM);
  const message = String(corps.message || "").trim().slice(0, MAX_MESSAGE);
  const contact = sansSautDeLigne(corps.contact).slice(0, 120);
  const depuis = provenance(req);

  if (message.length < 10) {
    return res.status(400).json({ erreur: "Le message est trop court." });
  }

  const attente = attenteRequise(ipDe(req));
  if (attente) {
    res.setHeader("Retry-After", String(attente));
    return res.status(429).json({
      erreur: "Merci ! Tu as déjà envoyé plusieurs suggestions. Réessaie plus tard.",
    });
  }

  const user = process.env.SMTP_USER;
  const pass = process.env.SMTP_PASS;
  const dest = process.env.SUGGESTION_TO;
  if (!user || !pass || !dest) {
    console.error("Variables SMTP manquantes");
    return res.status(500).json({ erreur: "Envoi indisponible pour le moment." });
  }

  try {
    const transport = nodemailer.createTransport({
      host: "smtp.gmail.com",
      port: 587,
      secure: false,
      auth: { user, pass },
    });

    await transport.sendMail({
      from: `"Deen Compagnon" <${user}>`,
      to: dest,
      replyTo: adresseValide(contact) ? contact : undefined,
      subject: `Suggestion Deen Compagnon${nom ? " — " + nom : ""}`,
      text:
        `De : ${nom || "(anonyme)"}\n` +
        `Contact : ${contact || "(non renseigné)"}\n` +
        `Depuis : ${depuis}\n` +
        `\n${message}\n`,
    });

    noterEnvoi(ipDe(req));
    return res.status(200).json({ ok: true });
  } catch (e) {
    console.error("Echec envoi suggestion :", e && e.message);
    return res.status(500).json({ erreur: "L'envoi a échoué. Réessaie plus tard." });
  }
};
