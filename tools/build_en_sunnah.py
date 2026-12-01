# -*- coding: utf-8 -*-
"""Remplace, dans lang/en, des passages restés en français (citations de hadiths, sens des
invocations, formules) par la traduction anglaise de sunnah.com, copiée mot pour mot.

  python tools/build_en_sunnah.py        (applique tools/sunnah_map.json)

Même mécanisme que tools/build_en_hadiths.py (HadeethEnc) :
- chaque passage de tools/sunnah_map.json donne le fichier, le texte français remplacé, le hadith
  sunnah.com (recueil + numéro + lien), les morceaux anglais EXACTS et la forme d'affichage ;
- « … » marque une coupe (début, fin ou milieu) ; aucun mot n'est ajouté, changé ou retiré ;
- le texte d'origine de chaque hadith est gardé dans la table (champ "src") : le contrôle
  tools/i18n_hadith_check.py vérifie que chaque morceau en est une sous-chaîne exacte.
Les passages de lang/en/app.js passent par tools/build_en_app.py (fichier généré).
Sans effet sur un passage déjà remplacé (le texte français n'est plus à sa place).
La clé de l'API n'est utilisée que par tools/sunnah_lib.py, jamais ici ni dans l'appli.
"""
import io, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
MAP = os.path.join(ROOT, "tools", "sunnah_map.json")


def js(s):
    return json.dumps(s, ensure_ascii=False)[1:-1]


def core(e):
    """Texte anglais de la citation (sans guillemets) : morceaux exacts, « … » aux coupes."""
    joins = e.get("joins") or []
    t = e["pieces"][0]
    for i, p in enumerate(e["pieces"][1:]):
        t += (joins[i] if i < len(joins) else " … ") + p
    if e.get("lead"):
        t = "…" + t
    if e.get("trail"):
        t = t + "…"
    if e.get("keep"):
        t = t + " " + e["keep"]
    return t


def render(e):
    """Texte affiché : reprend la forme du français (guillemets, gras entier ou partiel)."""
    fr = (e.get("fr") or "").strip()
    quoted = fr.startswith("«")
    inner = fr.strip("«» ").strip() if quoted else fr
    whole_bold = inner.startswith("<b>") and inner.endswith("</b>") and inner.count("<b>") == 1
    t = core(e)
    for b in e.get("bold") or []:
        t = t.replace(b, "<b>" + b + "</b>", 1)
    if whole_bold:
        t = "<b>" + t + "</b>"
    if quoted:
        t = "“" + t + "”"
    return t + (e.get("suffix") or "")


def target(f):
    if f == "en.js":
        return os.path.join(ROOT, "lang", "en.js")
    if f == "app.js":
        return os.path.join(ROOT, "tools", "build_en_app.py")
    return os.path.join(ROOT, "lang", "en", f)


def old_new(e):
    """(ancien texte, nouveau texte) dans le fichier cible."""
    if e["file"] == "app.js":     # source Python de lang/en/app.js
        if e["kind"] == "tr-fr":
            return 'FR("%s")' % e["fr"], json.dumps(render(e), ensure_ascii=False)
        return '"%s": "@fr"' % e["key"], '"%s": %s' % (e["key"], json.dumps(render(e), ensure_ascii=False))
    if e["kind"] == "tr-fr":
        return '<span class=\\"tr-fr\\" lang=\\"fr\\">' + js(e["fr"]) + "</span>", js(render(e))
    return '"%s": "@fr"' % js(e["key"]), '"%s": "%s"' % (js(e["key"]), js(render(e)))


def main():
    m = json.load(io.open(MAP, encoding="utf-8"))
    by_file = {}
    for e in m["entries"]:
        by_file.setdefault(e["file"], []).append(e)
    done = skipped = 0
    for fname, ents in by_file.items():
        path = target(fname)
        s = io.open(path, encoding="utf-8", newline="").read()
        # de la fin vers le début : les positions (relevées sur le fichier d'origine) restent justes
        for e in sorted(ents, key=lambda x: -x["pos"]):
            old, new = old_new(e)
            pos = e["pos"]
            if s[pos:pos + len(old)] != old:
                skipped += 1
                continue
            s = s[:pos] + new + s[pos + len(old):]
            done += 1
        io.open(path, "w", encoding="utf-8", newline="").write(s)
    print("remplacés : %d · déjà faits ou introuvables : %d" % (done, skipped))
    if "app.js" in by_file:
        print("→ relancer : python tools/build_en_app.py")


if __name__ == "__main__":
    main()
