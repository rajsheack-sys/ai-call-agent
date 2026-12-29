const C='agent-v7';const A=['./','index.html','manifest.webmanifest','icon.png','icon-192.png','greeting-ta.mp3','greeting-en.mp3'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(A))));
self.addEventListener('fetch',e=>e.respondWith(caches.match(e.request).then(r=>r||fetch(e.request))));
