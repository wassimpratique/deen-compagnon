# -*- coding: utf-8 -*-
"""Fiches des prophètes (Apprendre > Les prophètes), FR + EN.

  python3 tools/build_prophetes.py          contrôle seul
  python3 tools/build_prophetes.py --write  contrôle puis écrit index.html et lang/en/lessons_a.js

Chaque citation entre « » (FR) ou “ ” (EN) doit se trouver MOT POUR MOT dans les versets cités en
source, ou dans le hadith HadeethEnc lié sous la citation. Le reste est un résumé, à relire.
"""
import io, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hadeethenc_lib as L
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def H(i):   # source d'un hadith, dans les deux langues
    return "{H%s}" % i

# id, icône, versets, (titre, résumé, [(sous-titre, texte)…]) FR, puis EN
P = [
("p-hud", "🌪️", "7:65-72 11:50-60 46:21-25 69:6-7",
 ("Hûd ﷺ — le peuple de 'Âd", "Un peuple puissant, détruit par le vent.", [
  ("L'appel", "Hûd fut envoyé à son peuple, les <b>'Âd</b>. Il leur dit : « O mon peuple, adorez Allah. Vous n'avez point de divinité à part Lui. » Il les invita à demander pardon à Allah, pour qu'Il leur envoie la pluie et ajoute à leur force."),
  ("Le refus", "Ils refusèrent d'abandonner leurs idoles et le traitèrent de menteur. Hûd répondit : « Je place ma confiance en Allah, mon Seigneur et le vôtre. »"),
  ("Le vent", "Ils virent un nuage et crurent que c'était la pluie. C'était un <b>vent furieux</b>, qui souffla sept nuits et huit jours. Hûd et ceux qui avaient cru avec lui furent sauvés, par la miséricorde d'Allah."),
  ("La leçon", "La force ne protège pas celui qui se détourne d'Allah.")]),
 ("Hûd ﷺ — the people of 'Âd", "A powerful people, destroyed by the wind.", [
  ("The call", "Hûd was sent to his people, the <b>'Âd</b>. He said to them: “O my people, worship Allāh; you have no deity other than Him.” He invited them to ask Allah's forgiveness, so that He would send them rain and add to their strength."),
  ("The refusal", "They refused to give up their idols and called him a liar. Hûd answered: “I have relied upon Allāh, my Lord and your Lord.”"),
  ("The wind", "They saw a cloud and thought it was rain. It was a <b>violent wind</b>, which blew for seven nights and eight days. Hûd and those who believed with him were saved, by the mercy of Allah."),
  ("The lesson", "Strength does not protect the one who turns away from Allah.")])),
("p-salih", "🐪", "7:73-79 11:61-68 26:141-159 27:45-53",
 ("Sâlih ﷺ — la chamelle d'Allah", "Un signe clair, et un peuple qui le refusa.", [
  ("L'appel", "Sâlih fut envoyé aux <b>Thamûd</b>. Il leur dit : « Implorez donc Son pardon, puis repentez-vous à Lui. Mon Seigneur est bien proche et Il répond toujours »."),
  ("La chamelle", "Allah leur donna une <b>chamelle</b> comme signe. Elle avait son jour pour boire, et eux le leur. Sâlih les avertit : « Laissez-la donc manger sur la terre d'Allah et ne lui faites aucun mal »."),
  ("La trahison", "Ils la tuèrent. Neuf hommes jurèrent même d'attaquer Sâlih et sa famille de nuit, mais leur ruse échoua. Un délai de trois jours leur fut laissé, puis le châtiment vint. Sâlih et les croyants furent sauvés."),
  ("La leçon", "Voir un signe ne suffit pas : il faut encore l'accepter.")]),
 ("Sâlih ﷺ — the she-camel of Allah", "A clear sign, and a people who rejected it.", [
  ("The call", "Sâlih was sent to the <b>Thamûd</b>. He said to them: “ask forgiveness of Him and then repent to Him. Indeed, my Lord is near and responsive.”"),
  ("The she-camel", "Allah gave them a <b>she-camel</b> as a sign. She had her day to drink, and they had theirs. Sâlih warned them: “So leave her to eat within Allāh's land and do not touch her with harm”."),
  ("The betrayal", "They killed her. Nine men even swore to attack Sâlih and his family by night, but their plot failed. They were given three days, then the punishment came. Sâlih and the believers were saved."),
  ("The lesson", "Seeing a sign is not enough: one must also accept it.")])),
("p-lut", "🌃", "11:77-83 26:160-175 29:28-35 66:10-10",
 ("Lût ﷺ — seul face à son peuple", "Rester droit quand tout le monde autour s'égare.", [
  ("L'appel", "Les hommes de son peuple délaissaient leurs épouses pour d'autres hommes. Lût le leur reprocha et les appela à craindre Allah. Ils le menacèrent de l'expulser. Il répondit : « Je déteste vraiment ce que vous faites. »"),
  ("Les visiteurs", "Des <b>anges</b> vinrent chez lui comme des hôtes. Lût eut peur pour eux, car son peuple accourait. Ils le rassurèrent : « Ne crains rien et ne t'afflige pas »."),
  ("Le départ", "Il devait partir avec sa famille pendant la nuit. À l'aube, la cité fut renversée. Sa femme, qui n'avait pas cru, ne fut pas sauvée."),
  ("La leçon", "Être proche d'un prophète ne remplace pas la foi.")]),
 ("Lût ﷺ — alone before his people", "Staying upright when everyone around goes astray.", [
  ("The call", "The men of his people left their wives for other men. Lût reproached them for it and called them to fear Allah. They threatened to expel him. He said that he detested what they were doing."),
  ("The visitors", "<b>Angels</b> came to him as guests. Lût was afraid for them, because his people came rushing. They reassured him: “Fear not, nor grieve.”"),
  ("The departure", "He was to leave with his family during the night. At dawn, the city was overturned. His wife, who had not believed, was not saved."),
  ("The lesson", "Being close to a prophet does not replace faith.")])),
("p-ismail", "⛲", "2:125-129 14:37-37 19:54-55 37:100-107",
 ("Ismâ'îl ﷺ — Zamzam et la Kaaba", "Le fils patient, bâtisseur de la Kaaba avec son père.", [
  ("Dans la vallée déserte", "Sur ordre d'Allah, Ibrâhîm laissa Ismâ'îl, encore bébé, et sa mère Hâjar dans une vallée sans eau. Elle dit : « Alors, Il ne nous abandonnera pas ! » Elle alla sept fois d'As-Safâ à Al-Marwah pour chercher de l'aide, puis l'eau de <b>Zamzam</b> jaillit.{H8346}"),
  ("L'épreuve", "Ibrâhîm vit en songe qu'il devait le sacrifier. Ismâ'îl accepta : « tu me trouveras, s'il plaît à Allah, du nombre des endurants ». Allah l'épargna et le remplaça par « une immolation généreuse »."),
  ("La Kaaba", "Avec son père, il éleva les murs de la <b>Kaaba</b>. Ils disaient : « O notre Seigneur, accepte ceci de notre part! Car c'est Toi l'Audient, l'Omniscient. »"),
  ("Ses qualités", "Allah a dit de lui : « Il était fidèle à ses promesses; et c'était un Messager et un prophète. » Il commandait à sa famille la prière et la Zakât.")]),
 ("Ismâ'îl ﷺ — Zamzam and the Kaaba", "The patient son, who built the Kaaba with his father.", [
  ("In the barren valley", "By the command of Allah, Ibrâhîm left Ismâ'îl, still a baby, and his mother Hâjar in a valley without water. She said: “Then He will not neglect us.” She went seven times between As-Safâ and Al-Marwah looking for help, then the water of <b>Zamzam</b> sprang up.{H8346}"),
  ("The trial", "Ibrâhîm saw in a dream that he had to sacrifice him. Ismâ'îl accepted: “You will find me, if Allāh wills, of the steadfast.” Allah spared him and replaced him with “a great sacrifice”."),
  ("The Kaaba", "With his father, he raised the walls of the <b>Kaaba</b>. They were saying: “Our Lord, accept [this] from us.”"),
  ("His qualities", "Allah said of him: “he was true to his promise, and he was a messenger and a prophet.” He enjoined prayer and zakât on his family.")])),
("p-ishaq", "👶", "11:69-73 37:112-113 51:24-30",
 ("Ishâq ﷺ — la bonne nouvelle", "Le fils annoncé par les anges à des parents âgés.", [
  ("Les visiteurs", "Des <b>anges</b> vinrent chez Ibrâhîm. Il leur servit un veau rôti, mais ils n'y touchèrent pas. Ils lui annoncèrent la naissance d'un fils plein de savoir : Ishâq."),
  ("L'étonnement", "La femme d'Ibrâhîm était âgée et stérile. Les anges lui répondirent : « T'étonnes-tu de l'ordre d'Allah? »"),
  ("Une famille de prophètes", "Allah annonça Ishâq « comme prophète d'entre les gens vertueux ». Il fut le père de Ya'qûb, lui-même père de Yûsuf. C'est pour cela que le Prophète ﷺ a dit de Yûsuf : « Le noble, fils du noble, fils du noble, fils du noble ».{H10996}"),
  ("La leçon", "Ce qui paraît impossible aux gens est facile pour Allah.")]),
 ("Ishâq ﷺ — the good news", "The son announced by the angels to elderly parents.", [
  ("The visitors", "<b>Angels</b> came to Ibrâhîm. He served them a roasted calf, but they did not touch it. They announced to him the birth of a son full of knowledge: Ishâq."),
  ("The astonishment", "Ibrâhîm's wife was old and barren. The angels answered her: “Are you amazed at the decree of Allāh?”"),
  ("A family of prophets", "Allah announced Ishâq as “a prophet from among the righteous”. He was the father of Ya'qûb, himself the father of Yûsuf. That is why the Prophet ﷺ said of Yûsuf: “The honorable son of the honorable son of the honorable son of the honorable”.{H10996}"),
  ("The lesson", "What seems impossible to people is easy for Allah.")])),
("p-yaqub", "👁️", "2:132-133 12:4-18 12:83-100",
 ("Ya'qûb ﷺ — la belle patience", "Un père qui n'a jamais perdu espoir.", [
  ("La perte de Yûsuf", "Ses fils lui rapportèrent la tunique de Yûsuf, tachée d'un faux sang. Il ne les crut pas et choisit « une belle patience »."),
  ("Le chagrin", "Ses yeux blanchirent de tristesse. Mais il disait : « Je ne me plains qu'à Allah de mon déchirement et de mon chagrin. »"),
  ("L'espoir", "Il envoya ses fils chercher Yûsuf : « ne désespérez pas de la miséricorde d'Allah ». Quand on posa la tunique de Yûsuf sur son visage, il <b>retrouva la vue</b>, puis il retrouva son fils."),
  ("Sa dernière question", "Au moment de mourir, il demanda à ses fils : « Qu'adorerez-vous après moi? » Ils répondirent qu'ils adoreraient Allah, l'Unique.")]),
 ("Ya'qûb ﷺ — beautiful patience", "A father who never lost hope.", [
  ("The loss of Yûsuf", "His sons brought him Yûsuf's shirt, stained with false blood. He did not believe them and said: “patience is most fitting”."),
  ("The grief", "His eyes turned white with sorrow. But he said: “I only complain of my suffering and my grief to Allāh”."),
  ("The hope", "He sent his sons to look for Yûsuf: “despair not of relief from Allāh.” When Yûsuf's shirt was placed over his face, he <b>regained his sight</b>, then he found his son again."),
  ("His last question", "When death came to him, he asked his sons: “What will you worship after me?” They answered that they would worship Allah, the One.")])),
("p-chuayb", "⚖️", "7:85-93 11:84-95 26:176-191",
 ("Chu'ayb ﷺ — l'honnêteté dans le commerce", "Ne pas tricher sur le poids ni sur la mesure.", [
  ("L'appel", "Chu'ayb fut envoyé aux gens de <b>Madyan</b>, qui trichaient dans le commerce. Il les appela à adorer Allah seul et leur dit : « faites équitablement pleine mesure et plein poids »."),
  ("La réponse", "Ils se moquèrent de sa prière et refusèrent de changer. Il répondit : « Je ne veux que la réforme, autant que je le puis. Et ma réussite ne dépend que d'Allah. »"),
  ("La fin", "Le châtiment saisit les injustes dans leurs demeures. Chu'ayb et ceux qui avaient cru avec lui furent sauvés."),
  ("La leçon", "Adorer Allah, c'est aussi être honnête avec l'argent des autres.")]),
 ("Chu'ayb ﷺ — honesty in trade", "No cheating on weights or measures.", [
  ("The call", "Chu'ayb was sent to the people of <b>Madyan</b>, who cheated in trade. He called them to worship Allah alone and told them: “give full measure and weight in justice”."),
  ("The answer", "They mocked his prayer and refused to change. He answered: “I only intend reform as much as I am able. And my success is not but through Allāh.”"),
  ("The end", "The punishment seized the wrongdoers in their homes. Chu'ayb and those who believed with him were saved."),
  ("The lesson", "Worshipping Allah also means being honest with other people's money.")])),
("p-ayyub", "💧", "21:83-84 38:41-44",
 ("Ayyûb ﷺ — la patience dans l'épreuve", "Éprouvé, il s'est tourné vers Allah.", [
  ("L'épreuve", "Ayyûb fut touché par la détresse et la souffrance. Il invoqua son Seigneur : « Le mal m'a touché. Mais Toi, tu es le plus miséricordieux des miséricordieux »."),
  ("La guérison", "Allah lui dit de frapper la terre de son pied : une <b>eau fraîche</b> en sortit, pour se laver et pour boire. Son mal fut enlevé, et les siens lui furent rendus, et autant avec eux."),
  ("L'éloge", "Allah a dit de lui : « Nous l'avons trouvé vraiment endurant. Quel bon serviteur! Sans cesse il se repentait. »"),
  ("Les criquets en or", "Un jour, des criquets en or tombèrent sur lui et il se mit à les ramasser. Son Seigneur lui demanda s'Il ne l'avait pas déjà assez enrichi. Il répondit : « Cependant, je ne peux me passer de Ta Bénédiction. »{H5774}")]),
 ("Ayyûb ﷺ — patience in hardship", "When tested, he turned to Allah.", [
  ("The trial", "Ayyûb was touched by hardship and suffering. He called upon his Lord: “Indeed, adversity has touched me, and You are the most merciful of the merciful.”"),
  ("The healing", "Allah told him to strike the ground with his foot: <b>cool water</b> came out, to wash and to drink. His harm was removed, and his family was given back to him, and as many more with them."),
  ("The praise", "Allah said of him: “We found him patient, an excellent servant.”"),
  ("The golden locusts", "One day, golden locusts fell on him and he began to gather them. His Lord asked him whether He had not already made him rich enough. He answered: “I cannot dispense with Your blessing.”{H5774}")])),
("p-harun", "🤝", "19:53-53 20:29-36 20:83-94 28:34-35",
 ("Hârûn ﷺ — le soutien de Mûsâ", "Un frère choisi pour porter le message à deux.", [
  ("La demande de Mûsâ", "Envoyé vers Pharaon, Mûsâ demanda à Allah l'aide de son frère Hârûn, « plus éloquent que moi ». Allah accepta et fit de Hârûn un <b>prophète</b>."),
  ("Le veau", "Pendant l'absence de Mûsâ, le peuple se mit à adorer un <b>veau</b>. Hârûn les avertit : « c'est le Tout Miséricordieux qui est vraiment votre Seigneur. Suivez-moi donc et obéissez à mon commandement ». Ils refusèrent d'arrêter avant le retour de Mûsâ."),
  ("Le retour de Mûsâ", "Mûsâ revint en colère et lui demanda des comptes. Hârûn expliqua qu'il avait craint d'être accusé de diviser les enfants d'Israël."),
  ("La leçon", "Avoir un proche qui aide à faire le bien est une miséricorde d'Allah.")]),
 ("Hârûn ﷺ — the support of Mûsâ", "A brother chosen to carry the message together.", [
  ("The request of Mûsâ", "Sent to Pharaoh, Mûsâ asked Allah for the help of his brother Hârûn, “more fluent than me in tongue”. Allah accepted and made Hârûn a <b>prophet</b>."),
  ("The calf", "While Mûsâ was away, the people began to worship a <b>calf</b>. Hârûn warned them: “your Lord is the Most Merciful, so follow me and obey my order.” They refused to stop before Mûsâ returned."),
  ("The return of Mûsâ", "Mûsâ came back angry and asked him to explain himself. Hârûn said that he had feared being accused of dividing the children of Isrâ'îl."),
  ("The lesson", "Having someone close who helps you do good is a mercy from Allah.")])),
("p-dawud", "👑", "2:249-251 21:78-80 34:10-11 38:17-26",
 ("Dâwûd ﷺ — roi et prophète", "La force, la justice et l'adoration.", [
  ("Le combat", "Dans l'armée de Tâlût, Dâwûd tua leur ennemi <b>Jâlût</b>. Allah « lui donna la royauté et la sagesse »."),
  ("Les montagnes et le fer", "Les montagnes et les oiseaux louaient Allah avec lui. Allah rendit le <b>fer</b> souple pour lui, et lui apprit à fabriquer des cottes de mailles."),
  ("Juger avec justice", "Allah lui dit : « Juge donc en toute équité parmi les gens et ne suis pas la passion »."),
  ("Son adoration", "Le Prophète ﷺ a dit de lui : « Il dormait la moitié de la nuit, priait un tiers et dormait un sixième. Et il jeûnait un jour sur deux. »{H4541}"),
  ("Son travail", "Tout roi qu'il était, il « ne mangeait que le fruit du travail de ses mains ».{H3752}")]),
 ("Dâwûd ﷺ — king and prophet", "Strength, justice and worship.", [
  ("The battle", "In the army of Tâlût, Dâwûd killed their enemy <b>Jâlût</b>. “Allāh gave him the kingship and wisdom”."),
  ("The mountains and iron", "The mountains and the birds praised Allah with him. Allah made <b>iron</b> soft for him, and taught him to make coats of mail."),
  ("Judging with justice", "Allah told him: “judge between the people in truth and do not follow [your own] desire”."),
  ("His worship", "The Prophet ﷺ said of him: “He used to sleep half of the night, stand to pray one third of it, and then sleep one sixth of it, and he used to fast every other day.”{H4541}"),
  ("His work", "King though he was, he “used to eat from the earnings of his own hands”.{H3752}")])),
("p-sulayman", "🐜", "21:78-82 27:15-44 34:12-14 38:30-40",
 ("Sulaymân ﷺ — un royaume sans pareil", "Tout posséder et rester reconnaissant.", [
  ("Ses dons", "Fils de Dâwûd, il comprenait le <b>langage des oiseaux</b>. Allah lui soumit le vent, et des djinns travaillaient pour lui."),
  ("La fourmi", "Une fourmi prévint les autres de l'arrivée de son armée. Il sourit et dit : « Permets-moi Seigneur, de rendre grâce pour le bienfait dont Tu m'as comblé »."),
  ("La reine de Saba'", "La huppe lui apprit qu'une reine et son peuple adoraient le soleil. Il lui écrivit, et la reine finit par se soumettre à Allah. Devant le trône qu'on lui avait apporté, il dit : « Cela est de la grâce de mon Seigneur »."),
  ("Un jugement", "Deux femmes se disputaient un enfant. Sulaymân dit : « Apportez-moi un couteau que je le partage entre vous ! » La plus jeune préféra le laisser à l'autre pour qu'il vive. Il sut ainsi à qui le rendre : à elle.{H3120}")]),
 ("Sulaymân ﷺ — a kingdom like no other", "Owning everything and staying grateful.", [
  ("His gifts", "Son of Dâwûd, he understood the <b>language of the birds</b>. Allah subjected the wind to him, and jinn worked for him."),
  ("The ant", "An ant warned the others that his army was coming. He smiled and said: “enable me to be grateful for Your favor which You have bestowed upon me”."),
  ("The queen of Saba'", "The hoopoe told him that a queen and her people worshipped the sun. He wrote to her, and in the end the queen submitted to Allah. Before the throne that had been brought to him, he said: “This is from the favor of my Lord”."),
  ("A judgement", "Two women were arguing over a child. Sulaymân said: “Give me a knife so I may cut the child into two halves”. The younger one preferred to leave him to the other so that he would live. So he knew whom to give him to: her.{H3120}")])),
("p-ilyas", "📢", "37:123-132",
 ("Ilyâs ﷺ — contre l'idole Ba'l", "Rappeler Allah à un peuple qui adore une idole.", [
  ("L'appel", "Le peuple d'Ilyâs invoquait une idole nommée <b>Ba'l</b>. Il leur demanda : « délaisserez-vous le Meilleur des créateurs, Allah, votre Seigneur et le Seigneur de vos plus anciens ancêtres? »"),
  ("La réponse", "Ils le traitèrent de menteur. Allah annonça leur châtiment, sauf pour Ses serviteurs élus."),
  ("Son souvenir", "Allah a gardé son nom pour les générations suivantes et a dit de lui : « il était du nombre de Nos serviteurs croyants ».")]),
 ("Ilyâs ﷺ — against the idol Ba'l", "Reminding of Allah a people who worship an idol.", [
  ("The call", "The people of Ilyâs called upon an idol named <b>Ba'l</b>. He reproached them for leaving “the best of creators - Allāh, your Lord and the Lord of your first forefathers”."),
  ("The answer", "They called him a liar. Allah announced their punishment, except for His chosen servants."),
  ("His remembrance", "Allah kept his name for later generations and said of him: “he was of Our believing servants.”")])),
("p-yunus", "🐋", "10:98-98 21:87-88 37:139-148",
 ("Yûnus ﷺ et le poisson", "Appeler Allah, même au plus profond des ténèbres.", [
  ("Le départ", "Yûnus quitta son peuple, irrité. Il monta sur un bateau plein, et le tirage au sort le désigna pour être jeté à la mer."),
  ("Dans le ventre du poisson", "Un <b>poisson</b> l'avala. Dans les ténèbres, il appela Allah : « Pas de divinité à part Toi! Pureté à Toi! J'ai été vraiment du nombre des injustes »."),
  ("Le salut", "Allah l'exauça. Il fut rejeté sur la terre, affaibli, et un plant de courge poussa au-dessus de lui. Il fut envoyé vers cent mille hommes ou plus, et ils <b>crurent</b>."),
  ("La leçon", "« Et c'est ainsi que Nous sauvons les croyants. »")]),
 ("Yûnus ﷺ and the fish", "Calling upon Allah, even in the deepest darkness.", [
  ("The departure", "Yûnus left his people in anger. He boarded a full ship, and the drawing of lots designated him to be thrown into the sea."),
  ("Inside the fish", "A <b>fish</b> swallowed him. In the darkness, he called upon Allah: “There is no deity except You; exalted are You. Indeed, I have been of the wrongdoers.”"),
  ("The rescue", "Allah answered him. He was cast onto the shore, ill, and a gourd vine grew over him. He was sent to a hundred thousand people or more, and they <b>believed</b>."),
  ("The lesson", "“And thus do We save the believers.”")])),
("p-zakariya", "🤲", "3:37-41 19:2-11 21:89-90",
 ("Zakariyâ ﷺ — l'invocation exaucée", "Demander à Allah, même quand cela semble impossible.", [
  ("Un homme de confiance", "Il avait la garde de <b>Maryam</b>, et trouvait près d'elle de la nourriture venue d'Allah. Le Prophète ﷺ a dit : « Zakariyâ (sur lui la paix) était menuisier. »{H3754}"),
  ("L'invocation", "Il était âgé et sa femme était stérile. Il pria en secret : « O mon Seigneur, donne-moi, venant de Toi, une excellente descendance. »"),
  ("La réponse", "Allah lui annonça un fils, <b>Yahyâ</b>. Zakariyâ s'étonna, et il lui fut répondu : « Ceci m'est facile. » Son signe fut de ne pas pouvoir parler aux gens pendant trois nuits."),
  ("La leçon", "Aucune demande n'est trop grande pour Allah.")]),
 ("Zakariyâ ﷺ — the answered prayer", "Asking Allah, even when it seems impossible.", [
  ("A trusted man", "He was the guardian of <b>Maryam</b>, and found with her food that came from Allah. The Prophet ﷺ said: “Zakariyya (peace be upon him) was a carpenter.”{H3754}"),
  ("The prayer", "He was old and his wife was barren. He prayed in secret: “My Lord, grant me from Yourself a good offspring.”"),
  ("The answer", "Allah announced to him a son, <b>Yahyâ</b>. Zakariyâ was amazed, and he was told: “It is easy for Me”. His sign was that he could not speak to people for three nights."),
  ("The lesson", "No request is too great for Allah.")])),
("p-yahya", "📖", "3:39-39 19:7-7 19:12-15 21:90-90",
 ("Yahyâ ﷺ — la sagesse dès l'enfance", "Le fils de Zakariyâ, doux et pieux.", [
  ("Un nom unique", "Yahyâ est le fils de Zakariyâ. Son nom fut annoncé par Allah, et personne ne l'avait porté avant lui."),
  ("La sagesse", "Allah lui dit : « tiens fermement au Livre ». Il lui donna la <b>sagesse</b> alors qu'il était enfant."),
  ("Ses qualités", "Il était tendre, pur et pieux, « dévoué envers ses père et mère; et ne fut ni violent ni désobéissant »."),
  ("La paix sur lui", "« Que la paix soit sur lui le jour où il naquit, le jour où il mourra, et le jour où il sera ressuscité vivant! »")]),
 ("Yahyâ ﷺ — wisdom from childhood", "The son of Zakariyâ, gentle and pious.", [
  ("A unique name", "Yahyâ is the son of Zakariyâ. His name was announced by Allah, and no one had carried it before him."),
  ("Wisdom", "Allah told him to hold firmly to the Scripture. He gave him <b>wisdom</b> while he was still a child."),
  ("His qualities", "He was affectionate, pure and pious, “dutiful to his parents, and he was not a disobedient tyrant.”"),
  ("Peace upon him", "“And peace be upon him the day he was born and the day he dies and the day he is raised alive.”")])),
("p-idris", "✨", "6:86-86 19:56-57 21:85-86 38:48-48",
 ("Idrîs, Dhûl-Kifl et Al-Yasa' ﷺ", "Trois prophètes cités en quelques versets.", [
  ("Idrîs ﷺ", "Allah a dit de lui : « C'était un véridique et un prophète. Et Nous l'élevâmes à un haut rang. »"),
  ("Dhûl-Kifl ﷺ", "Le Coran le nomme avec Ismâ'îl et Idrîs, « tous endurants ». Allah les fit entrer dans Sa miséricorde, « car ils étaient vraiment du nombre des gens de bien »."),
  ("Al-Yasa' ﷺ", "Le Coran le cite parmi les prophètes qu'Allah a favorisés, et « parmi les meilleurs »."),
  ("Et leur histoire ?", "Le Coran ne la raconte pas en détail. Cette fiche s'en tient donc à ces versets.")]),
 ("Idrîs, Dhûl-Kifl and Al-Yasa' ﷺ", "Three prophets mentioned in a few verses.", [
  ("Idrîs ﷺ", "Allah said of him: “he was a man of truth and a prophet. And We raised him to a high station.”"),
  ("Dhûl-Kifl ﷺ", "The Quran names him with Ismâ'îl and Idrîs: “all were of the patient.” Allah admitted them into His mercy: “they were of the righteous.”"),
  ("Al-Yasa' ﷺ", "The Quran mentions him among the prophets whom Allah favoured, and “among the outstanding”."),
  ("And their story?", "The Quran does not tell it in detail. This page therefore keeps to these verses.")])),
]
# Ordre d'affichage : l'ordre habituel des récits ; la fiche commune en dernier.
ORDRE = "adam nuh hud salih ibrahim lut ismail ishaq yaqub yusuf chuayb ayyub musa harun dawud sulayman ilyas yunus zakariya yahya issa idris".split()
# Noms arabes seuls dans les 6 premières fiches (demande de Wassim, 30/12/2026).
TITRES = {"p-nuh": ("Nûh ﷺ — l'arche", "Nûh ﷺ — the ark"), "p-yusuf": ("Yûsuf ﷺ", "Yûsuf ﷺ"),
          "p-musa": ("Mûsâ ﷺ", "Mûsâ ﷺ"), "p-issa": ("'Îsâ ﷺ — le Messie", "'Îsâ ﷺ — the Messiah")}
