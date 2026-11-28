# Langues de Deen Compagnon

Le français est écrit directement dans `index.html` : c'est la langue par défaut **et** le repli de
tout texte non traduit (jamais de vide, jamais de clé brute à l'écran).
Les autres langues vivent ici, dans `lang/`. Le moteur est `i18n.js`, à la racine.

## Comment la langue est choisie

1. le choix manuel (Accueil → ⚙️ Réglages, ou la pastille 🌐 du bandeau), mémorisé dans `localStorage["dc_lang"]` ;
2. sinon `?lang=en` dans l'adresse ;
3. sinon la langue du téléphone (`navigator.languages`) si elle est disponible ;
4. sinon le français.

Changer de langue recharge la page (l'app dessine tout au chargement : c'est le moyen sûr de ne
laisser aucun texte de l'ancienne langue). Un événement `langchange` est émis juste avant.
`<html lang>` est mis à jour.

## Ce qu'il y a dans une langue

| Fichier | Contenu |
|---|---|
| `lang/en.js` | textes de l'interface : `"strings"` (texte français exact → traduction) et `"patterns"` (textes à variables, expressions régulières) |
| `lang/en/*.js` | gros contenus (leçons, du'as, quiz, rappels…) : un « overlay » par bloc de données |
| `lang/en/app.js` | petits blocs de `index.html` — **généré** par `tools/build_en_app.py` (modifier le script) |
| `quran/en/N.json` | traduction du sens du Coran **sous licence** (QuranEnc.com), générée par `tools/build_quran_en.py` |

Chaque fichier est du JSON strict entouré d'une ligne d'appel :
`DC_I18N.add("en", { … });` ou `DC_I18N.content("en", "nom", { … });`
(des fichiers `.js` et non `.json` : ils se chargent avant la page, sans `fetch`, y compris dans
l'app iOS/Android — le XHR synchrone est refusé par WKWebView).

### Textes de l'interface (`strings`)
La **clé est le texte français exact** tel qu'il s'affiche (espaces normalisés). Si l'élément contient
du gras ou un lien, la clé est son HTML (`Coche <b>chaque</b> prière…`) et la traduction garde les mêmes
balises. Un texte non traduit reste en français. La valeur `"@fr"` garde le français et ajoute
l'étiquette « traduction à venir ».
Pour un texte avec un nombre : un motif, ex. `["^(\\d+) versets$", "$1 verses"]`.
Dans le code : `tt("Texte français {n}", {n: 3})`.

### Contenus (overlays)
Même forme que le tableau français, avec seulement les champs traduits :
- objet `{"_by": "id", "<id>": {…}}` = appariement par identifiant ;
- tableau = appariement par position ; `"_chk": {"title": "titre FR exact"}` en tête d'élément :
  si le français change, la traduction est **ignorée** (pas de décalage) et le contrôle le signale ;
- `"@fr"` = le français reste, avec l'étiquette « traduction à venir ».
Les champs `ar` et `ph` sont refusés : **l'arabe et la phonétique ne se traduisent jamais.**

## Règles de Wassim pour les textes religieux
- **Coran** : uniquement une traduction reconnue, publiée par une institution sérieuse, dont la licence
  autorise notre usage. Jamais de traduction automatique. Anglais : *Saheeh International* (Noor
  International Center) via **QuranEnc.com**, `english_saheeh` v1.1.2-csv.1. Conditions QuranEnc :
  pas de modification/ajout/suppression, citer QuranEnc.com et la version, garder les infos de version
  (`quran/en/INFO.txt` + champ `info`), mettre à jour vers la dernière version, pas de publicité.
  L'onglet Coran, Al-Kahf et Al-Mulk affichent le texte intégral **avec** ses notes ; ailleurs (prière,
  leçons, Comprendre…) le texte est repris mot pour mot, **appels de note `[12]` compris** (décision du 28/11/2026).
  **L'anglais est le miroir exact du français** : quand le français ne cite qu'un bout de verset, l'anglais cite
  le même bout, copié tel quel dans Saheeh International, avec « … » à chaque coupe. Jamais de mot changé.
  Contrôle : `python tools/i18n_quran_check.py` (chaque extrait EN doit être une sous-chaîne exacte du verset).
  Mise à jour : télécharger le CSV sur https://quranenc.com/en/browse/english_saheeh puis
  `python tools/build_quran_en.py <fichier.csv>`.
- **Hadiths cités et sens des invocations** : pas de traduction de notre main. Tant qu'aucune traduction
  anglaise sous licence claire n'est intégrée, ils restent en français (`<span class="tr-fr" lang="fr">…</span>`
  ou `"@fr"`), avec l'étiquette « translation coming soon ». Les **références** ne changent pas.
- Les explications pédagogiques (leçons, étapes, mérites rédigés par l'app) sont traduites fidèlement.

## Ajouter une langue (ex. espagnol)
1. Copier `lang/en.js` → `lang/es.js` et remplacer `"en"` par `"es"` dans la ligne d'appel ;
   traduire les **valeurs** (jamais les clés françaises).
2. Copier `lang/en/` → `lang/es/`, même chose (ou ne garder que les fichiers traduits : le reste
   reste en français).
3. Ajouter la langue dans `LANGS` en haut de `i18n.js` :
   `es: { name: "Español", files: ["lang/es.js", "lang/es/lessons_a.js", …], quran: "es", locale: "es-ES" }`
   (`quran` seulement si une traduction du Coran sous licence est installée dans `quran/es/`).
4. Ajouter les nouveaux fichiers au `PRECACHE` de `sw.js` et monter `CACHE` d'un cran.
5. Langue écrite de droite à gauche (ourdou…) : ajouter `dir: "rtl"` dans `LANGS` et vérifier l'affichage.
6. Contrôler : `python tools/i18n_harvest.py --lang es` puis `python tools/i18n_check.py es`.
7. Captures : `python tools/i18n_captures.py docs/captures/i18n-es es` et les regarder **toutes**.

## Outils
- `python tools/i18n_harvest.py [--lang en]` — relève tous les textes affichés (Playwright).
- `python tools/i18n_check.py [en]` — fichiers valides, contenus manquants/périmés, textes encore
  en français à l'écran, textes codés en dur sans traduction, % de couverture.
- `python tools/i18n_captures.py <dossier> <fr|en> [--manual]` — captures 390×844.

## Application iOS / Android
`sync-www.py` (dépôt `deen-compagnon-android`) ne recopie que `index.html` et les modules `app-*.js`.
Il faut y ajouter `i18n.js`, `lang/` et `quran/en/`, sinon l'app reste en français (sans erreur :
`index.html` sait fonctionner sans `i18n.js`).
