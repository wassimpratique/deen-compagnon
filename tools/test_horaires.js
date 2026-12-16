/* Contrôle de la carte des horaires dans de vrais moteurs (Chromium = Android, WebKit = iPhone).
   PLAYWRIGHT=/chemin/node_modules/playwright node tools/test_horaires.js [dossier-captures]
   Aucun appel réseau réel : Aladhan = relevés de tools/fixtures ; horaires de mosquée FICTIFS. */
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

    { // A. source de la mosquée en panne, Internet présent
      const o = await ouvrir(MOSQUEE); await o.aller(); let v = await o.lire();
      verif(T("panne → heures calculées du 16/12"), JSON.stringify(v.h) === JSON.stringify(calcul(2026, 12, 16)), v.h);
      verif(T("panne → message vrai"), /Horaires de la mosquée momentanément indisponibles/.test(v.note) && /calculées/.test(v.note) && /L'heure à la mosquée peut différer/.test(v.note), v.note);
      verif(T("panne → en-tête « calculées », pas L'Olivier"), /calculées/i.test(v.lieu) && !/Olivier/.test(v.lieu), v.lieu);
      verif(T("panne → source = calcul UOIF"), /Calcul France — UOIF/.test(v.src) && !/Mawaqit|publiés/.test(v.tout), v.src);
      verif(T("panne → jamais « hors ligne » ni « Internet »"), !/hors ligne|Internet|Reconnecte/i.test(v.tout), v.tout);
      verif(T("panne → méthode 12 du mode ville"), /method=12/.test(o.e.calcUrls[0] || ""), o.e.calcUrls);
      verif(T("pas de débordement"), !v.deborde);
      await o.photo("1-source-en-panne");
      await o.p.click("#btnLieu"); const s = await o.p.textContent("#lieuActuelS");
      verif(T("écran Lieu → annonce l'indisponibilité"), /indisponible/.test(s) && !/publiés/.test(s), s); await o.p.click("#lieuClose");
      // B. la source revient (retour au premier plan)
      o.e.api = "16-12-2026"; for (let i = 0; i < 80; i++) { await o.p.clock.runFor(5e3); await o.p.waitForTimeout(15); }   // par pas de 5 s : la réponse a le temps d'arriver
      await o.p.waitForTimeout(400); v = await o.lire();
      verif(T("retour → horaires de la mosquée"), JSON.stringify(v.h) === JSON.stringify(FICTIF), v.h);
      verif(T("retour → plus aucune mention de calcul"), !v.note && !/alcul/.test(v.tout) && /Olivier/.test(v.lieu) && /publiés par la mosquée/.test(v.src), v.tout);
      await o.photo("3-source-revenue");
      // C. nouvelle panne le même jour : les vrais horaires du jour restent
      o.e.api = "panne"; await o.aller(); v = await o.lire();
      verif(T("panne après succès du jour → vrais horaires gardés"), JSON.stringify(v.h) === JSON.stringify(FICTIF) && !/hors ligne/.test(v.src), v);
      // D. le lendemain, appli restée ouverte : jamais les horaires d'hier
      await o.p.clock.setFixedTime(new Date("2026-12-17T08:00:00Z")); await o.p.evaluate(() => document.dispatchEvent(new Event("visibilitychange"))); await o.p.waitForTimeout(400); v = await o.lire();
      verif(T("lendemain → calcul du 17/12"), JSON.stringify(v.h) === JSON.stringify(calcul(2026, 12, 17)) && /17 décembre/.test(v.date), v);
      verif(T("aucune erreur JS"), !o.e.erreurs.length, o.e.erreurs); await o.ctx.close(); }
    { // E. pas d'Internet, rien en mémoire
      const o = await ouvrir(MOSQUEE); o.e.api = o.e.calc = "coupe"; await o.aller(); let v = await o.lire();
      verif(T("sans Internet ni mémoire → « hors ligne », aucune heure"), /hors ligne/.test(v.grille) && !v.h.length && !/momentanément/.test(v.tout), v.tout);
      await o.photo("2-sans-internet");
      o.e.api = "panne"; o.e.calc = "ok"; await o.p.evaluate(() => window.dispatchEvent(new Event("online"))); await o.p.waitForTimeout(400); v = await o.lire();
      verif(T("réseau revenu → carte remplie seule"), v.h.length === 6, v);
      o.e.api = o.e.calc = "coupe"; await o.aller(); v = await o.lire();
      verif(T("sans Internet, calcul en mémoire → message Internet + calcul"), v.h.length === 6 && /Pas de connexion/.test(v.note) && /calculées/.test(v.note) && !/momentanément/.test(v.note), v.note);
      await o.photo("2b-sans-internet-calcul-garde"); await o.ctx.close(); }
    { // F. tout en panne mais Internet présent
      const o = await ouvrir(MOSQUEE); o.e.calc = "panne"; await o.aller(); const v = await o.lire();
      verif(T("deux sources en panne → pas « hors ligne »"), !/hors ligne|Reconnecte/.test(v.tout) && /indisponibles/.test(v.grille) && !v.h.length, v.tout);
      o.e.calc = "coupe"; await o.aller(); const z = await o.lire();
      verif(T("calcul injoignable mais Internet présent → pas « hors ligne »"), !/hors ligne|Reconnecte/.test(z.tout) && /indisponibles/.test(z.grille), z.tout);
      o.e.calc = "ok"; await o.p.clock.runFor(61e3); await o.p.waitForTimeout(400); const w = await o.lire();
      verif(T("carte vide → nouvel essai automatique"), w.h.length === 6, w.tout); await o.ctx.close(); }
    { // G. changement de mois / d'année + réponse d'un autre jour refusée
      const o = await ouvrir(Object.assign({ date: "2026-12-31T22:59:45Z" }, MOSQUEE)); await o.aller(); let v = await o.lire();
      verif(T("31/12 → calcul du 31/12"), JSON.stringify(v.h) === JSON.stringify(calcul(2026, 12, 31)), v.h);
      await o.p.clock.runFor(31e3); await o.p.waitForTimeout(400); v = await o.lire();
      verif(T("minuit, appli ouverte → calcul du 01/01"), JSON.stringify(v.h) === JSON.stringify(calcul(2027, 1, 1)) && /1 janvier|1er janvier/.test(v.date), v);
      o.e.api = "31-12-2026"; await o.aller(); v = await o.lire();
      verif(T("réponse de la veille refusée"), JSON.stringify(v.h) === JSON.stringify(calcul(2027, 1, 1)), v.h); await o.ctx.close(); }
    { // H. rappels de l'appli installée
      const o = await ouvrir(Object.assign({ natif: true }, MOSQUEE)); await o.aller(); let v = await o.lire(); const c = calcul(2026, 12, 16);
      const n = v.notifs && v.notifs[1001];
      verif(T("rappels → heures calculées, dites calculées"), n && n.schedule.on.hour * 60 + n.schedule.on.minute === +c[0].slice(0, 2) * 60 + +c[0].slice(3) && /calculée/.test(n.body) && /mosquée/.test(n.body), n);
      verif(T("5 rappels calculés"), v.notifs && [1001, 1002, 1003, 1004, 1005].every(i => v.notifs[i] && /calculée/.test(v.notifs[i].body)));
      // deux chargements qui se croisent : jamais une heure calculée sans la mention
      await o.p.evaluate(() => { const L = window.Capacitor.Plugins.LocalNotifications, c = L.checkPermissions; let i = 0;
        L.checkPermissions = async () => { const j = i++; if (j === 0) await new Promise(r => { window.__lache = r; }); return c(); };
        SECOURS = "source"; scheduleAdhan({ Fajr: "07:21", Dhuhr: "12:47", Asr: "14:38", Maghrib: "16:55", Isha: "18:12" });
        SECOURS = ""; scheduleAdhan({ Fajr: "01:01", Dhuhr: "13:00", Asr: "14:14", Maghrib: "15:15", Isha: "16:16" }); });
      await o.p.waitForTimeout(150); await o.p.evaluate(() => window.__lache()); await o.p.waitForTimeout(150); v = await o.lire();
      verif(T("chargements croisés → le dernier gagne"), v.notifs[1001].schedule.on.hour === 1 && !/calculée/.test(v.notifs[1001].body), v.notifs[1001]);
      o.e.api = "16-12-2026"; await o.aller(); v = await o.lire();
      verif(T("source revenue → rappels de la mosquée"), v.notifs[1001].schedule.on.hour === 1 && !/calculée/.test(v.notifs[1001].body), v.notifs[1001]); await o.ctx.close(); }
    { // I. mode ville inchangé + lieu changé pendant un chargement lent
      const o = await ouvrir(Object.assign({ natif: true }, VILLE)); await o.aller(); let v = await o.lire();
      verif(T("mode ville inchangé"), JSON.stringify(v.h) === JSON.stringify(calcul(2026, 12, 16)) && v.lieu === "📍 Boulogne-Billancourt, France" && v.src === "Calcul France — UOIF" && !v.note && o.e.apiAppels === 0 && /C'est l'heure de la prière/.test(v.notifs[1001].body), v); await o.ctx.close();
      const q = await ouvrir(MOSQUEE); q.e.lent = 900; await q.p.goto(BASE); await q.p.waitForTimeout(150);
      await q.p.evaluate(l => appliquerLieu(l), VILLE.lieu); await q.p.waitForTimeout(1500); v = await q.lire();
      verif(T("réponse tardive ignorée après changement de lieu"), v.lieu === "📍 Boulogne-Billancourt, France" && !v.note, v); await q.ctx.close(); }
    { // J. téléphone dans un autre fuseau : jour et heure de Paris
      const o = await ouvrir(Object.assign({ date: "2026-12-16T23:30:00Z", tz: "America/Montreal" }, MOSQUEE)); await o.aller(); const v = await o.lire();
      verif(T("fuseau étranger → jour de Paris (17/12)"), JSON.stringify(v.h) === JSON.stringify(calcul(2026, 12, 17)), v); await o.ctx.close(); }
    { // K. anglais
      const o = await ouvrir(Object.assign({ langue: "en" }, MOSQUEE)); await o.aller(); const v = await o.lire();
      verif(T("anglais traduit"), /temporarily unavailable/.test(v.note) && /calculated/i.test(v.lieu) && /^Calculation: France/.test(v.src) && /may differ/.test(v.note) && !/mosquée|calculées|heure/.test(v.lieu + v.src + v.note), [v.lieu, v.src, v.note]);
      await o.photo("4-anglais"); await o.ctx.close(); }
    await nav.close();
  }
  serveur.close(); console.log(ok + " vérifications réussies, " + ko + " échec(s)");
  if (ko) process.exit(1); console.log("HORAIRES OK");
})().catch(e => { console.error(e); process.exit(1); });
