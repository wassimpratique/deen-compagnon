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

function ipDe(req) {
  const xff = (req.headers && req.headers["x-forwarded-for"]) || "";
  if (typeof xff === "string" && xff.trim()) return xff.split(",")[0].trim();
  return (req.socket && req.socket.remoteAddress) || "inconnue";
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
  res.setHeader("Access-Control-Allow-Origin", "*");
  res.setHeader("Access-Control-Allow-Headers", "Content-Type");
  res.setHeader("Access-Control-Allow-Methods", "POST, OPTIONS");
  if (req.method === "OPTIONS") return res.status(204).end();
  if (req.method !== "POST") return res.status(405).json({ erreur: "POST attendu" });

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
        `\n${message}\n`,
    });

    noterEnvoi(ipDe(req));
    return res.status(200).json({ ok: true });
  } catch (e) {
    console.error("Echec envoi suggestion :", e && e.message);
    return res.status(500).json({ erreur: "L'envoi a échoué. Réessaie plus tard." });
  }
};
