/* Deen Compagnon — service worker (offline)
   © 2026 Wassim Seddiki.
   Bump CACHE à chaque déploiement de contenu pour invalider l'ancien cache. */
const CACHE = "deen-v57";

/* Le strict minimum pour que l'app s'ouvre hors ligne. Le reste (sourates,
   audio, poses…) se met en cache tout seul au fur et à mesure de la navigation. */
const PRECACHE = [
  "/index.html",
  "/app-quiz.js",
  "/app-shell.js",
  /* Langues (i18n.js + lang/) : sans elles, l'app hors ligne retomberait en français.
     Ajouter ici les fichiers de toute nouvelle langue (voir lang/README.md). */
  "/i18n.js",
  "/lang/en.js",
  "/lang/en/lessons_a.js",
  "/lang/en/lessons_b.js",
  "/lang/en/sens.js",
  "/lang/en/rappels.js",
  "/lang/en/rappels_jour.js",
  "/lang/en/duas.js",
  "/lang/en/tibb.js",
  "/lang/en/repetitions.js",
  "/lang/en/tasbih.js",
  "/lang/en/adhkar.js",
  "/lang/en/quiz.js",
  "/lang/en/app.js",
  "/lang/en/tajwid.js",
  "/lang/en/citadelle.js",
  "/lang/en/hadith_sources.js",
  "/manifest.json",
  "/icons/icon-192.png",
  "/icons/icon-512.png"
];

self.addEventListener("install", (e) => {
  e.waitUntil(
    caches.open(CACHE)
      /* addAll échoue en bloc si UNE ressource manque : on tolère les absences. */
      .then((c) => Promise.allSettled(PRECACHE.map((u) => c.add(u))))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener("activate", (e) => {
  e.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (e) => {
  const req = e.request;
  if (req.method !== "GET") return;

  const url = new URL(req.url);
  /* Cross-origin (Google Fonts, everyayah, daralathar) : on laisse passer,
     les réponses opaques pollueraient le cache sans qu'on puisse les valider. */
  if (url.origin !== self.location.origin) return;

  /* L'audio est demandé en Range par <audio> : les 206 ne sont pas cachables. */
  if (req.headers.has("range")) return;

  /* Horaires de mosquée : jamais depuis le cache, ce seraient ceux d'un autre jour.
     L'app garde elle-même les horaires du jour et sait dire quand il n'y a pas de connexion. */
  if (url.pathname === "/api/times") return;

  /* Le HTML et les API doivent rester frais : réseau d'abord, cache en secours. */
  const isDoc = req.mode === "navigate" || url.pathname === "/" || url.pathname.endsWith(".html");
  if (isDoc || url.pathname.startsWith("/api/")) {
    e.respondWith(
      fetch(req)
        .then((res) => {
          if (res && res.status === 200) {
            const copy = res.clone();
            caches.open(CACHE).then((c) => c.put(req, copy));
          }
          return res;
        })
        .catch(() => caches.match(req).then((hit) => hit || caches.match("/index.html")))
    );
    return;
  }

  /* Le reste (Coran JSON, hadiths, images, audio local) ne change jamais
     sans un nouveau déploiement : cache d'abord, c'est instantané et hors ligne. */
  e.respondWith(
    caches.match(req).then((hit) => {
      if (hit) return hit;
      return fetch(req).then((res) => {
        if (res && res.status === 200 && res.type === "basic") {
          const copy = res.clone();
          caches.open(CACHE).then((c) => c.put(req, copy));
        }
        return res;
      });
    })
  );
});
