# -*- coding: utf-8 -*-
"""Remplace, dans lang/en, les citations de hadiths restées en français par la traduction
anglaise de HadeethEnc.com (texte copié mot pour mot, « … » aux coupes).

  python tools/build_en_hadiths.py            (applique tools/hadeethenc_map.json)

La table tools/hadeethenc_map.json décrit chaque passage : fichier, texte français remplacé,
identifiant HadeethEnc, morceaux anglais exacts. Le contrôle est tools/i18n_hadith_check.py.
Sans effet si un passage a déjà été remplacé (le texte français n'est plus là).
"""
import io, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")


def js(s):
    return json.dumps(s, ensure_ascii=False)[1:-1]


def render(e):
    """Texte anglais affiché, en reprenant la forme du français (guillemets, gras)."""
    fr = e.get("fr", "")
    inner = fr.strip()
    quoted = inner.startswith("«")
    core = inner.strip("«» ").strip()
    bold = core.startswith("<b>") and core.endswith("</b>") and core.count("<b>") == 1
    t = e["en"]
    if bold:
        t = "<b>" + t + "</b>"
    if quoted:
        t = "“" + t + "”"
    return t


def main():
    m = json.load(io.open(os.path.join(ROOT, "tools", "hadeethenc_map.json"), encoding="utf-8"))
    # source et lien affichés sous chaque extrait (i18n.js, citer)
    src = sorted({(e["en"], e["link"]) for e in m["entries"]})
    assert len({t for t, _ in src}) == len(src), "un extrait, deux liens"
    with io.open(os.path.join(ROOT, "lang", "en", "hadith_sources.js"), "w", encoding="utf-8", newline="\n") as f:
        f.write("/* GÉNÉRÉ par tools/build_en_hadiths.py : [extrait affiché, lien du hadith complet sur HadeethEnc.com] */\n")
        f.write('DC_I18N.content("en", "he_src", ' + json.dumps(src, ensure_ascii=False, indent=1) + ");\n")
    by_file = {}
    for e in m["entries"]:
        if e["file"].startswith("tools/"):
            continue
        by_file.setdefault(e["file"], []).append(e)
    done = skipped = 0
    for fname, ents in by_file.items():
        path = os.path.join(ROOT, "lang", fname) if fname == "en.js" else os.path.join(ROOT, "lang", "en", fname)
        s = io.open(path, encoding="utf-8").read()
        for e in sorted(ents, key=lambda x: -x.get("pos", 0) if "pos" in x else 0):
            if e["kind"] == "tr-fr":
                old = '<span class=\\"tr-fr\\" lang=\\"fr\\">' + js(e["fr"]) + "</span>"
                new = js(render(e))
                n = s.count(old)
                if n == 0:
                    skipped += 1
                    continue
                s = s.replace(old, new, 1)
                done += 1
            else:  # "@fr" : valeur d'un champ ou d'une clé de l'interface
                key = js(e["key"])
                old = '"%s": "@fr"' % key
                pos = e["pos"]
                if s[pos:pos + len(old)] != old:
                    skipped += 1
                    continue
                s = s[:pos] + '"%s": "%s"' % (key, js("“" + e["en"] + "”")) + s[pos + len(old):]
                done += 1
        io.open(path, "w", encoding="utf-8", newline="\n").write(s)
    print("remplacés : %d · déjà faits ou introuvables : %d" % (done, skipped))


if __name__ == "__main__":
    main()
