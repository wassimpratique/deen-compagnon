# -*- coding: utf-8 -*-
"""Client minimal de l'API sunnah.com (https://sunnah.api-docs.io), avec cache local.

La clé est lue dans .env (SUNNAH_API_KEY, fichier ignoré par git) ou dans l'environnement :
elle n'est jamais écrite ailleurs. Chaque réponse est gardée dans tools/sources/sunnah/cache/
(dossier ignoré par git et exclu de Vercel) : une même URL n'est jamais redemandée.
Limites de sunnah.com : 5 requêtes/seconde, 5 000/jour (on reste à ~3/s).
"""
import io, json, os, re, time, hashlib
import urllib.request, urllib.error, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "tools", "sources", "sunnah", "cache")
BASE = "https://api.sunnah.com/v1/"
_last = [0.0]


def _key():
    k = os.environ.get("SUNNAH_API_KEY")
    if k:
        return k.strip()
    p = os.path.join(ROOT, ".env")
    if os.path.exists(p):
        for line in io.open(p, encoding="utf-8"):
            m = re.match(r"\s*SUNNAH_API_KEY\s*=\s*['\"]?([^'\"\s]+)", line)
            if m:
                return m.group(1)
    raise SystemExit("SUNNAH_API_KEY introuvable (.env)")


def _cache_path(path):
    safe = re.sub(r"[^A-Za-z0-9._-]+", "_", path.strip("/"))
    if len(safe) > 120:
        safe = safe[:80] + "_" + hashlib.sha1(path.encode()).hexdigest()[:12]
    return os.path.join(CACHE, safe + ".json")


def get(path, offline=False):
    """GET BASE+path -> JSON (dict). Lit le cache d'abord. None si 404."""
    cp = _cache_path(path)
    if os.path.exists(cp):
        d = json.load(io.open(cp, encoding="utf-8"))
        return d.get("__body")
    if offline:
        raise KeyError("pas en cache : " + path)
    wait = 0.34 - (time.time() - _last[0])
    if wait > 0:
        time.sleep(wait)
    req = urllib.request.Request(BASE + path, headers={"X-API-Key": _key(), "Accept": "application/json",
                                                       "User-Agent": "deen-compagnon-i18n/1.0"})
    body, status = None, 0
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                status = r.status
                body = json.loads(r.read().decode("utf-8"))
            break
        except urllib.error.HTTPError as e:
            status = e.code
            if e.code == 404:
                body = None
                break
            if e.code == 429:
                time.sleep(2 + attempt * 2)
                continue
            raise
        finally:
            _last[0] = time.time()
    os.makedirs(CACHE, exist_ok=True)
    json.dump({"__path": path, "__status": status, "__body": body},
              io.open(cp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return body


def hadith(collection, number, offline=False):
    """Hadith d'un recueil par son numéro (tel que sunnah.com le numérote)."""
    return get("collections/%s/hadiths/%s" % (collection, urllib.parse.quote(str(number))), offline)


def english(h):
    """(body, chapterTitle, grade) en anglais d'une réponse hadith."""
    for x in (h or {}).get("hadith", []):
        if x.get("lang") == "en":
            return x.get("body") or "", x.get("chapterTitle") or "", x.get("grades") or []
    return "", "", []


def plain(html):
    """Texte brut d'un corps sunnah.com (balises retirées, espaces normalisés)."""
    t = re.sub(r"<br\s*/?>", "\n", html or "")
    t = re.sub(r"<[^>]+>", "", t)
    t = t.replace("&quot;", '"').replace("&amp;", "&").replace("&#39;", "'").replace("&nbsp;", " ")
    return re.sub(r"[ \t]+", " ", t).strip()


def hadith_any(collection, number, offline=False):
    """Comme hadith(), mais essaie aussi les sous-numéros de sunnah.com (« 2702 a », « 2702 b »…)."""
    out = []
    h = hadith(collection, number, offline)
    if h:
        out.append((str(number), h))
    if not h or collection == "muslim":
        for suf in "abcdefgh":
            n2 = "%s %s" % (number, suf)
            try:
                h2 = hadith(collection, n2, offline)
            except KeyError:
                break
            if not h2:
                break
            out.append((n2, h2))
    return out


def norm_src(html):
    """Texte de référence d'un hadith pour la vérification des citations : balises retirées
    (appels de note <sup> compris), entités décodées, espaces regroupés. Aucun mot n'est changé."""
    t = re.sub(r"<sup>.*?</sup>", "", html or "", flags=re.S)
    t = re.sub(r"<br\s*/?>", " ", t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = t.replace("&quot;", '"').replace("&amp;", "&").replace("&#39;", "'").replace("&nbsp;", " ")
    return re.sub(r"\s+", " ", t).strip()
