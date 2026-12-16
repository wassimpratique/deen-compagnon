/* Contrôle de /api/times (sans réseau) : node tools/test_api_times.js
   Le calendrier utilisé ici est FICTIF : il ne sert qu'aux essais. */
const assert = require("assert");
let appelsReseau = 0;
global.fetch = async () => { appelsReseau++; throw new Error("aucun appel réseau attendu"); };
const times = require("../api/times.js");

function appel(query) {
  const r = { h: {}, code: 0, corps: null };
  const res = { setHeader: (k, v) => { r.h[k.toLowerCase()] = v; }, status(c) { r.code = c; return this; }, json(b) { r.corps = b; return this; } };
  return Promise.resolve(times({ query: query || {} }, res)).then(() => r);
}
const JOUR = ["06:40", "08:35", "13:00", "14:30", "17:00", "18:30"];
const cal = jours => ({ nom: "L'Olivier", source: "essai", jours });
const le = s => new Date(s);

(async () => {
  // 1. calendrier vidé pour l'essai : réponse d'erreur claire, jamais d'horaires
  const _c = require("../api/_calendriers/lolivier-boulogne.json");
  _c.jours = {};
  let r = await appel();
  assert.strictEqual(r.code, 503); assert.strictEqual(r.corps.code, "mosquee_indisponible");
  assert.ok(!("times" in r.corps)); assert.strictEqual(r.h["cache-control"], "no-store");
  assert.strictEqual(r.h["access-control-allow-origin"], "*");
  // 2. mosquée inconnue / identifiant invalide
  assert.strictEqual((await appel({ mosque: "autre-mosquee" })).code, 404);
  assert.strictEqual((await appel({ mosque: "constructor" })).code, 404);
  assert.strictEqual((await appel({ mosque: "../x" })).code, 400);
  // 3. calendrier rempli : même format que celui lu par l'appli 2.23.0
  const f = times.reponseDuJour;
  let x = f("lolivier-boulogne", cal({ "2026-12-16": JOUR }), le("2026-12-16T17:00:00Z"));
  assert.deepStrictEqual(x.corps.times, ["06:40", "13:00", "14:30", "17:00", "18:30"]);
  assert.strictEqual(x.corps.shuruq, "08:35"); assert.strictEqual(x.corps.date, "16-12-2026");
  assert.strictEqual(x.corps.slug, "lolivier-boulogne"); assert.strictEqual(x.corps.name, "L'Olivier");
  // 4. changement de jour à l'heure de Paris, été comme hiver ; le cache ne passe jamais minuit
  assert.strictEqual(f("m", cal({ "2026-12-17": JOUR }), le("2026-12-16T22:59:00Z")), null);
  assert.ok(f("m", cal({ "2026-12-17": JOUR }), le("2026-12-16T23:00:00Z")));
  assert.ok(f("m", cal({ "2027-07-02": JOUR }), le("2027-07-01T22:00:00Z")));
  assert.strictEqual(f("m", cal({ "2026-12-16": JOUR }), le("2026-12-16T22:59:30Z")).cache, 30);
  assert.strictEqual(f("m", cal({ "2026-12-16": JOUR }), le("2026-12-16T12:00:00Z")).cache, 3600);
  // 5. jour absent ou mal rempli : rien plutôt que du faux
  for (const mauvais of [undefined, [], JOUR.slice(1), ["6:40", ...JOUR.slice(1)], ["25:40", ...JOUR.slice(1)], ["06:40", "13:00", "08:35", "14:30", "17:00", "18:30"], [null, ...JOUR.slice(1)]])
    assert.strictEqual(f("m", cal({ "2026-12-16": mauvais }), le("2026-12-16T12:00:00Z")), null, JSON.stringify(mauvais));
  assert.ok(f("m", cal({ "2026-12-16": [...JOUR.slice(0, 5), "00:20"] }), le("2026-12-16T12:00:00Z")), "Isha après minuit accepté");
  assert.strictEqual(appelsReseau, 0);
  console.log("API TIMES OK");
})().catch(e => { console.error(e); process.exit(1); });
