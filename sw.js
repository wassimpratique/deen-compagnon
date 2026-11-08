/* Deen Compagnon — service worker (offline)
   © 2026 Wassim Seddiki.
   Bump CACHE à chaque déploiement de contenu pour invalider l'ancien cache. */
const CACHE = "deen-v31";

/* Le strict minimum pour que l'app s'ouvre hors ligne. Le reste (sourates,
   audio, poses…) se met en cache tout seul au fur et à mesure de la navigation. */
const PRECACHE = [
  "/index.html",
  "/app-quiz.js",
  "/app-shell.js",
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
