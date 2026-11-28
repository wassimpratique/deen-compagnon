# Version anglaise — passages encore en français (28/11/2026)

Branche `i18n-hadiths`. Règle : on ne traduit jamais nous-mêmes un hadith ou une invocation ; uniquement le texte d'une source autorisée, mot pour mot.

Total : **197** passages (+ la Citadelle entière, en attente de la réponse d'IslamHouse).

- Citations de hadiths : 125
- Sens des invocations : 48
- Formules courtes : 16
- Citation trouvée mais texte non identique : 8

## Ce qui débloquerait le reste
- **sunnah.com** : leurs conditions autorisent la citation de hadiths choisis pour enseigner, mais interdisent le scraping. Il faut une clé API, demandée par une *issue* sur https://github.com/sunnah-com/api (à faire par Wassim, avec son compte GitHub). Avec la clé : citations de Bukhârî/Muslim/etc. par référence + Hisn al-Muslim pour le sens des invocations.
- **IslamHouse / HadeethEnc** (dev@islamhouse.com) : réponse au mail de demande d'autorisation (Citadelle en anglais + confirmation pour les extraits avec « … »).

## Liste


### Citation trouvée mais texte non identique

- `app.js` — « Gloire à mon Seigneur, l'Immense »  
  ↳ HadeethEnc dit « our Lord » là où le français dit « mon Seigneur » : pas un miroir exact
- `app.js` — « Gloire à mon Seigneur, le Très-Haut »  
  ↳ la seule source HadeethEnc contient une coquille (« Gory be to our Lord ») : on ne la recopie pas
- `en.js` — J'atteste qu'il n'y a de divinité digne d'adoration qu'Allah, Seul et sans associé, et j'atteste que Muhammad ﷺ est Son serviteur et Son messager.  
  ↳ la version HadeethEnc n'a pas « Seul et sans associé » : pas le même texte
- `lessons_b.js` — « Je ne suis qu'un être humain comme vous, j'oublie comme vous oubliez. »  
  ↳ hadith différent dans HadeethEnc (Zayd ibn Arqam), pas celui de Bukhârî 401
- `lessons_b.js` — « Priez avant Maghrib »  
  ↳ HadeethEnc a une autre version (« Offer two Rak‘ahs before Maghrib ») : pas le même texte que le français
- `lessons_b.js` — « pour qui le veut »  
  ↳ idem (suite du même hadith)
- `lessons_b.js` — « Ô Allah, pardonne-lui, fais-lui miséricorde, préserve-le et efface ses fautes. »  
  ↳ du'â différente dans HadeethEnc (autre formule)
- `rappels.js` — « Ne méprise aucune bonne action, même celle d'accueillir ton frère avec un visage souriant. »  
  ↳ la version anglaise HadeethEnc de ce hadith est tronquée (le passage sur le sourire n'y est pas)

### Citations de hadiths

- `duas.js` — « Allah me suffit »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `duas.js` — « Aucun homme affligé ne l'invoque sans qu'Allah ne le soulage. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `duas.js` — « Le maître des demandes de pardon. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `duas.js` — « Ne t'indiquerai-je pas un trésor parmi les trésors du Paradis ? Lâ hawla wa lâ quwwata illâ billâh. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `duas.js` — « Quiconque prie sur moi une seule fois, Allah prie sur lui dix fois. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `duas.js` — « améliore toute ma situation et ne me confie pas à moi-même le temps d'un clin d'œil »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `duas.js` — « des mots qui, si tu les dis, Allah acquittera ta dette même si elle était comme une montagne d'or. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `duas.js` — « Ô Muʿâdh, par Allah je t'aime. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `duas.js` — « Ô gens, repentez-vous à Allah et demandez-Lui pardon, car moi je me repens à Lui cent fois par jour »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `duas.js` — Ô Allah, répare ce qui est entre nous  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `duas.js` — Ô Vivant, ô Subsistant  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `en.js` — Gloire et louange à Toi, ô Allah. J'atteste qu'il n'y a de divinité que Toi. Je Te demande pardon et je me repens à Toi.  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `en.js` — « C'est autour de cela que nous tournons. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `en.js` — « Celui-ci s'est précipité. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `en.js` — « Je ne sais pas psalmodier comme toi ni comme Mou'âdh — moi, je demande à Allah le Paradis et je Lui demande protection contre le Feu. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `en.js` — « Le serviteur est le plus proche de son Seigneur quand il est prosterné — invoquez donc beaucoup. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `en.js` — « Votre Seigneur est Pudique et Généreux : Il a honte, quand Son serviteur lève les mains vers Lui, de les Lui renvoyer vides. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `en.js` — « Vous ordonnerez le convenable et interdirez le blâmable, sinon vous L'invoquerez et vous ne serez pas exaucés. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `en.js` — « qu'il choisisse l'invocation qui lui plaît. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `en.js` — « Ô Allah, guide-moi parmi ceux que Tu as guidés, préserve-moi parmi ceux que Tu as préservés, prends-moi en charge parmi ceux dont Tu T'occupes, bénis-moi dans  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `en.js` — « Ô Allah, je cherche refuge auprès de Toi contre le fait d'opprimer (quelqu'un) ou d'être opprimé. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `en.js` — « Ô Seigneur, ô Seigneur ! »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `en.js` — Ô Allah, place-moi parmi ceux qui se repentent souvent et parmi ceux qui se purifient.  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_a.js` — Me voici, ô Allah  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_a.js` — « Celui qui accomplit le Hajj sans obscénité ni désobéissance revient (pur) comme au jour où sa mère l'a enfanté. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_a.js` — « Je n'ai été envoyé que pour parfaire les nobles caractères. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_a.js` — « La soif est partie, les veines sont irriguées et la récompense est acquise, si Allah le veut. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_a.js` — « La véracité mène à la piété, et la piété mène au Paradis. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_a.js` — « ton sourire à ton frère est une aumône »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_a.js` — « Étonnante est l'affaire du croyant : tout est un bien pour lui — s'il reçoit un bien il remercie, s'il est touché par un mal il patiente. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Allah aime, lorsque l'un de vous fait un travail, qu'il le fasse avec maîtrise. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Allah t'enverra un gardien qui restera avec toi, et aucun diable ne t'approchera jusqu'au matin. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Attache-la, et place ta confiance en Allah. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Aucun prophète n'a été envoyé sans avoir gardé les moutons. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « C'est en Ton nom, ô Allah, que je meurs et que je vis. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Ce n'est pas la pauvreté que je crains pour vous. Ce que je crains, c'est que la dounia vous soit ouverte largement comme elle l'a été à ceux d'avant vous, qu  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Celui qui récite le Coran avec aisance sera avec les nobles anges scripteurs, et celui qui le récite en butant, avec difficulté, aura deux récompenses. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Celui qui se réveille doit se laver les mains avant de les mettre dans l'eau des ablutions, car il ne sait pas où ses mains ont passé la nuit. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Cherchez le savoir jusqu'en Chine »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Deux bienfaits dont beaucoup de gens sont dupés : la santé et le temps libre. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Dois-je attacher ma chamelle ou m'en remettre à Allah ? »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Dors, la nuit est longue. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Dupés »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Entre les deux appels, il y a une prière… pour qui le veut. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Il a dit vrai. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Je ne les ai plus jamais délaissées depuis que je l'ai entendu du Messager d'Allah ﷺ. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « L'homme suit la religion de son ami intime : que chacun regarde donc bien qui il prend pour ami. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « La main du dessus est meilleure que la main du dessous »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « La prière accomplie en son temps »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « La recherche du savoir est une obligation pour tout musulman »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Le bon compagnon et le mauvais compagnon sont comme le porteur de musc et le souffleur de forge. Du porteur de musc, ou bien il t'en offrira, ou bien tu lui e  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Le commerçant véridique et digne de confiance sera avec les prophètes, les véridiques et les martyrs. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Le croyant fort est meilleur et plus aimé d'Allah que le croyant faible — et en chacun il y a un bien. Recherche avec ardeur ce qui t'est utile, demande l'aid  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Les actes les plus aimés d'Allah sont les plus constants, même s'ils sont peu. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Les deux rak'ât de l'aube valent mieux que ce bas-monde et tout ce qu'il contient. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Louange à Allah qui nous a rendu la vie après nous avoir fait mourir, et c'est vers Lui la résurrection. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Pourquoi ne l'as-tu pas mis au-dessus pour que les gens le voient ? Celui qui triche n'est pas des nôtres. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Quand tu vas te coucher, fais tes ablutions comme pour la prière, puis allonge-toi sur le côté droit… »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Quand vous allez au lit, dites Allâhou akbar ×34, Soubhâna-llâh ×33 et Al-hamdou li-llâh ×33 : c'est meilleur pour vous qu'un serviteur. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Que celui qui oublie une prière la prie dès qu'il s'en souvient. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Quel excellent bien que le bien licite entre les mains d'un homme de bien ! »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Quiconque prie douze rak'ât dans un jour et une nuit, une maison lui sera construite au Paradis. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Saisis cinq choses avant cinq : ta jeunesse avant ta vieillesse, ta santé avant ta maladie, ta richesse avant ta pauvreté, ton temps libre avant ton occupatio  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Satan a passé la nuit dans le haut de son nez. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Si l'Heure survient alors que l'un de vous tient en main un jeune plant, qu'il le plante s'il en a la capacité avant qu'elle ne se dresse. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Si l'un de vous doute dans sa prière et ne sait plus s'il a prié trois ou quatre, qu'il écarte le doute et se base sur ce dont il est sûr, puis qu'il fasse de  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Sois ! »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « Va couper du bois et vends-le, et que je ne te revoie pas avant quinze jours. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `lessons_b.js` — « comme sa prosternation habituelle, ou un peu plus longue »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `rappels.js` — « Mange de ta main droite et bois de ta main droite, car le diable mange et boit de sa main gauche. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `rappels.js` — « Mon ami ﷺ m'a recommandé trois choses : jeûner trois jours par mois, prier les deux rak'ât de Duhâ, et faire le witr avant de dormir. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `rappels.js` — « Nourrissez l'affamé, visitez le malade et libérez le captif. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `rappels.js` — « Peut-être mangez-vous séparément ? Réunissez-vous autour de votre repas et mentionnez le nom d'Allah, il sera béni pour vous. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `rappels.js` — « Quand l'un de vous bâille, qu'il mette sa main sur sa bouche »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `rappels.js` — « Quand nous montions, nous disions Allahou akbar, et quand nous descendions, Subhân Allah. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `rappels.js` — « Quand tu te chausses, commence par le pied droit, et quand tu te déchausses, commence par le gauche. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `rappels.js` — « Quand tu vas te coucher, fais tes ablutions comme pour la prière, puis allonge-toi sur le côté droit »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `rappels.js` — « Si je n'avais pas craint de trop charger ma communauté, je lui aurais ordonné le siwak à chaque prière. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `rappels.js` — « Si tu demandes, demande à Allah. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `rappels.js` — « Si vous ne commettiez pas de péchés, Allah vous ferait disparaître et amènerait un peuple qui pécherait puis Lui demanderait pardon, et Il leur pardonnerait.   
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `rappels.js` — « Ton sourire à ton frère est une aumône. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `repetitions.js` — « Celui qui la dit cent fois dans une journée a la récompense de dix esclaves affranchis ; cent bonnes actions lui sont inscrites, cent péchés lui sont effacés,  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `repetitions.js` — « Je me repens à Lui cent fois par jour »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `repetitions.js` — « Quiconque prie sur moi une seule fois, Allah prie sur lui dix fois »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `repetitions.js` — « Un trésor parmi les trésors du Paradis »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `repetitions.js` — « plus de soixante-dix fois »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `sens.js` — « Allah a retenu l'Éléphant loin de La Mecque »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `sens.js` — « Des versets ont été révélés cette nuit, dont on n'a jamais vu de semblables. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `sens.js` — « Mon serviteur aura ce qu'il a demandé »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `sens.js` — « Muhammad, j'espère que ton démon t'a laissé : je ne l'ai pas vu s'approcher de toi depuis deux ou trois nuits. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `sens.js` — « Que tu périsses ! C'est pour ça que tu nous as réunis ? »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `sens.js` — « Une sourate vient de m'être révélée »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `sens.js` — « les sept versets répétés et le Coran sublime »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `sens.js` — « verset unique qui englobe tout »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tasbih.js` — « Deux pratiques qu'aucun musulman n'observe assidûment sans entrer au Paradis ; elles sont faciles, mais peu de gens les font. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tasbih.js` — « faites-en vingt-cinq chacune, et incluez-y le tahlîl »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « ...un bouillon d'orge pour le malade. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « Allez aux chamelles et buvez de leur lait et de leur urine. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « Celui qui mange 7 dattes 'Ajwa le matin, ni poison ni sorcellerie ne lui nuiront ce jour-là. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « Dans la graine noire, il y a une guérison contre toute maladie, sauf la mort. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « Dans le séné il y a une guérison contre toute maladie sauf la mort. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « Et qu'est-ce qui t'a dit qu'elle [Al-Fâtiha] est une roqya ? »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « Je voyais le Prophète ﷺ manger le concombre avec les dattes fraîches. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « Je voyais le Prophète ﷺ rechercher la courge tout autour du plat. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « Jeûnez, vous serez en bonne santé. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « L'eau de Zamzam est ce pour quoi on la boit. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « La guérison est dans trois : une gorgée de miel, une incision de hijama, une cautérisation par le feu ; et j'interdis à ma communauté la cautérisation. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « La talbina apaise le cœur du malade et dissipe une partie de la tristesse. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « La truffe fait partie de la manne, et son eau est un remède pour l'œil. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « Le Prophète ﷺ mangeait la pastèque avec les dattes fraîches. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « Le meilleur de vos khôls est l'ithmid : il éclaircit la vue et fait pousser les cils. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « Le meilleur de vos remèdes est la hijama. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « Le meilleur des parfums est le musc. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « Le morceau de viande qu'il ﷺ préférait était le bras (dhirâ'). »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « Le sel est le maître de votre nourriture. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « Mangez de l'huile d'olive et enduisez-vous-en, car elle provient d'un arbre béni. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « Nul musulman n'est atteint d'une fatigue, d'une maladie ou d'un chagrin sans qu'Allah n'efface par cela une partie de ses péchés. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « Prenez la marjolaine, elle est bonne contre le rhume de cerveau. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « Prenez le suhûr, car dans le suhûr il y a une bénédiction (baraka). »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « Que celui qui jeûne rompe avec des dattes ; s'il n'en trouve pas, avec de l'eau, car elle est pure. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « Si ma communauté savait ce qu'il y a dans le fenugrec, ils l'achèteraient à son poids en or. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « Traitez la pleurésie par le qust marin, le wars et l'huile d'olive. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « Utilisez ce bois d'Inde, il contient 7 remèdes ; on l'inhale contre l'angine et on l'applique contre la pleurésie. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « [Le Prophète ﷺ] ne subissait aucune blessure ni épine sans y appliquer du henné. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit
- `tibb.js` — « Ô Seigneur des hommes ! Fais partir le mal, guéris, Tu es le Guérisseur ; il n'est de guérison que la Tienne. »  
  ↳ hadith absent de la sélection HadeethEnc (ou correspondance pas certaine) : source prévue = sunnah.com via son API (clé à demander) — le scraping y est interdit

### Formules courtes

- `app.js` — « Allah est le plus grand »  
  ↳ courte formule de dhikr / réponse de quiz : pas de passage HadeethEnc équivalent mot pour mot
- `app.js` — « Seigneur, pardonne-moi »  
  ↳ courte formule de dhikr / réponse de quiz : pas de passage HadeethEnc équivalent mot pour mot
- `quiz.js` — Allah est le plus grand  
  ↳ courte formule de dhikr / réponse de quiz : pas de passage HadeethEnc équivalent mot pour mot
- `quiz.js` — Au nom d'Allah  
  ↳ courte formule de dhikr / réponse de quiz : pas de passage HadeethEnc équivalent mot pour mot
- `quiz.js` — Au nom d'Allah  
  ↳ courte formule de dhikr / réponse de quiz : pas de passage HadeethEnc équivalent mot pour mot
- `quiz.js` — Gloire à Allah  
  ↳ courte formule de dhikr / réponse de quiz : pas de passage HadeethEnc équivalent mot pour mot
- `quiz.js` — Les intentions  
  ↳ courte formule de dhikr / réponse de quiz : pas de passage HadeethEnc équivalent mot pour mot
- `quiz.js` — Louange à Allah  
  ↳ courte formule de dhikr / réponse de quiz : pas de passage HadeethEnc équivalent mot pour mot
- `quiz.js` — Merci Allah  
  ↳ courte formule de dhikr / réponse de quiz : pas de passage HadeethEnc équivalent mot pour mot
- `quiz.js` — les paroles  
  ↳ courte formule de dhikr / réponse de quiz : pas de passage HadeethEnc équivalent mot pour mot
- `quiz.js` — les prières  
  ↳ courte formule de dhikr / réponse de quiz : pas de passage HadeethEnc équivalent mot pour mot
- `quiz.js` — « Allah est le plus grand »  
  ↳ courte formule de dhikr / réponse de quiz : pas de passage HadeethEnc équivalent mot pour mot
- `quiz.js` — « Au nom d'Allah »  
  ↳ courte formule de dhikr / réponse de quiz : pas de passage HadeethEnc équivalent mot pour mot
- `quiz.js` — « les actes ne valent que par… »  
  ↳ courte formule de dhikr / réponse de quiz : pas de passage HadeethEnc équivalent mot pour mot
- `quiz.js` — « …les intentions. »  
  ↳ courte formule de dhikr / réponse de quiz : pas de passage HadeethEnc équivalent mot pour mot
- `tasbih.js` — « les paroles les plus aimées d'Allah »  
  ↳ courte formule de dhikr / réponse de quiz : pas de passage HadeethEnc équivalent mot pour mot

### Sens des invocations

- `adhkar.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `adhkar.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `adhkar.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `adhkar.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `adhkar.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `adhkar.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `adhkar.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `adhkar.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `app.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `app.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `duas.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `repetitions.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `repetitions.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `repetitions.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `repetitions.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `repetitions.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `repetitions.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `repetitions.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `repetitions.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
- `repetitions.js` — fr  
  ↳ sens d'une invocation : source prévue = sunnah.com (Hisn al-Muslim), API à clé ; ou accord d'IslamHouse (mail en attente)
