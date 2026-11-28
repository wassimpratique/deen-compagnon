# -*- coding: utf-8 -*-
"""Contrôle des textes HadeethEnc.com intégrés à l'app.

  python tools/i18n_hadith_check.py

1. Chaque passage de tools/hadeethenc_map.json : chaque morceau anglais est une sous-chaîne
   EXACTE du hadith HadeethEnc indiqué, et le texte affiché est bien présent dans le fichier.
2. hadiths/nawawi.json : arabe, français et anglais identiques au CSV HadeethEnc (42/42).
Sortie non nulle au moindre écart.
"""
import io, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hadeethenc_lib import load
from build_en_hadiths import render, js
sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    en, fr = load("en"), load("fr")
    errs = []
    m = json.load(io.open(os.path.join(ROOT, "tools", "hadeethenc_map.json"), encoding="utf-8"))
    for e in m["entries"]:
        src = en.get(e["id"], {}).get("hadith_text", "")
        for p in e["pieces"]:
            if p not in src:
                errs.append("morceau absent du hadith %s : %s" % (e["id"], p[:70]))
        f = e["file"]
        path = os.path.join(ROOT, f) if f.startswith("tools/") else os.path.join(ROOT, "lang", f) if f == "en.js" else os.path.join(ROOT, "lang", "en", f)
        txt = io.open(path, encoding="utf-8").read()
        shown = e["en"] if f.startswith("tools/") else js(render(e)) if e["kind"] == "tr-fr" else js("“" + e["en"] + "”")
        if shown not in txt:
            errs.append("texte affiché introuvable dans %s : %s" % (f, e["en"][:70]))
    n = json.load(io.open(os.path.join(ROOT, "hadiths", "nawawi.json"), encoding="utf-8"))
    hs = n["hadiths"]
    if len(hs) != 42:
        errs.append("nawawi.json : %d hadiths au lieu de 42" % len(hs))
    for h in hs:
        i = h["id"]
        if h["en"] != en[i]["hadith_text"] or h["ar"] != en[i]["hadith_text_ar"] or h["fr"] != fr[i]["hadith_text"]:
            errs.append("nawawi.json : hadith %d différent de HadeethEnc %s" % (h["n"], i))
    print("passages vérifiés : %d · Nawawî : %d" % (len(m["entries"]), len(hs)))
    for x in errs:
        print("  ✗", x)
    print("OK" if not errs else "%d ERREUR(S)" % len(errs))
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
