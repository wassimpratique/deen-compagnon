# -*- coding: utf-8 -*-
"""Captures FR / EN de Deen Compagnon (Playwright, 390x844, service worker coupe).

Usage :
  python tools/i18n_captures.py <dossier_sortie> <fr|en> [--manual]
    --manual : le contexte est en francais (locale fr-FR) et on passe en anglais
               via le selecteur de langue (teste le reglage manuel + le rechargement).
Sortie : un PNG par vue + erreurs.json (erreurs JS de la page).
"""
import json, os, subprocess, sys, time
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out, lang = sys.argv[1], sys.argv[2]
manual = "--manual" in sys.argv
os.makedirs(out, exist_ok=True)
PORT = 8765
srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT)], cwd=ROOT,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.2)
errs = []

def shot(pg, name, full=False):
    pg.wait_for_timeout(700)
    pg.screenshot(path=os.path.join(out, name + ".png"), full_page=full)

def tab(pg, p):
    pg.evaluate("p=>{var t=document.querySelector('.tab[data-p=\"'+p+'\"]'); t&&t.click();}", p)
    pg.wait_for_timeout(900)

try:
    with sync_playwright() as p:
        b = p.chromium.launch()
        loc = "en-US" if (lang == "en" and not manual) else "fr-FR"
        ctx = b.new_context(viewport={"width": 390, "height": 844}, locale=loc,
                            device_scale_factor=2, service_workers="block")
        # Pas d'intro « 1er lancement » ni de bandeaux qui masquent l'ecran
        ctx.add_init_script("""try{ if(!sessionStorage.getItem('cap_init')){ sessionStorage.setItem('cap_init','1');
          localStorage.setItem('dc_niveau','debutant');
          localStorage.setItem('dc_lieu', JSON.stringify({mode:'ville',lat:48.8566,lng:2.3522,tz:'Europe/Paris',pays:'FR',label:'Paris, France',methode:'auto'})); } }catch(e){}""")
        pg = ctx.new_page()
        pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
        pg.on("console", lambda m: errs.append("console.error: " + m.text) if m.type == "error" else None)
        pg.route("**/sw.js", lambda r: r.abort())
        pg.route("**/_vercel/**", lambda r: r.abort())
        pg.goto("http://localhost:%d/index.html" % PORT, wait_until="load")
        pg.wait_for_timeout(2500)
        if manual:
            pg.evaluate("()=>{var s=document.getElementById('langSel'); if(s){ s.value='en'; s.dispatchEvent(new Event('change',{bubbles:true})); }}")
            pg.wait_for_timeout(500)
            pg.wait_for_load_state("load")
            pg.wait_for_timeout(2500)
        info = pg.evaluate("()=>({lang:document.documentElement.lang, nav:navigator.language})")
        shot(pg, "01-accueil")
        pg.evaluate("()=>{var x=document.querySelector('[data-adr-close]'); if(x && !document.getElementById('adrBar').hidden) x.click();}")
        pg.evaluate("()=>{try{ouvrirLieu(true)}catch(e){}}"); shot(pg, "00-lieu")
        pg.evaluate("()=>{try{fermerLieu()}catch(e){}}")
        # parcours debutant (en haut de l'accueil) : ouvrir la 1re etape
        pg.evaluate("()=>{var e=document.querySelector('#parcours'); e&&e.scrollIntoView();}")
        shot(pg, "02-parcours")
        # reglages + formulaire de suggestion (bas de l'accueil)
        pg.evaluate("()=>{var e=document.querySelector('#reglages')||document.querySelector('.sout'); e&&e.scrollIntoView({block:'center'});}")
        shot(pg, "03-reglages")
        pg.evaluate("()=>{var e=document.querySelector('#soutForm'); e&&e.scrollIntoView({block:'center'});}")
        shot(pg, "04-suggestion")
        tab(pg, "coran"); shot(pg, "05-coran-liste")
        pg.evaluate("()=>openSurah(1)"); pg.wait_for_timeout(1500); shot(pg, "06-coran-fatiha")
        tab(pg, "salat"); shot(pg, "07-priere")
        pg.evaluate("()=>{var e=document.querySelector('#salatSteps'); e&&e.scrollIntoView();}"); shot(pg, "08-priere-etapes")
        pg.evaluate("()=>document.getElementById('startGuide').click()"); pg.wait_for_timeout(800); shot(pg, "09-guide-pas-a-pas")
        pg.evaluate("()=>{var n=document.getElementById('pgNext'); if(n){n.click();n.click();}}"); pg.wait_for_timeout(500); shot(pg, "10-guide-etape3")
        pg.evaluate("()=>{try{closeGuide()}catch(e){}}")
        tab(pg, "wudu"); shot(pg, "11-ablutions")
        pg.evaluate("()=>window.scrollBy(0,700)"); shot(pg, "12-ablutions-suite")
        tab(pg, "citadelle"); pg.wait_for_timeout(2500); shot(pg, "13-citadelle-liste")
        pg.evaluate("()=>gotoCitChapter(1)"); pg.wait_for_timeout(3000); shot(pg, "14-citadelle-chapitre")
        tab(pg, "apprendre"); shot(pg, "15-apprendre")
        pg.evaluate("()=>openLesson('5-piliers')"); pg.wait_for_timeout(600); shot(pg, "16-lecon")
        tab(pg, "duas"); shot(pg, "17-duas")
        tab(pg, "comprendre"); pg.evaluate("()=>openSens(112)"); pg.wait_for_timeout(1500); shot(pg, "18-comprendre")
        tab(pg, "tahajjud"); shot(pg, "19-tahajjud")
        tab(pg, "outils"); shot(pg, "20-outils")
        tab(pg, "rappels"); shot(pg, "21-rappels")
        tab(pg, "hadiths"); pg.wait_for_timeout(1200); shot(pg, "22-hadiths")
        tab(pg, "kahf"); pg.wait_for_timeout(1500); shot(pg, "23-kahf")
        if pg.evaluate("()=>!!document.querySelector('.tab[data-p=\"quiz\"]')"):
            tab(pg, "quiz"); shot(pg, "24-quiz")
        # coque de l'app (PWA installée / app native) : barre du bas + feuille « Plus »
        tab(pg, "home")
        pg.evaluate("()=>{var s=document.createElement('script'); s.src='app-shell.js'; document.body.appendChild(s);}")
        pg.wait_for_timeout(1200)
        pg.evaluate("()=>{var n=document.querySelectorAll('#appnav button'); if(n.length) n[n.length-1].click();}")
        shot(pg, "25-app-plus")
        b.close()
finally:
    srv.terminate()
json.dump({"info": info if 'info' in dir() else None, "errors": errs}, open(os.path.join(out, "erreurs.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("captures dans", out, "| erreurs JS :", len(errs))
for e in errs[:20]: print(" ", e[:300])
