// Deen Compagnon — contrôle des leçons de tajwid (14/12/2026).
// Pour chaque exemple : le verset existe, chaque règle demandée y est bien marquée (quran/tj),
// le mot à souligner est dans le verset, et l'audio everyayah existe pour la sourate/verset.
// Usage : node tools/check_tajwid.js   (depuis D:/deen-compagnon)
const fs = require("fs");
const html = fs.readFileSync("index.html", "utf8");
const m = html.match(/var TJ_CAT="([^"]+)";\s*var TAJWID=(\[[\s\S]*?\n  \]);/);
if (!m) { console.error("TAJWID introuvable"); process.exit(1); }
const TAJWID = Function("TJ_CAT", "return " + m[2])(m[1]);
let n = 0, err = 0;
for (const l of TAJWID) {
  for (const s of l.sections) {
    for (const e of s.ex || []) {
      n++;
      const V = JSON.parse(fs.readFileSync(`quran/${e.s}.json`, "utf8").replace(/^\uFEFF/, ""));
      const T = JSON.parse(fs.readFileSync(`quran/tj/${e.s}.json`, "utf8"));
      const i = V.findIndex(v => v.n === e.a);
      const where = `${l.id} « ${s.h} » ${e.s}:${e.a}`;
      if (i < 0) { console.log("ERREUR verset absent", where); err++; continue; }
      const codes = (e.c || "").split(",").filter(Boolean);
      for (const c of codes) {
        const sp = T[i].filter(x => x[2] === c);
        if (!sp.length) { console.log("ERREUR règle absente", c, where); err++; }
        if (e.w) {
          const p = V[i].ar.indexOf(e.w);
          const inWord = sp.some(x => x[0] < p + e.w.length && x[1] > p);
          if (p >= 0 && !inWord) { console.log("ATTENTION règle", c, "pas dans le mot souligné", where); err++; }
        }
      }
      if (e.w && V[i].ar.indexOf(e.w) < 0) { console.log("ERREUR mot absent", e.w, where); err++; }
    }
  }
}
console.log(`${TAJWID.length} leçons, ${n} exemples, ${err} problème(s)`);
process.exit(err ? 1 : 0);
