# Parcours « Je débute » — design (15/11/2026)

## Pourquoi
~7 suggestions sur 12 demandent « comment prier / où sont les sourates » alors que tout existe.
Cause : 20 onglets dans une barre défilante (3 visibles sur téléphone), accueil sans entrée « apprendre à prier ».
But : un débutant total trouve le chemin en 1 clic.

## Approches
- **A (choisie)** : gros bouton en haut de l'accueil → page de 5 étapes qui ouvrent les onglets existants. Peu de code, n'impacte pas les habitués.
- B : mode guidé avec barre « Suivant » dans chaque onglet. 2-3× plus de travail. Possible plus tard.
- Réorganiser les 20 onglets : écarté (casse les habitudes, ne donne pas de chemin).

## Design
- Bouton « 🌱 Je débute — apprendre à prier, pas à pas » en tête de `#home`, au-dessus de `#rappelJour`.
- Clic → panneau du parcours, 5 étapes : ① Ablutions (`wudu`) ② Comment prier (`salat`, mention « Suivre pas à pas ») ③ Al-Fâtiha (`fatiha`) ④ Petites sourates (`surah`) ⑤ Ta 1re prière (`home` → `#salatList`).
- Chaque étape : titre, 1 phrase, bouton Ouvrir. Cochée automatiquement à l'ouverture (décochable). Progression en localStorage (try/catch).
- 5/5 ou « Je connais déjà » → le gros bouton se réduit en petite ligne « 🌱 Mon parcours débutant (x/5) ».
- L'astuce du bas de l'accueil renvoie au parcours.

## Non-buts
- Aucun nouveau contenu religieux. Pas de refonte des onglets.

## Livraison (décision de Wassim)
- Envoi immédiat aux 2 stores : iOS = nouveau build de la 2.22.0 (annuler la soumission en cours, rattacher, resoumettre) ; Android = nouveau versionCode remplaçant la release en examen.
