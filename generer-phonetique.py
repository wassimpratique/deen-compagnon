#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Génère la phonétique française des 114 sourates, directement depuis le texte
arabe vocalisé de quran/*.json.

Pourquoi pas une translittération toute faite : les deux disponibles en ligne
sont dégradées. alquran.cloud écrit « Allazeena » pour الذين (ذ rendu par z,
donc lettre fausse pour le lecteur) ; quran.com donne « yu/minoona » et colle
les mots. Partir de l'arabe vocalisé est déterministe : chaque lettre a une
correspondance unique, aucune confusion possible.

Convention retenue : celle d'Al-Fâtiha dans index.html (`ou` et non `u`,
`'` pour la hamza et le ayn). C'est la plus lisible pour un francophone
débutant — `u` se lit « lune » en français, ce qui induit une erreur.

Ce que ça rend : les lettres et les voyelles.
Ce que ça ne rend PAS : le tajwid (prolongations, assimilations entre mots,
règles de pause). C'est une aide à la lecture, pas un substitut à
l'apprentissage auprès d'un professeur — l'app doit l'afficher ainsi.

    python generer-phonetique.py --test     # valide contre Al-Fâtiha
    python generer-phonetique.py            # génère les 114 sourates
"""

import json
import re
import sys
import unicodedata
from pathlib import Path

RACINE = Path(__file__).parent
QURAN = RACINE / "quran"

# ── caractères arabes ────────────────────────────────────────────────
FATHA, KASRA, DAMMA = "َ", "ِ", "ُ"
FATHATAN, KASRATAN, DAMMATAN = "ً", "ٍ", "ٌ"
SUKUN, SHADDA = "ْ", "ّ"
ALIF_SUSCRIT = "ٰ"   # ـٰ  (dague) : allonge en â
ALIF_WASLA = "ٱ"     # ٱ  : alif d'élision
ALIF, WAW, YA = "ا", "و", "ي"
ALIF_MAQSURA = "ى"
TA_MARBUTA = "ة"

VOYELLES = {FATHA: "a", KASRA: "i", DAMMA: "ou"}
TANWIN = {FATHATAN: "an", KASRATAN: "in", DAMMATAN: "oun"}

# Signes uthmaniques à ignorer : pauses, petits signes de récitation,
# hamza suscrite/souscrite décorative, marques de sajda.
IGNORER = set(
    "ؘؙؚؕؗ"
    "ۖۗۘۙۚۛۜ۝۞۟"
    "ۣ۠ۡۢۤۥۦۧۨ۩"
    "۪ۭ۫۬ـ"
)

CONSONNES = {
    "ء": "'",   "آ": "â",  "أ": "'",  "ؤ": "'",
    "إ": "'",   "ئ": "'",  "ب": "b",  TA_MARBUTA: "t",
    "ت": "t",   "ث": "th", "ج": "j",  "ح": "h",
    "خ": "kh",  "د": "d",  "ذ": "dh", "ر": "r",
    "ز": "z",   "س": "s",  "ش": "sh", "ص": "s",
    "ض": "d",   "ط": "t",  "ظ": "z",  "ع": "'",
    "غ": "gh",  "ف": "f",  "ق": "q",  "ك": "k",
    "ل": "l",   "م": "m",  "ن": "n",  "ه": "h",
    WAW: "w",        YA: "y",        ALIF: "",       ALIF_WASLA: "",
    ALIF_MAQSURA: "",
}

# Lettres solaires : l'article s'y assimile (ash-shams, et non al-shams)
SOLAIRES = set("تثدذرزسش"
               "صضطظلن")


DIACS = set(VOYELLES) | set(TANWIN) | {SUKUN, SHADDA, ALIF_SUSCRIT}


def sans_diac(mot: str) -> str:
    return "".join(c for c in mot if c not in DIACS)


# Le nom d'Allah s'écrit sans alif de prolongation : le â est implicite.
# Sans cas particulier, ٱللَّه est pris pour « article + lah ».
ALLAH = {
    "الله": "llâh",  "ٱلله": "llâh",
    "لله":  "li-llâh", "بالله": "bi-llâh", "والله": "wa-llâh",
    "فالله": "fa-llâh", "تالله": "ta-llâh",
    "اللهم": "Allâhoumma", "ٱللهم": "Allâhoumma",
}


def voyelle_finale(mot: str) -> str:
    """Dernier diacritique vocalique du mot (pour recoller après un cas
    particulier comme le nom d'Allah)."""
    for c in reversed(mot):
        if c in VOYELLES:
            return VOYELLES[c]
        if c in TANWIN:
            return TANWIN[c]
        if c in (SUKUN, SHADDA, ALIF_SUSCRIT):
            continue
        if c not in DIACS:
            break
    return ""


def couper_waqf(mot: str) -> str:
    """En fin de verset on s'arrête sur le sukûn : la voyelle casuelle finale
    tombe. rahîmi -> rahîm, 'âlamîna -> 'âlamîn, dîni -> dîn."""
    for suffixe in ("oun", "in", "an"):
        if mot.endswith(suffixe) and len(mot) > len(suffixe) + 1:
            return mot[: -len(suffixe)] + ("â" if suffixe == "an" else "")
    if mot.endswith(("ou", "a", "i")) and len(mot) > 2:
        # ne pas amputer une voyelle longue (â, î, oû) ni un mot d'une syllabe
        if mot.endswith("ou"):
            return mot[:-2]
        if mot[-2] not in "âîû":
            return mot[:-1]
    return mot


def nettoyer(txt: str) -> str:
    return "".join(c for c in txt if c not in IGNORER)


def translit_mot(mot: str) -> str:
    """Translittère un mot arabe vocalisé. Parcours caractère par caractère,
    en regardant la voyelle qui suit pour décider des allongements."""
    out = []
    i, n = 0, len(mot)
    while i < n:
        c = mot[i]

        # diacritique isolé (déjà consommé avec sa consonne) : on saute
        if c in VOYELLES or c in TANWIN or c in (SUKUN, SHADDA, ALIF_SUSCRIT):
            if c == ALIF_SUSCRIT:
                out.append("â")
            i += 1
            continue

        base = CONSONNES.get(c)
        if base is None:
            i += 1
            continue

        # diacritiques attachés à cette consonne
        j = i + 1
        shadda = voyelle = tanwin = False
        sukun = False
        dague = False
        while j < n and mot[j] in (SHADDA, SUKUN, ALIF_SUSCRIT,
                                   FATHA, KASRA, DAMMA,
                                   FATHATAN, KASRATAN, DAMMATAN):
            d = mot[j]
            if d == SHADDA:
                shadda = True
            elif d == SUKUN:
                sukun = True
            elif d == ALIF_SUSCRIT:
                dague = True
            elif d in VOYELLES:
                voyelle = VOYELLES[d]
            elif d in TANWIN:
                tanwin = TANWIN[d]
            j += 1

        # lettres de prolongation : و et ي sans voyelle propre, précédés
        # de la voyelle correspondante, donnent oû / î
        suivant = mot[j] if j < n else ""
        if c == ALIF and not voyelle:
            if out and out[-1] in "aiou":
                out[-1] = "â" if out[-1] == "a" else out[-1]
            elif out and out[-1] == "u" and len(out) > 1 and out[-2] == "o":
                pass
            else:
                out.append("â")
            i = j
            continue
        if c == ALIF_MAQSURA and not voyelle:
            if out and out[-1] == "a":
                out[-1] = "â"
            i = j
            continue
        if c == WAW and (sukun or not voyelle) and out and out[-1:] == ["ou"]:
            out[-1] = "oû"
            i = j
            continue
        if c == YA and (sukun or not voyelle) and out and out[-1:] == ["i"]:
            out[-1] = "î"
            i = j
            continue

        lettre = base * 2 if shadda else base
        out.append(lettre)
        if dague:
            out.append("â")          # ـٰ : allonge, ex. الرَّحْمَٰن -> rahmân
        elif voyelle:
            out.append(voyelle)
        elif tanwin:
            out.append(tanwin)
        i = j

    return "".join(out)


VOY_FIN = ("a", "i", "ou", "â", "î", "oû", "é")


def alif_otiose(mot: str) -> str:
    """Le alif muet qui suit le wâw du pluriel ne se prononce pas :
    kafaroûâ -> kafaroû."""
    return mot[:-1] if mot.endswith("oûâ") else mot


DIGRAPHES = ("kh", "gh", "th", "dh", "sh")


def degeminer_initiale(mot: str) -> str:
    """Une consonne géminée en tête de mot vient de l'assimilation avec le mot
    précédent (idghâm), pas d'une vraie gémination : elle ne se redouble pas.
    llilmouttaqîn -> lilmouttaqîn · mmin -> min · llahou -> lahou

    Exception : le nom d'Allah, dont le lâm géminé est bien réel."""
    if mot.startswith("llâh"):
        return mot
    for d in DIGRAPHES:
        if mot.startswith(d + d):
            return mot[len(d):]
    if len(mot) > 2 and mot[0] == mot[1] and mot[0].isalpha() and mot[0] not in "aeiouâîû":
        return mot[1:]
    return mot


def lier(mots):
    """Wasl : après une voyelle, l'alif de l'article et celui du nom d'Allah
    s'élident et se rattachent au mot précédent.
    yawmi + ad-dîn -> yawmi-d-dîn · bismi + llâhi -> bismi-llâhi"""
    def raccourcir(mot):
        """Le madd se raccourcit devant l'article assimilé : ihdinâ + as-sirât
        se récite ihdina-s-sirât."""
        return mot[:-1] + {"â": "a", "î": "i", "û": "ou"}[mot[-1]] if mot.endswith(("â", "î", "û")) else mot

    out = []
    for m in mots:
        if out and out[-1].endswith(VOY_FIN):
            if m.startswith("al-") or m.startswith("llâh") or (len(m) > 2 and m[0] == "a" and "-" in m[:4]):
                out[-1] = raccourcir(out[-1])
            if m.startswith("al-"):
                out[-1] += "-l-" + m[3:]
                continue
            if len(m) > 2 and m[0] == "a" and "-" in m[:4]:   # ar-, as-, ash-…
                out[-1] += "-" + m[1:]
                continue
            if m.startswith("llâh"):
                out[-1] += "-" + m
                continue
        out.append(m)
    return out


def translit_verset(ar: str, waqf: bool = True) -> str:
    ar = nettoyer(ar)
    sortie = []
    for mot in ar.split():
        if not mot.strip():
            continue

        # la conjonction wa- collée à une hamza : وَإِيَّاكَ -> wa iyyâka
        if len(mot) > 2 and mot[0] == WAW and mot[1] == FATHA and mot[2] in "أإآا":
            sortie.append("wa")
            mot = mot[2:]

        nu = sans_diac(mot)
        if nu in ALLAH:
            sortie.append(ALLAH[nu] + voyelle_finale(mot))
            continue

        art = None
        reste = mot
        if re.match(r"^[اٱ]ل", mot) and nu not in ALLAH:
            reste = mot[2:].lstrip(SUKUN)
            if reste[:1] == SHADDA:          # ٱلَّذِينَ : la shadda porte sur le lâm
                art, reste = "al-", "ل" + reste[1:]
                sortie.append(("al-" + translit_mot(reste)))
                continue
            prem = next((c for c in reste if c in CONSONNES), "")
            if prem in SOLAIRES:
                # devant un lâm on ne met pas de tiret : alladhîna
                art = "a" + CONSONNES[prem] + ("" if prem == "ل" else "-")
                reste = reste.replace(SHADDA, "", 1)  # la shadda = l'article
            else:
                art = "al-"

        t = translit_mot(reste)
        # hamza / alif de liaison en tête de mot : pas d'apostrophe initiale
        if not art and t.startswith("'") and reste[:1] in "ءأإئؤا" + ALIF_WASLA:
            t = t[1:]        # hamza initiale muette — mais jamais le ayn (ع)
        if not art and t.startswith("â") and reste[:1] in ("ا", ALIF_WASLA):
            t = "i" + t[1:]        # hamzat al-wasl : اهْدِنَا -> ihdinâ
        if art:
            t = art + t
        if t:
            sortie.append(t)

    # Une shadda en tete de mot marque l'assimilation avec le mot precedent
    # (idgham) : elle ne se redouble pas a l'ecrit.
    # houdan lilmouttaqin, et non houdan llilmouttaqin.
    sortie = [alif_otiose(degeminer_initiale(m)) for m in sortie]

    sortie = lier(sortie)

    if waqf and sortie:
        sortie[-1] = couper_waqf(sortie[-1])
    phrase = re.sub(r"\s+", " ", " ".join(sortie)).strip()
    if phrase.startswith("llâh"):
        phrase = "A" + phrase
    return phrase[:1].upper() + phrase[1:] if phrase else phrase


# ── validation contre la phonétique écrite à la main ─────────────────
REFERENCE_FATIHA = [
    ("بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ", "Bismi-llâhi-r-rahmâni-r-rahîm"),
    ("الْحَمْدُ لِلَّهِ رَبِّ الْعَالَمِينَ", "Al-hamdou li-llâhi rabbi-l-'âlamîn"),
    ("الرَّحْمَٰنِ الرَّحِيمِ", "Ar-rahmâni-r-rahîm"),
    ("مَالِكِ يَوْمِ الدِّينِ", "Mâliki yawmi-d-dîn"),
    ("إِيَّاكَ نَعْبُدُ وَإِيَّاكَ نَسْتَعِينُ", "Iyyâka na'boudou wa iyyâka nasta'în"),
    ("اهْدِنَا الصِّرَاطَ الْمُسْتَقِيمَ", "Ihdina-s-sirâta-l-moustaqîm"),
]


def test():
    print("Validation contre la phonétique manuelle d'Al-Fâtiha\n")
    for ar, attendu in REFERENCE_FATIHA:
        obtenu = translit_verset(ar)
        ok = "OK " if obtenu.lower().replace("-", " ") == attendu.lower().replace("-", " ") else "DIFF"
        print(f"[{ok}]")
        print(f"   attendu : {attendu}")
        print(f"   obtenu  : {obtenu}\n")


if __name__ == "__main__":
    if "--test" in sys.argv:
        test()
    else:
        print("lancer d'abord --test")
