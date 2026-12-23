/* Kurşun Kalem Dijital Okul · service worker
   Sayfalar ağdan gelir (her zaman güncel); bağlantı yoksa çevrimdışı sayfası gösterilir.
   Video, ses ve PDF gibi büyük dosyalara ve parçalı (Range) isteklere hiç dokunulmaz:
   tarayıcı onları doğrudan sunucudan akıtır. */
const CACHE = "kk-v3";
const SHELL = ["/cevrimdisi.html", "/style.css", "/maskot.svg", "/logo.svg", "/icon-192.png"];
self.addEventListener("install", e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting())); });
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  const r = e.request;
  if (r.method !== "GET") return;
  const url = new URL(r.url);
  if (url.origin !== location.origin) return;
  // Büyük medya ve parçalı istekler: service worker devre dışı
  if (r.headers.has("range") || r.destination === "video" || r.destination === "audio" ||
      /\.(mp4|webm|m4a|mp3|pdf|zip)$/i.test(url.pathname)) return;
  if (r.mode === "navigate") {
    e.respondWith(fetch(r).catch(() => caches.match("/cevrimdisi.html")));
    return;
  }
  e.respondWith(fetch(r).then(res => {
    if (res.ok && res.status === 200 && res.type === "basic") { const cp = res.clone(); caches.open(CACHE).then(c => c.put(r, cp)).catch(() => {}); }
    return res;
  }).catch(() => caches.match(r, { ignoreSearch: true })));
});
