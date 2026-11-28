# -*- coding: utf-8 -*-
"""Récolte des textes d'interface affichés par Deen Compagnon (Playwright).

Ouvre l'app (serveur local, service worker coupé, 390x844), parcourt les écrans
et relève chaque « unité » de texte telle que i18n.js la voit (même algorithme :
DC_I18N._units). Le résultat sert à i18n_check.py pour mesurer ce qui manque
dans chaque langue.

Usage :
  python tools/i18n_harvest.py                -> tools/i18n_keys.json (en français)
  python tools/i18n_harvest.py --lang en      -> tools/i18n_seen_en.json (ce qui s'affiche en anglais)
"""
import json, os, subprocess, sys, time
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANG = sys.argv[sys.argv.index("--lang") + 1] if "--lang" in sys.argv else "fr"
OUT = os.path.join(ROOT, "tools", "i18n_keys.json" if LANG == "fr" else "i18n_seen_%s.json" % LANG)
PORT = 8767

JS_COLLECT = r"""(view) => {
  const out = [];
  const I = window.DC_I18N; if (!I) return out;
  const roots = [document.head, document.body];
  const vis = el => { try { const r = (el.nodeType===3?el.parentElement:el); if(!r) return false;
      const cs = getComputedStyle(r); return cs.display!=="none" && cs.visibility!=="hidden"; } catch(e){ return true; } };
  roots.forEach(root => I._units(root, (kind, el, attr) => {
    let key, tag, cls, pending = false;
    if (kind === "attr") { key = (el.getAttribute(attr)||"").replace(/\s+/g," ").trim(); tag = el.tagName + "@" + attr; cls = el.className && el.className.baseVal===undefined ? el.className : ""; }
    else if (kind === "text") { key = el.nodeValue.replace(/\s+/g," ").trim(); tag = "#text<" + (el.parentElement?el.parentElement.tagName:"") ; cls = el.parentElement ? (el.parentElement.className||"") : ""; }
    else { key = I._key(el); tag = el.tagName; cls = typeof el.className === "string" ? el.className : ""; pending = el.classList.contains("tr-pending"); }
    if (!key) return;
    out.push({ k: key, kind: kind, tag: tag, cls: String(cls).slice(0,60), view: view, visible: vis(el), pending: pending, lang: (el.nodeType===1? el.getAttribute("lang") : null) });
  }));
  return out;
}"""

srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT)], cwd=ROOT,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.2)
items, errors = {}, []

def collect(pg, view):
    pg.wait_for_timeout(500)
    for it in pg.evaluate(JS_COLLECT, view):
        k = it["k"]
        if k not in items:
            items[k] = {"kind": it["kind"], "tag": it["tag"], "cls": it["cls"], "views": [view], "visible": it["visible"], "pending": it["pending"], "lang": it["lang"]}
        else:
            if view not in items[k]["views"]: items[k]["views"].append(view)
            items[k]["visible"] = items[k]["visible"] or it["visible"]

def ev(pg, js):
    try: pg.evaluate(js)
    except Exception as e: errors.append("evaluate %s: %s" % (js[:60], str(e)[:160]))
    pg.wait_for_timeout(700)

def tab(pg, p):
    ev(pg, "()=>{var t=document.querySelector('.tab[data-p=\"%s\"]'); t&&t.click();}" % p)

