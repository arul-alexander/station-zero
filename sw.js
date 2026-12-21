/* Service worker so the app opens offline. App code is fetched fresh when online (saved copy after 3 s or offline); pictures are served from the saved copy first. Bump VERSION on every release. */
const VERSION = 'sz-v79';
/* Reference sheets keep their own store, so a new release does not throw away pages saved for offline use */
const SHEETS = 'sz-sheets-1';
const FILES = ['./', 'index.html', 'style.css', 'app.js', 'engine.js', 'sync.js', 'tutor.js', 'vendor/firebase-app-compat.js', 'vendor/firebase-auth-compat.js', 'content/c01-03.js', 'content/c04-08.js', 'content/c09-14.js', 'content/reviews.js', 'content/fig-phy.js', 'content/fig-chem.js', 'content/fig-cs.js', 'content/fig-math.js', 'content/fig-q-phy.js', 'content/explore-phy.js', 'content/explore-chem.js', 'content/explore-cs.js', 'content/explore-math.js', 'content/chem-1.js', 'content/chem-2.js', 'content/chem-3.js', 'content/fig-q-chem.js', 'content/react-chem.js', 'content/cs-u1.js', 'content/cs-u23.js', 'content/cs-reviews.js', 'content/case.js', 'content/pyq.js', 'content/ncert.js', 'content/math-core.js', 'content/math-1.js', 'content/math-2.js', 'content/math-3.js', 'content/case-math.js', 'content/board.js', 'vendor/fonts/board-sans.woff2', 'vendor/fonts/board-mono.woff2', 'mathtex.js', 'vendor/katex/katex.min.js', 'vendor/katex/auto-render.min.js', 'vendor/katex/katex.min.css', 'vendor/katex/fonts/KaTeX_AMS-Regular.woff2', 'vendor/katex/fonts/KaTeX_Caligraphic-Bold.woff2', 'vendor/katex/fonts/KaTeX_Caligraphic-Regular.woff2', 'vendor/katex/fonts/KaTeX_Fraktur-Bold.woff2', 'vendor/katex/fonts/KaTeX_Fraktur-Regular.woff2', 'vendor/katex/fonts/KaTeX_Main-Bold.woff2', 'vendor/katex/fonts/KaTeX_Main-BoldItalic.woff2', 'vendor/katex/fonts/KaTeX_Main-Italic.woff2', 'vendor/katex/fonts/KaTeX_Main-Regular.woff2', 'vendor/katex/fonts/KaTeX_Math-BoldItalic.woff2', 'vendor/katex/fonts/KaTeX_Math-Italic.woff2', 'vendor/katex/fonts/KaTeX_SansSerif-Bold.woff2', 'vendor/katex/fonts/KaTeX_SansSerif-Italic.woff2', 'vendor/katex/fonts/KaTeX_SansSerif-Regular.woff2', 'vendor/katex/fonts/KaTeX_Script-Regular.woff2', 'vendor/katex/fonts/KaTeX_Size1-Regular.woff2', 'vendor/katex/fonts/KaTeX_Size2-Regular.woff2', 'vendor/katex/fonts/KaTeX_Size3-Regular.woff2', 'vendor/katex/fonts/KaTeX_Size4-Regular.woff2', 'vendor/katex/fonts/KaTeX_Typewriter-Regular.woff2', 'content/ar.js', 'manifest.json', 'icons/icon-192.png', 'icons/icon-512.png', 'icons/apple-touch-icon.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(VERSION).then(c => c.addAll(FILES)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil((async () => {
  const keep = await caches.open(SHEETS);
  for (const k of await caches.keys()) {
    if (k === VERSION || k === SHEETS) continue;
    const old = await caches.open(k);
    for (const r of await old.keys()) if (/\/ref\//.test(new URL(r.url).pathname) && !(await keep.match(r))) { const hit = await old.match(r); if (hit) await keep.put(r, hit); }
    await caches.delete(k);
  }
  await self.clients.claim();
})()); });
self.addEventListener('fetch', e => {
  /* Only this site's own files are cached. Sign-in and sync requests go straight to the network. */
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  const at = new URL(e.request.url).pathname, heavy = /\/(ref|icons)\//.test(at), store = /\/ref\//.test(at) ? SHEETS : VERSION;
  e.respondWith(caches.match(e.request, { ignoreSearch: true }).then(hit => {
    const net = fetch(e.request, heavy ? undefined : { cache: 'no-cache' }).then(res => { if (res.ok) { const copy = res.clone(); caches.open(store).then(c => c.put(e.request, copy)); } return res; });
    if (heavy) { if (hit) net.catch(() => {}); return hit || net; }
    if (!hit) return net;
    /* Fresh code when the network answers within 3 seconds, otherwise the saved copy */
    return Promise.race([net.catch(() => hit), new Promise(r => setTimeout(() => r(hit), 3000))]);
  }));
});
