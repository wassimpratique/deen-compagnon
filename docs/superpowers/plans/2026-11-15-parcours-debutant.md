# Parcours « Je débute » Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: superpowers:executing-plans. Steps use `- [ ]`.

**Goal:** Un débutant trouve en 1 clic le chemin ablutions → prière → Fâtiha → sourates → 1re prière.
**Architecture:** Carte `#parcours` en tête de `#home` (index.html, fichier unique) ; clic → la carte se déplie en 5 étapes ; chaque bouton clique l'onglet existant `.tab[data-p=…]` (même mécanisme que `gotoLesson`). État en localStorage `dc_parcours` = {"done":[ids], "replie":bool}.
**Tech Stack:** HTML/CSS/JS vanilla (index.html), Capacitor (copie `www` via `sync-www.py`).
**Spec:** docs/superpowers/specs/2026-11-15-parcours-debutant-design.md

## Global Constraints
- Aucun nouveau texte religieux ; textes d'étapes = descriptifs de navigation seulement.
- localStorage toujours dans try/catch (mode privé / WebView).
- Couleurs = variables CSS existantes (thème clair/sombre de l'appli).
- Largeur 360-400 px sans débordement horizontal.

## Review Focus
- localStorage indisponible → la carte s'affiche quand même, dépliable, rien ne plante.
- Étape 5 (« Ta 1re prière ») : reste sur Accueil et fait défiler jusqu'à `#salatList`, sans casser la barre d'onglets.
- Ouvrir une étape depuis le parcours puis revenir sur Accueil : progression conservée (x/5 à jour).
- Le guide plein écran `#prayerGuide` ouvert ne doit pas rester par-dessus quand on navigue.
- « Je connais déjà » → carte réduite ; un clic sur la ligne réduite la redéplie.

---

### Task 1: Carte parcours + navigation + progression

**Files:** Modify `index.html` (HTML en tête de `#home` ~l.554 ; CSS dans le `<style>` ; JS près de `gotoLesson` ~l.3727 ; texte de la `.note` astuce ~l.577).

**Interfaces — Produces:**
- `PARCOURS` : tableau de 5 `{id, ic, titre, txt, p}` avec ids `ablutions|priere|fatiha|sourates|premiere` et p `wudu|salat|fatiha|surah|home`.
- `parcoursEtat()` → `{done:string[], replie:boolean}` ; `parcoursSave(etat)`.
- `renderParcours()` : (re)dessine `#parcours`.
- `ouvrirEtape(id)` : coche l'étape, ferme `#prayerGuide` si ouvert, clique `.tab[data-p=p]`, `scrollTo(0)` (étape 5 : `#salatList.scrollIntoView`).

- [ ] Step 1: Test navigateur (Playwright 400×860, page locale) qui échoue : `#parcours` existe et est le 1er enfant de `#home`.
- [ ] Step 2: Ajouter HTML/CSS/JS. Textes fixés :
  - bouton : « 🌱 Je débute — apprendre à prier, pas à pas » + sous-titre « 5 étapes, dans l'ordre, avec ce qui est déjà dans l'appli »
  - ① 💧 Les ablutions — « Se purifier avant de prier : les gestes un par un. »
  - ② 🕌 Comment prier — « Le déroulé complet. Appuie sur « ▶ Suivre pas à pas » pour être guidé. »
  - ③ 📖 Al-Fâtiha — « La sourate qu'on récite à chaque rak'ah. »
  - ④ ✦ Les petites sourates — « Les sourates courtes à réciter après Al-Fâtiha. »
  - ⑤ ✅ Ta 1re prière — « Coche-la dans « Mes 5 prières » quand tu l'as faite. »
  - lien « Je connais déjà » ; réduite : « 🌱 Mon parcours débutant (x/5) ».
  - astuce bas d'accueil : « … Pas encore à l'aise ? Suis le parcours 🌱 Je débute en haut de l'accueil. »
- [ ] Step 3: Tests Playwright qui passent : (a) clic bouton → 5 étapes visibles ; (b) clic ① → onglet Ablutions actif, retour Accueil → « 1/5 » ; (c) ⑤ → reste sur Accueil ; (d) « Je connais déjà » → réduite, reclic → dépliée ; (e) localStorage qui jette → pas d'erreur console ; (f) aucune largeur > 400 px. Captures envoyées à Wassim.
- [ ] Step 4: Commit.

### Task 2: Publication immédiate (décision de Wassim)
- [ ] `python sync-www.py` → `npx cap sync android` → `gradlew bundleRelease` avec versionCode 48 (versionName « 2.22.0 ») ; vérifier « jar verified ».
- [ ] Play Console : nouvelle release Production qui remplace la 47 en examen, notes + « Parcours Je débute ».
- [ ] iOS : `gh workflow run ios-testflight.yml -f version_name=2.22.0 -f build_min=14` ; `asc_2220.py builds` → VALID ; annuler la soumission 17046acd ; Nouveautés + puce parcours ; `submit <build14>` → WAITING_FOR_REVIEW.
- [ ] Commits des deux dépôts + push dépôt appli ; mémoire mise à jour.
