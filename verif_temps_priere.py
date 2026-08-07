# -*- coding: utf-8 -*-
"""Verifie que la lecon 'Les temps de priere' s'affiche et s'ouvre reellement.

Un objet ajoute dans LESSONS ne prouve rien : il faut que la carte apparaisse
dans le hub Apprendre et que le detail s'ouvre avec ses sections.

    python verif_temps_priere.py [url]
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

CIBLE = sys.argv[1] if len(sys.argv) > 1 else Path("index.html").resolve().as_uri()

SECTIONS_ATTENDUES = [
    "L'erreur la plus courante",
    "Les 5 plages",
    "Les 3 moments",
    "Deux nuances",
]

echecs = []

with sync_playwright() as p:
    nav = p.chromium.launch()
    page = nav.new_page()
    page.goto(CIBLE)
    page.wait_for_timeout(1500)

    page.click('.tab[data-p="apprendre"]')
    page.wait_for_timeout(400)

    cartes = page.locator(".les-card, .les-c, [onclick*='openLesson']")
    print(f"Cartes de lecons dans le hub : {cartes.count()}")

    carte = page.locator("text=Les temps de prière (les waqt)").first
    if carte.count() == 0:
        echecs.append("la carte 'Les temps de priere' n'apparait pas dans le hub")
    else:
        print("OK - la carte apparait dans le hub Apprendre")
        carte.click()
        page.wait_for_timeout(400)
        texte = page.inner_text("#apprendre")
        for h in SECTIONS_ATTENDUES:
            if h not in texte:
                echecs.append(f"section manquante a l'ouverture : {h}")
        if "plage, pas un instant" not in texte and "PLAGE" not in texte.upper():
            echecs.append("le point central (plage vs instant) ne s'affiche pas")
        print(f"OK - lecon ouverte, {len(texte)} caracteres rendus")

    # Le renvoi ajoute dans la lecon istikhara
    page.click('.tab[data-p="apprendre"]')
    page.wait_for_timeout(300)
    isti = page.locator("text=La prière de consultation (Salât al-Istikhâra)").first
    if isti.count() == 0:
        echecs.append("la lecon istikhara a disparu")
    else:
        isti.click()
        page.wait_for_timeout(400)
        t = page.inner_text("#apprendre")
        if "temps de réprobation" not in t:
            echecs.append("le renvoi vers les temps de reprobation n'est pas dans l'istikhara")
        else:
            print("OK - l'istikhara renvoie bien vers les temps de reprobation")

    nav.close()

print()
if echecs:
    for e in echecs:
        print("ECHEC -", e)
    sys.exit(1)
print("TOUS LES TESTS PASSENT")