NOMS = re.compile(r"\b(Noé|Abraham|Isaac|Jacob|Joseph|Moïse|Aaron|David|Salomon|Élie|Elie|Élisée|Jonas|Zacharie|Jésus|Jean|Job|Lot|Loth|Ismaël|Noah|Moses|Solomon|Elias|Elijah|Elisha|Jonah|Zechariah|John|Jesus|Ishmael)\b")
NOMS_PAR = re.compile(r" \((?:Abraham|Jésus|Jesus)\)")   # « Ibrâhîm (Abraham) » -> « Ibrâhîm »

def versets(ref, lang):
    out = []
    for r in ref.split():
        s, ab = r.split(":"); a, b = map(int, (ab.split("-") * 2)[:2])
        d = json.load(io.open("%s/quran/%s%s.json" % (R, "en/" if lang == "en" else "", s), encoding="utf-8"))
        if lang == "en":
            d = next(v for v in d.values() if isinstance(v, (list, dict)) and len(v) > 2) if isinstance(d, dict) else d
        t = {v["n"]: v.get(lang) or v.get("t") for v in d} if isinstance(d, list) and isinstance(d[0], dict) \
            else ({int(k): v for k, v in d.items()} if isinstance(d, dict) else dict(enumerate(d, 1)))
        out.append(" ".join(t[n] for n in range(a, b + 1)))
    return " | ".join(out)
