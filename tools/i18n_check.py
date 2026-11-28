# -*- coding: utf-8 -*-
"""Contrôle des traductions de Deen Compagnon.

  python tools/i18n_check.py [en]        (défaut : toutes les langues de lang/)

Ce que le script vérifie, par langue :
 1. FICHIERS   : chaque lang/<code>.js et lang/<code>/*.js se lit (JSON valide entre
                 DC_I18N.add(...) / DC_I18N.content(...)) ; aucune clé interdite
                 (ar, ph : l'arabe et la phonétique ne se traduisent jamais).
 2. CONTENUS   : chaque overlay est confronté aux données françaises actuelles de
                 l'app (lues dans la page) : éléments manquants, éléments PÉRIMÉS
                 (garde "_chk" qui ne correspond plus au français), champs "@fr".
 3. INTERFACE  : à partir de tools/i18n_seen_<code>.json (python tools/i18n_harvest.py
                 --lang <code>), liste les textes affichés qui sont ENCORE en français
                 et calcule le pourcentage de couverture.
 4. CODE       : repère les textes français codés en dur dans index.html / app-*.js
                 (littéraux JS et HTML statique) qui n'ont aucune traduction.
Sortie : un résumé à l'écran + tools/i18n_report_<code>.json (détail complet).
"""
import io, json, os, re, subprocess, sys, time, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")

# ---------- détection « ce texte est en français » ----------
FR_WORDS = set("""le la les des du de un une et est sont pour avec dans sur pas ton ta tes ce cette ces qui que
qu au aux il elle nous vous tu ne se son sa ses mon ma mes plus chaque toute tout tous toutes sans après avant
comme quand où mais donc leur leurs été être fait faire prière prières sourate sourates verset versets réciter
invocation invocations aujourd hui jours jour fois toi moi lui très aussi encore déjà ici voir écouter suivant
retour chargement erreur impossible connexion vérifie choisis ouvrir fermer masquer afficher étape étapes
leçon leçons tes vos notre votre lorsque lors puis ensuite selon depuis entre vers chez sinon oui non rien
peut doit faut sera était avoir dire dis dit""".split())
FR_ACCENT = re.compile(r"[éèêëçœàùÉÈÊÀÇ]")
WORD = re.compile(r"[A-Za-zÀ-ÿœ']+")


def looks_french(txt):
    # les textes religieux volontairement laissés en français (balisés) ne comptent pas
    t = re.sub(r'<span class="tr-fr"[^>]*>.*?</span>', " ", txt or "", flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"&[a-z]+;", " ", t)
    words = [w.lower().strip("'") for w in WORD.findall(t)]
    if not words:
        return False
    hits = sum(1 for w in words if w in FR_WORDS or w.split("'")[-1] in FR_WORDS)
    acc = len(FR_ACCENT.findall(t))
    if len(words) <= 3:
        return hits >= 1 or acc >= 1
    return (hits + acc) / len(words) >= 0.12


# ---------- lecture des fichiers de langue ----------
RX_ADD = re.compile(r'DC_I18N\.add\(\s*"(\w+)"\s*,\s*(.*)\);\s*$', re.S)
RX_CONTENT = re.compile(r'DC_I18N\.content\(\s*"(\w+)"\s*,\s*"(\w+)"\s*,\s*')


def strip_comments(s):
    return re.sub(r"^\s*/\*.*?\*/", "", s, flags=re.S).strip()


def read_pack(code):
    """-> (strings, patterns, contents{name: data}, erreurs[])"""
    errs, strings, patterns, contents = [], {}, [], {}
    main = os.path.join(ROOT, "lang", code + ".js")
    files = ([main] if os.path.exists(main) else []) + sorted(glob.glob(os.path.join(ROOT, "lang", code, "*.js")))
    for f in files:
        rel = os.path.relpath(f, ROOT)
        s = strip_comments(io.open(f, encoding="utf-8").read())
        m = RX_ADD.match(s)
        if m:
            try:
                d = json.loads(m.group(2))
                strings.update(d.get("strings", {}))
                patterns += d.get("patterns", [])
            except Exception as e:
                errs.append("%s : JSON invalide (%s)" % (rel, e))
            continue
        # un ou plusieurs DC_I18N.content("xx","nom", {...});
        pos, n = 0, 0
        for m in RX_CONTENT.finditer(s):
            pass
        starts = [(m.start(), m.end(), m.group(2)) for m in RX_CONTENT.finditer(s)]
        if not starts:
            errs.append("%s : ni DC_I18N.add ni DC_I18N.content" % rel)
            continue
        for i, (a, b, name) in enumerate(starts):
            end = starts[i + 1][0] if i + 1 < len(starts) else len(s)
            chunk = s[b:end].rstrip()
            chunk = re.sub(r"\)\s*;\s*$", "", chunk)
            try:
                contents[name] = json.loads(chunk)
            except Exception as e:
                errs.append("%s [%s] : JSON invalide (%s)" % (rel, name, e))
    return strings, patterns, contents, errs


