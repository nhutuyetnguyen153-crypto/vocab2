// Luôn thử mạng trước, mất mạng thì dùng bản đã lưu
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open('vgs').then(c=>c.addAll(['./','index.html'])))});
self.addEventListener('activate',e=>e.waitUntil(clients.claim()));
self.addEventListener('fetch',e=>{if(e.request.method!='GET')return;e.respondWith(fetch(e.request).then(r=>{if(r.status==200){const c=r.clone();caches.open('vgs').then(x=>x.put(e.request,c))}return r}).catch(()=>caches.match(e.request,{ignoreSearch:true})))});
