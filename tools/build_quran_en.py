# -*- coding: utf-8 -*-
"""Genere quran/en/N.json depuis le CSV officiel de QuranEnc (english_saheeh).

Source : https://quranenc.com/en/browse/english_saheeh (Noor International Center,
« Saheeh International »). Conditions QuranEnc : pas de modification / ajout / suppression,
citer QuranEnc.com et le numero de version, garder les infos de version dans le fichier,
mettre a jour vers la derniere version, pas de publicite inappropriee.

Usage : python tools/build_quran_en.py chemin/vers/english_saheeh_vX-csv.1.csv
Le texte et les notes sont repris TELS QUELS (aucune retouche).
"""
import csv, io, json, os, re, sys

src = sys.argv[1]
raw = io.open(src, encoding="utf-8-sig").read()
# 1re cellule = bloc d'information de la traduction (a conserver, condition n°4)
m = re.match(r'"(Translation Info:.*?)",,,,\r?\n', raw, re.S)
info = m.group(1).strip()
ver = re.search(r"\((v[^)]+)\)", info).group(1)
rows = list(csv.DictReader(io.StringIO(raw[m.end():])))
out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "quran", "en")
os.makedirs(out_dir, exist_ok=True)
by = {}
for r in rows:
    by.setdefault(int(r["sura"]), []).append(r)
for s, lst in by.items():
    lst.sort(key=lambda r: int(r["aya"]))
    data = {
        "source": "QuranEnc.com — English Translation, Noor International Center (Saheeh International) — english_saheeh " + ver,
        "info": info,
        "v": [{"n": int(r["aya"]), "t": r["translation"], **({"f": r["footnotes"]} if r["footnotes"].strip() else {})} for r in lst],
    }
    io.open(os.path.join(out_dir, "%d.json" % s), "w", encoding="utf-8", newline="\n").write(
        json.dumps(data, ensure_ascii=False, separators=(",", ":")))
io.open(os.path.join(out_dir, "INFO.txt"), "w", encoding="utf-8", newline="\n").write(info + "\n")
print(len(by), "sourates,", len(rows), "versets, version", ver)
