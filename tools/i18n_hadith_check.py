# -*- coding: utf-8 -*-
"""Contrôle des textes HadeethEnc.com intégrés à l'app.

  python tools/i18n_hadith_check.py

1. Chaque passage de tools/hadeethenc_map.json : chaque morceau anglais est une sous-chaîne
   EXACTE du hadith HadeethEnc indiqué, et le texte affiché est bien présent dans le fichier.
2. hadiths/nawawi.json : arabe, français et anglais identiques au CSV HadeethEnc (42/42).
Sortie non nulle au moindre écart.
"""
import io, json, os, re, subprocess, sys, glob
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
    ns = check_sunnah(errs)
    print("passages vérifiés : %d · Nawawî : %d · sunnah.com : %d" % (len(m["entries"]), len(hs), ns))
    for x in errs:
        print("  ✗", x)
    print("OK" if not errs else "%d ERREUR(S)" % len(errs))
    sys.exit(1 if errs else 0)


def check_sunnah(errs):
    import build_en_sunnah as B
    import sunnah_lib as S
    p = os.path.join(ROOT, "tools", "sunnah_map.json")
    if not os.path.exists(p):
        return 0
    sm = json.load(io.open(p, encoding="utf-8"))
    idx = {}
    for f in glob.glob(os.path.join(S.CACHE, "*.json")):
        b = json.load(io.open(f, encoding="utf-8")).get("__body")
        for h in ([b] if b and "hadith" in b else (b or {}).get("data", []) if isinstance((b or {}).get("data"), list) else []):
            if isinstance(h, dict) and "hadithNumber" in h:
                idx.setdefault((h.get("collection"), h["hadithNumber"]), h)
    for e in sm["entries"]:
        tag = "sunnah #%d (%s)" % (e["n"], e["ref"])
        src, k0 = e["src"], 0
        joins = e.get("joins") or []
        for i, piece in enumerate(e["pieces"]):
            k = src.find(piece, k0)
            if k < 0:
                errs.append("%s : morceau absent du hadith : %s" % (tag, piece[:70]))
                break
            if i and i - 1 < len(joins) and joins[i - 1] == " " and not re.fullmatch(r"[\s\d\"'“”]*", src[k0:k]):
                errs.append("%s : morceaux collés par-dessus du texte" % tag)
            k0 = k + len(piece)
        if B.render(e) != e["en"]:
            errs.append("%s : texte affiché ≠ rendu recalculé" % tag)
        if (e["coll"], e["num"]) in idx and S.norm_src(S.english(idx[(e["coll"], e["num"])])[0]) != src:
            errs.append("%s : le texte gardé diffère de la réponse de sunnah.com en cache" % tag)
        if e["file"] == "app.js":
            for f, shown in (("tools/build_en_app.py", json.dumps(e["en"], ensure_ascii=False)),
                             ("lang/en/app.js", B.js(e["en"]))):
                if shown not in io.open(os.path.join(ROOT, f), encoding="utf-8").read():
                    errs.append("%s : texte affiché introuvable dans %s" % (tag, f))
        else:
            if B.js(e["en"]) not in io.open(B.target(e["file"]), encoding="utf-8").read():
                errs.append("%s : texte affiché introuvable dans %s" % (tag, e["file"]))
    env = os.path.join(ROOT, ".env")
    if os.path.exists(env):
        mk = re.search(r"SUNNAH_API_KEY\s*=\s*['\"]?([^'\"\s]+)", io.open(env, encoding="utf-8").read())
        if mk:
            r = subprocess.run(["git", "grep", "-F", "-l", mk.group(1)], cwd=ROOT, capture_output=True, text=True)
            if r.stdout.strip():
                errs.append("CLÉ API sunnah.com présente dans des fichiers suivis : " + ", ".join(r.stdout.split()))
    return len(sm["entries"])


if __name__ == "__main__":
    main()
