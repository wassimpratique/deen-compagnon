/* Deen Compagnon — traduction de l'interface (i18n), sans bundler.
   © 2026 Wassim Seddiki.

   Principe (validé avec Wassim, 28/11/2026) :
   - Le FRANÇAIS est écrit dans index.html : c'est la langue par défaut ET le repli
     de toute clé manquante. Une traduction absente n'affiche jamais de vide : elle
     laisse le français.
   - Langue choisie : réglage manuel mémorisé (localStorage "dc_lang") > ?lang=xx >
     langue du téléphone (navigator.languages) > français.
   - Chaque langue = des fichiers lang/<code>.js (+ lang/<code>/*.js pour les gros
     contenus) chargés AVANT le reste de la page (document.write, même origine :
     autorisé par la CSP script-src 'self'). Pas de fetch JSON : WKWebView (iOS,
     schéma capacitor://) refuse le XHR synchrone, et un chargement asynchrone
     obligerait à tout redessiner après coup.
   - Interface : traduction par TEXTE SOURCE (comme gettext). Le texte français
     d'un élément est la clé ; lang/<code>.js donne sa version. Un observateur
     traduit tout ce qui apparaît dans la page, y compris ce que le JS dessine.
   - Contenus (leçons, du'as, quiz…) : DC_I18N.overlay(TABLEAU, "nom") remplace
     les champs traduits AVANT le premier affichage. Jamais l'arabe ni la phonétique.
   - Coran : la traduction du sens vient d'une traduction RECONNUE et sous licence
     (quran/<code>/N.json, QuranEnc.com). Jamais de traduction automatique.
   - La phonétique (.ph) et l'arabe ne sont JAMAIS traduits.
   Ajouter une langue : voir lang/README.md. */
