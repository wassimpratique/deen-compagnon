# -*- coding: utf-8 -*-
"""Génère lang/en/app.js : petits blocs de données de index.html (noms des sourates,
ablutions, étapes de la prière, titres de la Citadelle…) + versets coraniques des
sourates de la prière tirés TELS QUELS de quran/en (Saheeh International, QuranEnc).
Relancer après une modification : python tools/build_en_app.py"""
import io, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def sah(s, a):
    d = json.load(io.open(os.path.join(ROOT, "quran", "en", "%d.json" % s), encoding="utf-8"))
    # TEL QUEL, appels de note [n] compris : la licence QuranEnc interdit toute
    # modification (décision de Wassim, 28/11/2026)
    return [v for v in d["v"] if v["n"] == a][0]["t"]


def FR(q):
    return '<span class="tr-fr" lang="fr">' + q + '</span>'


NAMES = ["The Opener", "The Cow", "The Family of Imran", "The Women", "The Table Spread", "The Cattle",
         "The Heights", "The Spoils of War", "The Repentance", "Jonah", "Hud", "Joseph", "The Thunder",
         "Abraham", "Al-Hijr", "The Bee", "The Night Journey", "The Cave", "Mary", "Ta-Ha", "The Prophets",
         "The Pilgrimage", "The Believers", "The Light", "The Criterion", "The Poets", "The Ant",
         "The Stories", "The Spider", "The Romans", "Luqman", "The Prostration", "The Combined Forces",
         "Saba", "The Originator", "Ya-Sin", "Those Lined Up in Rows", "Sad", "The Groups", "The Forgiver",
         "Explained in Detail", "The Consultation", "The Gold Adornments", "The Smoke", "The Kneeling",
         "The Wind-Curved Sandhills", "Muhammad", "The Victory", "The Rooms", "Qaf", "The Scattering Winds",
         "The Mount", "The Star", "The Moon", "The Most Merciful", "The Inevitable Event", "The Iron",
         "The Pleading Woman", "The Exile", "The Woman to Be Examined", "The Ranks", "Friday",
         "The Hypocrites", "The Mutual Loss", "The Divorce", "The Prohibition", "The Sovereignty", "The Pen",
         "The Inevitable Reality", "The Ascending Stairways", "Noah", "The Jinn", "The Wrapped One",
         "The Cloaked One", "The Resurrection", "Man", "Those Sent Forth", "The Great News",
         "Those Who Pull Out", "He Frowned", "The Wrapping", "The Breaking Apart", "Those Who Give Less",
         "The Splitting Open", "The Constellations", "The Night Comer", "The Most High", "The Overwhelming",
         "The Dawn", "The City", "The Sun", "The Night", "The Morning Brightness", "The Expansion", "The Fig",
         "The Clinging Clot", "The Night of Decree", "The Clear Proof", "The Earthquake", "The Chargers",
         "The Striking Calamity", "Competition in Increase", "Time", "The Slanderer", "The Elephant",
         "Quraysh", "Small Kindnesses", "Abundance", "The Disbelievers", "The Help", "The Palm Fibre",
         "Sincerity", "The Daybreak", "Mankind"]
assert len(NAMES) == 114
REV = {"mecquoise": "Meccan", "médinoise": "Medinan"}
_html = io.open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
REVS = {str(s["n"]): s["rev"] for s in json.loads(re.search(r"const QSURAHS=(\[.*?\]);", _html).group(1))}

out = {}
out["qsurahs"] = {"_by": "n"}
for i, nm in enumerate(NAMES):
    out["qsurahs"][str(i + 1)] = {"fr": nm, "rev": REV[REVS[str(i + 1)]]}

