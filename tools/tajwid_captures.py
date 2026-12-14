"""Captures de contrôle du tajwid (14/12/2026) : leçons + lecteur coloré, 390x844.
Usage : python tools/tajwid_captures.py <dossier_sortie> [fr|en] [chromium|webkit]
"""
import os, subprocess, sys, time
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = sys.argv[1]
lang = sys.argv[2] if len(sys.argv) > 2 else "fr"
engine = sys.argv[3] if len(sys.argv) > 3 else "chromium"
os.makedirs(out, exist_ok=True)
PORT = 8766
srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT)], cwd=ROOT,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.2)
errs = []


def shot(pg, name, full=False):
    pg.wait_for_timeout(900)
    pg.screenshot(path=os.path.join(out, "%s-%s-%s.png" % (engine, lang, name)), full_page=full)


try:
    with sync_playwright() as p:
        b = getattr(p, engine).launch()
        ctx = b.new_context(viewport={"width": 390, "height": 844}, locale="en-US" if lang == "en" else "fr-FR",
                            device_scale_factor=2, service_workers="block")
        ctx.add_init_script("""try{ if(!sessionStorage.getItem('cap_init')){ sessionStorage.setItem('cap_init','1');
          localStorage.setItem('dc_niveau','debutant'); localStorage.setItem('dc_lang','%s');
          localStorage.setItem('dc_lieu', JSON.stringify({mode:'ville',lat:48.8566,lng:2.3522,tz:'Europe/Paris',pays:'FR',label:'Paris, France',methode:'auto'})); } }catch(e){}""" % lang)
        pg = ctx.new_page()
        pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
        pg.on("console", lambda m: errs.append("console.error: " + m.text) if m.type == "error" else None)
        pg.route("**/sw.js", lambda r: r.abort())
        pg.route("**/_vercel/**", lambda r: r.abort())
        pg.route("**/everyayah.com/**", lambda r: r.abort())
        pg.goto("http://localhost:%d/index.html" % PORT, wait_until="load")
        pg.wait_for_timeout(2500)
        pg.evaluate("()=>{var x=document.querySelector('[data-adr-close]'); if(x) x.click();}")
        pg.add_style_tag(content="#adrBar,.adr-bar,[data-adr]{display:none!important}")
        # 1. Liste des sourates : carte d'accès aux leçons
        pg.evaluate("()=>pcAllerOnglet('coran')")
        shot(pg, "01-liste-sourates")
        # 2. Leçons : catégorie dans Apprendre
        pg.evaluate("()=>pcAllerOnglet('apprendre')")
        pg.evaluate("()=>{var c=[...document.querySelectorAll('.les-cat')][2]; c&&c.scrollIntoView();}")
        shot(pg, "02-apprendre")
        for lid in ["tj-intro", "tj-gris", "tj-madd", "tj-noun", "tj-arret"]:
            pg.evaluate("id=>openLesson(id)", lid)
            pg.wait_for_timeout(1500)
            shot(pg, "03-%s" % lid, full=True)
        # 3. Lecteur : sourate 112 puis 2, couleurs activées
        pg.evaluate("()=>{localStorage.setItem('dc_tj','1'); pcAllerOnglet('coran'); openSurah(112);}")
        pg.wait_for_timeout(1500)
        shot(pg, "04-lecteur-112")
        pg.evaluate("()=>openSurah(2)")
        pg.wait_for_timeout(2500)
        pg.evaluate("()=>window.scrollTo(0,600)")
        shot(pg, "05-lecteur-2")
        # bouton : désactiver
        pg.evaluate("()=>{window.scrollTo(0,0); document.getElementById('surTjBtn').click();}")
        pg.wait_for_timeout(1200)
        n_tj = pg.evaluate("()=>document.querySelectorAll('#coranContent .tj').length")
        print("spans colorés après désactivation :", n_tj)
        shot(pg, "06-lecteur-2-sans")
        b.close()
finally:
    srv.terminate()
print("erreurs :", len(errs))
for e in errs[:20]:
    print("  ", e)
