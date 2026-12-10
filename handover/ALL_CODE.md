# โค้ดทุกไฟล์ฉบับเต็ม — คลังหนังของออฟ

สร้างอัตโนมัติจากไฟล์จริง ไม่มีการย่อ ไฟล์ข้อมูล (`handover/data/*.json`, `backup/*.json`) และรูป (`covers/*.jpg`) ไม่ได้รวมไว้ที่นี่ เพราะเป็นข้อมูล ไม่ใช่โค้ด

## `handover/artifact/index.html`

~~~~~html
<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>คลังหนังของออฟ</title>
<meta name="claude:search" content="แอปบันทึกหนัง ซีรีส์ และอนิเมะที่ดูแล้วพร้อมคะแนน 1-10 สำหรับมือถือและไอแพด แยกหมวดตามปี ประเทศ และแนว มีหน้านักแสดงและผู้กำกับที่นับว่าดูผลงานไปกี่เรื่อง เพิ่มเรื่องได้ด้วยการพิมพ์หรือถ่ายรูปให้ AI กรอกข้อมูล หน้าตาคล้ายชั้นวางโปสเตอร์ในโรงหนัง แบบ Letterboxd">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Kanit:wght@500;700&family=Sarabun:wght@400;600&display=swap">
<style>
/* VOICE: เพลิน ๆ แบบคนรักหนัง แต่เป็นระเบียบ
   IDEA: ชั้นวางโปสเตอร์หน้าโรงหนัง ทุกปกมีคะแนนประทับมุม
   PICTURE: กริดปก (รูปที่ผู้ใช้เพิ่ม หรือปกสีที่สร้างจากชื่อเรื่อง)
   COLOUR/TYPE: แดงม่านโรงหนัง เป็นหลัก ขาวกระดาษ เขียวอมฟ้าเป็นสีเน้น; Kanit + Sarabun
   LAYOUT: แถบหัวแดงเต็มกว้าง แท็บล่างแบบแอป ไอแพดได้กริดกว้างขึ้น */