out["wudu"] = [
    ["The intention", "In the heart: the intention to purify yourself. Nothing to say out loud."],
    ["Bismillah", "Before starting, say « Bismillah » (In the name of Allah)."],
    ["The hands ×3 (Sunna)", "Wash the hands up to the wrists, right then left. This washing <b>at the very beginning</b> is a <b>Sunna</b> (recommended) — not obligatory. The <b>obligatory</b> washing of the hands is done with the forearms (see below)."],
    ["The mouth and the nose ×3", "With the same handful of water: rinse the mouth, then breathe the water into the nose (right hand) and blow it out (left hand). Thoroughly, unless you are fasting."],
    ["The face ×3", "From the top of the forehead to the bottom of the chin, from one ear to the other. Run your wet fingers through the beard."],
    ["The forearms ×3", "From the hands up to and including the elbow — <b>this is the obligatory washing of the hands</b> —, starting with the right then the left. Don't forget between the fingers."],
    ["The head and the ears ×1", "With wet hands: wipe from the front to the back of the head, then back again. Then wipe the ears — index finger inside, thumb outside — without wetting the hands again."],
    ["The feet ×3", "Up to and including the ankles, the right then the left. Pass the little finger between the toes."]]

S = [
    ("Niyya (intention)", "In the heart: the intention to perform this particular prayer. Nothing to say. Your gaze fixed on the place of prostration.", ""),
    ("Takbîrat al-ihrâm", "Standing, raise your hands (palms towards the Qibla, at shoulder or ear height) and say:", FR("« Allah est le plus grand »")),
    ("Opening supplication (istiftâh)", "Hands on the chest (the right over the left). Recite the opening supplication:", "“Glory be to You, O Allah, and praise. Blessed is Your name, exalted is Your greatness, and there is nothing worthy of worship but You”"),  # HadeethEnc.com EN v1.25.0, hadith 10905
    ("Isti'âdha (A'oûdhu) + Al-Fâtiha + surah", "Seek refuge with Allah — this formula is called the Isti'âdha —, then recite Al-Fâtiha, then a surah (in the first 2 rak'ât). <b>If you don't know which one → recite Al-Ikhlâs</b> (قُلْ هُوَ اللَّهُ أَحَدٌ): a surah that <b>the Prophet ﷺ used to recite</b> (reported in his prayers), short and always valid.", "Al-Fâtiha, then a surah — by default: Al-Ikhlâs (recited by the Prophet ﷺ)"),
    ("Roukoû' (bowing)", "Say « Allâhou akbar » as you bow (back straight, hands on the knees). Then say ×3:", "×3 — " + FR("« Gloire à mon Seigneur, l'Immense »")),
    ("Standing up again (I'tidâl)", "Stand up again, raising your hands and saying, then once standing:", "“Allah listens to he who praises Him; praise be to You, Our Lord!”"),  # HadeethEnc.com EN v1.25.0, hadith 3727
    ("Soujoûd (prostration)", "« Allâhou akbar » as you go down. 7 points touch the ground (forehead, nose, hands, knees, toes). Say ×3:", "×3 — " + FR("« Gloire à mon Seigneur, le Très-Haut »")),
    ("Jalsa (sitting)", "Sit up (« Allâhou akbar »), sit on the left foot and say ×2:", "×2 — " + FR("« Seigneur, pardonne-moi »")),
    ("2nd Soujoûd", "Prostrate again (« Allâhou akbar », same formula ×3). → This completes one rak'ah.", "×3"),
    ("Tashahhoud (sitting)", "After 2 rak'ât, sitting, index finger pointing towards the Qibla:", "The testimony of faith — another reported version says « as-salâmou 'alâ-n-nabiyy » (upon the Prophet): both are reported."),
    ("Salât Ibrâhîmiyya", "In the last rak'ah, after the Tashahhoud, the prayer upon the Prophet ﷺ:", "Prayer upon the Prophet ﷺ"),
    ("Supplication before the salam", "Before the final greeting, seek refuge with Allah:", "Refuge: the grave, Hellfire, the trials of life and death, and the Dajjâl"),
    ("Taslîm (final greeting)", "Turn your head to the right then to the left, saying on each side:", "End of the prayer ✦")]
out["salat"] = [dict(n=a, d=b, **({"x": c} if c else {})) for a, b, c in S]

