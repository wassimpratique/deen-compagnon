# -*- coding: utf-8 -*-
"""Fabrique lang/en/citadelle.js : le texte anglais de la Citadelle du Musulman, MOT POUR MOT.

  pip install pymupdf ; python tools/build_en_citadelle.py [livre.pdf]

Source : IslamHouse.com, livre 2846907 (édition « Message of The Two Holy Mosques »).
Permission écrite d'IslamHouse du 29/12/2026 (admin@islamhouse.com) : invocations complètes et
inchangées, auteur nommé, « Source : IslamHouse.com », lien du livre, contenu gratuit, dernière
version avant chaque mise à jour. Ne JAMAIS retoucher lang/en/citadelle.js à la main.

Le PDF distingue chaque texte par sa couleur. MAP dit quels passages du livre vont avec quelle
invocation de l'appli ("chapitre#index"). "3" = passage 3 du chapitre ; "2-5" = passages 2 à 5
(sans la phonétique) ; "7|début|fin" = morceau du passage 7, de « début » à « fin » inclus.
"""
import hashlib, json, os, re, sys, tempfile, urllib.request
import fitz

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = "https://d1.islamhouse.com/data/en/ih_books/single/risala_en_hisnulmuslim.pdf"
SHA256 = "95faa5fb5df9f90b4c73cddc0637b915c50d2ff7581b111c5b6f5f01ae85ef8c"   # nouvelle édition = relire MAP
PAGE = "https://islamhouse.com/en/books/2846907/"

