/* 随机抽取 · 离线缓存（应用外壳） */
const VER = 'rp-v2.4.0';
const SHELL = [
  './',
  './random-picker.html',
  './manifest.webmanifest',
  './icons/app-icon.svg',
  './icons/app-icon-maskable.svg'
];

self.addEventListener('install', e => {
  e.waitUntil(
    caches.open(VER)
      .then(c => c.addAll(SHELL))
      .catch(() => {})
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k !== VER).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return;

  // 页面导航：网络优先，断网回落到缓存
  if (req.mode === 'navigate') {
    e.respondWith(
      fetch(req)
        .then(res => {
          const copy = res.clone();
          caches.open(VER).then(c => c.put('./random-picker.html', copy)).catch(() => {});
          return res;
        })
        .catch(() => caches.match('./random-picker.html').then(hit => hit || caches.match('./')))
    );
    return;
  }

  // 静态资源：缓存优先
  e.respondWith(
    caches.match(req).then(hit => hit || fetch(req).then(res => {
      if (res && res.ok) {
        const copy = res.clone();
        caches.open(VER).then(c => c.put(req, copy)).catch(() => {});
      }
      return res;
    }))
  );
});
