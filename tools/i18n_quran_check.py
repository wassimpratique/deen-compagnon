# -*- coding: utf-8 -*-
"""Contrôle des citations coraniques anglaises (licence QuranEnc + règle « miroir du français »).

Pour chaque texte de lang/en.js et lang/en/*.js qui cite un verset Saheeh International
(quran/en/N.json) :
  1. le passage cité doit être une sous-chaîne EXACTE du verset (appels de note [n] compris) :
     aucun mot changé, aucune note retirée ;
  2. s'il commence ou s'arrête au milieu du verset, la coupe doit être marquée par « … ».
Usage : python tools/i18n_quran_check.py      (code de sortie 1 s'il y a une erreur)"""
import difflib, glob, html, io, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = 24
TRAIL = " \t.,;:!?\"'’”»-–—"   # ponctuation de fin de verset qu'on peut laisser tomber sans « … »


def plain(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s))


V = {}
for f in glob.glob(os.path.join(ROOT, "quran", "en", "*.json")):
    s = int(os.path.basename(f)[:-5])
    for v in json.load(io.open(f, encoding="utf-8"))["v"]:
        V[(s, v["n"])] = v["t"]
nonote = {k: re.sub(r" ([,.;:!?])", r"\1", re.sub(r" {2,}", " ", re.sub(r"\[\d+\]", "", t))).strip() for k, t in V.items()}
SH = {}
for k, t in V.items():
    for src in {t, nonote[k]}:
        for i in range(0, len(src) - K + 1):
            SH.setdefault(src[i:i + K], set()).add(k)

texts = []
for f in [os.path.join(ROOT, "lang", "en.js")] + sorted(glob.glob(os.path.join(ROOT, "lang", "en", "*.js"))):
    raw = io.open(f, encoding="utf-8").read()
    for m in re.finditer(r'"((?:[^"\\\n]|\\.)*)"', raw):
        try:
            s = json.loads('"' + m.group(1) + '"')
        except ValueError:
            continue
        if len(s) >= K:
            texts.append((os.path.relpath(f, ROOT), s))

# Explications rédigées par l'app (tafsîr résumé) qui ressemblent à un verset sans le citer
PARAPHRASES = {("en.js", "3:16"), ("sens.js", "4:69"), ("sens.js", "107:1")}
errors, warns, cites = [], [], 0
for f, s in texts:
    e = plain(s)
    cand = {}
    for i in range(0, len(e) - K + 1):
        for k in SH.get(e[i:i + K], ()):
            cand[k] = cand.get(k, 0) + 1
    found = []   # (taille, a0, a1, k, groupe)
    for k, c in cand.items():
        if c < 6:
            continue
        r = V[k]
        sm = difflib.SequenceMatcher(None, e, r, autojunk=False)
        blocks = [b for b in sm.get_matching_blocks() if b.size >= 8]
        if not blocks:
            continue
        groups, cur = [], [blocks[0]]
        for b in blocks[1:]:
            p = cur[-1]
            if b.a - (p.a + p.size) <= 12 and 0 <= b.b - (p.b + p.size) <= 60:
                cur.append(b)
            else:
                groups.append(cur); cur = [b]
        groups.append(cur)
        for g in groups:
            tot = sum(b.size for b in g)
            # passage significatif : au moins 35 caractères, ou le verset presque entier
            if max(b.size for b in g) < 25 or (tot < 35 and tot < 0.8 * len(r)):
                continue
            found.append((tot, g[0].a, g[-1].a + g[-1].size, k, g))
    # une région du texte = un seul verset (celui qui correspond le mieux)
    found.sort(key=lambda x: -x[0])
    kept = []
    for x in found:
        if all(x[2] <= y[1] or x[1] >= y[2] for y in kept):
            kept.append(x)
    for tot, a0, a1, k, g in kept:
        r = V[k]
        if (os.path.basename(f), "%d:%d" % k) in PARAPHRASES:
            continue
        cites += 1
        ref = "%d:%d" % k
        if len(g) > 1:
            b0, b1 = g[0].b, g[-1].b + g[-1].size
            errors.append("%s %s : passage MODIFIÉ\n    EN : %s\n    Saheeh : %s" % (f, ref, e[a0:a1], r[b0:b1]))
            continue
        b = g[0]
        before = e[max(0, b.a - 4):b.a]
        after = e[b.a + b.size:b.a + b.size + 4]
        if b.b > 0 and r[:b.b].strip(TRAIL + "[]0123456789") and "…" not in before:
            warns.append("%s %s : coupe au début sans « … » : %s" % (f, ref, e[b.a:b.a + 70]))
        rest = r[b.b + b.size:]
        mn = re.match(r"\[\d+\]", rest)
        if mn and not e[b.a + b.size:].startswith(mn.group(0)):
            errors.append("%s %s : appel de note %s retiré à la fin : …%s" % (f, ref, mn.group(0), e[max(0, b.a + b.size - 60):b.a + b.size]))
        if re.sub(r"\[\d+\]", "", rest).strip(TRAIL) and "…" not in after:
            warns.append("%s %s : coupe à la fin sans « … » : …%s" % (f, ref, e[max(0, b.a + b.size - 70):b.a + b.size]))

print("%d citations coraniques contrôlées dans %d textes" % (cites, len(texts)))
for x in errors:
    print("ERREUR", x)
for x in warns:
    print("ATTENTION", x)
print("%d erreur(s), %d avertissement(s)" % (len(errors), len(warns)))
sys.exit(1 if errors else 0)