MAP = {
 "0#0":"2-26",
 "1#0":"2","1#1":"4","1#2":"6","2#0":"2","3#0":"2","4#0":"2","4#1":"4","5#0":"2","6#0":"2","7#0":"2","8#0":"2",
 "9#0":"2","9#1":"4","9#2":"6","10#0":"2","10#1":"4","11#0":"2","12#0":"2",
 "12#1":'4|"O Allah|bones."',"12#2":'4|"And increase|in light."',"12#3":'4|"And bestow|upon light."',
 "13#0":"1 ;3","13#1":"5 ;7","14#0":"1 ;3 ;5 ;7",
 "15#0":"1 ;3","15#1":"4 ;6 ;7|He says this|faith.","15#2":"7|He invokes|should say: ;9","15#3":"10",
 "16#0":"2","16#1":"4","16#2":"6","16#3":"8","16#4":"10 ;11 ;13","16#5":"15",
 "17#0":"2 ;3","17#1":"5","17#2":"7","17#3":"9","17#4":"11","18#0":"2","18#1":"4","18#2":"6",
 "19#0":"2 ;3","19#1":"5","19#2":"7","19#3":"9","19#4":"11","19#5":"13","19#6":"15","20#0":"2","20#1":"4",
 "21#0":"2 ;3","21#1":"5","22#0":"2","23#0":"2","23#1":"4",
 "24#0":"2","24#1":"4","24#2":"6","24#3":"8","24#4":"10","24#5":"12","24#6":"14","24#7":"16","24#8":"18","24#9":"20","24#10":"22",
 "25#0":"2 ;3 ;5","25#1":"7 ;8 ;10","25#2":"12","25#3":"14 ;15 ;17","25#4":"18-23","25#5":"24 ;25","25#6":"27 ;28","25#7":"30",
 "26#0":"1 ;2 ;4 ;5 ;7",
 "27#0":"1|I seek|Satan ;2 ;3","27#1":"4-9","27#2m":"11","27#2s":"14","27#3":"16","27#4":"19","27#5":"21",
 "27#6m":"23 ;24|Four|times.","27#6s":"26 ;27","27#7m":"29","27#7s":"32","27#8":"34 ;35","27#9":"37 ;38","27#10":"40",
 "27#11":"42","27#12":"44 ;45","27#13":"47 ;48","27#14":"50","27#15m":"52","27#15s":"55","27#16m":"57","27#16s":"60",
 "27#17":"62 ;63","27#18":"65 ;66","27#19":"68 ;69","27#20":"71 ;72","27#21":"74 ;75","27#22":"77 ;78","27#23":"80 ;81","27#24":"83 ;84",
 "28#0":"1-7","28#1":"8 ;9","28#3":"13","28#4":"15","28#5":"17","28#6":"19","28#7":"21 ;23 ;25","28#8":"27","28#9":"29",
 "28#10":'31|"O Allah|Muslim."',"28#13":"33","29#0":"2","30#0":"2",
 "31#0":'1 ;3|"He should seek|he was on."',"31#1":'3|"He should stand|do so."',
 "32#0":"2","32#1":"4","32#2":"6","33#0":"2 ;4","34#0":"2","34#1":"4","35#0":"2","35#1":"4","35#2":"6","35#3":"8",
 "36#0":"2","36#1":"4","36#2":"6","37#0":"2","37#1":"4","38#0":"2","39#0":"2",
 "40#0":'1 ;3|(I seek|about."',"40#1":"3|He should say|: ;5","40#2":"6-8","41#0":"2","41#1":"4","42#0":"2","43#0":"2","44#0":"1",
 "45#0":'2|"Seeking|him."',"45#1":'2|"The Adhān|Qur’an." ;3 ;4 ;6 ;7',"46#0":"2","47#0":"2 ;3 ;5","48#0":"1 ;3",
 "49#0":"2","49#1":"4 ;5","50#0":"1 ;2","51#0":"2","51#1":"3 ;5","51#2":"7","52#0":"1 ;3","53#0":"2","54#0":"2",
 "55#0":"2","55#1":"4","55#2":"6","55#3":"8","56#0":"2 ;3 ;5 ;6","56#1":"8","57#0":"2","57#1":"3 ;5 ;6",
 "58#0":"2","59#0":"2","60#0":"2","61#0":"2","61#1":"4","62#0":"2","63#0":"2","63#1":"4","63#2":"6","64#0":"2","65#0":"2",
 "66#0":"2","67#0":"2","68#0":"2","68#1":"4","69#0":'1 ;3 ;5|In the|its end".',"69#1":'5|"Whoever|say: ;7 ;9',"70#0":"2","70#1":"4",
 "72#0":"2","73#0":"2","74#0":"1 ;2","75#0":"1","76#0":"2","77#0":"1 ;3 ;5 ;7","78#0":"2","79#0":"2","80#0":"1 ;3","81#0":"2",
 "82#0":"2","83#0":"2","84#0":"1 ;3","85#0":"2","86#0":"2","87#0":"2","88#0":"1 ;2","89#0":"2","90#0":"2","91#0":"2","92#0":"2",
 "93#0":"2","94#0":"2","95#0":"2 ;4 ;6 ;8","96#0":"2 ;4 ;6 ;8 ;9 ;11","97#0":"2","98#0":"2","99#0":"2","100#0":"2","101#0":"2",
 "101#1":"4","102#0":"1 ;3 ;5","103#0":"2","104#0":"2","105#0":"1 ;3","106#0":"1 ;3 ;4 ;6","107#0":"1-12","108#0":"1-4","109#0":"2",
 "110#0":"1-8","111#0":"1-4","112#0":"1 ;2","113#0":"1 ;2","114#0":"2","115#0":"2","116#0":"1","117#0":"2","118#0":"1-7",
 "119#0":"1-4","120#0":"5@119|“The Prophet|sun rose.”","121#0":'5@119|"He says|standing there."',"122#0":"2","122#1":"4","123#0":"1",
 "124#0":"1-5","125#0":"1","126#0":"2","127#0":"2","128#0":"2","129#0":"1-8","129#1":"9-14",
 "130#0":"1-4","130#1":"5-8","130#2":"9-12","130#3":"13-16","130#4":"17-19 ;21|“He|from him.”.","130#5":'21|"Whoever|says: ;23',
 "130#6":"24-29","130#7":"30-33","130#8":"34-41","130#9":'42 ;44|"O Allah|sustenance."',"130#10":'44|"Indeed|is: ;46 ;48|There|Allah."',
 "130#11":'48|"The lasting|are: ;50',"131#0":"1 ;2","132#0":"1-3",
}


# consignes françaises glissées dans la phonétique de l'appli (CIT_PH) : ce n'est pas le texte du livre
CONSIGNES = [["Puis, pour faire 100 :", "Then, to make 100:"], ["après Maghrib et Fajr", "after Maghrib and Fajr"],
             ["après le salâm du Fajr", "after the salâm of Fajr"], ["(×3, le matin)", "(×3, in the morning)"],
             ["(le matin)", "(in the morning)"], ["dans la journée", "during the day"], ["(×3, le soir)", "(×3, in the evening)"],
             ["(son prénom)", "(their name)"]]