out["pose_label"] = {"qiyam": "Standing", "ruku": "Roukoû'", "sujud": "Soujoûd", "julus": "Sitting",
                     "tashahhud": "Tashahhoud", "taslim": "Taslîm"}
out["prayers"] = [{"moment": m} for m in ["Dawn", "Midday", "Afternoon", "Sunset", "Night"]]
out["sunna_priere"] = {"fajr": "2 rak'ât <b>before</b> — the most important ones",
                       "dhuhr": "4 rak'ât <b>before</b>, 2 <b>after</b>",
                       "asr": "no regular sunna — 4 before if you wish",
                       "maghrib": "2 rak'ât <b>after</b>", "isha": "2 rak'ât <b>after</b>"}
out["witr_meta"] = {"87": ["", "The Most High"], "109": ["", "The Disbelievers"], "112": ["", "Sincerity"]}
out["pg_isti"] = {"fr": "@fr"}
out["pg_takbir"] = {"lbl": "Takbîr — change of position", "fr": "@fr"}
out["pg_basmala"] = {"fr": sah(1, 1)}
out["fatiha"] = [["", "", sah(1, i)] for i in range(1, 8)]
out["surahs"] = [{"t": t, "a": [["", "", sah(s, i)] for i in range(1, c + 1)]} for t, s, c in
                 [("Al-Ikhlâs (Sincerity) — 112", 112, 4), ("Al-Falaq (The Daybreak) — 113", 113, 5),
                  ("An-Nâs (Mankind) — 114", 114, 6)]]
out["adhkar_shortcuts"] = [{"label": l} for l in ["☀️ On waking up", "🌅 Morning supplications",
                                                  "🌇 Evening supplications", "😴 Before sleeping",
                                                  "🕌 After the prayer", "💧 After ablution"]]
out["parcours"] = [
    {"titre": "Make your ablution", "tags": ["💧 Step by step"]},
    {"titre": "Follow the prayer step by step", "tags": ["🔤 Phonetics", "From the intention to the salâm"]},
    {"titre": "Listen and repeat (auto mode)", "tags": ["🔊 Audio", "Without touching the screen"]},
    {"titre": "The supplications after the prayer", "tags": ["🔤 Phonetics", "🔊 Audio"]}]
out["cit_qv"] = {"1#3": "Recite verses 190 to 200 of surah Âl 'Imrân (3), the end of the surah.",
                 "28#2": "Recite the last two verses of surah Al-Baqara (2:285-286).",
                 "28#11": "Surah As-Sajda (no. 32, “The Prostration”), in full.",
                 "28#12": "Surah Al-Mulk (no. 67, “The Sovereignty”), in full."}
