self.addEventListener('install',event=>event.waitUntil(self.skipWaiting()))
self.addEventListener('activate',event=>event.waitUntil((async()=>{
for(const k of await caches.keys())if(/^klang-nang-v[1-4]$/.test(k))await caches.delete(k)
await self.clients.claim()
})()))
self.addEventListener('fetch',e=>{if(e.request.mode==='navigate'&&e.request.method==='GET')e.respondWith(fetch(e.request,{cache:'no-store'}).catch(()=>new Response('กรุณาเชื่อมต่ออินเทอร์เน็ตแล้วเปิดคลังอีกครั้ง',{headers:{'Content-Type':'text/plain;charset=utf-8'}})))})