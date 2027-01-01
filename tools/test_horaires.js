/* Contrôle de la carte des horaires dans de vrais moteurs (Chromium = Android, WebKit = iPhone).
   PLAYWRIGHT=/chemin/node_modules/playwright node tools/test_horaires.js [dossier-captures]
   Aucun appel réseau réel : Aladhan = relevés de tools/fixtures ; le mode mosquée n'existe plus (01/01/2027). */
const fs = require("fs"), path = require("path"), http = require("http");
const pw = require(process.env.PLAYWRIGHT || "playwright");
const RACINE = process.env.RACINE || path.join(__dirname, "..");
const SORTIE = process.argv[2] || "";
const TYPES = { ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".json": "application/json", ".png": "image/png" };
const serveur = http.createServer((q, r) => {
  let u = decodeURIComponent(q.url.split("?")[0]); if (u === "/") u = "/index.html";
  const f = path.join(RACINE, u);
  if (!f.startsWith(RACINE) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { "Content-Type": TYPES[path.extname(f)] || "application/octet-stream" }); fs.createReadStream(f).pipe(r);
});
const ALA = k => fs.readFileSync(path.join(__dirname, "fixtures", "aladhan-boulogne-" + k + ".json"), "utf8");
const calcul = (a, m, j) => { const t = JSON.parse(ALA(a + "-" + m)).data[j - 1].timings; return ["Fajr", "Sunrise", "Dhuhr", "Asr", "Maghrib", "Isha"].map(k => t[k].slice(0, 5)); };
const MOSQUEE = { lieu: { mode: "mosquee", mosque: "lolivier-boulogne", label: "L'Olivier — Boulogne-Billancourt", pays: "FR" } };
const VILLE = { lieu: { mode: "ville", lat: 48.83545, lng: 2.24128, tz: "Europe/Paris", pays: "FR", label: "Boulogne-Billancourt, France", methode: "auto" } };
const FICTIF = ["01:01", "02:02", "13:00", "14:14", "15:15", "16:16"];            // volontairement irréaliste
const repMosquee = date => ({ name: "Essai", times: [FICTIF[0], FICTIF[2], FICTIF[3], FICTIF[4], FICTIF[5]], shuruq: FICTIF[1], jumua: null, slug: "lolivier-boulogne", source: "essai", date });
let ko = 0, ok = 0;
const verif = (nom, c, vu) => { if (c) ok++; else { ko++; console.log("  ÉCHEC " + nom + (vu !== undefined ? " — vu : " + JSON.stringify(vu) : "")); } };

