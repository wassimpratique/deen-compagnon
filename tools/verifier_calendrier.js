/* Relit un calendrier de mosquée avant mise en ligne : node tools/verifier_calendrier.js lolivier-boulogne [année] */
const { ligneValide } = require("../api/times.js");
const slug = process.argv[2] || "lolivier-boulogne", an = +process.argv[3] || new Date().getFullYear();
const { jours } = require("../api/_calendriers/" + slug + ".json");
const fautes = Object.keys(jours).filter(j => !/^\d{4}-\d\d-\d\d$/.test(j) || !ligneValide(jours[j]));
const manque = [];
for (let d = new Date(Date.UTC(an, 0, 1)); d.getUTCFullYear() === an; d.setUTCDate(d.getUTCDate() + 1)) {
  const j = d.toISOString().slice(0, 10); if (!jours[j]) manque.push(j);
}
console.log(Object.keys(jours).length + " jour(s) rempli(s)");
if (fautes.length) console.log("À corriger : " + fautes.join(", "));
if (manque.length) console.log("Manquants en " + an + " : " + manque.length + " (le premier : " + manque[0] + ")");
if (fautes.length || manque.length) process.exit(1);
console.log("CALENDRIER COMPLET");
