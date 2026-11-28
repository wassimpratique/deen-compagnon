import csv, io, re, json, os, unicodedata
csv.field_size_limit(10**9)
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sources", "hadeethenc") + os.sep
def load(lang):
    f = {"en": "hadeethenc_en_v1.25.0.csv", "fr": "hadeethenc_fr_v1.17.0.csv"}[lang]
    lines = io.open(ROOT + f, encoding="utf-8").read().split("\n")
    k = next(i for i, l in enumerate(lines) if l.startswith("id,title_ar"))
    rows = list(csv.DictReader(io.StringIO("\n".join(lines[k:]))))
    return {r["id"]: r for r in rows}
AR_DIAC = re.compile(r"[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]")
def nar(s):
    s = AR_DIAC.sub("", s or "")
    s = s.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا").replace("ة", "ه").replace("ى", "ي")
    s = re.sub(r"[^\u0621-\u064A ]", " ", s)
    return re.sub(r"\s+", " ", s).strip()
