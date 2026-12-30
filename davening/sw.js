// Keeps the clock working without internet. The newest page is opened when it comes within two seconds, and otherwise the copy on the phone.
const NAME = 'shluchim-davening', FILES = ['./', 'manifest.json', 'icon-192.png', 'icon-512.png', '../web/lock.js'];
const OURS = FILES.map(f => new URL(f, location).href);
let update = false;
addEventListener('install', e => { update = !!registration.active; skipWaiting(); e.waitUntil(caches.open(NAME).then(c => c.addAll(FILES.map(f => new Request(f, { cache: 'reload' }))))); });
// (shluchim-chazan: the copy from its first day, when it was at chazan/)
addEventListener('activate', e => e.waitUntil(caches.delete('shluchim-chazan').then(() => clients.claim()).then(async () => { if (update) for (const c of await clients.matchAll({ type: 'window' })) c.navigate(c.url).catch(() => {}); })));
addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || !e.request.url.startsWith(registration.scope) && !OURS.includes(e.request.url)) return;
  e.respondWith(caches.open(NAME).then(async cache => {
    const page = e.request.mode === 'navigate' ? './' : e.request;
    const kept = await cache.match(page, { ignoreSearch: true });
    const newer = fetch(page, { cache: 'no-cache' }).then(r => { if (r.ok) cache.put(page, r.clone()); return r; });
    if (!kept) return newer;
    e.waitUntil(newer.catch(() => {}));
    if (page !== './') return kept;
    return Promise.race([newer.then(r => r.ok ? r : kept, () => kept), new Promise(r => setTimeout(r, 2000, kept))]);
  }));
});
