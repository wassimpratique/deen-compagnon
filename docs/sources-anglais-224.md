# Sources anglaises pour les passages restés en français — 28/11/2026

Recherche seule : aucun fichier du site n'a été modifié, rien n'a été publié.
Règle de Wassim : l'anglais est le miroir exact du français.

## 1. Inventaire

Les 224 passages comptés par `tools/i18n_check.py` se répartissent ainsi :
- 56 marqués `"@fr"` (champ entier gardé en français) ;
- 168 balises `tr-fr` (citation française insérée dans un texte déjà traduit).

| Catégorie | Fichiers | Nombre | Source du français actuel |
|---|---|---|---|
| **Citations de hadiths** (phrases du Prophète ﷺ citées dans les leçons, rappels, médecine prophétique, quiz, « Comprendre », du'as) | lessons_a/b, tibb, rappels, quiz, sens, duas, repetitions, tasbih | ≈ 160 | Traductions françaises propres à l'app, avec une référence (Bukhârî, Muslim, Tirmidhî…). Sur 126 citations extraites automatiquement : 99 citent leur recueil, dont 51 avec un numéro de hadith. Seules 18 sont identiques au texte français de HadeethEnc. |
| **Hadiths du « rappel du jour »** | rappels_jour | 8 | Courts hadiths connus (intention, conseil, « dis du bien ou tais-toi »…), traduction propre à l'app. |
| **Sens des invocations et du dhikr** (traduction du texte d'une du'â) | duas (29), adhkar (8), repetitions (9), app/prière (≈9), tasbih | ≈ 56 | Traductions issues de la Citadelle (Dar Al Athar) ou écrites pour l'app. |

**Hors des 224, également affichés en français aux anglophones :**
- **40 Hadiths de Nawawî** (42 hadiths, `hadiths/nawawi.json`). Le français vient de `fawazahmed0/hadith-api` (fra-nawawi). Le dépôt est sous Unlicense, mais **la licence de la traduction elle-même n'est pas indiquée** : c'est un risque, même côté français.
- **Citadelle du musulman** (132 chapitres, lue en direct sur daralathar.fr via `/api/citadelle`). Le français vient de Dar Al Athar, plus environ 50 traductions faites à la main pour les ch. 57-128.

## 2. Sources vérifiées

| Source | Conditions (vérifiées à la source) | Couverture |
|---|---|---|
| **HadeethEnc.com** (Encyclopédie des hadiths traduits, même groupe que QuranEnc) | Page d'accueil, « Terms and Policies » : (1) aucune modification, ajout ni suppression ; (2) citer HadeethEnc.com ; (3) indiquer le numéro de version ; (4) garder les infos de version ; (5) signaler les remarques ; (6) mettre à jour ; (7) pas de publicité inappropriée. Page api-docs : intégrité du sens, citer HadeethEnc.com, stockage hors ligne dans les applis autorisé, usage commercial autorisé si les traductions restent gratuites. | EN v1.25.0 (10/05/2026) : **2 328 hadiths**, FR : 1 790, avec l'arabe, la référence et le degré d'authenticité. Téléchargement : https://hadeethenc.com/en/browse/download/en/csv (aussi en Excel et SQLite). **Nawawî : 42/42 présents en EN et en FR** (correspondance faite sur l'arabe, titres vérifiés). Pour les citations : HadeethEnc n'est qu'une sélection. 18 correspondances exactes et environ 25 probables, le reste n'y est pas forcément. |
| **sunnah.com** | https://sunnah.com/about, §8 : « Reproducing individual hadith or selections of hadith for a teaching/didactic/presentation purpose is permitted. » Interdit : le scraping et la reproduction en masse de livres ou de recueils entiers. API avec une clé, à demander par une issue GitHub (https://sunnah.com/developers). | Recueils complets en anglais (Bukhârî, Muslim, Abû Dâwûd, Tirmidhî, Nasâ'î, Ibn Mâjah…), **Hisn al-Muslim** (sunnah.com/hisn, traduction Darussalam avec notes « (Translator) ») et **Nawawî 40** (sunnah.com/nawawi40). Couvre en pratique toutes les citations qui ont une référence. Autorisé seulement pour une **sélection**, pas pour la Citadelle entière. |
| **IslamHouse, encyclopédie de contenus** (enc.islamhouse.com, même groupe) | **Aucune condition de réutilisation publiée** : ni sur la fiche du livre, ni sur la page « À propos » (d1.islamhouse.com/…/about.html), ni dans la documentation de l'API (Postman, base `cnt.islamhouse.com/api/v1/`). | « Hisn Al-Muslim (Fortress of the Muslim) » en anglais complet, nouvelle traduction : https://enc.islamhouse.com/en/books/819/1 |
| hisnmuslim.com, jeux de données GitHub et Hugging Face (M-AI-C/hisnulmuslim, khalidelboray/data…) | Pas de licence claire sur le texte anglais : carte de licence vide, ou « données collectées sur le web ». **Écartés.** | — |
| Darussalam (éditeur du « Fortress of the Muslim » papier) | Aucune politique de réutilisation trouvée. Il faudrait demander une autorisation. | — |

