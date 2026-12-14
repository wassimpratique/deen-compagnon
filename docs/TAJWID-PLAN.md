# Tajwid — plan et portes de validation (14/12/2026)

Demande : suggestion de Saïd (« les règles pour mieux lire le Coran »), feu vert de Wassim :
« Si t'arrives à les trouver, vas-y, je te laisse faire le tajwid. »

## Source
- Texte coloré : API quran.com v4 `quran/verses/uthmani_tajweed` (balises `<tajweed class=...>` posées
  par quran.com, lecture Hafs 'an 'Asim). Les exemples des leçons sont PRIS dans ce marquage : chaque
  exemple montre une règle que quran.com a lui-même repérée, je n'invente aucun exemple.
- Règles : Tuhfat al-Atfal (al-Jamzûrî) + al-Jazariyya, niveau débutant. Recoupées avec une source en ligne.
- Audio : everyayah (déjà utilisé par le lecteur), verset par verset.

## Contenu
A. Catégorie « Lire le Coran (tajwid) » dans Apprendre : leçons courtes, exemples colorés + audio.
B. Lecteur Coran : interrupteur « Couleurs du tajwid » + légende (texte coloré hors ligne).
C. Anglais : miroir exact (lang/en).
D. Accès : depuis le bouton « Lire le Coran » de l'accueil et depuis le lecteur.

## Portes (vérifiées AVANT de dire fini)
1. Chaque exemple de leçon contient bien la balise quran.com de la règle qu'il illustre (script).
2. Les 114 sourates en couleurs : même nombre de versets que quran/N.json, texte sans balise = texte
   d'origine quran.com (script).
3. Capture Playwright 390×844 : leçon + lecteur coloré, FR et EN, rien de coupé (haut/bas).
4. Audio d'un exemple : URL everyayah répond 200.
5. Maquette montrée à Wassim AVANT la mise en ligne.
6. Hors ligne : fichiers dans www/ pour l'appli (sync-www.py).
