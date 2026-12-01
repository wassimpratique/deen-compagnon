# Version anglaise — passages encore en français (01/12/2026)

Branche `i18n-sunnah`. Règle : on ne traduit jamais nous-mêmes un hadith ou une invocation ; uniquement le texte d'une source autorisée, mot pour mot, même extrait que le français (« … » aux coupes).

## Bilan du 01/12/2026 (API sunnah.com)

- Avant : **197** passages en français (125 citations de hadiths, 48 sens d'invocations, 16 formules courtes, 8 « texte non identique »).
- Passés en anglais avec sunnah.com : **148** (table `tools/sunnah_map.json`, application `tools/build_en_sunnah.py`, contrôle `tools/i18n_hadith_check.py`).
- Restent : **49** passages (+ la Citadelle entière, en attente de la réponse d'IslamHouse).

Les 8 invocations de `adhkar.js` (données ADHKAR) sont traduites mais ne sont affichées nulle part dans l'app aujourd'hui (seuls les raccourcis vers la Citadelle le sont).

## Ce qui débloquerait le reste
- **Coquilles de sunnah.com** : on pourrait les signaler à sunnah.com (GitHub sunnah-com) ; une fois corrigées, relancer la récupération (le cache se vide en supprimant `tools/sources/sunnah/cache/`).
- **QuranEnc** : le titre « Allah me suffit » (verset 9:129), la basmala de l'isti'âdha et « Sois ! » relèvent du Coran, pas de sunnah.com.
- **Quiz** : 2 questions dont les réponses-pièges (« Merci Allah », « les paroles », « les prières ») ne sont pas des textes de hadith ; rien à sourcer.
- **IslamHouse / HadeethEnc** (dev@islamhouse.com) : réponse au mail (Citadelle en anglais).

## Liste, par raison

### Texte différent : la version de sunnah.com n'est pas le même texte que le français (15)

- `en.js` — « Ô Allah, je cherche refuge auprès de Toi contre le fait d'opprimer (quelqu'un) ou d'être opprimé. »  
  ↳ formule isolée qui n'existe dans les recueils qu'à l'intérieur d'une invocation plus longue (Abû Dâwûd 5094, 1544) : pas de coupe nette
- `en.js` — « Je ne sais pas psalmodier comme toi ni comme Mou'âdh — moi, je demande à Allah le Paradis et je Lui demande protection contre le Feu. »  
  ↳ Abû Dâwûd 792 : ordre et formulation différents (« O Allah, I ask Thee for Paradise… but I do not understand your sound and the sound of Mu'adh »)
- `en.js` — « C'est autour de cela que nous tournons. »  
  ↳ même hadith que le précédent (Abû Dâwûd 792), gardé en français avec lui pour ne pas couper la scène en deux langues
- `duas.js` — « Ô gens, repentez-vous à Allah et demandez-Lui pardon, car moi je me repens à Lui cent fois par jour »  
  ↳ le français a « et demandez-Lui pardon », absent de Muslim 2702 sur sunnah.com
- `duas.js` — « Aucun homme affligé ne l'invoque sans qu'Allah ne le soulage. »  
  ↳ le français dit « aucun homme affligé… sans qu'Allah ne le soulage » ; At-Tirmidhî 3505 dit « no Muslim man supplicates with it for anything… except Allah responds to him »
- `duas.js` — « des mots qui, si tu les dis, Allah acquittera ta dette même si elle était comme une montagne d'or. »  
  ↳ le français dit « une montagne d'or » ; At-Tirmidhî 3563 dit « the mountain of Sir »
- `duas.js` — Ô Allah, multiplie mes biens et ma descendance, et bénis ce que Tu m'as donné.  
  ↳ le français est adapté à la 1re personne ; le hadith (Al-Bukhârî 6334) est à la 3e personne (invocation pour Anas)
- `duas.js` — Ô Allah, répare ce qui est entre nous  
  ↳ titre = morceau non contigu de l'invocation (« O Allah, join our hearts, mend our social relationship… ») : pas de coupe nette
- `lessons_b.js` — « Quand vous allez au lit, dites Allâhou akbar ×34, Soubhâna-llâh ×33 et Al-hamdou li-llâh ×33 : c'est meilleur pour vous qu'un serviteur. »  
  ↳ Al-Bukhârî 3113 / 5361 / 6318 : l'ordre des formules ou la fin (« better than what you asked ») ne correspondent pas au français ; le n° 3705 du français n'est pas ce hadith sur sunnah.com
- `tibb.js` — « Dans le séné il y a une guérison contre toute maladie sauf la mort. »  
  ↳ Ibn Mâjah 3457 parle du séné ET du sannût (« in them there is healing… except the Sam ») : pas le même texte
- `tibb.js` — « [Le Prophète ﷺ] ne subissait aucune blessure ni épine sans y appliquer du henné. »  
  ↳ At-Tirmidhî 2054 : « he would order me to put Hinna on it » ; le français dit qu'il en appliquait lui-même
- `tibb.js` — « Allez aux chamelles et buvez de leur lait et de leur urine. »  
  ↳ Al-Bukhârî 233 / 5686 : ordre rapporté au discours indirect, pas la parole citée en français
- `tibb.js` — « Traitez la pleurésie par le qust marin, le wars et l'huile d'olive. »  
  ↳ At-Tirmidhî 2078 et 2079 sont deux textes séparés (huile + wars / qust + huile) ; le français les fond en une seule phrase
- `tibb.js` — « ...un bouillon d'orge pour le malade. »  
  ↳ pas de texte de sunnah.com qui corresponde à « un bouillon d'orge pour le malade »
- `tibb.js` — « Le morceau de viande qu'il ﷺ préférait était le bras (dhirâ'). »  
  ↳ Ibn Mâjah 3307 / At-Tirmidhî 1837 : récit (« the foreleg was offered to him which he liked »), pas la phrase du français

### Le français résume le hadith (une phrase du hadith est sautée sans « … ») : l'anglais ne serait pas le même extrait (3)

- `en.js` — « Vous ordonnerez le convenable et interdirez le blâmable, sinon vous L'invoquerez et vous ne serez pas exaucés. »  
  ↳ At-Tirmidhî 2169 contient « Allah vous enverra un châtiment », que le français saute
- `lessons_a.js` — « Étonnante est l'affaire du croyant : tout est un bien pour lui — s'il reçoit un bien il remercie, s'il est touché par un mal il patiente. »  
  ↳ Muslim 2999 contient « and this is not the case with anyone else except in the case of a believer », que le français saute
- `tibb.js` — « Nul musulman n'est atteint d'une fatigue, d'une maladie ou d'un chagrin sans qu'Allah n'efface par cela une partie de ses péchés. »  
  ↳ Al-Bukhârî 5641 énumère six maux et l'épine ; le français n'en garde que trois sans « … »

### Pas un hadith de sunnah.com (14)

- `app.js` — Je cherche protection auprès d'Allah contre Satan le maudit — Au nom d'Allah, le Tout Miséricordieux, le Très Miséricordieux.  
  ↳ isti'âdha + basmala collées : deux textes de sources différentes (la basmala relève de QuranEnc, déjà utilisé pour le Coran)
- `duas.js` — « Allah me suffit »  
  ↳ titre tiré du verset 9:129 : à prendre dans QuranEnc, comme le texte de l'invocation juste en dessous
- `duas.js` — Ô Toi qui ouvres (les portes fermées)…, puis ta demande, dans ta langue.  
  ↳ invocation personnelle par le nom Al-Fattâh, pas un texte de hadith
- `lessons_b.js` — « Sois ! »  
  ↳ « Sois ! » (Kun) est un mot du Coran, pas un hadith
- `lessons_b.js` — « Cherchez le savoir jusqu'en Chine »  
  ↳ hadith apocryphe : absent des recueils de sunnah.com
- `quiz.js` — Au nom d'Allah  
  ↳ question de quiz : la réponse-piège « Merci Allah » n'est pas un texte de hadith (rien à sourcer) ; la question reste entière en français
- `quiz.js` — Merci Allah  
  ↳ réponse-piège du quiz (voir ci-dessus)
- `quiz.js` — Gloire à Allah  
  ↳ même question de quiz (voir ci-dessus)
- `quiz.js` — « Au nom d'Allah »  
  ↳ même question de quiz (voir ci-dessus)
- `quiz.js` — « les actes ne valent que par… »  
  ↳ question de quiz : les réponses-pièges « les paroles » / « les prières » ne sont pas un texte de hadith ; la question reste entière en français
- `quiz.js` — Les intentions  
  ↳ même question de quiz (voir ci-dessus)
- `quiz.js` — les paroles  
  ↳ réponse-piège du quiz (voir ci-dessus)
- `quiz.js` — les prières  
  ↳ réponse-piège du quiz (voir ci-dessus)
- `quiz.js` — « …les intentions. »  
  ↳ même question de quiz (voir ci-dessus)

### Coquille dans le texte anglais de sunnah.com : on ne la recopie pas (9)

- `duas.js` — Ô Allah, je cherche refuge en Toi contre la pauvreté, le manque et l'humiliation, et je cherche refuge en Toi contre le fait de commettre une injustic…  
  ↳ Abû Dâwûd 1544 : guillemet orphelin au milieu de l'invocation (« from poverty", lack… »)
- `lessons_b.js` — « Si l'un de vous doute dans sa prière et ne sait plus s'il a prié trois ou quatre, qu'il écarte le doute et se base sur ce dont il est sûr, puis qu'i…  
  ↳ Muslim 571 : « he does Dot know », « (rak'ahs). he should »
- `lessons_b.js` — « Quand tu vas te coucher, fais tes ablutions comme pour la prière, puis allonge-toi sur le côté droit… »  
  ↳ Al-Bukhârî 247 : « lie or your right side » ; Muslim 2710 : « lie down pn the right side »
- `lessons_b.js` — « Dois-je attacher ma chamelle ou m'en remettre à Allah ? »  
  ↳ At-Tirmidhî 2517 : « rely(upon Allah) » (espace manquante) ; la question anglaise a aussi « or leave it loose », absent du français
- `lessons_b.js` — « Attache-la, et place ta confiance en Allah. »  
  ↳ At-Tirmidhî 2517 : « Tie it and rely(upon Allah) » (espace manquante)
- `lessons_b.js` — « Le croyant fort est meilleur et plus aimé d'Allah que le croyant faible — et en chacun il y a un bien. Recherche avec ardeur ce qui t'est utile, dem…  
  ↳ Muslim 2664 : « your" if" opens the (gate) for the Satan »
- `rappels.js` — « Mange de ta main droite et bois de ta main droite, car le diable mange et boit de sa main gauche. »  
  ↳ Muslim 2020 : « with his right hand. and when he (intends) » ; formulation différente du français
- `rappels.js` — « Quand tu vas te coucher, fais tes ablutions comme pour la prière, puis allonge-toi sur le côté droit »  
  ↳ Al-Bukhârî 247 : « lie or your right side » ; Muslim 2710 : « pn the right side »
- `sens.js` — « Des versets ont été révélés cette nuit, dont on n'a jamais vu de semblables. »  
  ↳ Muslim 814 a : « sent down today. the like of which » (et « today » là où le français dit « cette nuit »)

### Absent de l'API sunnah.com (recueil ou chapitre non disponible en anglais) (8)

- `lessons_a.js` — « Je n'ai été envoyé que pour parfaire les nobles caractères. »  
  ↳ Al-Adab al-Mufrad 273 et Muwatta Mâlik : non disponibles dans l'API
- `lessons_b.js` — « Quel excellent bien que le bien licite entre les mains d'un homme de bien ! »  
  ↳ Ahmad / Al-Adab al-Mufrad 299 : non disponibles dans l'API
- `lessons_b.js` — « Si l'Heure survient alors que l'un de vous tient en main un jeune plant, qu'il le plante s'il en a la capacité avant qu'elle ne se dresse. »  
  ↳ Al-Adab al-Mufrad 479 : chapitre non disponible dans l'API
- `lessons_b.js` — « Saisis cinq choses avant cinq : ta jeunesse avant ta vieillesse, ta santé avant ta maladie, ta richesse avant ta pauvreté, ton temps libre avant ton…  
  ↳ Al-Hâkim : pas de traduction anglaise sur sunnah.com (Mishkât le cite d'un autre narrateur, en mursal)
- `lessons_b.js` — « Allah aime, lorsque l'un de vous fait un travail, qu'il le fasse avec maîtrise. »  
  ↳ Al-Bayhaqî : pas de traduction anglaise sur sunnah.com
- `tibb.js` — « Si ma communauté savait ce qu'il y a dans le fenugrec, ils l'achèteraient à son poids en or. »  
  ↳ attribué, chaîne faible : absent de sunnah.com
- `tibb.js` — « Prenez la marjolaine, elle est bonne contre le rhume de cerveau. »  
  ↳ attribué, chaîne faible : absent de sunnah.com
- `tibb.js` — « Jeûnez, vous serez en bonne santé. »  
  ↳ attribué, chaîne faible : absent de sunnah.com

