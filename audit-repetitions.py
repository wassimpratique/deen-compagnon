#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Recense TOUTES les formules de Deen Compagnon pour lesquelles un nombre de
répétitions est prescrit ou conseillé.

Deux sources, parce que le contenu de l'app vient de deux endroits :
  1. les tableaux JS de index.html (DUAS, ADHKAR, TIBB…) — contenu local ;
  2. l'API Citadelle (132 chapitres) — contenu chargé à distance.

Sortie : un inventaire trié, pour décider ce qui mérite d'entrer dans un
compteur. On n'invente aucun nombre : on ne relève que ceux déjà écrits.

Usage : python audit-repetitions.py
"""

import json
import re
import sys
import urllib.request

API = "https://deen-compagnon.vercel.app/api/citadelle"

# Motifs de répétition, en chiffres comme en lettres, arabe inclus.
NOMBRES_MOTS = {
    "une": 1, "deux": 2, "trois": 3, "quatre": 4, "cinq": 5, "six": 6,
    "sept": 7, "huit": 8, "neuf": 9, "dix": 10, "onze": 11, "douze": 12,
    "vingt": 20, "trente": 30, "cent": 100, "mille": 1000,
}

MOTIFS = [
    re.compile(r"[×xX]\s*(\d+)"),                        # ×3, x7
    re.compile(r"\((\d+)\s*fois\)", re.I),               # (3 fois)
    re.compile(r"(\d+)\s*fois", re.I),                   # 3 fois, 100 fois
    re.compile(r"\(\s*(ثلاث|سبع|عشر|مائة|مئة)\s*", re.U),  # arabe
    re.compile(r"\b(" + "|".join(NOMBRES_MOTS) + r")\s+fois", re.I),
]


def nombres_dans(texte):
    """Renvoie l'ensemble des nombres de répétition trouvés dans un texte."""
    if not texte:
        return set()
    trouves = set()
    for m in MOTIFS:
        for g in m.findall(texte):
            g = g.strip()
            if g.isdigit():
                n = int(g)
                # On ignore les nombres qui ne sont visiblement pas des
                # comptes de répétition (années, numéros de hadith, versets).
                if 2 <= n <= 1000:
                    trouves.add(n)
            elif g.lower() in NOMBRES_MOTS:
                trouves.add(NOMBRES_MOTS[g.lower()])
            else:
                trouves.add({"ثلاث": 3, "سبع": 7, "عشر": 10,
                             "مائة": 100, "مئة": 100}.get(g, 0))
    trouves.discard(0)
    return trouves


def depuis_index(chemin="index.html"):
    """Extrait les objets {title/t, ar, ph, when, times…} des tableaux JS."""
    try:
        s = open(chemin, encoding="utf-8").read()
    except OSError as e:
        print("index.html illisible :", e, file=sys.stderr)
        return []

    resultats = []
    # Chaque objet de données tient sur un bloc { ... } contenant un champ ar:
    for bloc in re.finditer(r"\{[^{}]*\bar\s*:\s*\"(.*?)\"[^{}]*\}", s, re.S):
        obj = bloc.group(0)
        titre = re.search(r"\b(?:title|t)\s*:\s*\"(.*?)\"", obj, re.S)
        titre = titre.group(1) if titre else "(sans titre)"
        champs = " ".join(re.findall(r":\s*\"(.*?)\"", obj, re.S))
        n = nombres_dans(champs)
        if n:
            resultats.append(("index.html", titre[:70], sorted(n)))
    return resultats


def depuis_citadelle():
    """Parcourt les 132 chapitres de la Citadelle."""
    resultats = []
    try:
        index = json.load(urllib.request.urlopen(API, timeout=60))
    except Exception as e:
        print("API Citadelle injoignable :", e, file=sys.stderr)
        return resultats

    chapitres = index.get("chapters", [])
    print("... %d chapitres a parcourir" % len(chapitres), file=sys.stderr)
    for i, c in enumerate(chapitres, 1):
        titre = (c.get("title") or "").strip()
        try:
            j = json.load(urllib.request.urlopen(
                API + "?p=" + c["id"], timeout=60))
        except Exception:
            continue
        if i % 20 == 0:
            print("    %d/%d" % (i, len(chapitres)), file=sys.stderr)
        for it in j.get("items", []):
            champs = " ".join(str(it.get(k) or "")
                              for k in ("ar", "ph", "fr", "note", "src"))
            n = nombres_dans(champs)
            if n:
                resultats.append(("Citadelle", titre[:70], sorted(n)))
    return resultats


def main():
    lignes = depuis_index() + depuis_citadelle()

    print("")
    print("=" * 78)
    print("FORMULES AVEC UN NOMBRE DE REPETITIONS PRESCRIT")
    print("=" * 78)
    if not lignes:
        print("Aucune trouvee.")
        return 0

    par_source = {}
    for src, titre, nombres in lignes:
        par_source.setdefault(src, []).append((titre, nombres))

    for src in sorted(par_source):
        print("\n--- %s (%d entrees) ---" % (src, len(par_source[src])))
        vus = set()
        for titre, nombres in par_source[src]:
            cle = (titre, tuple(nombres))
            if cle in vus:
                continue
            vus.add(cle)
            print("  %-62s %s" % (titre, "x".join(map(str, nombres))))

    tous = sorted({n for _, _, ns in lignes for n in ns})
    print("\n" + "=" * 78)
    print("Nombres rencontres :", ", ".join(map(str, tous)))
    print("Total d'entrees concernees :", len(lignes))
    return 0


if __name__ == "__main__":
    sys.exit(main())
