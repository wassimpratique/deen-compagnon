/* ============================================================
   Coque APP-NATIVE — spécifique à l'application Deen Compagnon.
   Chargé UNIQUEMENT dans l'app (le site web garde ses onglets en haut).
   Remplace la barre d'onglets web par une barre de navigation EN BAS
   (pattern natif), + feuille "Plus" pour les sections secondaires.
   Ne touche À RIEN de la logique existante : il pilote les onglets
   cachés d'origine via .click(), donc tout le moteur (horaires, prière,
   Coran, Citadelle, quiz, adhan) continue de marcher tel quel.
   ============================================================ */
(function () {
  "use strict";

  /* --- BORD À BORD (Android 15 / SDK 35+) -------------------------------
     Depuis Android 15, une appli qui cible le SDK 35+ est bord à bord
     d'office : la WebView dessine SOUS la barre de statut. Sans
     `viewport-fit=cover`, `env(safe-area-inset-*)` vaut 0 et tout le
     padding de sécurité plus bas est du code mort → le titre passe sous
     l'heure et la batterie.
     On le pose ici (et pas dans le index.html du site) pour respecter la
     règle « ne rien ajouter au site » : c'est une correction app-only.
     -------------------------------------------------------------------- */
  (function edgeToEdge() {
    var mv = document.querySelector('meta[name="viewport"]');
    if (!mv) {
      mv = document.createElement("meta");
      mv.setAttribute("name", "viewport");
      mv.setAttribute("content", "width=device-width, initial-scale=1.0");
      document.head.appendChild(mv);
    }
    var c = mv.getAttribute("content") || "";
    if (!/viewport-fit/.test(c)) {
      mv.setAttribute("content", c.replace(/\s*$/, "") + ", viewport-fit=cover");
    }
  })();

  function init() {
    if (document.getElementById("appnav")) return;
    var tabs = document.getElementById("tabs");
    if (!tabs) return;

    var PRIMARY = [
      { p: "home", ic: "🏠", label: "Accueil" },
      { p: "salat", ic: "🕌", label: "Prière" },
      { p: "fatiha", ic: "📖", label: "Fâtiha" },
      { p: "citadelle", ic: "📿", label: "Citadelle" },
      { p: "__more", ic: "☰", label: "Plus" }
    ];
    var OVERFLOW = [
      { p: "comprendre", ic: "📘", label: "Comprendre les sourates de la prière" },
      { p: "tahajjud", ic: "🌙", label: "Tahajjud (prière de nuit)" },
      { p: "madhlum", ic: "🤲", label: "Du'â de l'opprimé" },
      { p: "apprendre", ic: "📚", label: "Apprendre l'Islam" },
      { p: "coran", ic: "📖", label: "Le Coran" },
      { p: "wudu", ic: "💧", label: "Ablutions" },
      { p: "surah", ic: "✦", label: "Sourates & petites sourates" },
      { p: "kahf", ic: "📗", label: "Sourate Al-Kahf (vendredi)" },
      { p: "mulk", ic: "📕", label: "Sourate Al-Mulk (avant de dormir)" },
      { p: "rappels", ic: "💡", label: "Rappels & conseils" },
      { p: "tibb", ic: "🌿", label: "Médecine prophétique" },
      { p: "hadiths", ic: "📜", label: "Les 40 Hadiths" },
      { p: "outils", ic: "🧭", label: "Outils (tasbîh, qibla, zakât)" },
      { p: "adhkar", ic: "🌅", label: "Adhkar (matin / soir)" },
      { p: "duas", ic: "🤲", label: "Du'as essentielles" },
      { p: "quiz", ic: "🎯", label: "Quiz" }
    ];

    /* --- styles --- */
    var css =
      ".tabs{display:none!important}" +
      /* max() = filet de sécurité : si la WebView ne renvoie pas les encarts
         (env() à 0 sur certains Android), on garde quand même de quoi passer
         sous la barre de statut / la barre de gestes. */
      "body{padding-bottom:max(calc(74px + env(safe-area-inset-bottom,0px)),82px)!important}" +
      "header{padding-top:max(calc(20px + env(safe-area-inset-top,0px)),46px)!important}" +
      "#appnav{position:fixed;left:0;right:0;bottom:0;z-index:50;display:flex;background:#fff;" +
        "border-top:1px solid var(--line);padding-bottom:max(env(safe-area-inset-bottom,0px),8px);" +
        "box-shadow:0 -6px 20px rgba(14,42,36,.06)}" +
      "#appnav button{flex:1;border:none;background:none;padding:9px 2px 7px;display:flex;flex-direction:column;" +
        "align-items:center;gap:3px;color:var(--muted);font:inherit;font-size:11px;font-weight:600;cursor:pointer}" +
      "#appnav button .i{font-size:21px;line-height:1}" +
      "#appnav button.on{color:var(--green)}" +
      ".sheet-back{position:fixed;inset:0;background:rgba(14,42,36,.45);z-index:60;opacity:0;pointer-events:none;transition:.2s}" +
      ".sheet-back.show{opacity:1;pointer-events:auto}" +
      ".sheet{position:fixed;left:0;right:0;bottom:0;z-index:61;background:var(--paper);border-radius:20px 20px 0 0;" +
        "padding:8px 12px calc(env(safe-area-inset-bottom,0px) + 16px);transform:translateY(102%);transition:transform .26s ease;" +
        "max-height:80vh;overflow-y:auto;overflow-x:hidden;-webkit-overflow-scrolling:touch;overscroll-behavior:contain}" +
      ".sheet.show{transform:translateY(0)}" +
      ".sheet .grab{width:42px;height:4px;background:var(--line);border-radius:2px;margin:8px auto 10px}" +
      ".sheet .st{font-family:'Amiri',serif;font-size:18px;color:var(--ink);text-align:center;margin:2px 0 10px}" +
      ".sheet button{width:100%;display:flex;align-items:center;gap:13px;border:none;background:var(--card);font:inherit;" +
        "font-size:15.5px;font-weight:600;color:var(--text);padding:15px 16px;border-radius:14px;cursor:pointer;margin-bottom:8px;text-align:left}" +
      ".sheet button .i{font-size:20px}" +
      ".sheet button:active{background:var(--green-soft)}";
    var st = document.createElement("style");
    st.textContent = css;
    document.head.appendChild(st);

    /* --- barre du bas --- */
    var nav = document.createElement("nav");
    nav.id = "appnav";
    var navBtns = {};
    PRIMARY.forEach(function (item) {
      var b = document.createElement("button");
      b.innerHTML = '<span class="i">' + item.ic + "</span>" + item.label;
      b.addEventListener("click", function () { go(item.p); });
      nav.appendChild(b);
      navBtns[item.p] = b;
    });
    document.body.appendChild(nav);

    /* --- feuille "Plus" --- */
    var back = document.createElement("div");
    back.className = "sheet-back";
    var sheet = document.createElement("div");
    sheet.className = "sheet";
    var inner = '<div class="grab"></div><div class="st">۞ Plus de sections ۞</div>';
    OVERFLOW.forEach(function (item) {
      inner += '<button data-p="' + item.p + '"><span class="i">' + item.ic + "</span>" + item.label + "</button>";
    });
    sheet.innerHTML = inner;
    document.body.appendChild(back);
    document.body.appendChild(sheet);
    back.addEventListener("click", closeSheet);
    [].slice.call(sheet.querySelectorAll("button")).forEach(function (b) {
      b.addEventListener("click", function () { go(b.getAttribute("data-p")); });
    });

    function openSheet() { sheet.style.transition = ""; sheet.style.transform = ""; back.classList.add("show"); sheet.classList.add("show"); document.body.style.overflow = "hidden"; sheet.scrollTop = 0; }
    function closeSheet() { sheet.style.transition = ""; sheet.style.transform = ""; back.classList.remove("show"); sheet.classList.remove("show"); document.body.style.overflow = ""; }

    /* --- glisser vers le bas pour fermer (comme iOS) --- */
    var dragY0 = 0, dragging = false, dragDelta = 0;
    sheet.addEventListener("touchstart", function (e) {
      if (e.touches.length !== 1 || sheet.scrollTop > 0) { dragging = false; return; }
      dragY0 = e.touches[0].clientY; dragging = true; dragDelta = 0;
      sheet.style.transition = "none";
    }, { passive: true });
    sheet.addEventListener("touchmove", function (e) {
      if (!dragging) return;
      dragDelta = e.touches[0].clientY - dragY0;
      if (dragDelta < 0) { dragDelta = 0; return; }
      sheet.style.transform = "translateY(" + dragDelta + "px)";
      back.style.opacity = Math.max(0, 1 - dragDelta / 400);
    }, { passive: true });
    sheet.addEventListener("touchend", function () {
      if (!dragging) return; dragging = false;
      sheet.style.transition = ""; back.style.opacity = "";
      if (dragDelta > 110) { closeSheet(); }
      else { sheet.style.transform = ""; }
    });

    function setActive(p) {
      Object.keys(navBtns).forEach(function (k) { navBtns[k].classList.remove("on"); });
      if (navBtns[p]) navBtns[p].classList.add("on");
      else navBtns["__more"].classList.add("on"); // section dans "Plus"
    }

    // pilote l'onglet caché d'origine -> toute la logique existante s'exécute
    function go(p) {
      if (p === "__more") { openSheet(); return; }
      closeSheet();
      var orig = tabs.querySelector('.tab[data-p="' + p + '"]');
      if (orig) orig.click(); // le handler d'onglet du site gère le scroll (restaure la position mémorisée)
      setActive(p);
    }
    window.dcAppGo = go;   // liens internes (data-tab) : passent par ici pour garder la barre du bas à jour

    setActive("home");

    /* --- finitions natives --- */
    var isNative = !!(window.Capacitor && Capacitor.isNativePlatform && Capacitor.isNativePlatform());
    if (isNative) {
      try {
        var SB = Capacitor.Plugins.StatusBar;
        /* PLUS de setBackgroundColor : il appelle Window.setStatusBarColor,
           obsolète depuis Android 15 et signalé par la Play Console. La teinte
           vient maintenant du dégradé du <header> qui remonte sous la barre
           (statut transparent déclaré dans styles.xml).
           setStyle reste : il passe par WindowInsetsController, pas déprécié.
           "DARK" = icônes CLAIRES, ce qu'il faut sur notre teal foncé. */
        SB && SB.setStyle && SB.setStyle({ style: "DARK" });
      } catch (e) {}
      try {
        Capacitor.Plugins.App.addListener("backButton", function () {
          var pg = document.getElementById("prayerGuide");
          if (pg && pg.classList.contains("show")) { pg.classList.remove("show"); document.body.style.overflow = ""; return; }
          if (sheet.classList.contains("show")) { closeSheet(); return; }
          var onHome = navBtns["home"].classList.contains("on");
          if (!onHome) { go("home"); }
          else { try { Capacitor.Plugins.App.exitApp(); } catch (e) {} }
        });
      } catch (e) {}
    }
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();

/* ============================================================
   MISE À JOUR IN-APP (Google Play In-App Updates) — app-only.
   On passe par l'API officielle de Play plutôt que par un
   « version.json » maison : c'est Play qui sait ce qui est publié,
   il n'y a donc rien à héberger ni à penser à mettre à jour.

   DÉTECTION in-app, MISE À JOUR sur le Play Store.
   🔴 04/09/2026 — le mode « flexible » (téléchargement sans quitter
   l'app) a été RETIRÉ : en réel, la barre restait bloquée sur
   « Téléchargement en cours… » à l'infini. startFlexibleUpdate()
   ne rejette pas, mais aucun événement onFlexibleUpdateStateChange
   n'arrive → l'utilisateur reste devant un chargement sans fin, et
   sans aucun moyen de s'en sortir. Le bouton ouvre donc directement
   la fiche Play Store : c'est une étape de plus, mais ça aboutit
   toujours et l'utilisateur voit ce qui se passe.

   ⚠ Ne se déclenche QUE sur une app installée depuis Google Play
   (y compris les tests internes). Sur un APK/AAB installé à la main,
   getAppUpdateInfo renvoie une erreur : c'est normal, pas un bug.
   ============================================================ */
(function () {
  "use strict";

  var IGNORE_KEY = "dc_maj_ignoree";      /* version refusée par l'utilisateur */
  var DELAI = 2500;                       /* laisse l'app démarrer d'abord */
  var DISPO = 2;                          /* AppUpdateAvailability.UPDATE_AVAILABLE */
  var FICHE_PLAY = "https://play.google.com/store/apps/details?id=fr.webcraftwr.deencompagnon";

  function plugin() {
    return (window.Capacitor && window.Capacitor.Plugins && window.Capacitor.Plugins.AppUpdate) || null;
  }

  function styles() {
    if (document.getElementById("majCss")) return;
    var st = document.createElement("style");
    st.id = "majCss";
    st.textContent =
      "#majBar{position:fixed;left:10px;right:10px;z-index:55;background:var(--card,#fff);" +
        "border:1px solid var(--line,#e3ded2);border-radius:14px;box-shadow:0 8px 26px rgba(14,42,36,.16);" +
        "padding:12px 14px;display:flex;align-items:center;gap:12px;font-size:14px;color:var(--text,#1a1a1a);" +
        "bottom:max(calc(86px + env(safe-area-inset-bottom,0px)),94px);" +
        "transform:translateY(18px);opacity:0;transition:transform .25s ease,opacity .25s ease}" +
      "#majBar.on{transform:none;opacity:1}" +
      "#majBar .txt{flex:1;line-height:1.35}" +
      "#majBar .txt b{display:block;font-weight:700;color:var(--ink,#0e2a24)}" +
      "#majBar .txt span{color:var(--muted,#6b6459);font-size:12.5px}" +
      "#majBar .go{border:none;background:var(--green,#0f766e);color:#fff;font:inherit;font-weight:700;" +
        "font-size:13.5px;padding:9px 15px;border-radius:10px;cursor:pointer;white-space:nowrap}" +
      "#majBar .go[disabled]{opacity:.55}" +
      "#majBar .no{border:none;background:none;color:var(--muted,#6b6459);font-size:19px;line-height:1;" +
        "cursor:pointer;padding:2px 4px}";
    document.head.appendChild(st);
  }

  /* La barre est reconstruite à chaque étape : c'est plus simple à suivre
     qu'un jeu d'états sur les mêmes noeuds, et elle vit quelques secondes. */
  function barre(titre, detail, libelle, action, fermable) {
    styles();
    var old = document.getElementById("majBar");
    if (old) old.remove();

    var bar = document.createElement("div");
    bar.id = "majBar";

    var txt = document.createElement("div");
    txt.className = "txt";
    var b = document.createElement("b"); b.textContent = titre;
    var s = document.createElement("span"); s.textContent = detail || "";
    txt.appendChild(b); txt.appendChild(s);
    bar.appendChild(txt);

    if (libelle) {
      var go = document.createElement("button");
      go.className = "go"; go.type = "button"; go.textContent = libelle;
      go.addEventListener("click", function () { action && action(go); });
      bar.appendChild(go);
    }
    if (fermable) {
      var no = document.createElement("button");
      no.className = "no"; no.type = "button"; no.setAttribute("aria-label", "Ignorer");
      no.textContent = "×";
      no.addEventListener("click", function () { fermer(); fermable(); });
      bar.appendChild(no);
    }

    document.body.appendChild(bar);
    requestAnimationFrame(function () { bar.classList.add("on"); });
    return bar;
  }

  function fermer() {
    var bar = document.getElementById("majBar");
    if (!bar) return;
    bar.classList.remove("on");
    setTimeout(function () { bar.remove(); }, 260);
  }

  /* Ouvre la fiche Play Store. openAppStore() du plugin d'abord ; s'il
     manque ou échoue, on ouvre l'URL — dans la webview Capacitor, un lien
     play.google.com est pris en charge par l'app Play Store du téléphone. */
  function ouvrirPlayStore(AppUpdate) {
    try {
      if (AppUpdate && AppUpdate.openAppStore) {
        var p = AppUpdate.openAppStore();
        if (p && p.catch) p.catch(function () { window.open(FICHE_PLAY, "_system"); });
        return;
      }
    } catch (e) {}
    window.open(FICHE_PLAY, "_system");
  }

  function proposer(AppUpdate, info) {
    var version = info.availableVersionName ? "Version " + info.availableVersionName + " disponible."
                                            : "Une nouvelle version est disponible.";
    barre("Mise à jour disponible", version, "Mettre à jour", function (go) {
      /* On n'affiche AUCUN état d'attente : le Play Store prend la main tout
         de suite. Une barre « en cours » qui ne se met plus jamais à jour est
         précisément le bug corrigé le 04/09. */
      go.disabled = true;
      ouvrirPlayStore(AppUpdate);
      fermer();
    }, function () {
      /* refus : on note la version pour ne pas le relancer à chaque ouverture */
      try { localStorage.setItem(IGNORE_KEY, String(info.availableVersionCode || "")); } catch (e) {}
    });
  }

  function verifier() {
    var AppUpdate = plugin();
    if (!AppUpdate) return;                       /* pas dans l'app native */
    /* Sur iPhone, l'App Store met les applis à jour tout seul, et cette barre
       renverrait vers le Play Store : on ne l'affiche que sur Android. */
    if (window.Capacitor && window.Capacitor.getPlatform &&
        window.Capacitor.getPlatform() !== "android") return;
    AppUpdate.getAppUpdateInfo().then(function (info) {
      if (!info || info.updateAvailability !== DISPO) return;
      /* Plus de test sur flexibleUpdateAllowed : on n'utilise plus le mode
         flexible, et ce test masquait la barre alors qu'une MAJ existait. */
      var vu = null;
      try { vu = localStorage.getItem(IGNORE_KEY); } catch (e) {}
      if (vu && vu === String(info.availableVersionCode || "")) return;
      proposer(AppUpdate, info);
    }).catch(function () {
      /* installation hors Play, hors ligne, ou Play indisponible : on se tait. */
    });
  }

  function demarrer() { setTimeout(verifier, DELAI); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", demarrer);
  else demarrer();
})();
