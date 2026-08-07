# -*- coding: utf-8 -*-
"""Ajoute la lecon 'Les temps de priere (waqt)' + renvoie l'istikhara vers elle.

Origine : Wassim a bute sur 'il est 15h, Dhuhr c'etait a 14h, donc ce n'est plus
Dhuhr'. La confusion n'est pas propre a l'istikhara : un waqt est une PLAGE, pas
un instant. Rien dans l'app ne l'expliquait.

    python add_lecon_temps_priere.py
"""
import io
import json

P = "index.html"
s = io.open(P, encoding="utf-8").read()

LECON = {
    "id": "temps-priere",
    "cat": "Les adorations",
    "ic": "⏳",
    "title": "Les temps de prière (les waqt)",
    "summary": "Un temps de prière est une plage, pas un instant — et les 3 moments où l'on ne prie pas de surérogatoire.",
    "sections": [
        {
            "h": "L'erreur la plus courante",
            "b": "« Il est 15h, Dhuhr c'était à 14h, donc ce n'est plus Dhuhr. » <b>Faux.</b> "
                 "L'heure affichée dans l'app (ou annoncée à la mosquée) est l'heure <b>d'ENTRÉE</b> "
                 "du temps, pas le seul instant où l'on peut prier. Chaque prière a un "
                 "<b>waqt</b> (وَقْت) = une <b>plage horaire</b> qui commence à cette heure-là et "
                 "court jusqu'à l'entrée de la prière suivante. À 15h, tu es donc toujours "
                 "<i>dans le temps de Dhuhr</i>, même si tu l'as déjà priée à 14h.",
        },
        {
            "h": "Pourquoi c'est important",
            "b": "Parce que c'est ça qui te dit : jusqu'à quand tu peux encore prier une prière "
                 "que tu n'as pas faite, à quel moment tu peux prier une <b>surérogatoire</b> "
                 "(istikhâra, tahajjud, sunan…), et quand il vaut mieux s'abstenir. "
                 "Tant que la prière suivante n'est pas entrée, la plage en cours n'est pas finie.",
        },
        {
            "h": "Les 5 plages",
            "b": "<b>Fajr</b> : de l'aube véritable (fajr sâdiq) → jusqu'au <b>lever du soleil</b>.<br>"
                 "<b>Dhuhr</b> : quand le soleil quitte le zénith → jusqu'à l'entrée de 'Asr.<br>"
                 "<b>'Asr</b> : quand l'ombre d'un objet égale sa longueur (+ son ombre de midi) → "
                 "jusqu'au <b>coucher du soleil</b>. Il est fortement recommandé de la prier "
                 "<b>avant que le soleil ne jaunisse</b>.<br>"
                 "<b>Maghrib</b> : dès le coucher du soleil → jusqu'à la disparition de la lueur "
                 "rouge à l'horizon (entrée de 'Ishâ').<br>"
                 "<b>'Ishâ'</b> : de là → jusqu'à la <b>moitié de la nuit</b> (temps de choix), "
                 "et en cas de nécessité jusqu'à l'aube. <i>Ne pas</i> la repousser par simple négligence.<br><br>"
                 "<i>Divergence connue : l'école hanafite fait entrer 'Asr plus tard (quand l'ombre "
                 "vaut deux fois l'objet). Suis le calendrier de ta mosquée — celui de l'app vient "
                 "de la mosquée L'Olivier.</i>",
        },
        {
            "h": "Le mieux : prier au DÉBUT de la plage",
            "b": "On a le droit de prier n'importe quand dans la plage, mais le Prophète ﷺ, "
                 "interrogé sur l'œuvre la plus aimée d'Allah, a répondu : "
                 "« <b>La prière accomplie en son temps</b> » — comprendre : dès son entrée. "
                 "La plage est une <b>marge</b> pour ne pas te mettre en difficulté, pas une "
                 "raison de repousser.",
        },
        {
            "h": "Les 3 moments où l'on ne prie pas de surérogatoire",
            "b": "C'est la <b>seule vraie contrainte</b> pour une prière surérogatoire "
                 "(istikhâra, nâfila, tahiyyat al-masjid…) :<br><br>"
                 "<b>1.</b> Après avoir prié <b>Fajr</b>, jusqu'à ce que le soleil soit levé "
                 "et se soit un peu élevé (≈ 15-20 min après le lever).<br>"
                 "<b>2.</b> Au <b>zénith</b>, les quelques minutes où le soleil est au plus haut, "
                 "juste avant l'entrée de Dhuhr.<br>"
                 "<b>3.</b> Après avoir prié <b>'Asr</b>, jusqu'au coucher du soleil.<br><br>"
                 "⚠️ Attention à ne pas confondre : ce ne sont <b>pas</b> « les temps de prière ». "
                 "Il y a toujours un waqt en cours dans la journée — sinon on ne pourrait jamais "
                 "prier de surérogatoire. Ce sont ces trois fenêtres précises, et elles seules.",
        },
        {
            "h": "Deux nuances à connaître",
            "b": "<b>Une prière obligatoire manquée</b> se rattrape <b>dès qu'on y pense</b>, y "
                 "compris pendant ces trois fenêtres : « Que celui qui oublie une prière la prie "
                 "dès qu'il s'en souvient. »<br><br>"
                 "<b>Les prières « à cause » </b>(dhawât al-asbâb : istikhâra pour une affaire "
                 "urgente, salut de la mosquée, prière après les ablutions…) : les <b>Shâfi'ites</b> "
                 "les autorisent dans ces fenêtres, les <b>Hanafites et Hanbalites</b> sont plus "
                 "stricts. Si ce n'est pas urgent, attends — c'est plus simple et tout le monde "
                 "est d'accord.",
        },
        {
            "h": "Ce que ça change concrètement",
            "b": "<b>Istikhâra</b> : aucun horaire prescrit. Tu la pries quand la décision se pose, "
                 "en évitant juste les 3 fenêtres ci-dessus. → leçon <b>Salât al-Istikhâra</b>.<br>"
                 "<b>Tahajjud</b> : le dernier tiers de la nuit est le meilleur moment, mais c'est "
                 "une <b>recommandation</b>, pas une condition. → onglet <b>🌙 Tahajjud</b>, qui "
                 "calcule ton créneau réel.<br>"
                 "<b>Du'a</b> : entre l'adhân et l'iqâma, en soujoûd, et au dernier tiers de la nuit "
                 "sont des moments d'exaucement espéré.",
        },
    ],
    "src": "Sunna · Muslim 612 (bornes des 5 temps) · Al-Bukhârî 581-586 & Muslim 825-831 "
           "(temps de réprobation) · Al-Bukhârî 597, Muslim 684 (rattrapage) · "
           "Al-Bukhârî 527, Muslim 85 (la prière en son temps)",
}