:root{color-scheme:light dark;
--bg:light-dark(#f7f4ef,#121014);--card:light-dark(#fff,#1d1a20);--ink:light-dark(#1b1619,#f1ecee);--mut:light-dark(#6f666b,#a69ca2);
--line:light-dark(#e6dfd8,#322c33);--red:light-dark(#b3122e,#d93a52);--acc:light-dark(#0d7377,#4fc3c7);--gold:light-dark(#d99a00,#f2b93b)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Sarabun,system-ui,sans-serif;overflow-x:clip;padding-bottom:calc(76px + env(safe-area-inset-bottom))}
h1,h2,h3{font-family:Kanit,Sarabun,sans-serif;font-weight:700;line-height:1.1;margin:0}
button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}
:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
</head>
<body>

<style>
.top{background:var(--red);color:#fff;padding:calc(18px + env(safe-area-inset-top)) max(4vw,16px) 18px}
.top h1{font-size:clamp(28px,6vw,44px)}
.top p{margin:4px 0 12px;opacity:.88;font-size:14px}
.top input{width:100%;min-height:44px;border:0;border-radius:12px;padding:0 14px;font-size:16px;background:#fff;color:#1b1619}
</style>
<header class="top">
  <h1>คลังหนังของออฟ</h1>
  <p id="sub">กำลังโหลด…</p>
  <input id="q" type="search" placeholder="ค้นชื่อเรื่อง นักแสดง ผู้กำกับ ประเทศ…" aria-label="ค้นหา">
</header>

<style>
main{max-width:1240px;margin:0 auto;padding:16px max(4vw,16px) 96px}
.row .n{padding-right:2px}
.chips{display:flex;gap:8px;overflow-x:auto;padding-bottom:4px;scrollbar-width:none}
.chips.w{flex-wrap:wrap}
.chip{flex:none;min-height:40px;padding:0 14px;border-radius:99px;border:1px solid var(--line);background:var(--card);font-size:15px}
.chip[aria-pressed=true]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.chip small{color:var(--mut)}.chip[aria-pressed=true] small{color:inherit;opacity:.7}
.bar{display:flex;justify-content:space-between;align-items:center;gap:8px;margin:12px 0}
.bar select{min-height:40px;border-radius:10px;border:1px solid var(--line);background:var(--card);padding:0 10px;font-size:15px}
.cnt{color:var(--mut);font-size:14px}
.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
@media(min-width:640px){.grid{grid-template-columns:repeat(auto-fill,minmax(160px,1fr))}}
.pc{border:0;padding:0;background:none;text-align:start;display:flex;flex-direction:column;gap:6px;width:100%;-webkit-appearance:none;appearance:none}
.cv{position:relative;width:100%;aspect-ratio:2/3;border-radius:12px;overflow:hidden;box-shadow:0 6px 16px -8px rgba(0,0,0,.45);display:flex;flex-direction:column;justify-content:flex-end;padding:10px;color:#fff}
.cv img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.cv .t{position:relative;font-family:Kanit,sans-serif;font-weight:700;font-size:clamp(13px,3.4vw,19px);line-height:1.1;text-shadow:0 2px 8px rgba(0,0,0,.4);overflow-wrap:anywhere}
.cv .y{position:relative;font-size:12px;opacity:.85}
.cv.im .t,.cv.im .y{display:none}
.sc{position:absolute;top:8px;right:8px;background:var(--gold);color:#1b1619;font:700 15px/1 Kanit,sans-serif;padding:6px 8px;border-radius:9px}
.ty{position:absolute;top:8px;left:8px;background:rgba(0,0,0,.5);font-size:11px;padding:2px 8px;border-radius:99px}
.pc .nm{font-size:14px;font-weight:600;line-height:1.25;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.pc .mt{font-size:12px;color:var(--mut);margin-top:-4px}
.empty{padding:36px 18px;text-align:center;color:var(--mut);background:var(--card);border:1px dashed var(--line);border-radius:16px}
.empty b{display:block;color:var(--ink);font:700 20px Kanit;margin-bottom:6px}
.sec{margin:22px 0 10px;font-size:22px}
.sec small{font:400 14px Sarabun;color:var(--mut);margin-left:6px}
.rows{display:flex;flex-direction:column;gap:8px}
.row{display:flex;align-items:center;gap:12px;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:10px 12px;min-height:60px;text-align:start;width:100%}
.av{flex:none;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;color:#fff;font:700 16px Kanit;overflow:hidden;position:relative}
.av img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 20%}
.av.bad img{display:none}
.cast{display:flex;gap:12px;overflow-x:auto;padding:4px 2px 8px;scrollbar-width:none;margin:0 -2px}
.cast button{flex:none;width:84px;border:0;background:none;padding:0;display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center}
.cast .av{width:68px;height:68px;font-size:22px}
.cast b{font-size:12.5px;font-weight:600;line-height:1.2;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.cast small{font-size:11px;color:var(--mut);margin-top:-4px}
.sub{font:700 16px Kanit,sans-serif;margin:16px 0 8px}
.av.fl{background:var(--card)!important;border:1px solid var(--line);font-size:28px;font-family:system-ui,'Apple Color Emoji','Segoe UI Emoji',sans-serif}
.row .g{flex:1}.row .g b{display:block;font-weight:600}.row .g span{font-size:13px;color:var(--mut);display:-webkit-box;-webkit-line-clamp:1;-webkit-box-orient:vertical;overflow:hidden}
.row .n{font:700 22px Kanit;color:var(--red);text-align:end}.row .n small{font:400 12px Sarabun;color:var(--mut);display:block;white-space:nowrap}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px}
.tile{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px}
.tile .v{font:700 28px Kanit;overflow-wrap:anywhere}.tile .l{font-size:13px;color:var(--mut)}
.hb{display:flex;align-items:center;gap:8px;font-size:14px;margin:6px 0}
.hb i{display:block;height:20px;background:var(--red);border-radius:5px;min-width:2px}
.hb span:first-child{width:3.4em;flex:none}.hb .w{flex:1}
</style>
<main id="view"></main>

<style>
nav.tabs{position:fixed;inset:auto 0 0 0;background:var(--card);border-top:1px solid var(--line);display:grid;grid-template-columns:repeat(4,1fr);padding-bottom:env(safe-area-inset-bottom);z-index:5}
nav.tabs button{border:0;background:none;min-height:62px;font-size:13px;color:var(--mut);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px}
nav.tabs svg{width:24px;height:24px;stroke:currentColor;fill:none;stroke-width:1.8}
nav.tabs button[aria-selected=true]{color:var(--red);font-weight:600}
.fab{position:fixed;right:18px;bottom:calc(80px + env(safe-area-inset-bottom));width:58px;height:58px;border-radius:50%;border:0;background:var(--acc);color:#fff;font-size:30px;box-shadow:0 8px 20px -6px rgba(0,0,0,.5);z-index:6}
</style>
<nav class="tabs" role="tablist">
  <button role="tab" data-t="lib" aria-selected="true"><svg viewBox="0 0 24 24"><rect x="3" y="4" width="7" height="10" rx="1.5"/><rect x="14" y="4" width="7" height="10" rx="1.5"/><path d="M3 19h18"/></svg>คลัง</button>
  <button role="tab" data-t="cat"><svg viewBox="0 0 24 24"><path d="M4 6h16M4 12h10M4 18h6"/></svg>หมวด</button>
  <button role="tab" data-t="ppl"><svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4-6 8-6s7 2 8 6"/></svg>คนทำหนัง</button>
  <button role="tab" data-t="st"><svg viewBox="0 0 24 24"><path d="M5 20V10M12 20V4M19 20v-7"/></svg>สถิติ</button>
</nav>
<button class="fab" id="add" aria-label="เพิ่มเรื่อง">+</button>

<style>
.sh{position:fixed;inset:0;background:rgba(0,0,0,.5);z-index:10;display:flex;align-items:flex-end;justify-content:center}
.sh[hidden]{display:none}
.pn{background:var(--bg);width:min(640px,100%);max-height:92vh;overflow:auto;border-radius:20px 20px 0 0;padding:18px 18px calc(24px + env(safe-area-inset-bottom));animation:up .22s ease-out}
@keyframes up{from{transform:translateY(40px);opacity:.4}}
@media(min-width:700px){.sh{align-items:center}.pn{border-radius:20px}}
.dh{display:flex;gap:16px}.dh .cv{width:120px;flex:none}
.cv.bad img{display:none}.cv.bad .t,.cv.bad .y{display:block}
.dh h2{font-size:24px;overflow-wrap:anywhere}
.big{font:700 44px Kanit;color:var(--red);line-height:1}.big small{font-size:16px;color:var(--mut)}
.kv{display:grid;grid-template-columns:5.5em 1fr;gap:6px 10px;font-size:15px;margin:14px 0}
.kv dt{color:var(--mut)}.kv dd{margin:0}
.lk{color:var(--acc);font-weight:600;background:none;border:0;padding:0;text-decoration:underline;text-align:start}
.btns{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.b{min-height:44px;padding:0 16px;border-radius:12px;border:1px solid var(--line);background:var(--card);font-weight:600;display:inline-flex;align-items:center;gap:6px;text-decoration:none;color:inherit;cursor:pointer}
.b.p{background:var(--red);color:#fff;border-color:var(--red)}.b.a{background:var(--acc);color:#fff;border-color:var(--acc)}
.b.d{color:var(--red);border-color:var(--red);background:transparent}
.b:disabled{opacity:.5}
.x{float:right;border:0;background:var(--card);width:40px;height:40px;border-radius:50%;font-size:20px}
.f label{display:block;font-size:14px;color:var(--mut);margin-top:10px}
.f input,.f select,.f textarea{width:100%;min-height:44px;border:1px solid var(--line);border-radius:10px;padding:8px 12px;font-size:16px;background:var(--card)}
.f .two{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.rate{display:grid;grid-template-columns:repeat(10,minmax(0,1fr));gap:4px;margin-top:6px}
.rate button{min-height:44px;border-radius:10px;border:1px solid var(--line);background:var(--card);font:700 16px Kanit;padding:0}
.rate button[aria-pressed=true]{background:var(--gold);color:#1b1619;border-color:var(--gold)}
.ai{background:var(--card);border:1px solid var(--acc);border-radius:16px;padding:14px;margin-top:12px}
.ai h3{font-size:17px;color:var(--acc)}
.ai textarea{min-height:64px}
.thumb{width:64px;height:64px;border-radius:10px;object-fit:cover;vertical-align:middle}
.note{font-size:13px;color:var(--mut);margin-top:8px}
.err{color:var(--red);font-size:14px;margin-top:8px}
.sc.w{background:var(--acc);color:#fff;font-size:12px;padding:5px 7px}
.pb{position:absolute;left:0;right:0;bottom:0;height:6px;background:rgba(0,0,0,.5)}.pb i{display:block;height:100%;background:var(--acc)}
.shelf{display:grid;grid-auto-flow:column;grid-auto-columns:clamp(110px,30vw,160px);gap:14px;overflow-x:auto;padding-bottom:6px;scrollbar-width:none}
.snl{background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden}
.snl div{display:flex;justify-content:space-between;gap:10px;padding:9px 14px;border-top:1px solid var(--line);font-size:15px}
.snl div:first-child{border-top:0}.snl b{white-space:nowrap;font-family:Kanit,sans-serif;font-weight:500}
.snl .cur{background:color-mix(in srgb,var(--acc) 14%,transparent)}.snl em{font-style:normal;color:var(--acc);font-size:13px;font-weight:600}
.snl .sum{background:var(--bg)}.snl .sum span{font-weight:600}.snl .sum b{color:var(--red);font-weight:700}
.prog{background:var(--card);border:1px solid var(--acc);border-radius:16px;padding:12px 14px;margin-top:14px}
.pbar{height:10px;border-radius:5px;background:var(--line);overflow:hidden;margin:6px 0 10px}.pbar i{display:block;height:100%;background:var(--acc)}
.stp{display:flex;align-items:center;gap:8px;flex-wrap:wrap}.stp b{font:700 18px Kanit;min-width:5.5em;text-align:center}
.stp select{min-height:44px;border-radius:10px;border:1px solid var(--line);background:var(--bg);padding:0 8px;font-size:15px;max-width:100%}
.toast{position:fixed;left:50%;bottom:calc(150px + env(safe-area-inset-bottom));transform:translateX(-50%);background:var(--ink);color:var(--bg);padding:10px 18px;border-radius:99px;z-index:20;font-size:15px}
</style>
<div class="sh" id="sheet" hidden><div class="pn" id="pn" role="dialog" aria-modal="true"></div></div>

<script>
{
const COVERS={};
let dl=null, D=[], P={}, pcol=null, col=null, assets=null, sample=null, ready=false, failed=false;
const S={tab:'lib',type:'ทั้งหมด',sort:'d',q:'',filt:null,ppl:'a'};
const $=s=>document.querySelector(s);
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const hash=s=>{let h=0;for(const ch of String(s))h=(h*31+ch.codePointAt(0))>>>0;return h};
const grad=s=>{const h=hash(s)%360;return `linear-gradient(160deg,hsl(${h} 55% 42%),hsl(${(h+40)%360} 60% 18%))`};
const FL={'อเมริกา':'US','สหรัฐอเมริกา':'US','ไทย':'TH','ญี่ปุ่น':'JP','เกาหลีใต้':'KR','เกาหลี':'KR','อังกฤษ':'GB','สหราชอาณาจักร':'GB','จีน':'CN','ฮ่องกง':'HK','ไต้หวัน':'TW','ฝรั่งเศส':'FR','เยอรมนี':'DE','อิตาลี':'IT','สเปน':'ES','แคนาดา':'CA','ออสเตรเลีย':'AU','นิวซีแลนด์':'NZ','อินเดีย':'IN','รัสเซีย':'RU','เม็กซิโก':'MX','บราซิล':'BR','อินโดนีเซีย':'ID','ฟิลิปปินส์':'PH','เวียดนาม':'VN','มาเลเซีย':'MY','สิงคโปร์':'SG','เดนมาร์ก':'DK','สวีเดน':'SE','นอร์เวย์':'NO','ไอร์แลนด์':'IE','เบลเยียม':'BE','ตุรกี':'TR','อาร์เจนตินา':'AR','โปแลนด์':'PL','เนเธอร์แลนด์':'NL','ฟินแลนด์':'FI','อิหร่าน':'IR','แอฟริกาใต้':'ZA'};
const flag=c=>{const k=FL[String(c).trim()];return k?String.fromCodePoint(...[...k].map(ch=>0x1F1E6+ch.charCodeAt(0)-65)):''};
const pid=n=>{let a=0,b=7;for(const ch of String(n)){const v=ch.codePointAt(0);a=(a*31+v)>>>0;b=(b*131+v)>>>0}return 'p'+a.toString(36)+b.toString(36)};
const okImg=u=>/^data:image\/(jpeg|png|webp);base64,/.test(u||'');
const pUrl=u=>okImg(u)?u:/^[0-9a-f]{32}$/.test(u||'')?'/_blob/'+u:'';
function avatar(n,big){const ph=P[pid(n)],u=ph?pUrl(ph.img):'',st=big?';width:64px;height:64px;font-size:22px':'';return `<span class="av" style="background:${grad(n)}${st}">${esc(ini(n))}${u?`<img src="${esc(u)}" alt="" loading="lazy">`:''}</span>`}
const ini=n=>String(n).split(/\s+/).map(w=>[...w][0]||'').slice(0,2).join('').toUpperCase();
const avg=a=>{const r=a.filter(x=>x.r);return r.length?r.reduce((s,x)=>s+x.r,0)/r.length:0};
const arr=v=>Array.isArray(v)?v.map(String).filter(Boolean):(v?String(v).split(',').map(s=>s.trim()).filter(Boolean):[]);
const today=()=>{const d=new Date();return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')};
const imgUrl=x=>!x.img?'':COVERS[x.img]?COVERS[x.img]:/^data:image\/(jpeg|png|webp);base64,/.test(x.img)?x.img:/^covers\/[a-z0-9-]+\.jpg$/.test(x.img)?x.img:/^[0-9a-f]{32}$/.test(x.img)?'/_blob/'+x.img:'';
function shrink(file,sq){return new Promise((ok,no)=>{const u=URL.createObjectURL(file),im=new Image();im.onload=()=>{const c=document.createElement('canvas'),w=im.naturalWidth,h=im.naturalHeight;if(sq){const m=Math.min(w,h),S=Math.min(200,m);c.width=c.height=S;c.getContext('2d').drawImage(im,(w-m)/2,Math.max(0,(h-m)/4),m,m,0,0,S,S)}else{const sc=Math.min(1,300/w);c.width=Math.round(w*sc);c.height=Math.round(h*sc);c.getContext('2d').drawImage(im,0,0,c.width,c.height)}URL.revokeObjectURL(u);ok(c.toDataURL('image/jpeg',0.75))};im.onerror=()=>{URL.revokeObjectURL(u);no(new Error('img'))};im.src=u})}
const TYPES=['หนัง','ซีรีส์','อนิเมะ'];
function toast(m){const t=document.createElement('div');t.className='toast';t.textContent=m;document.body.appendChild(t);setTimeout(()=>t.remove(),2600)}
const snArr=v=>Array.isArray(v)?v.map((s,i)=>({n:String(s&&s.n||('ซีซัน '+(i+1))),e:Math.max(0,Math.round(+(s&&s.e)||0))})):[];
function norm(id,d){const pg=d.pg||{};return {id,t:String(d.t||'ไม่มีชื่อ'),th:String(d.th||''),ty:TYPES.includes(d.ty)?d.ty:'หนัง',y:+d.y||0,c:String(d.c||''),g:arr(d.g),dr:arr(d.dr),a:arr(d.a),r:Math.max(0,Math.min(10,+d.r||0)),date:String(d.date||''),note:String(d.note||''),img:String(d.img||''),at:+d.at||0,st:d.st==='w'?'w':'d',sn:snArr(d.sn),pg:{s:Math.max(1,Math.round(+pg.s||1)),e:Math.max(0,Math.round(+pg.e||0))},wat:+d.wat||0}}
const tot=x=>x.sn.reduce((s,a)=>s+a.e,0);
const seen=x=>x.st!=='w'?tot(x):x.sn.slice(0,x.pg.s-1).reduce((s,a)=>s+a.e,0)+x.pg.e;
const done=()=>D.filter(x=>x.st!=='w'), watching=()=>D.filter(x=>x.st==='w');
const pgTxt=x=>(x.sn.length>1?'SS'+x.pg.s+' · ':'')+'EP '+x.pg.e;
const pct=x=>{const T=tot(x);return T?Math.min(100,Math.round(seen(x)/T*100)):0};
function parseSn(v){return String(v||'').split(/[,\n]/).map(s=>s.trim()).filter(Boolean).map((s,i)=>{const m=s.match(/^(.*)[:：]\s*(\d+)\s*(ตอน)?$/);if(m)return {n:m[1].trim()||('ซีซัน '+(i+1)),e:+m[2]};const k=s.match(/^(\d+)\s*(ตอน)?$/);return k?{n:'ซีซัน '+(i+1),e:+k[1]}:{n:s,e:0}})}

function cover(x){
  const u=imgUrl(x);
  return `<div class="cv${u?' im':''}" style="background:${grad(x.t)}">${u?`<img src="${esc(u)}" alt="">`:''}
  <span class="ty">${esc(x.ty)}</span>${x.st==='w'?`<span class="sc w">${pgTxt(x)}</span>`:x.r?`<span class="sc">${x.r}</span>`:''}<span class="t">${esc(x.th||x.t)}</span><span class="y">${x.y||''}${x.c?' · '+esc(x.c):''}</span>
  ${x.st==='w'&&tot(x)?`<span class="pb"><i style="width:${pct(x)}%"></i></span>`:''}</div>`;
}
function card(x){const T=tot(x);return `<button class="pc" data-id="${esc(x.id)}">${cover(x)}<span class="nm">${esc(x.th||x.t)}</span><span class="mt">${x.y||'–'}${x.c?' · '+(flag(x.c)||esc(x.c)):''}${T?' · '+(x.st==='w'?seen(x)+'/':'')+T+' ตอน':''}</span></button>`}

function list(){
  const q=S.q.trim().toLowerCase();
  let a=D.filter(x=>(S.type==='ทั้งหมด'||(S.type==='กำลังดู'?x.st==='w':x.ty===S.type))&&(!q||[x.t,x.th,x.c,x.y,x.note,...x.g,...x.a,...x.dr].join(' ').toLowerCase().includes(q)));
  if(S.filt)a=a.filter(S.filt.fn);
  const by={d:(p,o)=>(o.date||'').localeCompare(p.date||'')||o.at-p.at,r:(p,o)=>o.r-p.r||o.y-p.y,yn:(p,o)=>o.y-p.y,yo:(p,o)=>p.y-o.y,t:(p,o)=>(p.th||p.t).localeCompare(o.th||o.t,'th')}[S.sort];
  return a.sort(by);
}
function emptyBox(){
  if(!ready)return `<div class="empty">${failed?'<b>เชื่อมต่อที่เก็บข้อมูลไม่ได้</b>ลองปิดแล้วเปิดหน้านี้ใหม่อีกครั้ง':'กำลังโหลดคลังหนัง…'}</div>`;
  return `<div class="empty"><b>ยังไม่มีเรื่องในคลัง</b>กดปุ่ม + แล้วพิมพ์ชื่อเรื่องหรือถ่ายรูปโปสเตอร์ หรือพิมพ์บอก Claude ในแชทว่า "ดูเรื่องนี้มา ให้ 8"</div>`;
}

function vLib(){
  if(!D.length)return emptyBox();
  let a=list();
  const W=watching(), shelf=S.type==='ทั้งหมด'&&!S.q.trim()&&!S.filt&&W.length;
  if(shelf)a=a.filter(x=>x.st!=='w');
  return `<div class="chips">${['ทั้งหมด',...(W.length?['กำลังดู']:[]),...TYPES].map(t=>`<button class="chip" data-type="${t}" aria-pressed="${S.type===t}">${t==='กำลังดู'?'▶ กำลังดู <small>'+W.length+'</small>':t}</button>`).join('')}
  ${S.filt?`<button class="chip" id="clr" aria-pressed="true">${esc(S.filt.label)} ✕</button>`:''}</div>
  ${shelf?`<h2 class="sec">กำลังดู <small>${W.length} เรื่อง</small></h2><div class="shelf">${W.sort((p,o)=>(o.wat||o.at)-(p.wat||p.at)).map(card).join('')}</div><h2 class="sec">ดูจบแล้ว</h2>`:''}
  <div class="bar"><span class="cnt">${a.length} เรื่อง</span>
  <select id="sort" aria-label="เรียงลำดับ"><option value="d">ดูล่าสุด</option><option value="r">คะแนนสูงสุด</option><option value="yn">ปีฉายใหม่สุด</option><option value="yo">ปีฉายเก่าสุด</option><option value="t">ชื่อ ก-ฮ / A-Z</option></select></div>
  ${a.length?`<div class="grid">${a.map(card).join('')}</div>`:'<div class="empty">ไม่พบเรื่องที่ค้นหา</div>'}`;
}

function group(fn){const m={};D.forEach(x=>{[].concat(fn(x)).forEach(k=>{if(k||k===0)(m[k]=m[k]||[]).push(x)})});return m}
function vCat(){
  if(!D.length)return emptyBox();
  const yr=group(x=>x.y||[]),dec={};
  Object.keys(yr).forEach(y=>{const d=Math.floor(y/10)*10;(dec[d]=dec[d]||[]).push(+y)});
  const ct=Object.entries(group(x=>x.c||[])).sort((a,b)=>b[1].length-a[1].length);
  const gn=Object.entries(group(x=>x.g)).sort((a,b)=>b[1].length-a[1].length);
  return `<h2 class="sec">ตามปีที่ฉาย</h2>${Object.keys(dec).sort((a,b)=>b-a).map(d=>`<div style="margin:10px 0"><div class="cnt">ยุค ${d}s</div><div class="chips w">${dec[d].sort((a,b)=>b-a).map(y=>`<button class="chip" data-f="y" data-v="${y}">${y} <small>${yr[y].length}</small></button>`).join('')}</div></div>`).join('')}
  <h2 class="sec">ตามประเทศ</h2><div class="rows">${ct.map(([c,a])=>`<button class="row" data-f="c" data-v="${esc(c)}">${flag(c)?`<span class="av fl">${flag(c)}</span>`:`<span class="av" style="background:${grad(c)}">${esc([...c].slice(0,2).join(''))}</span>`}<span class="g"><b>${esc(c)}</b><span>คะแนนเฉลี่ย ${avg(a).toFixed(1)}</span></span><span class="n">${a.length}<small>เรื่อง</small></span></button>`).join('')}</div>
  ${gn.length?`<h2 class="sec">ตามแนว</h2><div class="chips w">${gn.map(([g,a])=>`<button class="chip" data-f="g" data-v="${esc(g)}">${esc(g)} <small>${a.length}</small></button>`).join('')}</div>`:''}`;
}

function people(k){return Object.entries(group(x=>x[k])).sort((a,b)=>b[1].length-a[1].length||avg(b[1])-avg(a[1]))}
function vPpl(){
  if(!D.length)return emptyBox();
  const q=S.q.trim().toLowerCase(), k=S.ppl==='a'?'a':'dr';
  const a=people(k).filter(([n])=>!q||n.toLowerCase().includes(q));
  return `<div class="chips"><button class="chip" data-ppl="a" aria-pressed="${S.ppl==='a'}">นักแสดง</button><button class="chip" data-ppl="dr" aria-pressed="${S.ppl==='dr'}">ผู้กำกับ</button></div>
  <h2 class="sec">${S.ppl==='a'?'นักแสดง':'ผู้กำกับ'} <small>${a.length} คน · เรียงตามจำนวนเรื่องที่ดู</small></h2>
  ${a.length?`<div class="rows">${a.map(([n,l])=>`<button class="row" data-who="${esc(n)}" data-k="${k}">${avatar(n)}<span class="g"><b>${esc(n)}</b><span>${esc(l.map(x=>x.th||x.t).join(', '))}</span></span><span class="n">${l.length}<small>เรื่อง · ${avg(l).toFixed(1)}</small></span></button>`).join('')}</div>`:'<div class="empty">ยังไม่มีข้อมูล</div>'}`;
}

function vSt(){
  if(!D.length)return emptyBox();
  const cnt=Array(11).fill(0);D.forEach(x=>{if(x.r)cnt[x.r]++});const mx=Math.max(1,...cnt);
  const top=[...D].filter(x=>x.r).sort((a,b)=>b.r-a.r||b.y-a.y).slice(0,6);
  const cs=Object.entries(group(x=>x.c||[])).filter(e=>e[1].length>=2).map(([c,a])=>[c,avg(a)]).sort((a,b)=>b[1]-a[1]);
  const ta=people('a')[0], td=people('dr')[0];
  const yr=new Date().getFullYear(), thisYr=D.filter(x=>x.date.startsWith(String(yr))).length;
  const T=(v,l)=>`<div class="tile"><div class="v">${v}</div><div class="l">${l}</div></div>`;
  const W=watching().length, eps=D.reduce((s,x)=>s+seen(x),0);
  return `<div class="tiles">${T(done().length,'เรื่องที่ดูแล้ว')}${W?T(W,'กำลังดู'):''}${T(avg(done()).toFixed(1),'คะแนนเฉลี่ย')}${T(thisYr,'ดูในปี '+yr)}${eps?T(eps.toLocaleString(),'ตอนซีรีส์/อนิเมะที่ดูไป'):''}
  ${TYPES.map(t=>T(D.filter(x=>x.ty===t).length,t)).join('')}
  ${cs[0]?T(esc(cs[0][0]),'ประเทศที่ให้คะแนนเฉลี่ยสูงสุด'):''}
  ${ta?`<div class="tile"><div class="v" style="font-size:19px">${esc(ta[0])}</div><div class="l">นักแสดงที่ดูบ่อยสุด (${ta[1].length} เรื่อง)</div></div>`:''}
  ${td?`<div class="tile"><div class="v" style="font-size:19px">${esc(td[0])}</div><div class="l">ผู้กำกับที่ดูบ่อยสุด (${td[1].length} เรื่อง)</div></div>`:''}</div>
  <h2 class="sec">คะแนนที่ให้</h2>${[10,9,8,7,6,5,4,3,2,1].filter(n=>cnt[n]||n>=5).map(n=>`<div class="hb"><span>${n} คะแนน</span><span class="w"><i style="width:${cnt[n]/mx*100}%"></i></span><span>${cnt[n]}</span></div>`).join('')}
  ${top.length?`<h2 class="sec">คะแนนสูงสุด</h2><div class="grid">${top.map(card).join('')}</div>`:''}`;
}

function render(){
  const W=watching().length;
  $('#sub').textContent=!ready?(failed?'เชื่อมต่อไม่ได้':'กำลังโหลด…'):D.length?`ดูแล้ว ${done().length} เรื่อง${W?' · กำลังดู '+W:''} · คะแนนเฉลี่ย ${avg(done()).toFixed(1)}`:'บันทึกทุกเรื่องที่ดู ให้คะแนน 1–10';
  $('#view').innerHTML=({lib:vLib,cat:vCat,ppl:vPpl,st:vSt})[S.tab]();
  const so=$('#sort');if(so)so.value=S.sort;
  document.querySelectorAll('nav.tabs button').forEach(b=>b.setAttribute('aria-selected',b.dataset.t===S.tab));
  if(open&&!$('#sheet').hidden){if(open.kind==='d'&&D.find(y=>y.id===open.id))detail(open.id);else if(open.kind==='p')who(open.n,open.k)}
}
function go(tab){S.tab=tab;render();scrollTo({top:0})}

let open=null;
function openSheet(html,o){open=o||null;$('#pn').innerHTML='<button class="x" data-close aria-label="ปิด">✕</button>'+html;$('#sheet').hidden=false}
function closeSheet(){$('#sheet').hidden=true;open=null}

function detail(id){
  const x=D.find(y=>y.id===id);if(!x)return closeSheet();
  const C=(k,n,role)=>`<button data-who="${esc(n)}" data-k="${k}">${avatar(n)}<b>${esc(n)}</b><small>${role}</small></button>`;
  const crew=[...x.dr.map(n=>C('dr',n,'ผู้กำกับ')),...x.a.map(n=>C('a',n,'นักแสดง'))].join('');
  openSheet(`<div class="dh">${cover(x)}<div><h2>${esc(x.th||x.t)}</h2>${x.th?`<div class="cnt">${esc(x.t)}</div>`:''}<div class="cnt">${esc(x.ty)}${x.y?' · '+x.y:''}</div>
  ${x.st==='w'&&!x.r?`<div class="big" style="margin-top:12px;color:var(--acc);font-size:34px">${pgTxt(x)}</div><div class="cnt">กำลังดู</div>`:`<div class="big" style="margin-top:12px">${x.r||'–'}<small>/10</small></div>`}</div></div>
  ${x.st==='w'?progBox(x):''}
  <div class="rate" aria-label="ให้คะแนน">${[1,2,3,4,5,6,7,8,9,10].map(n=>`<button data-rate="${n}" aria-pressed="${x.r===n}">${n}</button>`).join('')}</div>
  <dl class="kv">
  <dt>ประเทศ</dt><dd>${x.c?`${flag(x.c)} <button class="lk" data-f="c" data-v="${esc(x.c)}">${esc(x.c)}</button>`:'–'}</dd>
  <dt>ปีที่ฉาย</dt><dd>${x.y?`<button class="lk" data-f="y" data-v="${x.y}">${x.y}</button>`:'–'}</dd>
  <dt>แนว</dt><dd>${x.g.length?x.g.map(g=>`<button class="lk" data-f="g" data-v="${esc(g)}">${esc(g)}</button>`).join(', '):'–'}</dd>
  <dt>ดูเมื่อ</dt><dd>${x.date?esc(new Date(x.date+'T00:00:00').toLocaleDateString('th-TH',{day:'numeric',month:'short',year:'numeric'})):'–'}</dd>
  ${x.note?`<dt>โน้ต</dt><dd>${esc(x.note)}</dd>`:''}</dl>
  ${x.sn.length?`<h3 class="sub">ซีซันและตอน</h3><div class="snl">${x.sn.map((s,i)=>`<div class="${x.st==='w'&&x.pg.s===i+1?'cur':''}"><span>${esc(s.n)}${x.st==='w'&&x.pg.s===i+1?' <em>← ดูถึงตอน '+x.pg.e+'</em>':''}</span><b>${s.e?s.e+' ตอน':'–'}</b></div>`).join('')}
  <div class="sum"><span>รวมทั้งหมด ${x.sn.length} ซีซัน</span><b>${tot(x)} ตอน</b></div></div>`:''}
  ${crew?`<h3 class="sub">ผู้กำกับและนักแสดง</h3><div class="cast">${crew}</div>`:''}
  <div class="btns"><button class="b a" data-card="${esc(x.id)}">📤 การ์ดแชร์</button>${x.st!=='w'&&x.ty!=='หนัง'?`<button class="b" data-rew="${esc(x.id)}">▶ ดูซ้ำ/ย้ายไปกำลังดู</button>`:''}${col?`<label class="b p">เปลี่ยนรูปปก<input type="file" accept="image/*" data-cover="${esc(x.id)}" hidden></label>`:''}
  <a class="b" href="https://www.imdb.com/find/?q=${encodeURIComponent(x.t+(x.y?' '+x.y:''))}" target="_blank" rel="noopener">IMDb ↗</a>
  <button class="b" data-edit="${esc(x.id)}">แก้ไข</button><button class="b d" data-del="${esc(x.id)}">ลบ</button></div>`,{kind:'d',id:x.id});
}
function progBox(x){
  const T=tot(x), cur=x.sn[x.pg.s-1];
  return `<div class="prog">${T?`<div class="cnt">ดูไปแล้ว ${seen(x)} / ${T} ตอน (${pct(x)}%)</div><div class="pbar"><i style="width:${pct(x)}%"></i></div>`:''}
  <div class="stp">${x.sn.length>1?`<select data-pgs aria-label="ซีซัน">${x.sn.map((s,i)=>`<option value="${i+1}"${x.pg.s===i+1?' selected':''}>${esc(s.n)}</option>`).join('')}</select>`:''}
  <button class="b" data-pe="-1" aria-label="ถอยหนึ่งตอน">−</button><b>ตอน ${x.pg.e}${cur&&cur.e?' / '+cur.e:''}</b><button class="b p" data-pe="1">+1 ตอน</button></div>
  <div class="btns" style="margin-top:8px"><button class="b a" data-fin>✓ ดูจบแล้ว</button></div></div>`;
}
function who(n,k){
  const l=D.filter(x=>x[k].includes(n));
  openSheet(`<div style="display:flex;gap:14px;align-items:center">${avatar(n,1)}
  <div><h2>${esc(n)}</h2><div class="cnt">${k==='a'?'นักแสดง':'ผู้กำกับ'} · ดูไปแล้ว ${l.length} เรื่อง · คะแนนเฉลี่ย ${avg(l).toFixed(1)}</div></div></div>
  ${pcol?`<div class="btns"><label class="b">${P[pid(n)]&&P[pid(n)].img?'เปลี่ยนรูป':'เพิ่มรูป'}<input type="file" accept="image/*" data-pimg="${esc(n)}" hidden></label></div>`:''}
  <div class="grid" style="margin-top:16px">${l.sort((a,b)=>b.r-a.r).map(card).join('')}</div>`,{kind:'p',n,k});
}

/* ---- share card ---- */
function wrapTxt(g,s,maxW,maxL){
  const seg=typeof Intl!=='undefined'&&Intl.Segmenter?[...new Intl.Segmenter('th',{granularity:'word'}).segment(s)].map(p=>p.segment):[...s];
  const L=[];let cur='';
  for(const w of seg){const t=cur+w;if(g.measureText(t).width>maxW&&cur){L.push(cur.trim());cur=w.trimStart()}else cur=t}
  if(cur.trim())L.push(cur.trim());
  if(L.length>maxL){L.length=maxL;L[maxL-1]=L[maxL-1].replace(/.{0,2}$/,'…')}
  return L;
}
function rr(g,x,y,w,h,r){g.beginPath();g.moveTo(x+r,y);g.arcTo(x+w,y,x+w,y+h,r);g.arcTo(x+w,y+h,x,y+h,r);g.arcTo(x,y+h,x,y,r);g.arcTo(x,y,x+w,y,r);g.closePath()}
function drawCoverFit(g,im,x,y,w,h){const s=Math.max(w/im.naturalWidth,h/im.naturalHeight),iw=im.naturalWidth*s,ih=im.naturalHeight*s;g.drawImage(im,x+(w-iw)/2,y+(h-ih)/2,iw,ih)}
async function shareCard(id){
  const x=D.find(y=>y.id===id);if(!x)return;
  openSheet(`<h2>การ์ดแชร์</h2><p class="cnt">กดค้างที่รูปเพื่อบันทึกลงเครื่อง แล้วเอาไปลงสตอรี่ได้เลย</p><div id="cardw" style="margin-top:12px" class="cnt">กำลังสร้างรูป…</div>`,{kind:'s',id});
  try{
    await Promise.all(['700 90px Kanit','500 40px Kanit','600 40px Sarabun','400 40px Sarabun'].map(f=>document.fonts.load(f))).catch(()=>{});
    const W=1080,H=1920,c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');
    const u=imgUrl(x);let im=null;
    if(u)im=await new Promise(ok=>{const i=new Image();i.onload=()=>ok(i);i.onerror=()=>ok(null);i.src=u});
    const h=hash(x.t)%360,bg=g.createLinearGradient(0,0,0,H);bg.addColorStop(0,`hsl(${h} 45% 28%)`);bg.addColorStop(1,'#0c0a0d');g.fillStyle=bg;g.fillRect(0,0,W,H);
    if(im){g.save();g.filter='blur(36px)';g.globalAlpha=.55;drawCoverFit(g,im,-80,-80,W+160,H+160);g.restore()}
    const sh=g.createLinearGradient(0,0,0,H);sh.addColorStop(0,'rgba(0,0,0,.25)');sh.addColorStop(.55,'rgba(0,0,0,.35)');sh.addColorStop(1,'rgba(0,0,0,.85)');g.fillStyle=sh;g.fillRect(0,0,W,H);
    // poster
    const pw=600,ph=900,px=(W-pw)/2,py=150;
    g.save();g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=60;g.shadowOffsetY=24;rr(g,px,py,pw,ph,32);g.fillStyle='#222';g.fill();g.restore();
    g.save();rr(g,px,py,pw,ph,32);g.clip();
    if(im)drawCoverFit(g,im,px,py,pw,ph);else{const pg=g.createLinearGradient(px,py,px+pw,py+ph);pg.addColorStop(0,`hsl(${h} 55% 42%)`);pg.addColorStop(1,`hsl(${(h+40)%360} 60% 18%)`);g.fillStyle=pg;g.fillRect(px,py,pw,ph);g.fillStyle='#fff';g.font='700 64px Kanit';g.textAlign='center';wrapTxt(g,x.th||x.t,pw-80,4).forEach((l,i)=>g.fillText(l,W/2,py+ph-120-(3-i)*74))}
    g.restore();
    // score / progress badge on poster corner
    const wt=x.st==='w', badge=wt?pgTxt(x):x.r?String(x.r):'';
    if(badge){g.font=wt?'700 44px Kanit':'700 72px Kanit';const bw=Math.max(120,g.measureText(badge).width+48),bh=wt?84:110;rr(g,px+pw-bw+24,py-24,bw,bh,24);g.fillStyle=wt?'#4fc3c7':'#f2b93b';g.fill();g.fillStyle=wt?'#fff':'#1b1619';g.textAlign='center';g.textBaseline='middle';g.fillText(badge,px+pw-bw/2+24,py-24+bh/2+4);g.textBaseline='alphabetic'}
    // title
    let y=py+ph+130;g.textAlign='center';g.fillStyle='#fff';g.font='700 76px Kanit';
    wrapTxt(g,x.th||x.t,W-140,2).forEach(l=>{g.fillText(l,W/2,y);y+=88});
    g.font='400 38px Sarabun';g.fillStyle='rgba(255,255,255,.75)';
    const meta=[x.th&&x.th!==x.t?x.t:'',x.ty,x.y||'',x.c].filter(Boolean).join('  ·  ');
    wrapTxt(g,meta,W-160,2).forEach(l=>{g.fillText(l,W/2,y-14);y+=50});
    y+=40;
    if(wt){
      const T=tot(x);g.font='700 64px Kanit';g.fillStyle='#4fc3c7';g.fillText('กำลังดู · '+pgTxt(x),W/2,y+30);y+=80;
      if(T){const bw=720,bx=(W-bw)/2;rr(g,bx,y,bw,22,11);g.fillStyle='rgba(255,255,255,.2)';g.fill();rr(g,bx,y,Math.max(22,bw*pct(x)/100),22,11);g.fillStyle='#4fc3c7';g.fill();g.font='400 36px Sarabun';g.fillStyle='rgba(255,255,255,.8)';g.fillText(`ดูไปแล้ว ${seen(x)} / ${T} ตอน`,W/2,y+80)}
    }else if(x.r){
      g.font='700 150px Kanit';g.fillStyle='#f2b93b';const sw=g.measureText(String(x.r)).width;g.font='500 56px Kanit';const tw=g.measureText('/10').width;
      const sx=W/2-(sw+tw)/2;g.textAlign='left';g.font='700 150px Kanit';g.fillStyle='#f2b93b';g.fillText(String(x.r),sx,y+110);g.font='500 56px Kanit';g.fillStyle='rgba(255,255,255,.7)';g.fillText('/10',sx+sw+8,y+110);g.textAlign='center';
      const d=34,gap=18,tw2=10*d+9*gap;for(let i=0;i<10;i++){g.beginPath();g.arc((W-tw2)/2+d/2+i*(d+gap),y+170,d/2,0,7);g.fillStyle=i<x.r?'#f2b93b':'rgba(255,255,255,.2)';g.fill()}
      const T=tot(x);if(T){g.font='400 36px Sarabun';g.fillStyle='rgba(255,255,255,.8)';g.fillText(`ดูครบ ${x.sn.length} ซีซัน · ${T} ตอน`,W/2,y+250)}
    }
    // footer
    g.font='700 40px Kanit';g.fillStyle='#fff';g.fillText('คลังหนังของออฟ',W/2,H-110);
    g.font='400 32px Sarabun';g.fillStyle='rgba(255,255,255,.6)';
    const dt=x.date?new Date(x.date+'T00:00:00').toLocaleDateString('th-TH',{day:'numeric',month:'long',year:'numeric'}):'';
    g.fillText(wt?'อัปเดต '+new Date().toLocaleDateString('th-TH',{day:'numeric',month:'long',year:'numeric'}):dt?'ดูเมื่อ '+dt:'',W/2,H-60);
    const url=c.toDataURL('image/jpeg',.9);
    const w=$('#cardw');if(!w)return;
    w.innerHTML=`<img src="${url}" alt="การ์ดแชร์ ${esc(x.th||x.t)}" style="width:100%;max-width:360px;display:block;margin:0 auto;border-radius:14px;box-shadow:0 10px 30px -10px rgba(0,0,0,.6)">
    ${dl?`<div class="btns" style="justify-content:center"><button class="b a" id="shr">⬇ บันทึก / แชร์รูป</button></div>`:''}`;
    const blob=await new Promise(ok=>c.toBlob(ok,'image/jpeg',.9));
    const sb=$('#shr');if(sb)sb.onclick=async()=>{try{await dl.save({filename:(x.t||'card').replace(/[^\w฀-๿-]+/g,'_')+'.jpg',data:blob});toast('บันทึกแล้ว')}catch(e){const k=e&&e.code;if(k==='declined')return;toast(k==='rate_limited'?'รอสักครู่แล้วลองใหม่ครับ':'บันทึกไม่ได้ในหน้านี้ กดค้างที่รูปเพื่อบันทึกแทนครับ')}};
  }catch(e){const w=$('#cardw');if(w)w.textContent='สร้างรูปไม่สำเร็จ ลองใหม่อีกครั้งครับ'}
}

/* ---- add / edit ---- */
let draft=null, photo=null;
function form(x){
  return `<form class="f" id="fm">
  <label>ชื่อเรื่อง (ชื่อทางการ/อังกฤษ)<input name="t" required value="${esc(x.t)}"></label>
  <label>ชื่อภาษาไทย (ถ้ามี)<input name="th" value="${esc(x.th)}"></label>
  <div class="two"><label>ประเภท<select name="ty">${TYPES.map(t=>`<option${x.ty===t?' selected':''}>${t}</option>`).join('')}</select></label>
  <label>ปีที่ฉาย<input name="y" type="number" inputmode="numeric" value="${x.y||''}"></label></div>
  <div class="two"><label>ประเทศ<input name="c" value="${esc(x.c)}"></label><label>วันที่ดู<input name="date" type="date" value="${esc(x.date||today())}"></label></div>
  <div class="two"><label>สถานะ<select name="st"><option value="d"${x.st!=='w'?' selected':''}>ดูจบแล้ว</option><option value="w"${x.st==='w'?' selected':''}>กำลังดู</option></select></label>
  <div class="two" style="gap:6px"><label>ดูถึงซีซัน<input name="ps" type="number" inputmode="numeric" min="1" value="${x.pg.s}"></label><label>ตอน<input name="pe" type="number" inputmode="numeric" min="0" value="${x.pg.e}"></label></div></div>
  <label>ซีซันและจำนวนตอน (ซีรีส์/อนิเมะ คั่นด้วย , เช่น "Season 1:24, Season 2:12" หรือ "24, 12")<input name="sn" value="${esc(x.sn.map(s=>s.n+':'+s.e).join(', '))}"></label>
  <label>แนว (คั่นด้วย ,)<input name="g" value="${esc(x.g.join(', '))}"></label>
  <label>ผู้กำกับ (คั่นด้วย ,)<input name="dr" value="${esc(x.dr.join(', '))}"></label>
  <label>นักแสดง (คั่นด้วย ,)<input name="a" value="${esc(x.a.join(', '))}"></label>
  <label>คะแนน</label><div class="rate">${[1,2,3,4,5,6,7,8,9,10].map(n=>`<button type="button" data-fr="${n}" aria-pressed="${x.r===n}">${n}</button>`).join('')}</div>
  <input type="hidden" name="r" value="${x.r||''}">
  <label>โน้ต<input name="note" value="${esc(x.note)}"></label>
  ${photo?`<p class="note"><img class="thumb" src="${esc(photo.url)}" alt=""> รูปนี้จะใช้เป็นปก</p>`:''}
  <div class="btns"><button class="b p" type="submit">บันทึก</button></div><p class="err" id="ferr"></p></form>`;
}
function addSheet(){
  draft=norm('',{});photo=null;
  openSheet(`<h2>เพิ่มเรื่องใหม่</h2>
  ${sample?`<div class="ai"><h3>ให้ AI กรอกให้</h3><p class="note" style="margin-top:2px">พิมพ์ชื่อเรื่องและคะแนน หรือถ่ายรูปโปสเตอร์/หน้าจอ แล้วกด "หาข้อมูล"</p>
  <textarea id="aiq" rows="2" placeholder="เช่น ดู Shutter มา ให้ 7" style="width:100%;margin-top:8px;border:1px solid var(--line);border-radius:10px;padding:8px 12px;font-size:16px;background:var(--bg)"></textarea>
  <div class="btns"><label class="b">📷 รูป<input type="file" accept="image/*" id="aiimg" hidden></label><span id="aiprev"></span>
  <button class="b a" id="aigo" type="button">หาข้อมูล</button></div><p class="note" id="aimsg"></p></div>`:''}
  <div id="fwrap">${form(draft)}</div>`,{kind:'a'});
}
function editSheet(id){const x=D.find(y=>y.id===id);if(!x)return;draft={...x};photo=null;openSheet(`<h2>แก้ไข</h2>${form(draft)}`,{kind:'e',id})}

async function aiFill(){
  const q=$('#aiq').value.trim(), f=$('#aiimg').files[0], msg=$('#aimsg'), btn=$('#aigo');
  if(!q&&!f){msg.textContent='พิมพ์ชื่อเรื่อง หรือเลือกรูปก่อนครับ';return}
  btn.disabled=true;msg.textContent='กำลังหาข้อมูล…';
  try{
    let images;
    if(f){const lim=await sample.limits().catch(()=>null);if(lim&&lim.images)images=[f];else if(!q){msg.textContent='ตอนนี้ส่งรูปให้ AI อ่านไม่ได้ ลองพิมพ์ชื่อเรื่องแทนครับ';btn.disabled=false;return}}
    const prompt=`You fill in a personal movie/series/anime watch log. The user wrote (Thai or English): "${q||'(no text, see the image)'}"${images?' and attached a photo of the poster or screen.':'.'}
Identify the single most likely title. Reply ONLY a JSON object:
{"t":"official English/original title","th":"Thai title if one is commonly used in Thailand, else empty","ty":"หนัง"|"ซีรีส์"|"อนิเมะ","y":release year number,"c":"country of origin in Thai, e.g. อเมริกา ญี่ปุ่น เกาหลีใต้ ไทย อังกฤษ จีน","g":["1-3 genres in Thai, e.g. แอ็กชัน ดราม่า ไซไฟ สยองขวัญ ตลก โรแมนติก ระทึกขวัญ แฟนตาซี"],"dr":["director names in English"],"a":["up to 5 main cast in English; for anime the main Japanese voice actors"],"r":rating 1-10 if the user gave one else 0,"st":"w" if the user says they are still watching / stopped partway (กำลังดู, ค้าง, ถึงตอน) else "d","pg":{"s":season number they are on,"e":last episode watched} (only when st is "w"),"sn":[{"n":"season or part name","e":number of episodes}] (for a series or anime list every TV season/part in order with its episode count; empty array for a movie),"sure":true|false}
Use the names people commonly use; for a series use the first season's year. If unsure, set "sure":false.`;
    const v=await sample.json(prompt,images?{images}:{});
    draft=norm('',{...v,date:today()});
    if(f){try{const d=await shrink(f);photo={id:d,url:d}}catch(e){photo=null}}
    $('#fwrap').innerHTML=form(draft);
    msg.textContent=v&&v.sure===false?'AI ไม่แน่ใจ ตรวจข้อมูลด้านล่างก่อนบันทึกนะครับ':'กรอกให้แล้ว ตรวจดูแล้วกดบันทึกได้เลย';
  }catch(e){msg.textContent=e&&e.code==='rate_limited'?'ใช้บ่อยเกินไป รอสักครู่แล้วลองใหม่ครับ':'หาข้อมูลไม่สำเร็จ กรอกเองด้านล่าง หรือพิมพ์บอก Claude ในแชทได้ครับ'}
  btn.disabled=false;
}
async function save(e){
  e.preventDefault();
  const fd=new FormData(e.target), o=open||{};
  const d={t:fd.get('t'),th:fd.get('th'),ty:fd.get('ty'),y:+fd.get('y')||0,c:fd.get('c'),g:arr(fd.get('g')),dr:arr(fd.get('dr')),a:arr(fd.get('a')),r:+fd.get('r')||0,date:fd.get('date')||'',note:fd.get('note'),st:fd.get('st'),sn:parseSn(fd.get('sn')),pg:{s:+fd.get('ps')||1,e:+fd.get('pe')||0},wat:Date.now()};
  const id=o.kind==='e'?o.id:'t'+Date.now().toString(36)+Math.random().toString(36).slice(2,6);
  const old=D.find(x=>x.id===id);
  const doc={...(old?{img:old.img,at:old.at}:{at:Date.now(),img:''}),...d};
  if(photo)doc.img=photo.id;
  const n=norm(id,doc);delete n.id;
  try{await col.doc(id).set(n);closeSheet();toast(old?'แก้ไขแล้ว':'เพิ่มเข้าคลังแล้ว');if(!old){S.filt=null;S.type='ทั้งหมด';S.sort='d';go('lib')}}
  catch(err){$('#ferr').textContent='บันทึกไม่สำเร็จ ลองใหม่อีกครั้งครับ'}
}
async function patch(id,f){const x=D.find(y=>y.id===id);if(!x)return;const n={...x,...f};delete n.id;try{await col.doc(id).set(n)}catch(e){toast('บันทึกไม่สำเร็จ')}}
/* Uploaded files (/_blob/) do not load in the mobile app: convert them once, where they do load, into inline JPEG data */
const HEX=/^[0-9a-f]{32}$/;let migOn=false;
function blobToData(id,max,sq){return new Promise((ok,no)=>{const im=new Image();im.onload=()=>{try{const c=document.createElement('canvas'),w=im.naturalWidth,h=im.naturalHeight;if(sq){const m=Math.min(w,h),S=Math.min(max,m);c.width=c.height=S;c.getContext('2d').drawImage(im,(w-m)/2,Math.max(0,(h-m)/4),m,m,0,0,S,S)}else{const s=Math.min(1,max/w);c.width=Math.round(w*s);c.height=Math.round(h*s);c.getContext('2d').drawImage(im,0,0,c.width,c.height)}ok(c.toDataURL('image/jpeg',0.7))}catch(e){no(e)}};im.onerror=()=>no(new Error('load'));im.src='/_blob/'+id})}
async function migrate(){
  if(migOn||!col||!pcol)return;migOn=true;
  const jobs=[...D.filter(x=>HEX.test(x.img)).map(x=>({t:1,id:x.id,img:x.img})),...Object.entries(P).filter(([,p])=>p&&HEX.test(p.img||'')).map(([id,p])=>({t:0,id,img:p.img,n:p.n}))];
  if(!jobs.length){migOn=false;return}
  let n=0;
  for(const j of jobs){
    try{const d=await blobToData(j.img,j.t?200:120,!j.t);
      if(j.t){const x=D.find(y=>y.id===j.id);if(x&&HEX.test(x.img)){const o={...x,img:d};delete o.id;await col.doc(j.id).set(o);n++}}
      else{const p=P[j.id];if(p&&HEX.test(p.img||'')){await pcol.doc(j.id).set({...p,img:d});n++}}
    }catch(e){}
    await new Promise(r=>setTimeout(r,350));
  }
  migOn=false;
  if(n)toast('ปรับรูป '+n+' รูปให้ขึ้นบนมือถือแล้ว');
}

document.addEventListener('click',async e=>{
  if(e.target===$('#sheet'))return closeSheet();
  const t=e.target.closest('button');if(!t)return;
  const ds=t.dataset;
  if(ds.close!==undefined)return closeSheet();
  if(ds.t)return go(ds.t);
  if(ds.type){S.type=ds.type;return render()}
  if(ds.ppl){S.ppl=ds.ppl;return render()}
  if(t.id==='clr'){S.filt=null;return render()}
  if(t.id==='add')return col?addSheet():toast('ยังเชื่อมต่อไม่เสร็จ รอสักครู่ครับ');
  if(t.id==='aigo')return aiFill();
  if(ds.who)return who(ds.who,ds.k);
  if(ds.f){const f=ds.f,v=ds.v;S.filt={label:(f==='y'?'ปี ':f==='c'?'ประเทศ ':'แนว ')+v,fn:f==='g'?x=>x.g.includes(v):x=>String(x[f])===v};S.type='ทั้งหมด';closeSheet();return go('lib')}
  if(ds.rate&&open&&open.id)return patch(open.id,{r:+ds.rate});
  if(ds.fr){$('#fm [name=r]').value=ds.fr;t.parentNode.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b===t));return}
  if(ds.pe&&open&&open.id){const x=D.find(y=>y.id===open.id);if(!x)return;let s=x.pg.s,ep=x.pg.e+(+ds.pe);const cur=x.sn[s-1];
    if(cur&&cur.e&&ep>cur.e&&s<x.sn.length){s++;ep=1;toast('ขึ้น '+x.sn[s-1].n+' แล้ว')}
    if(ep<0&&s>1){s--;ep=x.sn[s-1].e||0}
    return patch(open.id,{pg:{s,e:Math.max(0,ep)},wat:Date.now()})}
  if(ds.fin!==undefined&&open&&open.id){const x=D.find(y=>y.id===open.id);if(!x)return;const L=x.sn.length;await patch(open.id,{st:'d',pg:{s:L||1,e:L?x.sn[L-1].e:x.pg.e},date:today()});return toast('ย้ายไป "ดูจบแล้ว" · ให้คะแนนได้เลย')}
  if(ds.rew){await patch(ds.rew,{st:'w',pg:{s:1,e:0},wat:Date.now()});return toast('ย้ายไป "กำลังดู" แล้ว')}
  if(ds.card)return shareCard(ds.card);
  if(ds.edit)return editSheet(ds.edit);
  if(ds.del){if(t.dataset.sure){try{await col.doc(ds.del).delete();closeSheet();toast('ลบแล้ว')}catch(err){toast('ลบไม่สำเร็จ')}}else{t.dataset.sure='1';t.textContent='กดอีกครั้งเพื่อยืนยันการลบ'}return}
  if(ds.id!==undefined)return detail(ds.id);
});
document.addEventListener('change',async e=>{
  const el=e.target;
  if(el.id==='sort'){S.sort=el.value;return render()}
  if(el.dataset.pgs!==undefined&&open&&open.id)return patch(open.id,{pg:{s:+el.value||1,e:0},wat:Date.now()});
  if(el.id==='aiimg'&&el.files[0]){$('#aiprev').innerHTML=`<img class="thumb" src="${URL.createObjectURL(el.files[0])}" alt="">`;return}
  if(el.dataset.pimg&&el.files[0]&&pcol){const n=el.dataset.pimg;toast('กำลังบันทึกรูป…');try{const d=await shrink(el.files[0],1);await pcol.doc(pid(n)).set({n,img:d});toast('ใส่รูปแล้ว')}catch(err){toast('บันทึกรูปไม่สำเร็จ')}return}
  if(el.dataset.cover&&el.files[0]){toast('กำลังบันทึกรูป…');try{const d=await shrink(el.files[0]);await patch(el.dataset.cover,{img:d});toast('เปลี่ยนรูปปกแล้ว')}catch(err){toast('อัปโหลดรูปไม่สำเร็จ')}}
});
document.addEventListener('error',e=>{const t=e.target;if(t&&t.tagName==='IMG'&&t.parentNode&&t.parentNode.classList)t.parentNode.classList.add('bad')},true);
document.addEventListener('submit',e=>{if(e.target.id==='fm')save(e)});
$('#q').addEventListener('input',e=>{S.q=e.target.value;render()});
document.addEventListener('keydown',e=>{if(e.key==='Escape')closeSheet()});
render();

(async()=>{
  const c=window.claude;
  const timer=setTimeout(()=>{if(!ready){failed=true;render()}},12000);
  if(!c||typeof c.use!=='function'){clearTimeout(timer);failed=true;return render()}
  try{
    const db=await c.use('db');
    if(!db){clearTimeout(timer);failed=true;return render()}
    col=db.collection('titles');
    pcol=db.collection('people');
    pcol.onSnapshot(s=>{P={};s.docs.forEach(d=>{P[d.id]=d.data()});if(ready)render()},()=>{});
    col.onSnapshot(s=>{clearTimeout(timer);D=s.docs.map(d=>norm(d.id,d.data()));ready=true;failed=false;render();if(!migOn)setTimeout(migrate,4000)},
      ()=>{clearTimeout(timer);failed=true;render()});
  }catch(e){clearTimeout(timer);failed=true;render()}
  c.use('assets').then(a=>{assets=a;if(open&&open.kind==='d')detail(open.id)}).catch(()=>{});
  c.use('sample').then(s=>{sample=s}).catch(()=>{});
  c.use('downloads').then(d=>{dl=d}).catch(()=>{});
})();
}
</script>
</body>
</html>
~~~~~

## `scripts/pid.py`

~~~~~python
#!/usr/bin/env python3
"""pid(name) -> people doc id. Must match the artifact's JS exactly:
n=>{let a=0,b=7;for(const ch of String(n)){const v=ch.codePointAt(0);a=(a*31+v)>>>0;b=(b*131+v)>>>0}return 'p'+a.toString(36)+b.toString(36)}

Usage: python3 scripts/pid.py "Mark Wahlberg" "Jack Reynor"
"""
import sys

_DIGITS = "0123456789abcdefghijklmnopqrstuvwxyz"


def _b36(n: int) -> str:
    if n == 0:
        return "0"
    s = ""
    while n:
        n, r = divmod(n, 36)
        s = _DIGITS[r] + s
    return s


def pid(name: str) -> str:
    a, b = 0, 7
    for ch in str(name):  # Python iterates code points, same as JS for..of
        v = ord(ch)
        a = (a * 31 + v) & 0xFFFFFFFF
        b = (b * 131 + v) & 0xFFFFFFFF
    return "p" + _b36(a) + _b36(b)


def _selftest():
    assert pid("Mark Wahlberg") == "p1axrw1llpltwa", pid("Mark Wahlberg")
    assert pid("Jack Reynor") == "p12ahaz053uqxt", pid("Jack Reynor")


if __name__ == "__main__":
    _selftest()
    if len(sys.argv) == 1:
        print("self-test OK")
    for n in sys.argv[1:]:
        print(f"{pid(n)}\t{n}")
~~~~~

## `scripts/wiki.py`

~~~~~python
#!/usr/bin/env python3
"""Wikipedia summary lookup + thumbnail download, with retry on 429/5xx.

Usage:
  python3 scripts/wiki.py summary "Midsommar (film)"        # prints JSON: title, description, extract, thumbnail, original
  python3 scripts/wiki.py image "Midsommar (film)" out.jpg [320]  # downloads a 320px thumbnail (fallback: summary image)
  python3 scripts/wiki.py search "Midsommar 2019 film"      # prints top page titles
"""
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

UA = "movie-log-helper/1.0 (personal non-commercial movie log) python-urllib/3"
API = "https://en.wikipedia.org"


def fetch(url: str, retries: int = 6, accept: str = "application/json") -> bytes:
    delay = 2.0
    for attempt in range(retries):
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and attempt < retries - 1:
                ra = e.headers.get("Retry-After")
                wait = min(float(ra), 30.0) if ra and ra.isdigit() else delay
                print(f"[wiki] HTTP {e.code}, retry in {wait:.0f}s", file=sys.stderr)
                time.sleep(wait)
                delay = min(delay * 2, 60)
                continue
            raise
        except urllib.error.URLError:
            if attempt < retries - 1:
                time.sleep(delay)
                delay = min(delay * 2, 60)
                continue
            raise
    raise RuntimeError("unreachable")


def summary(title: str) -> dict:
    t = urllib.parse.quote(title.replace(" ", "_"), safe="")
    d = json.loads(fetch(f"{API}/api/rest_v1/page/summary/{t}?redirect=true"))
    return {
        "title": d.get("title"),
        "description": d.get("description"),
        "extract": d.get("extract"),
        "thumbnail": (d.get("thumbnail") or {}).get("source"),
        "original": (d.get("originalimage") or {}).get("source"),
        "type": d.get("type"),
    }


def search(q: str, n: int = 5) -> list:
    url = f"{API}/w/api.php?" + urllib.parse.urlencode(
        {"action": "query", "list": "search", "srsearch": q, "srlimit": n, "format": "json"})
    return [h["title"] for h in json.loads(fetch(url))["query"]["search"]]


def download(url: str, out: str) -> None:
    # thumb.wikimedia.org is not on this environment's allowlist; the same path serves from upload.wikimedia.org
    url = url.replace("://thumb.wikimedia.org/", "://upload.wikimedia.org/").split("?")[0]
    data = fetch(url, accept="image/*")
    with open(out, "wb") as f:
        f.write(data)


def thumb(title: str, size: int = 320) -> str:
    """Small thumbnail URL via pageimages (much lighter than the original file)."""
    url = f"{API}/w/api.php?" + urllib.parse.urlencode(
        {"action": "query", "prop": "pageimages", "titles": title, "pithumbsize": size,
         "redirects": 1, "format": "json"})
    pages = json.loads(fetch(url))["query"]["pages"]
    for p in pages.values():
        if p.get("thumbnail"):
            return p["thumbnail"]["source"]
    return ""


def image(title: str, out: str, size: int = 320) -> str:
    url = thumb(title, size)
    if not url:
        s = summary(title)
        url = s["thumbnail"] or s["original"]
    if not url:
        raise SystemExit(f"no image for {title!r}")
    download(url, out)
    return url


if __name__ == "__main__":
    cmd, *args = sys.argv[1:] or ["-h"]
    if cmd == "summary":
        print(json.dumps(summary(args[0]), ensure_ascii=False, indent=2))
    elif cmd == "search":
        print("\n".join(search(" ".join(args))))
    elif cmd == "image":
        print(image(args[0], args[1], int(args[2]) if len(args) > 2 else 320))
    else:
        print(__doc__)
~~~~~

## `scripts/inline.py`

~~~~~python
#!/usr/bin/env python3
"""Make small inline JPEGs for the DB `img` field (data:image/jpeg;base64,...), and verify them.

Usage:
  python3 scripts/inline.py <image> poster    # 160px wide, q55
  python3 scripts/inline.py <image> person    # 120x120 crop (centre, upper third), q55
      -> writes <image-stem>.<kind>.jpg and .b64, prints paths, size and sha256 of the base64
  python3 scripts/inline.py --check <db_query as_file output> <doc-id> <file.b64>
      -> exit 0 if the stored img equals data:image/jpeg;base64,<file.b64>
"""
import base64, hashlib, json, os, sys
from PIL import Image

PREFIX = "data:image/jpeg;base64,"


def make(src, kind):
    im = Image.open(src)
    if im.mode in ("P", "LA", "RGBA"):
        im = im.convert("RGBA")
        bg = Image.new("RGB", im.size, (255, 255, 255))
        bg.paste(im, mask=im.split()[-1])
        im = bg
    im = im.convert("RGB")
    if kind == "poster":
        w = 160
        if im.width > w:
            im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    elif kind == "person":
        m = min(im.size)
        x = (im.width - m) // 2
        y = max(0, (im.height - m) // 4)
        im = im.crop((x, y, x + m, y + m)).resize((min(120, m),) * 2, Image.LANCZOS)
    else:
        raise SystemExit("kind must be poster or person")
    stem = os.path.splitext(src)[0] + "." + kind
    im.save(stem + ".jpg", "JPEG", quality=55, optimize=True)
    b64 = base64.b64encode(open(stem + ".jpg", "rb").read()).decode()
    open(stem + ".b64", "w").write(b64)
    print(stem + ".jpg", stem + ".b64", len(b64), hashlib.sha256(b64.encode()).hexdigest()[:16])


def check(qfile, doc_id, b64file):
    want = PREFIX + open(b64file).read().strip()
    for line in open(qfile):
        if "{" not in line:
            continue
        d = json.loads(line[line.index("{"):])
        if d.get("id") == doc_id:
            ok = d["data"].get("img") == want
            print("MATCH" if ok else "MISMATCH", doc_id, "version", d.get("version"))
            sys.exit(0 if ok else 1)
    print("NOT FOUND", doc_id)
    sys.exit(2)


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 4 and a[0] == "--check":
        check(*a[1:])
    elif len(a) == 2:
        make(*a)
    else:
        raise SystemExit(__doc__)
~~~~~

## `scripts/b64fix.py`

~~~~~python
#!/usr/bin/env python3
"""Diff a stored img against its .b64 file and print [[old_str,new_str],...] for db_str_replace.
Usage: python3 scripts/b64fix.py <db_query as_file output> <doc-id> <file.b64>"""
import json,sys,difflib
qfile,docid,b64=sys.argv[1:4]
for l in open(qfile):
    if '{' in l:
        d=json.loads(l[l.index('{'):])
        if d['id']==docid: got=d['data']['img']
want='data:image/jpeg;base64,'+open(b64).read().strip()
sm=difflib.SequenceMatcher(None,got,want,autojunk=False)
ops=[o for o in sm.get_opcodes() if o[0]!='equal']
# merge ops closer than 12 chars
merged=[]
for o in ops:
    if merged and o[1]-merged[-1][2]<12:
        m=merged[-1]; merged[-1]=('replace',m[1],o[2],m[3],o[4])
    else: merged.append(o)
out=[]
for _,i1,i2,j1,j2 in merged:
    for pad in range(4,60):
        a,b=max(0,i1-pad),min(len(got),i2+pad)
        old=got[a:b]
        if got.count(old)==1:
            new=got[a:i1]+want[j1:j2]+got[i2:b]; out.append((old,new)); break
print(json.dumps(out))
~~~~~

## `scripts/resize.py`

~~~~~python
#!/usr/bin/env python3
"""Resize an image to a max width and save as JPEG (needs Pillow).

Usage:
  python3 scripts/resize.py in.png out.jpg 400   # posters
  python3 scripts/resize.py in.jpg out.jpg 240   # people photos
"""
import sys
from PIL import Image


def resize(src: str, dst: str, max_w: int, quality: int = 85) -> tuple:
    im = Image.open(src)
    im = im.convert("RGBA") if im.mode in ("P", "LA") else im
    if im.mode == "RGBA":  # flatten transparency onto white
        bg = Image.new("RGB", im.size, (255, 255, 255))
        bg.paste(im, mask=im.split()[-1])
        im = bg
    im = im.convert("RGB")
    if im.width > max_w:
        im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
    im.save(dst, "JPEG", quality=quality, optimize=True, progressive=True)
    return im.size


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    print(resize(sys.argv[1], sys.argv[2], int(sys.argv[3])))
~~~~~

## `CLAUDE.md`

~~~~~markdown
# movie-log — คลังหนังของออฟ

This repo exists to add titles to the artifact **"คลังหนังของออฟ"**.

- Artifact: https://claude.ai/artifact/G7Ht6FJLKouqMgN4JToBw6
- slug: `7a59f21b-1256-4f4b-af90-3705841c6459`
- **Private.** Never pass `shared_live`, never change its sharing.
- Always reply to the user in **Thai**.

## Tools

claude-artifacts MCP: `db_query`, `db_get`, `db_write`, `upload_asset` (deferred — load with
ToolSearch `select:mcp__claude-artifacts__db_query,mcp__claude-artifacts__db_write,mcp__claude-artifacts__upload_asset`).

Network: the cloud environment **movie-log** allows `en.wikipedia.org` and `upload.wikimedia.org`.
If a fetch gets a proxy 403 (`CONNECT tunnel failed`), the session is on the wrong environment.

## Database

### `titles/<id>`
id = slug of title + year, e.g. `midsommar-2019`, `14-no-yoru-2016` (lowercase, ascii, `-`).

| field | meaning |
|---|---|
| `t` | original/English title |
| `th` | Thai title, or `""` |
| `ty` | `"หนัง"` \| `"ซีรีส์"` \| `"อนิเมะ"` |
| `y` | year (number), `0` if unknown |
| `c` | country in Thai (อเมริกา, ญี่ปุ่น, เกาหลีใต้, ไทย, อังกฤษ, ...) |
| `g` | genres[] in Thai, only from: แอ็กชัน ตลก สยองขวัญ ระทึกขวัญ ดราม่า ไซไฟ แฟนตาซี ผจญภัย อาชญากรรม |
| `dr` | directors[] |
| `a` | main cast[], up to 5 |
| `r` | score 1–10 (from the user) |
| `date` | `YYYY-MM-DD` watched; today if not given |
| `note` | `""` unless given |
| `img` | poster asset `opaque_id` (from `upload_asset`) |
| `at` | `Date.now()` ms at write time |
| `st` | `"d"` done \| `"w"` watching |
| `sn` | seasons `[{n, e}]` (season no., episode count) for ซีรีส์/อนิเมะ, else `[]` |
| `pg` | progress `{s, e}`; films: `{s:1, e:0}` |

### `people/<pid>`
`{n: name, img: assetId}` — one per director/cast member.

- Run `db_query` on `people` first, and **skip names that already exist**.
- A doc that already exists needs `ifVersion` (from the query) on any write.
- `pid` must match this JS exactly (implemented in `scripts/pid.py`):
  ```js
  n=>{let a=0,b=7;for(const ch of String(n)){const v=ch.codePointAt(0);a=(a*31+v)>>>0;b=(b*131+v)>>>0}return 'p'+a.toString(36)+b.toString(36)}
  ```
  Test: `pid("Mark Wahlberg") = p1axrw1llpltwa`, `pid("Jack Reynor") = p12ahaz053uqxt`.

## Images

**Store images inline, NOT as `/_blob/` asset ids.** The Claude mobile app cannot load uploaded
files (`/_blob/<id>`) or bundled files (`covers/x.jpg`) — only `data:image/jpeg;base64,...` in the
doc itself shows on the phone (tested 2026-12-09). So `img` = a data URL.

- Poster: Wikipedia summary API image of the film page → **160px wide, JPEG q55** (~10–12 KB base64).
- **People photos: do NOT fetch them** (user's choice, 2026-12-10: too slow, Wikimedia rate-limits).
  New directors/cast are created as `{n, img: ""}`; the user adds photos in the page (it stores them inline).
  Only if the user asks for a photo: Wikipedia image → 120×120 centre/top crop, JPEG q55.
- No poster found → use the image the user sent.
- **Posters the user sends** (one or many): inline them too, never `upload_asset` + computer migration
  (user, 2026-12-10: they won't open a computer). Make each 140px wide, JPEG q50 (~7–9 KB base64), and
  write it with the chunked method below (~2500–3000-char chunks, 3 calls per poster). For a batch,
  create all title docs first with `img: ""`, then fill posters one by one, verifying in pairs.
- **Look at every image (Read tool) before writing it.**
- Make the data URL with `python3 scripts/inline.py <in> poster|person` (prints base64 to a .b64 file + sha).
- **Copying base64 by hand is error-prone** (long or repetitive strings get garbled). Write it in pieces:
  1. `db_write` set/update with `img` = `data:image/jpeg;base64,` + first ~1500 chars + `@@END@@`
  2. for each next ~1500-char chunk: `db_str_replace` field `img`, old `@@END@@` → chunk + `@@END@@`
     (last chunk: without the marker). Print chunks with `B=$(cat x.b64); echo "${B:0:1500}"` etc.
  3. `db_query` as_file → `scripts/inline.py --check <file> <id> <x.b64>`; on MISMATCH run
     `scripts/b64fix.py <file> <id> <x.b64>` and apply each pair with `db_str_replace`, then check again.
  Person photos (~4 KB) can go in one write, then check/fix the same way.
- Optional backup: also `upload_asset` the full-size file (≤10 per call); record nothing in the DB.
- Person with no usable photo: create `{n, img: ""}`, mention it in the report.
- Keep downloads in the scratchpad, one fresh dir per batch; run scripts with `python3 -I`.

The page also has a one-off migration: when opened where `/_blob/` loads (computer), it converts any
remaining 32-hex `img` (titles + people) into inline data. Original asset ids are in `backup/`.

## Wikipedia fetching

- `wiki.py image` uses the pageimages API thumbnail and rewrites `thumb.wikimedia.org` → `upload.wikimedia.org`
  (only the latter is on the environment allowlist).
- Wikimedia rate-limits this container (HTTP 429, sometimes "robot policy"). Space requests ~20–40 s apart;
  if a person photo still fails, create `{n, img: ""}` and say so; the user can add a photo later.

## db_write limits

- Max **50 ops per call**; wait **2 s** between calls; one call at a time.
- New doc: `set` without `ifVersion`. Existing doc: needs `ifVersion`.

## Scripts (`scripts/`)

```bash
python3 scripts/pid.py "Florence Pugh" "Ari Aster"          # pid per name (self-tests first)
python3 scripts/wiki.py search "Midsommar 2019 film"         # find page titles
python3 scripts/wiki.py summary "Midsommar (film)"           # description/extract/thumbnail
python3 scripts/wiki.py image "Midsommar (film)" out.raw     # download image (retries 429/5xx)
python3 scripts/resize.py out.raw poster.jpg 400             # full-size copy (optional upload)
python3 scripts/inline.py out.raw poster                      # -> out.poster.jpg + out.poster.b64 (data URL body)
python3 scripts/inline.py --check <query.txt> <doc-id> <file.b64>  # verify what the DB stored
```

## Workflow (when the user sends a movie name or screenshot + score)

1. Identify the title (screenshot → read it; ambiguous → `wiki.py search`, check year/description).
2. Fill all fields from the Wikipedia summary/extract (+ own knowledge for Thai title, country, genres, cast ≤5).
   Check whether `titles/<id>` already exists (`db_query` where `t` ==, or `db_get`).
3. `db_query` `people` → list of existing names; compute pids for the new directors + cast.
4. Download the poster only, make the inline JPEG (`scripts/inline.py`), **look at it**. No people photos.
5. `db_write`: `titles/<id>` (first poster chunk) + `people/<pid>` `{n, img: ""}` for new names in one call; then the poster chunks.
6. Verify with `db_query` as_file: docs exist and each stored base64 matches its `.b64` file.
7. Report in Thai: title, year, score, genres, cast added/skipped, anything missing.

Do not add any title unless the user asks.
~~~~~

## `README.md`

~~~~~markdown
# movie-log
~~~~~

## `.gitignore`

~~~~~
__pycache__/
*.pyc
~~~~~
