# -*- coding: utf-8 -*-
import io, json

P = "index.html"
s = io.open(P, encoding="utf-8").read()

i = s.find("Décision & guidance")
assert i > 0, "du'a istikhara introuvable"
start = s.rfind("{", 0, i)
end = s.find("}", i) + 1
d = json.loads(s[start:end])

# Arabe : version PROPRE, uniquement ce qui se récite (on retire les incises du rapporteur)
d["ar"] = ("اللَّهُمَّ إِنِّي أَسْتَخِيرُكَ بِعِلْمِكَ، وَأَسْتَقْدِرُكَ بِقُدْرَتِكَ، "
           "وَأَسْأَلُكَ مِنْ فَضْلِكَ الْعَظِيمِ، فَإِنَّكَ تَقْدِرُ وَلَا أَقْدِرُ، "
           "وَتَعْلَمُ وَلَا أَعْلَمُ، وَأَنْتَ عَلَّامُ الْغُيُوبِ. "
           "اللَّهُمَّ إِنْ كُنْتَ تَعْلَمُ أَنَّ هَذَا الْأَمْرَ خَيْرٌ لِي فِي دِينِي "
           "وَمَعَاشِي وَعَاقِبَةِ أَمْرِي فَاقْدُرْهُ لِي وَيَسِّرْهُ لِي ثُمَّ بَارِكْ لِي فِيهِ، "
           "وَإِنْ كُنْتَ تَعْلَمُ أَنَّ هَذَا الْأَمْرَ شَرٌّ لِي فِي دِينِي وَمَعَاشِي "
           "وَعَاقِبَةِ أَمْرِي فَاصْرِفْهُ عَنِّي وَاصْرِفْنِي عَنْهُ وَاقْدُرْ لِيَ الْخَيْرَ "
           "حَيْثُ كَانَ ثُمَّ أَرْضِنِي بِهِ")

# Phonétique : récitation propre + repère clair [nomme ton affaire] aux 2 endroits
d["ph"] = ("Allâhumma innî astakhîruka bi 'ilmik, wa astaqdiruka bi qudratik, "
           "wa as'aluka min fadlika-l-'azîm. Fa-innaka taqdiru wa lâ aqdir, "
           "wa ta'lamu wa lâ a'lam, wa anta 'allâmu-l-ghuyûb. "
           "Allâhumma in kunta ta'lamu anna hâdha-l-amra [nomme ton affaire] "
           "khayrun lî fî dînî wa ma'âshî wa 'âqibati amrî, faqdur-hu lî wa yassir-hu lî "
           "thumma bârik lî fîh. Wa in kunta ta'lamu anna hâdha-l-amra [nomme ton affaire] "
           "sharrun lî fî dînî wa ma'âshî wa 'âqibati amrî, fasrif-hu 'annî wasrif-nî 'anhu, "
           "waqdur liya-l-khayra haythu kâna thumma ardinî bih.")

d["virtue"] = ("Le Prophète ﷺ nous enseignait l'istikhâra pour chaque décision comme il "
               "nous enseignait le Coran. On la dit après avoir prié 2 rak'ah (hors prières "
               "obligatoires). ⚠️ Là où tu vois [nomme ton affaire], tu penses simplement à "
               "ta décision (ex : « me marier avec Untel », « accepter ce travail ») — "
               "tu ne récites PAS ces mots, c'est juste un repère.")

new = json.dumps(d, ensure_ascii=False)
s = s[:start] + new + s[end:]
io.open(P, "w", encoding="utf-8").write(s)

# validation
check = json.loads(s[s.find("{", s.find("Décision & guidance")-200):
                     s.find("}", s.find("Décision & guidance"))+1])
print("OK — ar/ph/virtue nettoyés")
print("ar contient encore une incise ?",
      ("يُسَمِّي" in d["ar"]) or ("أَوْ قَالَ" in d["ar"]))