# 1) La lecon, poussee juste avant le rendu du hub.
ANCRE = "\n  renderApprendre();"
assert s.count(ANCRE) == 1, "ancre renderApprendre introuvable ou multiple"
push = "\n  LESSONS.push(" + json.dumps(LECON, ensure_ascii=False) + ");"
s = s.replace(ANCRE, push + ANCRE)

# 2) Renvoi depuis l'istikhara : c'est la question qu'il se pose en premier.
i = s.find('"id":"salat-istikhara"')
assert i > 0, "lecon istikhara introuvable"
st = s.rfind("{", 0, i)
d = 0
for j in range(st, len(s)):
    if s[j] == "{":
        d += 1
    elif s[j] == "}":
        d -= 1
        if d == 0:
            en = j + 1
            break
lec = json.loads(s[st:en])
for sec in lec["sections"]:
    if sec["h"] == "Quand la faire ?":
        sec["b"] = (
            "Pour toute décision où tu <b>hésites</b>. Pas besoin pour une évidence "
            "(prier, être honnête…) ni pour un péché. Tu peux la refaire <b>plusieurs fois</b> "
            "si le doute persiste.<br><br>"
            "<b>Aucun horaire n'est prescrit</b> : ni jour, ni heure. Tu la pries quand "
            "l'affaire te préoccupe. La seule contrainte est celle de toute prière "
            "surérogatoire — éviter les <b>3 temps de réprobation</b> (après Fajr jusqu'au "
            "lever du soleil, au zénith, après 'Asr jusqu'au coucher). "
            "Être « dans le temps de Dhuhr » ou de Maghrib n'empêche rien : un temps de prière "
            "est une plage, pas un instant. → leçon <b>Les temps de prière (les waqt)</b>.<br>"
            "Le dernier tiers de la nuit est un moment de choix, mais c'est une "
            "<b>recommandation générale</b> sur l'invocation, pas une condition de l'istikhâra : "
            "ne repousse pas une décision pour l'attendre."
        )
        break
else:
    raise AssertionError("section 'Quand la faire ?' introuvable")
s = s[:st] + json.dumps(lec, ensure_ascii=False) + s[en:]

io.open(P, "w", encoding="utf-8", newline="").write(s)
print("OK - lecon 'temps-priere' ajoutee + istikhara mise a jour")
print("   taille index.html :", len(s), "caracteres")