T = ["The merits of supplication", "On waking up", "When getting dressed", "When wearing a new garment",
     "For someone wearing a new garment", "When undressing", "When entering the toilet", "When leaving the toilet",
     "Before ablution", "After ablution", "When entering the home", "When leaving the home",
     "When going to the mosque", "When entering the mosque", "When leaving the mosque", "The call to prayer",
     "The opening supplications of the prayer", "When bowing (roukoû')", "When rising from bowing",
     "During prostration", "Between the two prostrations", "When prostrating during Quran recitation",
     "The tashahhud", "The prayer upon the Prophet ﷺ", "After the last tashahhud, before the greeting",
     "After the greeting (salâm)", "The supplications of the prayer of guidance (istikhâra)",
     "The morning and evening supplications", "Before sleeping", "When turning over during sleep",
     "When waking up suddenly in distress", "On seeing a good dream or a nightmare",
     "The Qunût supplication in the Witr prayer", "After the greeting of the Witr prayer",
     "When worried and sad", "In times of distress", "On meeting an enemy or the authorities",
     "When fearing the injustice of a ruler", "Against the enemy", "When fearing a group of people",
     "When in doubt about one's faith", "To settle one's debts",
     "When troubled during the prayer or Quran recitation", "When one commits a sin",
     "To drive away the devil and his whispers", "When something displeasing happens or one is overwhelmed",
     "On receiving joyful or painful news", "To congratulate the parents of a newborn", "To protect children",
     "When visiting a sick person", "The merit of visiting the sick", "When the sick person despairs of life",
     "To assist a dying person", "When struck by misfortune", "When closing the eyes of the deceased",
     "During the funeral prayer", "During the funeral prayer for a child", "To offer condolences",
     "When placing the deceased in the grave", "After the burial", "When visiting a cemetery",
     "When the wind blows", "When thunder rumbles", "Supplications to ask for rain", "When rain falls",
     "After the rain has fallen", "When fearing damage from the rain", "On seeing the new moon",
     "When breaking the fast", "When starting a meal", "At the end of a meal", "When invited to a meal",
     "For the one who offers you a drink", "When breaking the fast with hosts",
     "When the fasting person declines food", "When the fasting person is insulted", "On seeing the first fruits",
     "When sneezing", "When a disbeliever sneezes and praises Allah", "Supplication for the newly married",
     "When marrying or buying a mount", "Before intercourse", "When angry", "On seeing someone afflicted",
     "During a gathering", "At the end of a gathering", "For the one who says « May Allah forgive you »",
     "For the one who does you a favour", "For protection against the False Messiah (Dajjâl)",
     "For the one who says « I love you for the sake of Allah »", "For the one who offers you his wealth",
     "When repaying a loan", "For protection against associating partners with Allah",
     "To the one who says « May Allah bless you »", "Against evil omens", "When mounting one's ride",
     "When travelling", "When entering a town or village", "When entering the market",
     "When one's mount stumbles", "The traveller's supplication for the resident",
     "The resident's supplication for the traveller",
     "Proclaiming Allah's greatness and glory throughout the journey",
     "The traveller's supplication before dawn", "When stopping somewhere to camp", "On returning from a journey",
     "On hearing good or bad news", "The merit of the prayer upon the Prophet ﷺ",
     "The merit of the greeting of peace", "How to return the greeting of a disbeliever",
     "On hearing a rooster crow or a donkey bray", "On hearing dogs bark at night",
     "Supplication for those one has insulted", "When praising one's brother", "When receiving praise",
     "The Talbiya during Hajj and 'Umra", "At the Black Stone", "Between the Yemeni corner and the Black Stone",
     "When standing on As-Safâ and Al-Marwa", "Supplication on the day of 'Arafa",
     "On arriving at Al-Mash'ar Al-Harâm",
     "Proclaiming Allah's greatness when throwing the pebbles at the Jamarât", "In amazement and joy",
     "On hearing good news", "When feeling pain in the body", "Against one's own evil eye", "In times of fright",
     "When slaughtering an animal", "To repel the plots of the rebellious devils",
     "Seeking forgiveness and repentance",
     "The merits of saying « Glory be to Allah, praise be to Allah, there is no god but Allah, Allah is the Greatest »",
     "How the Prophet ﷺ glorified Allah", "Some beneficial manners and rules"]
assert len(T) == 133, len(T)
out["cit_titles"] = {str(i): t for i, t in enumerate(T)}

body = ['DC_I18N.content("en", %s, %s);' % (json.dumps(k), json.dumps(v, ensure_ascii=False, indent=1))
        for k, v in out.items()]
HDR = ("/* Deen Compagnon — English content overlay: app (small data blocks of index.html).\n"
       "   GENERATED by tools/build_en_app.py — edit that script, not this file.\n"
       "   Quranic verses: Saheeh International via QuranEnc.com (english_saheeh v1.1.2), copied verbatim\n"
       "   (footnote markers kept, as the licence requires). Invocation meanings stay in French (\"@fr\" / tr-fr)\n"
       "   until a licensed English translation is integrated. */\n")
io.open(os.path.join(ROOT, "lang", "en", "app.js"), "w", encoding="utf-8", newline="\n").write(HDR + "\n".join(body) + "\n")
print("lang/en/app.js :", ", ".join(out.keys()))