def norm(s): return re.sub(r"\s+", " ", re.sub(r"\[\d+\]", "", s).replace("’", "'").replace("‘", "'")).strip()

def controle():
    hd = {"fr": L.load("fr"), "en": L.load("en")}; n = 0
    for pid, ic, ref, fr, en in P:
        assert len(fr[2]) == len(en[2]), pid
        for lang, (t, s, secs) in (("fr", fr), ("en", en)):
            v = norm(versets(ref, lang))
            for h, b in secs:
                hid = re.search(r"\{H(\d+)\}", b)
                base = v + (" | " + norm(hd[lang][hid.group(1)]["hadith_text"]) if hid else "")
                for q in re.findall(r"« (.+?) »" if lang == "fr" else r"“(.+?)”", b):
                    n += 1
                    assert norm(q) in base, "CITATION INEXACTE %s %s : %s" % (pid, lang, q)
                if hid: assert hd[lang][hid.group(1)]["grade"].lower().lstrip("[").startswith(("auth", "sahih"))
            x = NOMS.search(" ".join([t, s] + [h + " " + b for h, b in secs]))
            assert not x, "nom non arabe %s %s : %s" % (pid, lang, x and x.group())
    assert len(P) == 16 and set(ORDRE) >= {p[0][2:] for p in P}
    print("OK : 16 fiches, %d citations exactes" % n)

