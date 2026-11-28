// Fonction serveur Vercel — récupère les horaires officiels d'une mosquée depuis
// Mawaqit, côté serveur (Mawaqit ne renvoie pas d'en-tête CORS, d'où ce proxy).
// © 2026 Wassim Seddiki.
//
// Usage : /api/times?mosque=<slug-mawaqit>
// Sans paramètre, on retombe sur L'Olivier (Boulogne-Billancourt) : c'était le
// comportement unique jusqu'au 04/08/2026, et les APK déjà installés en test
// interne appellent encore /api/times tout court. Ne pas retirer ce défaut.
//
// Les horaires CALCULÉS (position de l'utilisateur, ville choisie) ne passent pas
// par ici : le front interroge Aladhan en direct, qui autorise le CORS.

const MOSQUE_DEFAUT = "lolivier-boulogne";

// Un slug Mawaqit est un identifiant d'URL : lettres, chiffres, tirets.
// On le valide avant de le concaténer, sinon on offre un proxy vers n'importe
// quelle URL à qui appelle notre endpoint.
const SLUG_VALIDE = /^[a-z0-9][a-z0-9-]{0,80}$/i;

function extractConfData(html) {
  const key = "confData = ";
  let i = html.indexOf(key);
  if (i < 0) throw new Error("confData introuvable");
  i += key.length;
  while (i < html.length && html[i] !== "{") i++;
  const start = i;
  let depth = 0, inStr = false, esc = false;
  for (; i < html.length; i++) {
    const ch = html[i];
    if (inStr) {
      if (esc) esc = false;
      else if (ch === "\\") esc = true;
      else if (ch === '"') inStr = false;
    } else {
      if (ch === '"') inStr = true;
      else if (ch === "{") depth++;
      else if (ch === "}") {
        depth--;
        if (depth === 0) return JSON.parse(html.slice(start, i + 1));
      }
    }
  }
  throw new Error("confData non terminé");
}

module.exports = async function handler(req, res) {
  res.setHeader("Access-Control-Allow-Origin", "*");
  try {
    const slug = String((req.query && req.query.mosque) || MOSQUE_DEFAUT).trim();
    if (!SLUG_VALIDE.test(slug)) {
      res.status(400).json({ error: "Identifiant de mosquée invalide" });
      return;
    }
    // 28/11 (audit) : délai max 5 s ; une mosquée inconnue = 404 MIS EN CACHE (sinon chaque slug inventé
    // relance un fetch vers Mawaqit : coût Vercel + risque de blocage de notre IP par Mawaqit)
    const r = await fetch("https://mawaqit.net/en/" + slug, {
      headers: { "User-Agent": "Mozilla/5.0 (compatible; DeenCompagnon/1.0)" },
      signal: AbortSignal.timeout(5000)
    });
    if (r.status === 404) {
      res.setHeader("Cache-Control", "s-maxage=21600, stale-while-revalidate=86400");
      res.status(404).json({ error: "Mosquée introuvable" });
      return;
    }
    if (!r.ok) throw new Error("Mawaqit HTTP " + r.status);
    const html = await r.text();
    const c = extractConfData(html);
    // cache CDN: 1h frais, sert l'ancien jusqu'à 24h pendant le rafraîchissement
    res.setHeader("Cache-Control", "s-maxage=3600, stale-while-revalidate=86400");
    res.status(200).json({
      name: c.name,
      times: c.times,     // [Fajr, Dhuhr, Asr, Maghrib, Isha]
      shuruq: c.shuruq,   // lever du soleil
      jumua: c.jumua,
      slug: slug,
      source: "Mawaqit — " + (c.name || slug)
    });
  } catch (e) {
    // erreur détaillée dans les logs seulement ; erreurs mises en cache 5 min (anti-rafale)
    console.error("times :", e && e.message);
    res.setHeader("Cache-Control", "s-maxage=300");
    res.status(502).json({ error: "Horaires indisponibles pour le moment" });
  }
};
