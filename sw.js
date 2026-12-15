/* Cache-first service worker so the app opens offline. Bump VERSION on every release. */
const VERSION = 'sz-v6';
const FILES = ['./', 'index.html', 'style.css', 'app.js', 'engine.js', 'sync.js', 'tutor.js', 'vendor/firebase-app-compat.js', 'vendor/firebase-auth-compat.js', 'content/c01-03.js', 'content/c04-08.js', 'content/c09-14.js', 'content/reviews.js', 'manifest.json', 'icons/icon-192.png', 'icons/icon-512.png', 'icons/apple-touch-icon.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(VERSION).then(c => c.addAll(FILES)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  /* Only this site's own files are cached. Sign-in and sync requests go straight to the network. */
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(caches.match(e.request, { ignoreSearch: true }).then(hit => {
    const net = fetch(e.request).then(res => { if (res.ok && new URL(e.request.url).origin === location.origin) { const copy = res.clone(); caches.open(VERSION).then(c => c.put(e.request, copy)); } return res; }).catch(() => hit);
    return hit || net;
  }));
});