def rendu(lang, b):
    if lang == "fr": b = b.replace("« ", "«\u00a0").replace(" »", "\u00a0»")   # guillemet jamais seul à la ligne
    mot = "Source : " if lang == "fr" else "Source: "
    return re.sub(r"\{H(\d+)\}", lambda m: ' (%s<a href="https://hadeethenc.com/%s/browse/hadith/%s" target="_blank" rel="noopener" style="color:inherit">HadeethEnc.com</a>)' % (mot, lang, m.group(1)), b)
def src(ref, lang):
    r = " ; ".join(re.sub(r":(\d+)-\1$", r":\1", x) for x in ref.split())
    return ("Coran " if lang == "fr" else "Quran ") + (r if lang == "fr" else r.replace(" ; ", "; "))

def ecrire():
    f = R + "/index.html"; s = io.open(f, encoding="utf-8", newline="").read()
    a = s.index('  LESSONS.push({"id":"p-adam"') + len("  LESSONS.push("); fin = s.index("\n", a)
    ligne = s[a:fin]; assert ligne.rstrip().endswith(");")
    items = json.loads("[" + ligne.rstrip()[:-2] + "]")
    new = {p[0] for p in P}
    vieux = {x["id"]: x for x in items if x["id"].startswith("p-") and x["id"] not in new}
    autres = [x for x in items if not x["id"].startswith("p-")]; assert len(vieux) == 6
    for k, (t, _) in TITRES.items(): vieux[k]["title"] = t
    for x in vieux.values():
        for q in x["sections"]: q["b"] = NOMS_PAR.sub("", q["b"])
    for pid, ic, ref, (t, u, secs), _ in P:
        vieux[pid] = {"id": pid, "cat": "Les prophètes", "ic": ic, "title": t, "summary": u,
                      "sections": [{"h": h, "b": rendu("fr", b)} for h, b in secs], "src": src(ref, "fr")}
    out = [vieux["p-" + k] for k in ORDRE] + autres
    s = s[:a] + ",".join(json.dumps(x, ensure_ascii=False, separators=(",", ":")) for x in out) + ");" + s[fin:]
    io.open(f, "w", encoding="utf-8", newline="").write(s)
    for nom in ("lessons_a", "lessons_b"):   # p-issa vit dans lessons_b
        f = "%s/lang/en/%s.js" % (R, nom); s = io.open(f, encoding="utf-8", newline="").read()
        i = s.index("{", s.index("DC_I18N.content(")); d, k = json.JSONDecoder().raw_decode(s[i:])
        for pid, (_, t) in TITRES.items():
            if pid in d: d[pid]["title"] = t
        for pid in vieux:
            if pid in d and pid not in new:
                for q in d[pid]["sections"]: q["b"] = NOMS_PAR.sub("", q["b"])
        if nom == "lessons_a":
            for pid, ic, ref, _, (t, u, secs) in P:
                d[pid] = {"cat": "The prophets", "title": t, "summary": u,
                          "sections": [{"h": h, "b": rendu("en", b)} for h, b in secs], "src": src(ref, "en")}
        io.open(f, "w", encoding="utf-8", newline="").write(s[:i] + json.dumps(d, ensure_ascii=False, indent=1) + s[i + k:])
    print("écrit : index.html, lang/en/lessons_a.js, lang/en/lessons_b.js")

controle()
if "--write" in sys.argv: ecrire()