def forbidden_keys(obj, path=""):
    bad = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in ("ar", "ph"):
                bad.append(path + "." + k)
            bad += forbidden_keys(v, path + "." + k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            bad += forbidden_keys(v, "%s[%d]" % (path, i))
    return bad


# ---------- données françaises actuelles (lues dans la page) ----------
TARGETS = {  # overlay -> expression JS des données françaises
    "lessons_a": "LESSONS", "lessons_b": "LESSONS", "sens": "SENS_SOURATES", "rappels": "RAPPELS",
    "rappels_jour": "RAPPELS_JOUR", "duas": "DUAS", "tibb": "TIBB", "repetitions": "REPETITIONS",
    "tasbih": "TASBIH_MODES", "adhkar": "ADHKAR", "qsurahs": "QSURAHS", "wudu": "WUDU", "salat": "SALAT",
    "pose_label": "POSE_LABEL", "prayers": "PRAYERS_FULL", "sunna_priere": "SUNNA_PRIERE",
    "witr_meta": "WITR_META", "pg_isti": "PG_ISTI", "pg_takbir": "PG_TAKBIR", "pg_basmala": "PG_BASMALA",
    "fatiha": "FATIHA", "surahs": "SURAHS", "adhkar_shortcuts": "ADHKAR_SHORTCUTS", "parcours": "PARCOURS",
    "cit_qv": "CIT_QV", "cit_titles": "CHAP_TITLES", "quiz": "__QUIZ__"}


def french_data():
    from playwright.sync_api import sync_playwright
    port = 8768
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(port)], cwd=ROOT,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.2)
    try:
        with sync_playwright() as p:
            b = p.chromium.launch()
            ctx = b.new_context(locale="fr-FR", service_workers="block")
            ctx.add_init_script("try{localStorage.setItem('dc_lang','fr')}catch(e){}")
            pg = ctx.new_page()
            pg.route("**/sw.js", lambda r: r.abort()); pg.route("**/_vercel/**", lambda r: r.abort())
            pg.goto("http://localhost:%d/index.html" % port, wait_until="load")
            pg.wait_for_timeout(1500)
            out = {}
            for name, expr in TARGETS.items():
                if expr == "__QUIZ__":
                    continue
                out[name] = pg.evaluate("typeof %s!=='undefined' ? %s : null" % (expr, expr))
            b.close()
    finally:
        srv.terminate()
    q = io.open(os.path.join(ROOT, "app-quiz.js"), encoding="utf-8").read()
    m = re.search(r"var LEVELS = (\[.*?\]);\r?\n", q, re.S)
    out["quiz"] = json.loads(m.group(1)) if m else None
    return out


def count_fr_markers(o):
    s = json.dumps(o, ensure_ascii=False)
    return s.count('"@fr"'), s.count('tr-fr')


def check_overlay(name, fr, ov, rep):
    """Compare un overlay aux données FR. Remplit rep (manquants / périmés)."""
    def walk(f, o, path):
        if isinstance(f, list):
            if isinstance(o, dict) and "_by" in o:
                by = o["_by"]
                ids = {str(x.get(by)) for x in f if isinstance(x, dict)}
                for x in f:
                    if isinstance(x, dict) and str(x.get(by)) not in o and name not in ("lessons_a", "lessons_b"):
                        rep["missing"].append("%s%s[%s=%s]" % (name, path, by, x.get(by)))
                for k in o:
                    if k != "_by" and k not in ids:
                        rep["stale"].append("%s%s : id « %s » n'existe plus" % (name, path, k))
                for x in f:
                    if isinstance(x, dict) and str(x.get(by)) in o:
                        walk(x, o[str(x.get(by))], "%s[%s]" % (path, x.get(by)))
            elif isinstance(o, list):
                if len(o) != len(f):
                    rep["stale"].append("%s%s : %d éléments traduits pour %d en français" % (name, path, len(o), len(f)))
                for i, (fx, ox) in enumerate(zip(f, o)):
                    if isinstance(ox, dict) and "_chk" in ox and isinstance(fx, dict):
                        for k, v in ox["_chk"].items():
                            if fx.get(k) != v:
                                rep["stale"].append("%s%s[%d] : le français de « %s » a changé" % (name, path, i, k))
                    walk(fx, ox, "%s[%d]" % (path, i))
        elif isinstance(f, dict) and isinstance(o, dict):
            for k, v in f.items():
                if k in ("ar", "ph", "audio", "aud", "url", "id", "ic", "s", "a", "n", "c", "key", "rak", "aloud",
                         "m", "fin", "weak", "tr"):
                    continue
                if isinstance(v, str) and looks_french(v) and k not in o:
                    rep["missing"].append("%s%s.%s" % (name, path, k))
                elif k in o:
                    walk(v, o[k], path + "." + k)
    walk(fr, ov, "")