try:
    with sync_playwright() as p:
        b = p.chromium.launch()
        loc = "en-US" if LANG == "en" else "fr-FR"
        # 1) premier lancement : écran d'intro + lieu des horaires
        ctx = b.new_context(viewport={"width": 390, "height": 844}, locale=loc, service_workers="block")
        pg = ctx.new_page()
        pg.on("pageerror", lambda e: errors.append("pageerror: " + str(e)))
        pg.route("**/sw.js", lambda r: r.abort()); pg.route("**/_vercel/**", lambda r: r.abort())
        pg.goto("http://localhost:%d/index.html" % PORT, wait_until="load"); pg.wait_for_timeout(3000)
        collect(pg, "premier-lancement")
        ctx.close()
        # 2) usage normal
        ctx = b.new_context(viewport={"width": 390, "height": 844}, locale=loc, service_workers="block")
        ctx.add_init_script("""try{ localStorage.setItem('dc_niveau','debutant');
          if(!localStorage.getItem('dc_lieu')) localStorage.setItem('dc_lieu', JSON.stringify({mode:'ville',lat:48.8566,lng:2.3522,tz:'Europe/Paris',pays:'FR',label:'Paris, France',methode:'auto'})); }catch(e){}""")
        pg = ctx.new_page()
        pg.on("pageerror", lambda e: errors.append("pageerror: " + str(e)))
        pg.route("**/sw.js", lambda r: r.abort()); pg.route("**/_vercel/**", lambda r: r.abort())
        pg.goto("http://localhost:%d/index.html" % PORT, wait_until="load"); pg.wait_for_timeout(3500)
        collect(pg, "accueil")
        ev(pg, "()=>{try{ouvrirLieu(false)}catch(e){}}"); collect(pg, "lieu"); ev(pg, "()=>{try{fermerLieu()}catch(e){}}")
        ev(pg, "()=>{var b=document.querySelector('[data-pc-etape]'); b&&b.click();}"); collect(pg, "parcours-etape")
        tabs = pg.evaluate("()=>[...document.querySelectorAll('.tab')].map(t=>t.dataset.p)")
        for t in tabs:
            tab(pg, t); pg.wait_for_timeout(1200); collect(pg, "onglet-" + t)
        tab(pg, "coran"); ev(pg, "()=>openSurah(2)"); pg.wait_for_timeout(1500); collect(pg, "sourate")
        ev(pg, "()=>surahMemo()"); collect(pg, "sourate-memo")
        tab(pg, "comprendre"); ev(pg, "()=>openSens(1)"); pg.wait_for_timeout(1500); collect(pg, "comprendre-1")
        ev(pg, "()=>openSens(111)"); pg.wait_for_timeout(1200); collect(pg, "comprendre-111")
        tab(pg, "apprendre")
        for lid in pg.evaluate("()=>LESSONS.map(l=>l.id)"):
            ev(pg, "()=>openLesson(%s)" % json.dumps(lid)); collect(pg, "lecon")
        tab(pg, "salat")
        for k in ["fajr", "dhuhr", "asr", "maghrib", "isha"]:
            ev(pg, "()=>{var b=document.querySelector('#prayerPick [data-k=\"%s\"]'); b&&b.click();}" % k); collect(pg, "priere-" + k)
        ev(pg, "()=>document.getElementById('startGuide').click()")
        for i in range(40):
            collect(pg, "guide")
            if not pg.evaluate("()=>{var n=document.getElementById('pgNext'); if(n && !n.disabled && document.querySelector('#prayerGuide.show')){n.click();return true;} return false;}"): break
        ev(pg, "()=>{try{closeGuide()}catch(e){}}")
        tab(pg, "tahajjud"); collect(pg, "tahajjud")
        tab(pg, "citadelle"); pg.wait_for_timeout(3000); collect(pg, "citadelle")
        for n in [1, 9, 25, 27, 28, 55, 123]:
            ev(pg, "()=>gotoCitChapter(%d)" % n); pg.wait_for_timeout(3000); collect(pg, "citadelle-%d" % n)
        ev(pg, "()=>{try{renderDeathList()}catch(e){}}"); collect(pg, "citadelle-deces")
        tab(pg, "outils"); pg.wait_for_timeout(800)
        ev(pg, "()=>{var b=document.getElementById('tasbihTap'); if(b){for(var i=0;i<3;i++) b.click();}}"); collect(pg, "outils-tasbih")
        ev(pg, "()=>{var b=document.getElementById('repTap'); if(b){for(var i=0;i<3;i++) b.click();}}"); collect(pg, "outils-rep")
        if pg.evaluate("()=>!!document.querySelector('.tab[data-p=\"quiz\"]')"):
            tab(pg, "quiz"); collect(pg, "quiz")
            ev(pg, "()=>{var c=document.querySelector('#quizBox .lvl-card'); c&&c.click();}"); collect(pg, "quiz-question")
            for i in range(10):
                ev(pg, "()=>{var o=document.querySelector('#quizBox .qz-opt'); o&&o.click(); var n=document.getElementById('qzNext'); n&&n.click();}")
            collect(pg, "quiz-resultat")
        b.close()
finally:
    srv.terminate()

json.dump({"lang": LANG, "count": len(items), "errors": errors, "items": items},
          open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(OUT, len(items), "unités ;", len(errors), "erreurs")
for e in errors[:10]: print("  ", e[:200])