(function () {
  "use strict";

  /* ---- Langues disponibles : ajouter une langue = une ligne ici + ses fichiers ---- */
  var LANGS = {
    fr: { name: "Français", files: [] },
    en: {
      name: "English",
      files: ["lang/en.js", "lang/en/lessons_a.js", "lang/en/lessons_b.js", "lang/en/sens.js",
              "lang/en/rappels.js", "lang/en/rappels_jour.js", "lang/en/duas.js", "lang/en/tibb.js",
              "lang/en/repetitions.js", "lang/en/tasbih.js", "lang/en/adhkar.js", "lang/en/quiz.js",
              "lang/en/app.js", "lang/en/tajwid.js", "lang/en/citadelle.js", "lang/en/hadith_sources.js"],
      quran: "en",          /* dossier quran/en/ : Saheeh International (QuranEnc.com) */
      locale: "en-GB"
    }
  };
  var DEFAULT = "fr";
  var KEY = "dc_lang";

  function stored() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function store(l) { try { localStorage.setItem(KEY, l); } catch (e) {} }

  function detect() {
    var s = stored();
    if (s && LANGS[s]) return s;
    try {
      var q = /[?&]lang=([a-z]{2})\b/i.exec(location.search);
      if (q && LANGS[q[1].toLowerCase()]) return q[1].toLowerCase();
    } catch (e) {}
    var list = [];
    try { list = (navigator.languages && navigator.languages.length) ? navigator.languages : [navigator.language || ""]; } catch (e) {}
    for (var i = 0; i < list.length; i++) {
      var code = String(list[i] || "").toLowerCase().split("-")[0];
      if (LANGS[code]) return code;
    }
    return DEFAULT;
  }

  var lang = detect();
  var root = document.documentElement;
  root.setAttribute("lang", lang);
  root.setAttribute("dir", LANGS[lang].dir || "ltr");

  var S = Object.create(null);   /* textes d'interface : clé française -> traduction */
  var P = [];                    /* motifs : [RegExp, remplacement] pour les textes à variables */
  var C = Object.create(null);   /* contenus : nom -> overlay */

  function norm(s) { return String(s == null ? "" : s).replace(/\s+/g, " ").trim(); }

  var I = {
    lang: lang,
    langs: LANGS,
    isDefault: lang === DEFAULT,
    locale: LANGS[lang].locale || "fr-FR",
    /* Appelé par lang/<code>.js */
    add: function (code, pack) {
      if (code !== lang || !pack) return;
      var k, st = pack.strings || {};
      for (k in st) if (st[k] != null && st[k] !== "") S[norm(k)] = st[k];
      (pack.patterns || []).forEach(function (p) {
        try { P.push([new RegExp(p[0], "g"), p[1]]); } catch (e) {}
      });
    },
    /* Appelé par lang/<code>/<nom>.js */
    content: function (code, name, data) { if (code === lang) C[name] = data; },
    has: function (name) { return !!C[name]; },
    get: function (name) { return C[name]; },
    /* Texte d'interface utilisé dans le code : tt("Bonjour {n}", {n: 3}) */
    t: function (fr, vars) {
      var v = lookup(norm(fr));
      var out = (v == null || v === "@fr") ? String(fr) : v;
      if (vars) out = out.replace(/\{(\w+)\}/g, function (m, k) { return vars[k] != null ? vars[k] : m; });
      return out;
    },
    overlay: function (target) {
      for (var i = 1; i < arguments.length; i++) if (C[arguments[i]]) merge(target, C[arguments[i]]);
      return target;
    },
    setLang: function (code) {
      if (!LANGS[code] || code === lang) return;
      store(code);
      try { window.dispatchEvent(new CustomEvent("langchange", { detail: { from: lang, to: code } })); } catch (e) {}
      /* L'app est un gros fichier qui dessine tout au chargement : recharger est le
         moyen sûr de ne laisser aucun texte de l'ancienne langue. */
      location.reload();
    },
    /* Classe à ajouter sur un texte religieux resté en français faute de traduction sous licence */
    pendingClass: function () { return lang === DEFAULT ? "" : " tr-pending"; },
    quranLang: LANGS[lang].quran || null,
    _key: unitKey,
    _units: units,
    _S: S
  };
  window.DC_I18N = I;
  window.tt = I.t;

  function lookup(key) {
    if (!key) return null;
    var v = S[key];
    if (v != null) return v;
    if (key.length > 2000) return null;
    /* Motifs : appliqués à la suite (un texte peut contenir plusieurs morceaux variables) */
    var out = key;
    for (var i = 0; i < P.length; i++) out = out.replace(P[i][0], P[i][1]);
    return out === key ? null : out;
  }

  /* ---- Overlays de contenu ----
     - tableau + overlay objet {"_by":"id", "<id>": {...}} : appariement par champ ;
     - tableau + overlay tableau : par index ; "_chk": {champ: "valeur FR"} = garde
       anti-décalage (si le français a changé, la traduction est ignorée) ;
     - "@fr" = garder le français et le signaler « traduction à venir ». */
  var NEVER = { ar: 1, ph: 1, audio: 1, aud: 1, url: 1, id: 1, ic: 1 };   /* jamais l'arabe ni la phonétique */
  function chkOk(item, chk) {
    if (!chk || !item) return true;
    for (var k in chk) if (item[k] !== chk[k]) return false;
    return true;
  }
  function pendingWrap(v) {
    if (typeof v !== "string" || !v) return v;
    if (v.indexOf("tr-fr") >= 0) return v;
    return '<span class="tr-fr" lang="fr">' + v + "</span>";
  }
  function applyAt(parent, key, ov) {
    if (ov == null || NEVER[key]) return;
    var cur = parent[key];
    if (typeof ov === "string") {
      if (ov === "@fr") { parent[key] = pendingWrap(cur); return; }
      if (ov !== "" && (typeof cur === "string" || cur === undefined)) parent[key] = ov;
      return;
    }
    if (typeof ov !== "object" || cur == null || typeof cur !== "object") return;
    if (!Array.isArray(ov) && ov._chk && !chkOk(cur, ov._chk)) return;
    merge(cur, ov);
  }
  function merge(t, o) {
    if (!t || !o || typeof t !== "object") return;
    var k;
    if (Array.isArray(t)) {
      if (Array.isArray(o)) {
        for (var i = 0; i < o.length && i < t.length; i++) applyAt(t, i, o[i]);
      } else if (o._by) {
        for (var j = 0; j < t.length; j++) {
          var it = t[j]; if (!it || typeof it !== "object") continue;
          var ov = o[String(it[o._by])];
          if (ov) applyAt(t, j, ov);
        }
      }
      return;
    }
    for (k in o) if (k.charAt(0) !== "_") applyAt(t, k, o[k]);
  }

  /* ---- Coran : la traduction du sens remplace celle de Hamidullah ----
     Toutes les lectures de quran/N.json passent par fetch : on y fusionne
     quran/<code>/N.json (texte publié TEL QUEL, appels de note [12] compris :
     la licence QuranEnc interdit toute modification ; l'onglet Coran affiche en
     plus le texte des notes : champ frx + fn). Hors ligne ou fichier absent : le français reste. */
  if (I.quranLang && window.fetch) {
    var nativeFetch = window.fetch;
    var QRE = /(?:^|\/)quran\/(\d{1,3})\.json(?:[?#].*)?$/;
    window.fetch = function (input, init) {
      var url = typeof input === "string" ? input : (input && input.url) || "";
      var m = QRE.exec(url);
      if (!m) return nativeFetch.apply(this, arguments);
      var trUrl = "quran/" + I.quranLang + "/" + m[1] + ".json";
      return Promise.all([
        nativeFetch.call(window, input, init),
        nativeFetch.call(window, trUrl).then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; })
      ]).then(function (res) {
        var base = res[0], tr = res[1];
        if (!tr || !base || !base.ok) return base;
        return base.json().then(function (verses) {
          var map = {};
          (tr.v || []).forEach(function (x) { map[x.n] = x; });
          verses.forEach(function (v) {
            var x = map[v.n]; if (!x) return;
            v.fr = x.t;   /* TEL QUEL (licence QuranEnc : aucune modification) */
            v.frx = x.t; if (x.f) v.fn = x.f; v.trl = I.quranLang;
          });
          if (verses[0]) verses[0].trsrc = tr.source;   /* crédit (un tableau JSON ne garde pas de propriété) */
          return new Response(JSON.stringify(verses), { status: 200, headers: { "Content-Type": "application/json" } });
        });
      });
    };
  }

  /* ---- Traduction du DOM ----
     Une « unité » = un élément dont tout le contenu est du texte en ligne (b, i,
     span, br, a…) : sa clé est son HTML intérieur normalisé (ou son texte s'il n'a
     pas d'enfant). Les textes isolés entre deux blocs sont traduits seuls.
     Jamais traduit : .ph (phonétique), .ar, [lang=ar], [dir=rtl], .tr-fr,
     [data-noi18n], scripts, styles, champs de saisie. */
  var SKIP = ".ph,.ar,[lang='ar'],[dir='rtl'],script,style,noscript,svg,textarea,[data-noi18n],.tr-fr,.tr-pending";
  var INLINE = { B: 1, I: 1, EM: 1, STRONG: 1, BR: 1, SPAN: 1, SUP: 1, SUB: 1, SMALL: 1, A: 1, U: 1, MARK: 1,
                 ABBR: 1, Q: 1, CITE: 1, WBR: 1, S: 1, TIME: 1, IMG: 1 };
  var ATTRS = ["placeholder", "title", "aria-label", "alt"];
  var LETTER = /[A-Za-zÀ-ÿ]/;

  function skipped(el) { return !!(el.closest && el.closest(SKIP)); }
  function isUnit(el) {
    if (!el.firstChild) return false;
    var kids = el.children;
    for (var i = 0; i < kids.length; i++) {
      if (!INLINE[kids[i].tagName]) return false;
      if (kids[i].id || kids[i].querySelector("[id]")) return false;   /* le JS garde peut-être une référence */
    }
    return LETTER.test(el.textContent);
  }
  function unitKey(el) { return el.children.length ? norm(el.innerHTML) : norm(el.textContent); }

  /* Liste les unités / textes isolés sous un nœud (sert aussi à l'outil de contrôle). */
  function units(rootEl, cb) {
    if (!rootEl) return;
    if (rootEl.nodeType === 3) {
      var pe = rootEl.parentElement;
      if (pe && !skipped(pe)) { if (isUnit(pe)) cb("unit", pe); else if (LETTER.test(rootEl.nodeValue)) cb("text", rootEl); }
      return;
    }
    if (rootEl.nodeType !== 1 || skipped(rootEl)) return;
    (function walk(el) {
      if (el.nodeType !== 1) return;
      if (el.tagName === "TEXTAREA" || el.tagName === "INPUT") {   /* contenu saisi : jamais ; attributs (placeholder…) : oui */
        for (var t = 0; t < ATTRS.length; t++) if (el.hasAttribute(ATTRS[t])) cb("attr", el, ATTRS[t]);
        return;
      }
      if (el.matches && el.matches(SKIP)) return;
      for (var a = 0; a < ATTRS.length; a++) if (el.hasAttribute(ATTRS[a])) cb("attr", el, ATTRS[a]);
      if (el.tagName === "OPTGROUP" && el.label) cb("attr", el, "label");
      if (isUnit(el)) {
        cb("unit", el);
        var inner = el.querySelectorAll("[title],[aria-label],[alt]");
        for (var j = 0; j < inner.length; j++) for (var b = 0; b < ATTRS.length; b++) if (inner[j].hasAttribute(ATTRS[b])) cb("attr", inner[j], ATTRS[b]);
        return;
      }
      for (var n = el.firstChild; n; n = n.nextSibling) {
        if (n.nodeType === 3) { if (LETTER.test(n.nodeValue)) cb("text", n); }
        else if (n.nodeType === 1) walk(n);
      }
    })(rootEl);
  }

  function translateNode(node) {
    units(node, function (kind, el, attr) {
      var v;
      if (kind === "attr") {
        v = lookup(norm(el.getAttribute(attr)));
        if (v != null && v !== "@fr") el.setAttribute(attr, v);
      } else if (kind === "text") {
        var raw = el.nodeValue, key = norm(raw);
        v = lookup(key);
        if (v != null && v !== "@fr" && v !== key) {
          var lead = /^\s*/.exec(raw)[0], trail = /\s*$/.exec(raw)[0];
          el.nodeValue = lead + v + trail;
        }
      } else {
        var k = unitKey(el);
        v = lookup(k);
        if (v == null || v === k) return;
        if (v === "@fr") { el.classList.add("tr-pending"); return; }
        if (!el.children.length && v.indexOf("<") < 0 && v.indexOf("&") < 0) el.textContent = v;
        else el.innerHTML = v;
      }
    });
  }

  /* Extraits de hadiths de HadeethEnc : « Source : HadeethEnc.com » + lien vers le texte complet sous chaque
     extrait affiché (condition écrite d'IslamHouse, 29/12/2026). Liste : lang/<code>/hadith_sources.js.
     #hadiths (42 Nawawî) a déjà son crédit et ses liens. */
  var GRAS = { B: 1, I: 1, EM: 1, STRONG: 1, U: 1, SMALL: 1 };
  function plat(el) { return el.textContent.replace(/\s+/g, " "); }
  function placer(el, texte, lien) {
    var dedans = [].filter.call(el.children, function (c) { return plat(c).indexOf(texte) >= 0; });
    if (dedans.length) { dedans.forEach(function (c) { placer(c, texte, lien); }); return; }
    if (el.closest("script,style,template,#hadiths")) return;
    while (GRAS[el.tagName]) el = el.parentElement;
    var bouton = el.closest("button,summary,label,a"), hote = bouton ? bouton.parentElement : el;
    if ([].some.call(hote.children, function (c) { return c.className === "he-src" && c.getAttribute("href") === lien; })) return;
    var a = document.createElement("a");
    a.className = "he-src"; a.href = lien; a.target = "_blank"; a.rel = "noopener"; a.textContent = "Source: HadeethEnc.com";
    hote.insertBefore(a, bouton ? bouton.nextSibling : null);
  }
  function citer(node) {
    var el = node && node.nodeType === 3 ? node.parentElement : node;
    if (!C.he_src || !el || el.nodeType !== 1 || !el.isConnected) return;
    var t = plat(el);
    C.he_src.forEach(function (s) { if (t.indexOf(s[0]) >= 0) placer(el, s[0], s[1]); });
  }

  if (lang !== DEFAULT) {
    /* 1. Fichiers de la langue, chargés ici même (bloquant, avant le corps de la page) */
    var files = LANGS[lang].files;
    for (var f = 0; f < files.length; f++) document.write('<script src="' + files[f] + '"><\/script>');

    /* 2. Observateur : traduit tout ce qui est ajouté ou modifié */
    var busy = false;
    var mo = new MutationObserver(function (recs) {
      if (busy) return;
      busy = true;
      try {
        for (var i = 0; i < recs.length; i++) {
          var r = recs[i];
          if (r.type === "childList") { for (var j = 0; j < r.addedNodes.length; j++) { translateNode(r.addedNodes[j]); citer(r.addedNodes[j]); } }
          else if (r.type === "characterData") translateNode(r.target);
          else if (r.type === "attributes") {
            var v = lookup(norm(r.target.getAttribute(r.attributeName)));
            if (v != null && v !== "@fr") r.target.setAttribute(r.attributeName, v);
          }
        }
      } finally { mo.takeRecords(); busy = false; }
    });
    mo.observe(root, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ATTRS });

    /* 3. Passage complet une fois la page construite (filet de sécurité) */
    document.addEventListener("DOMContentLoaded", function () {
      busy = true;
      try { translateNode(document.head); translateNode(document.body); citer(document.body); } finally { mo.takeRecords(); busy = false; }
    });
  }

  /* Étiquette « traduction à venir » des textes religieux laissés en français */
  document.addEventListener("DOMContentLoaded", function () {
    if (lang === DEFAULT) return;
    root.style.setProperty("--dc-soon", JSON.stringify(I.t("traduction à venir")));
  });
})();
