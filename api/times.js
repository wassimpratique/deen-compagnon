// Fonction serveur Vercel — horaires d'une mosquée, lus dans le calendrier annuel
// que la mosquée nous transmet (api/_calendriers/<mosquée>.json).
// © 2026 Wassim Seddiki.
//
// Usage : /api/times?mosque=<identifiant>
// Sans paramètre, on retombe sur L'Olivier (Boulogne-Billancourt) : les toutes
// premières applis installées appellent /api/times tout court. Ne pas retirer ce défaut.
//
// 16/12/2026 : on ne lit plus les pages de Mawaqit. Leurs conditions demandent un accord
// écrit, et le bloc que nous lisions (confData) en a disparu. Tant que le calendrier de la
// mosquée est vide, on répond 503 : JAMAIS d'heures calculées ici, car l'appli 2.23.0 déjà
// installée les afficherait sous « Horaires publiés par la mosquée (Mawaqit) ».
// C'est l'appli qui bascule sur un calcul, en le disant.

const CALENDRIERS = new Map([
  ["lolivier-boulogne", require("./_calendriers/lolivier-boulogne.json")]
]);
const MOSQUE_DEFAUT = "lolivier-boulogne";
const SLUG_VALIDE = /^[a-z0-9][a-z0-9-]{0,80}$/i;
const HEURE = /^([01]\d|2[0-3]):[0-5]\d$/;

/* Jour et heure à Paris : les serveurs Vercel tournent en UTC. */
function aParis(d) {
  const o = {};
  new Intl.DateTimeFormat("en-GB", {
    timeZone: "Europe/Paris", hourCycle: "h23", year: "numeric", month: "2-digit",
    day: "2-digit", hour: "2-digit", minute: "2-digit", second: "2-digit"
  }).formatToParts(d).forEach(p => { o[p.type] = p.value; });
  return o;
}

/* Une ligne est valable si les 6 heures sont bien écrites et dans l'ordre de la journée
   (seule l'Isha peut tomber après minuit, l'été). */
function ligneValide(l) {
  if (!Array.isArray(l) || l.length !== 6 || !l.every(h => typeof h === "string" && HEURE.test(h))) return false;
  for (let i = 1; i < 5; i++) if (l[i] <= l[i - 1]) return false;
  return l[5] > l[4] || l[5] < "03:00";
}

function reponseDuJour(slug, cal, maintenant) {
  const p = aParis(maintenant);
  const l = cal && cal.jours && cal.jours[p.year + "-" + p.month + "-" + p.day];
  if (!ligneValide(l)) return null;
  const avantMinuit = 86400 - (+p.hour * 3600 + +p.minute * 60 + +p.second);
  return {
    cache: Math.max(1, Math.min(3600, avantMinuit)),   // jamais les horaires de la veille
    corps: {
      name: cal.nom,
      times: [l[0], l[2], l[3], l[4], l[5]],           // [Fajr, Dhuhr, Asr, Maghrib, Isha]
      shuruq: l[1],                                    // lever du soleil
      jumua: cal.joumoua || null,
      slug: slug,
      source: cal.source,
      date: p.day + "-" + p.month + "-" + p.year       // jour auquel ces heures s'appliquent
    }
  };
}

module.exports = function handler(req, res) {
  res.setHeader("Access-Control-Allow-Origin", "*");
  const slug = String((req.query && req.query.mosque) || MOSQUE_DEFAUT).trim();
  if (!SLUG_VALIDE.test(slug)) {
    res.status(400).json({ error: "Identifiant de mosquée invalide" });
    return;
  }
  const cal = CALENDRIERS.get(slug);
  if (!cal) {
    res.setHeader("Cache-Control", "s-maxage=21600");
    res.status(404).json({ error: "Mosquée introuvable" });
    return;
  }
  const r = reponseDuJour(slug, cal, new Date());
  if (!r) {
    res.setHeader("Cache-Control", "no-store");
    res.status(503).json({ error: "Horaires de la mosquée momentanément indisponibles", code: "mosquee_indisponible" });
    return;
  }
  res.setHeader("Cache-Control", "public, max-age=0, s-maxage=" + r.cache);
  res.status(200).json(r.corps);
};
module.exports.reponseDuJour = reponseDuJour;
module.exports.ligneValide = ligneValide;