# ---------- textes français codés en dur ----------
def hardcoded_french(strings, patterns, contents, fr_data=None):
    src = io.open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    src += "\n" + io.open(os.path.join(ROOT, "app-quiz.js"), encoding="utf-8").read()
    if os.path.exists(os.path.join(ROOT, "app-shell.js")):
        src += "\n" + io.open(os.path.join(ROOT, "app-shell.js"), encoding="utf-8").read()
    # retirer les gros blocs de données déjà couverts par les overlays
    src = re.sub(r"^\s*(LESSONS|DUAS|RAPPELS|TIBB)\.push\(.*$", "", src, flags=re.M)
    src = re.sub(r"^\s*(const|var) (LESSONS|SENS_SOURATES|QSURAHS|MULK|KAHF|LEVELS)\s*=.*$", "", src, flags=re.M)
    src = re.sub(r"var LEVELS = \[.*?\];", "", src, flags=re.S)
    # blocs de données couverts par un overlay, ou volontairement laissés en français
    # (sens des invocations : pas de traduction sous licence) -> pas « codés en dur »
    DATA = ("WUDU|SALAT|POSE_LABEL|PRAYERS_FULL|SUNNA_PRIERE|WITR_META|PG_ISTI|PG_TAKBIR|PG_BASMALA|FATIHA|SURAHS|"
            "ADHKAR|ADHKAR_SHORTCUTS|PARCOURS|CIT_QV|CHAP_TITLES|RAPPELS_JOUR|REPETITIONS|TASBIH_MODES|DUAS|RAPPELS|TIBB|"
            "CIT_FR_OVERRIDE|CIT27_FR|CIT27_VAR|CIT_FEM|CIT_MANUAL|CIT_PH|CIT_AR|WITR_PH|KURSI_AR|KURSI_PH|KURSI_FR")
    src = re.sub(r"^\s*(?:const|var|let) (?:%s)\s*=.*?^\s*[\]\}];?.*?$" % DATA, "", src, flags=re.S | re.M)
    src = re.sub(r"^\s*(?:const|var|let) (?:%s)\s*=.*$" % DATA, "", src, flags=re.M)
    src = re.sub(r"<script type=\"application/ld\+json\">.*?</script>", "", src, flags=re.S)
    src = re.sub(r"/\*.*?\*/", "", src, flags=re.S)
    src = re.sub(r"<!--.*?-->", "", src, flags=re.S)
    src = re.sub(r"^\s*//.*$", "", src, flags=re.M)
    # textes des blocs de données français couverts par un overlay : pas « codés en dur »
    data_txt = []
    def flat(o):
        if isinstance(o, str): data_txt.append(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", o)))
        elif isinstance(o, dict): [flat(v) for v in o.values()]
        elif isinstance(o, list): [flat(v) for v in o]
    flat(fr_data or {})
    data_blob = "\n".join(data_txt)
    known = " ".join(list(strings.keys()) + list(strings.values()) + [json.dumps(c, ensure_ascii=False) for c in contents.values()])
    known_n = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", known))
    pats = []
    for p in patterns:
        try: pats.append(re.compile(p[0]))
        except re.error: pass
    cands = set()
    # fragments de texte entre balises (HTML statique + gabarits JS)
    for m in re.finditer(r">([^<>]{3,})<", src):
        cands.add(m.group(1))
    # littéraux JS
    for m in re.finditer(r'"((?:[^"\\\n]|\\.){4,})"|\'((?:[^\'\\\n]|\\.){4,})\'', src):
        cands.add(m.group(1) or m.group(2))
    out = []
    for c in cands:
        t = re.sub(r"\$\{[^}]*\}", " ", c)
        # séquences d'échappement JS : \' \" â -> caractère réel (sinon faux positifs)
        t = re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m.group(1), 16)), t)
        t = t.replace("\\'", "'").replace('\\"', '"')
        if "tt(" in t or re.search(r"'\s*\+|\+\s*'", t):   # code JS (concaténation, appel tt) et non texte
            continue
        t = re.sub(r"<[^>]+>|&[a-z#0-9]+;", " ", t)
        t = re.sub(r"\s+", " ", t).strip(" '\"+:·—-")
        if len(t) < 4 or not looks_french(t) or re.search(r"[{};=]|\bfunction\b|\breturn\b|\.(js|json|mp3|png)\b", t):
            continue
        if re.search(r"[؀-ۿ]", t):
            continue
        # couvert si le fragment apparaît dans une clé / valeur / un contenu traduit
        frag = t[:60]
        if frag in known_n or frag in data_blob or any(p.search(t) for p in pats):
            continue
        out.append(t)
    return sorted(set(out), key=lambda x: (-len(x), x))


