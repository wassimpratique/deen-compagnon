# -*- coding: utf-8 -*-
"""Génère hadiths/nawawi.json (40 hadiths de Nawawî, 42 avec les ajouts d'Ibn Rajab)
depuis HadeethEnc.com : arabe, français et anglais copiés tels quels, sans modification.

  python tools/build_nawawi.py

Conditions de HadeethEnc.com : aucune modification, ajout ni suppression ; citer
HadeethEnc.com et la version ; garder les informations de version ; mettre à jour.
Mise à jour : retélécharger https://hadeethenc.com/en/browse/download/en/csv et
.../fr/csv dans tools/sources/hadeethenc/, ajuster les noms ci-dessous, relancer.
L'appariement n° Nawawî -> identifiant HadeethEnc a été fait sur le texte arabe et
vérifié titre par titre le 28/11/2026 (42/42).
"""
import io, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hadeethenc_lib import load
sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDS = {1: "66511", 2: "4563", 3: "66512", 4: "66513", 5: "66514", 6: "66515", 7: "66516", 8: "4211",
       9: "66517", 10: "66518", 11: "66519", 12: "65255", 13: "66520", 14: "4714", 15: "5437", 16: "4709",
       17: "66521", 18: "4302", 19: "66522", 20: "66523", 21: "66524", 22: "66525", 23: "66526", 24: "4810",
       25: "4558", 26: "66527", 27: "66540", 28: "66529", 29: "66530", 30: "66510", 31: "4307", 32: "66531",
       33: "66532", 34: "65001", 35: "4706", 36: "4801", 37: "66533", 38: "66534", 39: "4216", 40: "4704",
       41: "66535", 42: "5456"}
VERSIONS = {"en": "v1.25.0 (2026-05-10)", "fr": "v1.17.0 (2026-05-10)"}


def main():
    en, fr = load("en"), load("fr")
    out = []
    for n in range(1, 43):
        i = IDS[n]
        e, f = en[i], fr[i]
        out.append({"n": n, "id": i, "ar": e["hadith_text_ar"], "fr": f["hadith_text"], "en": e["hadith_text"],
                    "ref": {"fr": f["takhrij"], "en": e["takhrij"]}, "grade": {"fr": f["grade"], "en": e["grade"]},
                    "link": {"fr": "https://hadeethenc.com/fr/browse/hadith/" + i, "en": e["link"]}})
    data = {"info": {"source": "HadeethEnc.com — Encyclopédie des hadiths prophétiques traduits",
                     "versions": VERSIONS, "url": "https://hadeethenc.com",
                     "conditions": "Texte publié, non modifié ; source et version citées."},
            "hadiths": out}
    io.open(os.path.join(ROOT, "hadiths", "nawawi.json"), "w", encoding="utf-8", newline="\n").write(
        json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    print("hadiths/nawawi.json : %d hadiths" % len(out))


if __name__ == "__main__":
    main()