def lire(pdf):
    """Découpe le livre en {chapitre: [(genre, texte)]} ; T = vert (phonétique ou verset), le reste = anglais."""
    units, ch = [], 0
    def add(k, t):
        if units and units[-1][0] == ch and units[-1][1] == k: units[-1][2] += t
        else: units.append([ch, k, t])
    for page in list(pdf)[3:]:
        for b in page.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                for s in l["spans"]:
                    if s["size"] < 11 or not ("Cambria" in s["font"] or "Arial" in s["font"]): continue
                    t = s["text"]
                    if not t.strip():
                        if units: units[-1][2] += " "
                    elif "Bold" in s["font"] and s["color"] == 0x6400:
                        m = re.match(r"\s*(\d+)\.\s", t)
                        if m and int(m[1]) == ch + 1: ch += 1
                        add("H", t)
                    else: add({0xd80: "E", 0x187600: "T"}.get(s["color"], "P"), t)
                if any("KFGQ" in s["font"] for s in l["spans"]) and units and units[-1][1] != "A": units.append([ch, "A", ""])
                elif units and not units[-1][2].rstrip().endswith("-"): units[-1][2] += " "   # « Ever-|Living » coupé en fin de ligne
                elif units: units[-1][2] = units[-1][2].rstrip()
    out = {}
    prec = None
    for c, k, t in units:
        t = net(t)
        if k == "A": prec = (c, "A"); continue
        if not t: continue
        L = out.setdefault(c, [])
        if prec == (c, k): L[-1] = (k, net(L[-1][1] + " " + t))
        else: L.append((k, t))
        prec = (c, k)
    return out


def net(t):
    return re.sub(r"\s+([,.;:!?])", r"\1", re.sub(r"\s+", " ", t)).strip()


def passage(livre, ch, spec):
    morceaux = []
    for p in spec.split(" ;"):
        p, *bornes = p.split("|")
        num, _, autre = p.partition("@")
        L = livre[int(autre or ch)]
        if "-" in num:
            a, b = map(int, num.split("-"))
            morceaux += [t for k, t in L[a:b + 1] if k in "EP" or t.startswith("{")]
            continue
        k, t = L[int(num)]
        assert k in "EP" or t.startswith("{"), (ch, spec, k, t[:40])
        if bornes:
            i = t.index(bornes[0]); j = t.index(bornes[1], i) + len(bornes[1]); t = t[i:j]
        morceaux.append(t)
    return " ".join(morceaux)


def main():
    if len(sys.argv) > 1: brut = open(sys.argv[1], "rb").read()
    else: brut = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read()
    assert hashlib.sha256(brut).hexdigest() == SHA256, "Le livre a changé sur IslamHouse : relire MAP avant de régénérer."
    livre = lire(fitz.open(stream=brut, filetype="pdf"))
    assert sorted(livre) == list(range(133)), "chapitres manquants"
    out = {k: passage(livre, k.split("#")[0], v) for k, v in MAP.items()}
    # 6#1 = la note de bas de page sur l'ajout de « Au nom d'Allah »
    notes = net(" ".join(s["text"] for b in fitz.open(stream=brut, filetype="pdf")[14].get_text("dict")["blocks"]
                         for l in b.get("lines", []) for s in l["spans"] if s["size"] == 8))
    out["6#1"] = notes[notes.index("The addition of:"):notes.index("1/244.") + 6]
    assert all(v and not re.search(r"[<>]", v) for v in out.values())
    with open(os.path.join(ROOT, "lang/en/citadelle.js"), "w", encoding="utf-8", newline="\n") as f:
        f.write("/* GÉNÉRÉ par tools/build_en_citadelle.py, ne pas modifier. Texte exact de « Hisn Al-Muslim (Fortress of the Muslim) »,\n"
                "   Saeed bin Ali bin Wahf Al-Qahtani. Source : IslamHouse.com " + PAGE + " (permission écrite du 29/12/2026). */\n")
        f.write('DC_I18N.content("en", "cit_txt", ' + json.dumps(out, ensure_ascii=False, indent=1) + ");\n")
        f.write('DC_I18N.content("en", "cit_consignes", ' + json.dumps(CONSIGNES, ensure_ascii=False) + ");\n")
    print(len(out), "textes écrits")


if __name__ == "__main__":
    main()