def main():
    codes = sys.argv[1:] or sorted({os.path.splitext(os.path.basename(f))[0] for f in glob.glob(os.path.join(ROOT, "lang", "*.js"))})
    fr_data = None
    for code in codes:
        print("=" * 70)
        print("Langue :", code)
        strings, patterns, contents, errs = read_pack(code)
        rep = {"lang": code, "files_errors": errs, "forbidden": [], "missing": [], "stale": [],
               "fr_kept": {}, "ui": {}, "hardcoded": []}
        for name, c in contents.items():
            rep["forbidden"] += [name + b for b in forbidden_keys(c)]
        print("1. Fichiers : %d textes d'interface, %d motifs, %d contenus%s" % (
            len(strings), len(patterns), len(contents), (" — ERREURS : " + "; ".join(errs)) if errs else " — OK"))
        if rep["forbidden"]:
            print("   ⚠ clés interdites (arabe/phonétique) :", rep["forbidden"][:10])
        # 2. contenus
        if fr_data is None:
            fr_data = french_data()
        for name, ov in contents.items():
            if name in TARGETS and fr_data.get(name) is not None:
                check_overlay(name, fr_data[name], ov, rep)
            rep["fr_kept"][name] = count_fr_markers(ov)
        no_overlay = [n for n in TARGETS if n not in contents]
        print("2. Contenus : %d manquants, %d périmés%s" % (len(rep["missing"]), len(rep["stale"]),
              (" ; sans traduction : " + ", ".join(no_overlay)) if no_overlay else ""))
        for x in (rep["stale"] + rep["missing"])[:15]:
            print("   -", x)
        kept = sum(a + b for a, b in rep["fr_kept"].values())
        print("   textes religieux laissés en français (@fr + tr-fr, faute de traduction sous licence) :", kept)
        # 3. interface
        seen_f = os.path.join(ROOT, "tools", "i18n_seen_%s.json" % code)
        if os.path.exists(seen_f):
            seen = json.load(io.open(seen_f, encoding="utf-8"))["items"]
            tr = miss = pend = 0; tr_c = miss_c = 0; missing = []
            for k, it in seen.items():
                if it.get("pending"):
                    pend += 1; continue
                if it.get("lang") == "fr":
                    pend += 1; continue
                if looks_french(k):
                    miss += 1; miss_c += len(k); missing.append({"k": k, "views": it["views"][:3], "tag": it["tag"], "cls": it["cls"]})
                else:
                    tr += 1; tr_c += len(re.sub(r"<[^>]+>", "", k))
            cov = 100.0 * tr / max(1, tr + miss)
            cov_c = 100.0 * tr_c / max(1, tr_c + miss_c)
            rep["ui"] = {"translated": tr, "missing": miss, "religious_pending": pend,
                         "coverage_units": round(cov, 1), "coverage_chars": round(cov_c, 1), "missing_list": missing}
            print("3. Interface affichée : %d unités traduites, %d encore en français, %d textes religieux en attente"
                  % (tr, miss, pend))
            print("   COUVERTURE : %.1f %% des unités · %.1f %% des caractères" % (cov, cov_c))
            for x in missing[:25]:
                print("   -", x["k"][:110], "|", ",".join(x["views"][:2]))
        else:
            print("3. Interface : lancer d'abord  python tools/i18n_harvest.py --lang %s" % code)
        # 4. code
        rep["hardcoded"] = hardcoded_french(strings, patterns, contents, fr_data)
        print("4. Textes français codés en dur sans traduction (index.html, app-*.js) : %d" % len(rep["hardcoded"]))
        for x in rep["hardcoded"][:15]:
            print("   -", x[:110])
        json.dump(rep, io.open(os.path.join(ROOT, "tools", "i18n_report_%s.json" % code), "w", encoding="utf-8"),
                  ensure_ascii=False, indent=1)
        print("Détail : tools/i18n_report_%s.json" % code)


if __name__ == "__main__":
    main()
