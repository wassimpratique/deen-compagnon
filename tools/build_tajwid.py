"""Deen Compagnon — couleurs du tajwid (14/12/2026).

Source : cpfair/quran-tajweed (https://github.com/cpfair/quran-tajweed), licence CC BY 4.0,
annotations Hafs 'an 'Asim établies d'après les mushafs de tajwid Dar al-Maarifah et ReciteQuran.com.
Les annotations portent sur LEUR copie du texte Tanzil (tools/tajwid-src/quran-uthmani-cpfair.txt).
Notre texte (quran/N.json, Tanzil plus récent) a en plus les signes de pause, le petit mîm de l'iqlab
et le hizb : on recale chaque annotation sur NOTRE texte par alignement caractère par caractère,
et on vérifie que la lettre colorée est exactement la même.

Sortie : quran/tj/N.json = une liste par verset (même ordre que quran/N.json) de [début, fin, code],
indices en points de code dans v.ar.

Usage : python tools/build_tajwid.py   (depuis D:/deen-compagnon)
"""
import difflib
import json
import os
import sys
import unicodedata

ICI = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(ICI)
SRC = os.path.join(ICI, "tajwid-src")

CODES = {
    "hamzat_wasl": "w", "lam_shamsiyyah": "l", "silent": "s",
    "madd_2": "m2", "madd_246": "ma", "madd_munfasil": "mf", "madd_muttasil": "mt", "madd_6": "m6",
    "ghunnah": "g", "idghaam_ghunnah": "ig", "idghaam_no_ghunnah": "in", "idghaam_shafawi": "is",
    "idghaam_mutajanisayn": "ij", "idghaam_mutaqaribayn": "ik",
    "ikhfa": "k", "ikhfa_shafawi": "ks", "iqlab": "q", "qalqalah": "qq",
}
IQLAB_MIM = {"\u06e2", "\u06ed"}  # petit mîm haut / bas : signe de l'iqlab, absent du texte cpfair
# Signes que NOTRE texte a en plus (pause, hizb, mîm de l'iqlab, espace qui les sépare) : ignorés au contrôle
EXTRA = IQLAB_MIM | {chr(c) for c in range(0x06D6, 0x06DD)} | {"\u06de", "\u06e9", " "}


def core(x):
    """Les lettres et voyelles, sans les signes ajoutés, dans un ordre stable (l'ordre des signes
    combinés peut différer d'une copie de Tanzil à l'autre)."""
    return sorted(c for c in x if c not in EXTRA)


BASM = None  # = le verset 1:1 de cpfair suivi d'une espace (mêmes points de code, rempli au chargement)


def load_cp_text():
    t = {}
    for line in open(os.path.join(SRC, "quran-uthmani-cpfair.txt"), encoding="utf-8"):
        line = line.rstrip("\r\n").lstrip("\ufeff")
        if not line or line.startswith("#"):
            continue
        s, a, x = line.split("|", 2)
        t[(int(s), int(a))] = x
    return t


def main():
    global BASM
    cpt = load_cp_text()
    BASM = cpt[(1, 1)] + " "
    ann = {(e["surah"], e["ayah"]): e["annotations"]
           for e in json.load(open(os.path.join(SRC, "tajweed.hafs.uthmani-pause-sajdah.json"), encoding="utf-8"))}
    out_dir = os.path.join(SITE, "quran", "tj")
    os.makedirs(out_dir, exist_ok=True)
    total = kept = dropped_basmala = 0
    errors = []
    unknown = set()
    for s in range(1, 115):
        verses = json.load(open(os.path.join(SITE, "quran", "%d.json" % s), encoding="utf-8-sig"))
        res = []
        for v in verses:
            a, b = v["ar"], cpt[(s, v["n"])]
            anns = ann.get((s, v["n"]), [])
            # cpfair garde la basmala dans le verset 1 ; chez nous elle est affichée à part
            if v["n"] == 1 and s not in (1, 9):
                # 95 et 97 : Tanzil écrit la basmala avec une chadda sur le bâ' (liaison avec la sourate d'avant)
                variantes = [BASM, BASM[0] + "\u0651" + BASM[1:]]
                pref = next((x for x in variantes if b.startswith(x)), None)
                if pref is None:
                    errors.append((s, 1, "basmala attendue chez cpfair"))
                    continue
                off = len(pref)
                b = b[off:]
                dropped_basmala += sum(1 for x in anns if x["start"] < off)
                total += sum(1 for x in anns if x["start"] < off)
                anns = [dict(x, start=x["start"] - off, end=x["end"] - off) for x in anns if x["start"] >= off]
            # carte position cpfair -> position chez nous (blocs identiques seulement)
            pos = [None] * (len(b) + 1)
            sm = difflib.SequenceMatcher(None, b, a, autojunk=False)
            for bi, ai, size in sm.get_matching_blocks():
                for k in range(size):
                    pos[bi + k] = ai + k
            spans = []
            unmatched_b = sum(1 for k in range(len(b)) if pos[k] is None)
            if unmatched_b:
                errors.append((s, v["n"], "%d lettre(s) cpfair absentes de notre texte" % unmatched_b))
            for an in anns:
                total += 1
                code = CODES.get(an["rule"])
                if code is None:
                    unknown.add(an["rule"])
                    continue
                st, en = an["start"], an["end"]
                if pos[st] is None or pos[en - 1] is None:
                    errors.append((s, v["n"], an, "non aligné"))
                    continue
                a0, a1 = pos[st], pos[en - 1] + 1
                # le petit mîm de l'iqlab, placé juste après chez nous, fait partie de la règle
                while a1 < len(a) and a[a1] in IQLAB_MIM:
                    a1 += 1
                # contrôle : même texte une fois retirés les signes que cpfair n'a pas
                want = b[st:en]
                if core(a[a0:a1]) != core(want):
                    errors.append((s, v["n"], an, "texte différent", want, a[a0:a1]))
                    continue
                if code == "in":
                    # Idgham sans ghunna : seul le nûn / tanwîn disparaît (gris). Le lâm ou le râ' qui suit
                    # se prononce (doublé) : on le laisse hors du gris, comme dans les mushafs de tajwid.
                    j = max(a.rfind("\u0644", a0, a1), a.rfind("\u0631", a0, a1))
                    if j <= a0:
                        errors.append((s, v["n"], an, "idgham sans ghunna sans lâm ni râ'"))
                        continue
                    a1 = j
                    while a1 > a0 and a[a1 - 1] == " ":
                        a1 -= 1
                spans.append([a0, a1, code])
                kept += 1
            spans.sort()
            res.append(spans)
        with open(os.path.join(out_dir, "%d.json" % s), "w", encoding="utf-8") as f:
            json.dump(res, f, ensure_ascii=False, separators=(",", ":"))
    size = sum(os.path.getsize(os.path.join(out_dir, x)) for x in os.listdir(out_dir))
    print("annotations cpfair :", total)
    print("posées sur notre texte :", kept)
    print("dans la basmala retirée (normal) :", dropped_basmala)
    print("règles inconnues :", sorted(unknown))
    print("ERREURS :", len(errors))
    for e in errors[:15]:
        print("  ", e)
    print("taille quran/tj :", size, "octets")
    if errors or unknown:
        sys.exit(1)


if __name__ == "__main__":
    main()