(async () => {
  await new Promise(r => serveur.listen(0, "127.0.0.1", r));
  const BASE = "http://127.0.0.1:" + serveur.address().port + "/";
  for (const [nomT, moteur, appareil] of [["iphone", pw.webkit, pw.devices["iPhone 14"]], ["iphone-se", pw.webkit, pw.devices["iPhone SE"]], ["android", pw.chromium, pw.devices["Galaxy S24"] || pw.devices["Galaxy S9+"]], ["android-petit", pw.chromium, Object.assign({}, pw.devices["Galaxy S9+"], { viewport: { width: 360, height: 640 } })]]) {
    const nav = await moteur.launch();
    async function ouvrir({ lieu, date = "2026-12-16T12:00:00Z", natif = false, langue = "fr", tz = "Europe/Paris" }) {
      const ctx = await nav.newContext(Object.assign({}, appareil, { timezoneId: tz, locale: "fr-FR", serviceWorkers: "block" }));
      const e = { api: "panne", calc: "ok", apiAppels: 0, calcAppels: 0, erreurs: [], calcUrls: [] };
      await ctx.route(/.*/, async r => {
        const u = r.request().url();
        if (u.startsWith(BASE)) return r.continue();
        if (u.includes("/api/times")) { e.apiAppels++;
          const etat = e.api; if (e.lent) await new Promise(x => setTimeout(x, e.lent));
          if (etat === "coupe") return r.abort("internetdisconnected");
          if (etat === "panne") return r.fulfill({ status: 503, headers: { "access-control-allow-origin": "*" }, json: { error: "Horaires indisponibles pour le moment", code: "mosquee_indisponible" } });
          return r.fulfill({ status: 200, headers: { "access-control-allow-origin": "*" }, json: repMosquee(etat) }); }
        if (u.includes("api.aladhan.com")) { e.calcAppels++; e.calcUrls.push(u);
          if (e.calc === "coupe") return r.abort("internetdisconnected");
          if (e.calc === "panne") return r.fulfill({ status: 500, headers: { "access-control-allow-origin": "*" }, body: "" });
          const m = u.match(/calendar\/(\d+)\/(\d+)/);
          return r.fulfill({ status: 200, contentType: "application/json", headers: { "access-control-allow-origin": "*" }, body: ALA(m[1] + "-" + m[2]) }); }
        return r.abort();
      });
      const p = await ctx.newPage(); await p.clock.install({ time: new Date(date) });
      p.on("pageerror", x => e.erreurs.push(String(x)));
      await p.addInitScript(({ lieu, natif, langue }) => {
        if (!localStorage.getItem("dc_lieu")) localStorage.setItem("dc_lieu", JSON.stringify(lieu));
        localStorage.setItem("dc_lang", langue);
        ["dc_parcours_niveau", "dc_intro_vu", "dc_onboard_v1"].forEach(k => localStorage.setItem(k, "1"));
        if (natif) { window.__notifs = {};
          const LN = { checkPermissions: async () => ({ display: "granted" }), requestPermissions: async () => ({ display: "granted" }), createChannel: async () => { }, addListener: () => { },
            cancel: async o => o.notifications.forEach(n => delete window.__notifs[n.id]), schedule: async o => o.notifications.forEach(n => window.__notifs[n.id] = n), checkExactNotificationSetting: async () => ({ exact_alarm: "granted" }) };
          window.Capacitor = { isNativePlatform: () => true, getPlatform: () => "android", Plugins: { LocalNotifications: LN } }; }
      }, { lieu, natif, langue });
      const aller = async () => { await p.goto(BASE); await p.waitForTimeout(700); };
      const lire = () => p.evaluate(() => { const t = s => { const x = document.querySelector(s); return x ? x.innerText.replace(/\s+/g, " ").trim() : ""; };
        return { lieu: t("#timesLieu"), src: t("#timesSrc"), note: t("#mosqueeNote"), grille: t("#timesGrid"), date: t("#timesDate"), suite: t("#nextPrayer"), h: [...document.querySelectorAll("#timesGrid .tt")].map(x => x.textContent), deborde: document.documentElement.scrollWidth > innerWidth, notifs: window.__notifs || null, tout: t(".times-card") }; });
      const photo = async n => { if (!SORTIE) return; fs.mkdirSync(SORTIE, { recursive: true }); await p.evaluate(() => { document.querySelectorAll(".show,[class*=intro]").forEach(x => { if (x.id !== "pgLieu") return; }); document.querySelector(".times-card").scrollIntoView({ block: "center" }); }); await p.screenshot({ path: path.join(SORTIE, nomT + "-" + n + ".png") }); };
      return { p, e, ctx, aller, lire, photo };
    }
    const T = s => nomT + " : " + s;

    const egal = (v, a, m, j) => JSON.stringify(v.h) === JSON.stringify(calcul(a, m, j));
    { // A. ancien utilisateur de la mosquée : passe au calcul de sa ville, sans rien faire
      const o = await ouvrir(MOSQUEE); await o.aller(); let v = await o.lire();
      verif(T("ancienne mosquée → calcul de Boulogne"), egal(v, 2026, 12, 16) && /Boulogne/.test(v.lieu) && !/Olivier|osquée/.test(v.lieu + v.src), v);
      verif(T("réglage enregistré en mode ville"), await o.p.evaluate(() => JSON.parse(localStorage.getItem("dc_lieu")).mode) === "ville");
      verif(T("notre serveur n'est plus appelé"), o.e.apiAppels === 0, o.e.apiAppels);
      await o.p.evaluate(() => document.querySelector("#timesLieu").click()); await o.p.waitForTimeout(400);
      const ecran = await o.p.evaluate(() => ({ t: document.querySelector("#pgLieu").innerText, d: document.querySelector("#lieuMethode").disabled, b: !!document.querySelector("#lieuMosquee") }));
      verif(T("écran du lieu sans mosquée, méthode réglable"), !/Olivier|Suivre/i.test(ecran.t) && !ecran.d && !ecran.b, ecran);
      await o.photo("1-lieu"); o.e.calc = "coupe"; await o.aller(); v = await o.lire();
      verif(T("hors ligne, mois en mémoire → heures gardées"), egal(v, 2026, 12, 16), v.h);
      verif(T("aucune erreur JS"), !o.e.erreurs.length, o.e.erreurs); await o.ctx.close(); }
    { // B. pas d'Internet, rien en mémoire, puis retour
      const o = await ouvrir(VILLE); o.e.calc = "coupe"; await o.aller(); let v = await o.lire();
      verif(T("sans Internet ni mémoire → « hors ligne »"), /hors ligne/.test(v.grille) && !v.h.length, v.grille);
      o.e.calc = "ok"; await o.p.evaluate(() => window.dispatchEvent(new Event("online"))); await o.p.waitForTimeout(400); v = await o.lire();
      verif(T("réseau revenu → carte remplie seule"), v.h.length === 6, v.h); await o.ctx.close(); }
    { // C. service en panne, puis nouvel essai
      const o = await ouvrir(VILLE); o.e.calc = "panne"; await o.aller(); let v = await o.lire();
      verif(T("service en panne → pas « hors ligne »"), !/hors ligne|Reconnecte/.test(v.grille) && /indisponibles/.test(v.grille), v.grille);
      o.e.calc = "ok"; await o.p.clock.runFor(61e3); await o.p.waitForTimeout(400); v = await o.lire();
      verif(T("nouvel essai automatique"), v.h.length === 6, v.h); await o.ctx.close(); }
    { // D. minuit, changement d'année, appli ouverte
      const o = await ouvrir(Object.assign({ date: "2026-12-31T22:59:45Z" }, VILLE)); await o.aller(); let v = await o.lire();
      verif(T("31/12"), egal(v, 2026, 12, 31), v.h); await o.p.clock.runFor(31e3); await o.p.waitForTimeout(400); v = await o.lire();
      verif(T("minuit passé → 01/01"), egal(v, 2027, 1, 1), v.h); await o.ctx.close(); }
    { // E. rappels : les 7 prochains jours à leur vraie heure, même en changeant d'année, et dans un autre fuseau
      for (const [nom, date, tz, ecart] of [["milieu de mois", "2026-12-16T12:00:00Z", "Europe/Paris", 0], ["fin d'année", "2026-12-29T20:00:00Z", "Europe/Paris", 0], ["Montréal", "2026-12-16T12:00:00Z", "America/Montreal", -360]]) {
        const o = await ouvrir(Object.assign({ natif: true, date, tz }, MOSQUEE));
        await o.p.addInitScript(() => { [1001, 1002, 1003, 1004, 1005].forEach(i => window.__notifs[i] = { vieux: 1 }); });
        await o.aller(); await o.p.waitForTimeout(300); const v = await o.lire(), pose = Object.entries(v.notifs || {}).filter(([id]) => id >= 1100);
        const attendu = {}, t0 = +new Date(date), P = [0, 2, 3, 4, 5];
        for (let d = 0; d < 9; d++) { const q = new Date(Date.UTC(2026, 11, +date.slice(8, 10) + d)), c = calcul(q.getUTCFullYear(), q.getUTCMonth() + 1, q.getUTCDate());
          P.forEach((x, k) => { const mn = +c[x].slice(0, 2) * 60 + +c[x].slice(3), inst = +q + (mn - 60) * 6e4; if (inst <= t0 || inst > t0 + 7 * 864e5 + 36e5) return;
            const l = new Date(+q + (mn + ecart) * 6e4), id = 1100 + (l.getUTCDay() + 1) * 10 + k; if (!attendu[id]) attendu[id] = [l.getUTCDay() + 1, l.getUTCHours(), l.getUTCMinutes()].join(); }); }
        const faux = pose.filter(([id, n]) => [n.schedule.on.weekday, n.schedule.on.hour, n.schedule.on.minute].join() !== attendu[id]);
        verif(T("35 rappels, " + nom), pose.length === 35 && Object.keys(attendu).length === 35, [pose.length, Object.keys(attendu).length]);
        verif(T("toutes les heures exactes, " + nom), !faux.length, faux.slice(0, 2).map(([id, n]) => [id, n.schedule.on, attendu[id]]));
        verif(T("réveil et répétition, " + nom), pose.every(([, n]) => n.schedule.allowWhileIdle && n.schedule.repeats));
        verif(T("anciens rappels quotidiens retirés, " + nom), ![1001, 1002, 1003, 1004, 1005].some(i => v.notifs[i])); await o.ctx.close(); } }
    { // F. téléphone dans un autre fuseau, puis anglais
      const o = await ouvrir(Object.assign({ date: "2026-12-16T23:30:00Z", tz: "America/Montreal" }, VILLE)); await o.aller(); verif(T("fuseau : jour de Paris"), egal(await o.lire(), 2026, 12, 17)); await o.ctx.close();
      const a = await ouvrir(Object.assign({ langue: "en" }, VILLE)); await a.aller(); const v = await a.lire(); verif(T("anglais"), v.h.length === 6 && !a.e.erreurs.length, a.e.erreurs); await a.ctx.close(); }
    await nav.close();
  }
  serveur.close(); console.log(ok + " vérifications réussies, " + ko + " échec(s)");
  if (ko) process.exit(1); console.log("HORAIRES OK");
})().catch(e => { console.error(e); process.exit(1); });
