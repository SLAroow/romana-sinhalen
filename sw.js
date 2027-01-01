const CACHE='romana-sinhalen-v50';
const ASSETS=['./','index.html','img-data.js','img-data2.js','audio-data.js','audio-data2.js','audio-data3.js','audio-data4.js','audio-data5.js','audio-data6.js','audio-data7.js','audio-data8.js','audio-data9.js','audio-data10.js','audio-data11.js','audio-data12.js','audio-data13.js','audio-data14.js'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(ASSETS)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  if(e.request.method!=='GET')return;
  e.respondWith(caches.match(e.request,{ignoreSearch:true}).then(hit=>{
    const net=fetch(e.request).then(r=>{if(r.ok){const cp=r.clone();caches.open(CACHE).then(c=>c.put(e.request,cp))}return r}).catch(()=>hit);
    return hit||net;
  }));
});
