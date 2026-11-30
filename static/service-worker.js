const CACHE_NAME = 'civic-fix-shell-v2';
const SHELL_FILES = [
  '/voice',
  '/static/style.css',
  '/static/civic.css',
  '/static/platform.css',
  '/static/voice-service.js',
  '/static/voice-controls.js',
  '/static/i18n.js',
  '/static/offline.js',
  '/static/navigation.js',
  '/static/locations.js',
  '/static/complaint.js',
  '/static/voice.js',
  '/static/community.js',
  '/static/offline.html'
];

self.addEventListener('install', (event) => {
  event.waitUntil(caches.open(CACHE_NAME).then((cache) => cache.addAll(SHELL_FILES)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((names) => Promise.all(names.filter((name) => name !== CACHE_NAME).map((name) => caches.delete(name))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  const request = event.request;
  const url = new URL(request.url);
  if (request.method !== 'GET' || url.origin !== self.location.origin) return;
  if (url.pathname.startsWith('/api/')) {
    if (url.pathname === '/api/districts' || url.pathname.startsWith('/api/taluks/')) {
      event.respondWith(fetch(request).then(async (response) => {
        if (response.ok) {
          try {
            const cache = await caches.open(CACHE_NAME);
            await cache.put(request, response.clone());
          } catch (error) {
            console.warn('Location list could not be cached:', error.message);
          }
        }
        return response;
      }).catch(async () => (await caches.match(request)) || Response.error()));
    }
    return;
  }
  if (request.mode === 'navigate') {
    event.respondWith(fetch(request).then(async (response) => {
      if (['/voice', '/complaint'].includes(url.pathname) && response.ok && !response.redirected) {
        try {
          const cache = await caches.open(CACHE_NAME);
          await cache.put(url.pathname, response.clone());
        } catch (error) {
          console.warn('Offline page could not be cached:', error.message);
        }
      }
      return response;
    }).catch(async () => {
      const cache = await caches.open(CACHE_NAME);
      const cachedPage = ['/voice', '/complaint'].includes(url.pathname)
        ? await cache.match(url.pathname)
        : null;
      return cachedPage || await cache.match('/static/offline.html')
        || Response.error();
    }));
    return;
  }
  if (url.pathname.startsWith('/static/')) {
    event.respondWith(caches.match(request).then((cached) => {
      const network = fetch(request).then((response) => {
        if (response.ok) caches.open(CACHE_NAME).then((cache) => cache.put(request, response.clone()));
        return response;
      });
      return cached || network;
    }));
  }
});