Contact officiel de HadeethEnc **et** d'IslamHouse (adresse décodée sur la politique de confidentialité de HadeethEnc) : **dev@islamhouse.com**.

## 3. Recommandation

| Catégorie | Source recommandée | Couverture | Conditions | Lien |
|---|---|---|---|---|
| 40 Hadiths de Nawawî | **HadeethEnc** (EN). Basculer aussi le français sur HadeethEnc FR, pour avoir la même source dans les deux langues et une licence propre. | 42/42 | Texte intact, citer HadeethEnc.com et la version (v1.25.0), mettre à jour | hadeethenc.com/en/browse/download/en/csv |
| Citations de hadiths (≈ 160) et rappels du jour (8) | **HadeethEnc** quand le hadith y est, sinon **sunnah.com** à partir de la référence | HadeethEnc : une partie ; sunnah.com : le reste | HadeethEnc : texte mot pour mot, avec « … » aux coupes (même règle que QuranEnc). sunnah.com : sélection pédagogique autorisée, citer « sunnah.com » et la référence | — |
| Sens des invocations (≈ 56) | **sunnah.com Hisn al-Muslim** (sélection, avec le n° du Hisn), ou le texte de la du'â dans le hadith HadeethEnc correspondant | Quasi totale | Sélection autorisée, citer la source | sunnah.com/hisn |
| Citadelle entière (132 ch.) | **Demander une autorisation écrite** à IslamHouse pour l'anglais d'enc.islamhouse.com (même groupe que HadeethEnc, qui publie ses textes pour être diffusés). sunnah.com n'autorise pas la reproduction d'un livre entier. | Totale si accord | À fixer par écrit | enc.islamhouse.com/en/books/819/1 |

**Ce qu'on ne fait pas :** traduire nous-mêmes un hadith ou une du'â sans le dire, et utiliser une source sans licence claire.

**Point à faire confirmer** : dans les conditions de HadeethEnc, « aucune suppression » couvre-t-il la citation d'un extrait avec « … » ? La page api-docs ne parle que de modifications « qui altèrent le sens », ce qui va dans notre sens. Il vaut mieux le faire confirmer par écrit, dans le même mail.

## 4. Brouillon de mail (anglais) à dev@islamhouse.com

> Subject: Permission request — HadeethEnc and Hisn al-Muslim (English) in a free, ad-free learning app
>
> As-salāmu ʿalaykum,
>
> I develop Deen Compagnon, a free app with no ads that helps beginners learn the prayer
> (web, Android and iOS: https://deen-compagnon.vercel.app). We already use the Saheeh International
> translation from QuranEnc.com under its terms, and we are adding an English version of the app.
>
> We would like your permission for two things:
> 1. HadeethEnc.com English translations: to show some hadiths in full (e.g. the 40 Hadith of
>    an-Nawawi) and, in lessons, short verbatim excerpts of a hadith (marked with "…"), without
>    changing any word, always crediting HadeethEnc.com and the version number. Could you confirm
>    that such verbatim excerpts respect your "no modification, addition or deletion" condition?
> 2. The English "Hisn Al-Muslim (Fortress of the Muslim)" published on enc.islamhouse.com: to
>    display it in full inside the app (stored offline), unchanged, crediting IslamHouse.com, with
>    no ads and free of charge.
>
> Jazākumu Allāhu khayran for your work.
>
> Wassim Seddiki — Deen Compagnon
> lewaa.contact@gmail.com

## 5. Prochaine action

1. Wassim relit puis envoie le mail ci-dessus, depuis lewaa.contact@gmail.com.
2. Sans attendre la réponse : intégrer les **40 Nawawî depuis HadeethEnc** (FR et EN), puisque la licence le permet déjà. Ensuite, traiter les citations une par une : HadeethEnc d'abord, sunnah.com sinon, avec la référence affichée.

Fichiers de travail (scratchpad de la session) : `src224/inv.json` (inventaire), `src224/atfr.json`
(texte français des `@fr`), `src224/fuzzy.json` (rapprochements HadeethEnc), `src224/nawawi_match.json`
(Nawawî → id HadeethEnc), `dl_hadeethenc/en.csv` et `fr.csv` (téléchargés le 28/11/2026).
