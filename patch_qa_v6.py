#!/usr/bin/env python3
"""QA-V6 fixes: SW update, sticky header Learn/Practice, search 48,
Practice own view + beginner gate, deep-link number/Back/modal,
unit numbering 1-9 + review offset, Lesson0 31 letters, Sinhala UI."""
import pathlib
p = pathlib.Path(__file__).with_name('index.html')
s = p.read_text(encoding='utf-8')
assert 'QA-V6' not in s, 'already applied'

# --- targeted source string fixes (UI only, exact phrases) ---
fixes = [
    ('Unit 1 සිට Unit 10 දක්වා පිළිවෙලට. Tag එකකින් Unit එක තෝරන්න, නැත්නම් පාඩම හොයන්න. පාඩම් ඔක්කොම open — lock නෑ.',
     'Unit 1 සිට Unit 9 දක්වා පිළිවෙලට. පාඩම හොයන්න, නැත්නම් මට්ටම අනුව තෝරන්න. පාඩම් ඔක්කොම විවෘතයි — අගුලු නෑ.'),
    ('placeholder="🔎 පාඩමක් හොයන්න (සිංහල / Romanian / අංකය)"',
     'placeholder="🔎 පාඩමක් හොයන්න" aria-label="පාඩමක් හොයන්න — සිංහල, Romanian හෝ අංකය"'),
    ('🎯 මගේ මට්ටම බලන්න — placement test එක', '🎯 මගේ මට්ටම බලන්න'),
    ("'Unit 1–10 පිළිවෙලට පාඩම් 100ම'", "'Unit 1–9 පිළිවෙලට පාඩම් 100ම'"),
    ("'Placement, review සහ අවසාන විභාගය වෙනම'", "'මට්ටම බලන එක, ආයෙත් මතක් කිරීම සහ අවසාන විභාගය වෙනම'"),
    ('👤 මගේ profile එක', '👤 මගේ විස්තර'),
    ("ශබ්දය: ${S.sound?'on':'off'}", "ශබ්දය: ${S.sound?'ඇත':'නැත'}"),
    ('💎 Gems shop — 💎', '💎 කාසි සාප්පුව — 💎'),
    ('ℹ️ අපි ගැන / privacy', 'ℹ️ අපි ගැන / පෞද්ගලිකත්වය'),
    ('🗑️ ප්‍රගතිය reset කරන්න', '🗑️ ප්‍රගතිය මකන්න'),
    ("confirm('ප්‍රගතිය ඔක්කොම reset කරන්නද?')", "confirm('ප්‍රගතිය ඔක්කොම මකන්නද?')"),
    ('<b>Privacy:</b> account එකක් නෑ. ප්‍රගතිය සහ profile එක මේ උපාංගයේ browser එකේ විතරයි save වෙන්නේ, server එකකට යන්නේ නෑ.',
     '<b>පෞද්ගලිකත්වය:</b> ගිණුමක් නෑ. ප්‍රගතිය සහ ඔබේ විස්තර මේ උපාංගයේම විතරයි තැන්පත් වෙන්නේ, වෙන තැනකට යන්නේ නෑ.'),
    ('<b>Feedback:</b> වැරැද්දක් දැක්කොත් Sachith ට කියන්න.',
     '<b>අදහස්:</b> වැරැද්දක් දැක්කොත් Sachith ට කියන්න.'),
    ('search එකෙන් හොයන්න. පාඩම් lock නෑ.', 'හොයන තැනින් හොයන්න. පාඩම් අගුලු නෑ.'),
    ('ප්‍රගතිය මේ phone එකේම save වෙනවා.', 'ප්‍රගතිය මේ දුරකථනයේම තැන්පත් වෙනවා.'),
    ('පාඩම 84 — විභාග format එක, වචන, mock පුහුණුව', 'පාඩම 84 — විභාග ආකෘතිය, වචන, අත්හදා බැලීම'),
    ('Placement — වචන විතරයි, ප්‍රශ්න 12ක්', 'මට්ටම බලන එක — වචන විතරයි, ප්‍රශ්න 12ක්'),
    ('හොඳම ලකුණ save වෙනවා', 'හොඳම ලකුණ තැන්පත් වෙනවා'),
    ('Filter එක හරි මාර්ගය හරි වෙනස් කරලා බලන්න', 'තේරීම හරි මාර්ගය හරි වෙනස් කරලා බලන්න'),
    ('⌨️ ලිවීම (typing)', '⌨️ ලිවීම'),
    ('තෝරපු රැකියාව save වෙනවා', 'තෝරපු රැකියාව තැන්පත් වෙනවා'),
    ('ඔක්කොම open', 'ඔක්කොම විවෘතයි'),
    ('B1 පාඩම් lock නෑ', 'B1 පාඩම් අගුලු නෑ'),
    ('දින streak එක', 'දින ගණන'),
    ('Crown levels', 'කිරුළු මට්ටම්'),
    ('Crown level ${lv}/5', 'කිරුළු මට්ටම ${lv}/5'),
    ('Hearts ඉවරයි!', 'හදවත් ඉවරයි!'),
    ('Hearts පුරවන්න', 'හදවත් පුරවන්න'),
    ('Hearts පිරුණා!', 'හදවත් පිරුණා!'),
    ('💎 20 — Hearts පුරවන්න', '💎 20 — හදවත් පුරවන්න'),
    ('❤️ Hearts පුරවන්න — 💎 20', '❤️ හදවත් පුරවන්න — 💎 20'),
    ('Hearts ❤️', 'හදවත් ❤️'),
    ('<span>Hearts</span>', '<span>හදවත්</span>'),
    ('<span>Gems</span>', '<span>කාසි</span>'),
    ('<span>STREAK</span>', '<span>දින ගණන</span>'),
    ('<span>GEMS</span>', '<span>කාසි</span>'),
    ("toast('🔇 ශබ්දය off කරලා තියෙනවා')", "toast('🔇 ශබ්දය නවත්වලා තියෙනවා')"),
    ('🔁 Unit Tests', '🔁 Unit ආයෙත් මතක් කිරීමේ විභාග'),
    ('Unit test එකක්', 'Unit විභාගයක්'),
]
for a, b in fixes:
    if a in s:
        s = s.replace(a, b)
    else:
        print('MISS:', a[:60])

v6 = r'''
<style id="QA-V6">
/* QA-V6 tokens only. token-exception: line-height 1.55/1.6 diacritics ăâîșț + Sinhala. */
.topbar{position:sticky;top:0;z-index:80}
.topbar .in{flex-wrap:wrap}
.hdrsearch{min-width:0}
.hdrsearch input{height:var(--tap);min-height:var(--tap);line-height:1.55;overflow-wrap:anywhere}
.hdrsearch input::placeholder{line-height:1.55}
@media(max-width:760px){
 .hdrsearch{display:block;order:5;flex:1 1 100%;max-width:none;margin:0 0 var(--sp-2)}
 .topbar .in{padding-bottom:var(--sp-1)}
}
#updBar{position:fixed;left:var(--sp-3);right:var(--sp-3);bottom:calc(84px + var(--safe-b));z-index:90;display:none;align-items:center;gap:var(--sp-3);background:var(--c-ink);color:var(--c-bg);border-radius:var(--r);padding:var(--sp-3) var(--sp-4);font-weight:800;line-height:1.6;box-shadow:0 12px 32px rgba(0,0,0,.25)}
#updBar button{flex:0 0 auto;min-width:var(--tap);min-height:var(--tap);border:0;border-radius:99px;background:var(--c-brand);color:var(--c-bg);font:inherit;font-weight:900;padding:0 var(--sp-4)}
#updBar .updX{background:transparent;color:var(--c-bg);padding:0 var(--sp-2)}
.alpha button small{line-height:1.6;overflow-wrap:anywhere}
.alpha .foreign{color:var(--c-blue);font-weight:900}
.verline{text-align:center;color:var(--c-mut);font-weight:700;font-size:13px;margin:var(--sp-4) 0;line-height:1.6}
</style>
<script>
/* QA-V6 */
const APP_VERSION='2027-01-01 · v51';
/* review offset: lesson 20 = Unit 1 review ... lesson 90 = Unit 8 review (Units 1-9) */
[19,29,39,49,59,69,79,89].forEach((i,k)=>{L[i].title='Unit '+(k+1)+' ආයෙත් මතක් කිරීම'});
/* header: Learn(පාඩම්) + Practice(පුහුණුව) in sticky nav */
if(!NAV.some(n=>n[0]==='practice'))NAV.splice(NAV.findIndex(n=>n[0]==='stats'),0,['practice','🏋️','පුහුණුව','']);
/* search: 48px, short placeholder never clips at 360px */
(function(){const inp=document.getElementById('hdrSearch');if(inp){inp.placeholder='🔎 හොයන්න';
 inp.setAttribute('aria-label','හොයන්න — පාඩම, වචනය, ව්‍යාකරණ');}})();
/* Practice: own view, not a sheet below Exams */
(function(){const d=document.createElement('div');d.className='wrap hide';d.id='practiceView';
 const ex=$('examView');ex.parentNode.insertBefore(d,ex.nextSibling)})();
function renderPractice(){
 const v=$('practiceView');
 v.innerHTML='<div class="pagehead"><h2>🏋️ පුහුණුව</h2><p>මට්ටමට ගැලපෙන පුහුණුවක් තෝරන්න.</p></div>'
  +'<div class="skel" aria-label="පූරණය වෙනවා"></div><div class="skel"></div>';
 setTimeout(()=>{
  try{
   const beginner=S.mode==='beginner';
   v.innerHTML=`<div class="pagehead"><h2>🏋️ පුහුණුව</h2>
   <p>${beginner?'පටන් ගන්න අයට: මුල් පාඩම් 30 වචන විතරයි, අහලා/තෝරලා/ගලපලා පුහුණු වෙන්නේ. ලිවීමේ අමාරු ප්‍රශ්න නෑ.':'මට්ටමයි මාතෘකාවයි තෝරලා පුහුණු වෙන්න.'}</p></div>
   <div class="filters"><select id="prLevel" aria-label="මට්ටම"><option value="">මට්ටම: මගේ මට්ටම</option><option>A1</option><option>A2</option><option>B1</option></select>
   <select id="prTopic" aria-label="මාතෘකාව"><option value="">මාතෘකාව: ඔක්කොම</option>${UNITS9.map((u,i)=>`<option value="${i+1}">Unit ${i+1} ${u[0]}</option>`).join('')}</select></div>
   <div class="moregrid">
   <button onclick="practiceStart('mixed')">🔀 මිශ්‍ර පුහුණුව</button>
   <button onclick="weakReview()">🎯 දුර්වල වචන</button>
   <button onclick="practiceStart('listen')">🎧 ඇසීම</button>
   <button onclick="practiceStart('type')">⌨️ ලිවීම</button>
   <button onclick="practiceStart('job')">💼 රැකියා වචන${S.job!==undefined&&JOBS[S.job]?' — '+esc(JOBS[S.job].title):''}</button>
   <button onclick="practiceStart('conv')">💬 සංවාද වාක්‍ය</button></div>
   <p class="verline">අනුවාදය ${APP_VERSION}</p>`;
  }catch(e){v.innerHTML='<div class="errbox">පුහුණුව පෙන්වන්න බැරි වුණා.<br><button class="tagbtn" onclick="renderPractice()">🔁 ආයෙත් උත්සාහ කරන්න</button></div>'}
 },180);
}
/* showView: nav closes modal/drawer; practice is a real view */
const _showViewV6=showView;
showView=function(v){
 closeSheet();toggleDrawer(false);
 const pv=$('practiceView');
 if(v==='practice'){curView='practice';
  ['home','lessons','exam','grammar','jobs','stats','conv'].forEach(x=>{const el=$(x+'View');if(el)el.classList.add('hide')});
  $('exView').classList.add('hide');$('bottomNav').classList.remove('hide');
  pv.classList.remove('hide');renderNav();renderPractice();route('practice');scrollTo(0,0);return}
 if(pv)pv.classList.add('hide');
 _showViewV6(v)};
practiceLanding=function(){showView('practice')};
practice=practiceLanding;
/* beginner vocab gate: lessons 1-30 only, choice/listen/match only */
practiceStart=function(kind){
 closeSheet();
 if(S.hearts<=0&&S.mode==='beginner'){refillSheet();return}
 const beginner=S.mode==='beginner';
 const lv=document.getElementById('prLevel'),tp=document.getElementById('prTopic');
 let pool=L.map((l,i)=>i);
 if(beginner)pool=pool.filter(i=>i<30);
 else if(lv&&lv.value)pool=pool.filter(i=>lvlOf(i)===lv.value);
 if(tp&&tp.value)pool=pool.filter(i=>unitOf(i)===+tp.value);
 if(!pool.length){toast(beginner?'පටන් ගන්න අයට මුල් Unit 1–3 විතරයි — මාතෘකාව වෙනස් කරන්න':'ගැලපෙන පාඩමක් නෑ — තේරීම වෙනස් කරන්න');return}
 const gate=exs=>beginner?exs.filter(e=>['choice','listen','match'].includes(e.type)):exs;
 if(kind==='job'&&!beginner&&S.job!==undefined&&JOBS[S.job]){const j=JOBS[S.job];
  const pseudo={id:j.id,title:j.title,sub:j.sub,img:j.img,ico:j.ico,lines:j.lines,vocab:j.vocab};
  EX={li:-1,Lobj:pseudo,exs:shuffle(buildExercises(pseudo)).slice(0,6),idx:0,correct:0,sel:null,picked:[],matchSel:null,matchDone:0,matchWrong:false,practice:true};showEx();return}
 if(kind==='conv'&&!beginner){const c=CONV[Math.floor(Math.random()*CONV.length)];
  const pseudo={id:c.id,title:c.title,sub:c.sub,img:c.img||'greet',ico:c.ico,lines:c.pairs.map(p=>[p[0][0]?'🧑':'',p[0][0],p[0][1],p[0][2]]),vocab:convSentences(c).map(x=>[x[0],x[2],'',x[1]])};
  EX={li:-1,Lobj:pseudo,exs:shuffle(buildExercises(pseudo)).slice(0,6),idx:0,correct:0,sel:null,picked:[],matchSel:null,matchDone:0,matchWrong:false,practice:true};showEx();return}
 const i=pool[Math.floor(Math.random()*pool.length)];
 let exs=gate(shuffle(buildExercises(L[i])));
 if(kind==='listen')exs=exs.filter(e=>e.type==='listen').concat(exs);
 if(kind==='type'&&!beginner)exs=exs.filter(e=>e.type==='type').concat(exs);
 if(!exs.length){toast('මේ පාඩමෙන් පුහුණුවක් හදන්න බැරි වුණා — ආයෙත් ඔබන්න');return}
 EX={li:i,exs:exs.slice(0,6),idx:0,correct:0,sel:null,picked:[],matchSel:null,matchDone:0,matchWrong:false,practice:true};showEx()};
/* deep link: lesson number preserved in sheet + title */
const _openLessonV6=openLesson;
openLesson=function(i){_openLessonV6(i);
 const h=$('sheet').querySelector('h2');
 if(h&&!/^පාඩම \d+:/.test(h.textContent))h.textContent='පාඩම '+(i+1)+': '+h.textContent;
 document.title='පාඩම '+(i+1)+' — Română සිංහලෙන්'};
const _closeSheetV6=closeSheet;
closeSheet=function(){_closeSheetV6();document.title='Română සිංහලෙන් — Romanian Course'};
/* Back: leaving a detail route closes the modal */
addEventListener('popstate',()=>{const p=location.hash.replace(/^#\/?/,'').split('/');
 const detail=(['lessons','grammar','jobs','conv'].includes(p[0])&&p[1])||(p[0]==='exam'&&p[1]);
 if(!detail){closeSheet();toggleDrawer(false)}});
/* Lesson 0: full 31 letters, k q w x y marked foreign/loanwords */
lesson0=function(){
 const A=[['a','ආ','casă'],['ă','ඇ (කෙටි)','masă'],['â','අ් (ගැඹුරු)','România'],['î','අ් (මුල/අග)','în'],
 ['b','බ්','bine'],['c','ක් / ච් (e,i ඉදිරියේ)','casă / ce'],['d','ද්','da'],['e','එ','este'],['f','ෆ්','foarte'],
 ['g','ග් / ජ් (e,i)','gata / gel'],['h','හ්','hotel'],['i','ඉ','bine'],['j','ෂ් (මෘදු)','jos'],
 ['k','ක්','kilogram',1],['l','ල්','la'],['m','ම්','mare'],['n','න්','nu'],['o','ඔ','om'],['p','ප්','pe'],
 ['q','ක්','quasar',1],['r','ර් (දඟර)','România'],['s','ස්','sunt'],['ș','ෂ්','școală'],['t','ත්','tu'],
 ['ț','ට්ස්','țară'],['u','උ','unde'],['v','ව්','vorbesc'],['w','ව්','watt',1],['x','ක්ස්','taxi',1],
 ['y','ඉ / ය්','yoga',1],['z','ස් (හඬ සහිත)','zi']];
 sheetHTML(`<h2 style="text-align:center">🔤 පාඩම 0 — අක්ෂර සහ උච්චාරණය</h2>
 <p class="sub" style="text-align:center">Romanian අක්ෂර 31යි. විශේෂ: ă â î ș ț. <span class="foreign">k, q, w, x, y</span> විදේශීය/ආගන්තුක වචනවල විතරයි. අක්ෂරය ඔබලා උදාහරණ වචනය අහන්න.</p>
 <div class="alpha">${A.map(a=>`<button onclick="speak('${a[2]}',this)">${a[0]}<br><small>${a[1]}</small><br><small>${a[2]} 🔊</small>${a[3]?'<br><small class="foreign">විදේශීය වචනවල</small>':''}</button>`).join('')}</div>
 <p><b>උච්චාරණ නීති:</b> ce/ci = චෙ/චි, ge/gi = ජෙ/ජි, che/chi = කෙ/කි, ghe/ghi = ගෙ/ගි. වචන අග -i බොහෝ විට නිහඬයි.</p>
 <button class="bigbtn" onclick="closeSheet();openLesson(0)">පාඩම 1ට යමු ▶</button>
 <button class="bigbtn ghost" onclick="closeSheet()">වහන්න</button>`);route('lessons/0')};
/* version line in More sheet */
const _moreSheetV6=moreSheet;
moreSheet=function(){_moreSheetV6();
 const g=$('sheet').querySelector('.moregrid');
 if(g&&!document.getElementById('verLine')){const d=document.createElement('p');
  d.className='verline';d.id='verLine';d.textContent='අනුවාදය '+APP_VERSION;g.after(d)}};
/* SW update prompt + version (network-first nav in sw.js, no old SPA) */
(function(){
 if(!('serviceWorker' in navigator)||!location.protocol.startsWith('http'))return;
 const bar=document.createElement('div');bar.id='updBar';bar.setAttribute('role','alert');
 bar.innerHTML='<span>✨ අලුත් අනුවාදයක් තියෙනවා. දැන්ම අලුත් කරන්නද?</span>'
  +'<button id="updNow">අලුත් කරන්න</button><button class="updX" id="updLater" aria-label="පස්සේ">✖️</button>';
 document.body.appendChild(bar);
 let waiting=null,reloading=false;
 bar.querySelector('#updLater').onclick=()=>{bar.style.display='none'};
 bar.querySelector('#updNow').onclick=()=>{
  if(waiting)waiting.postMessage({type:'SKIP_WAITING'});
  else location.reload()};
 navigator.serviceWorker.addEventListener('controllerchange',()=>{
  if(reloading)return;reloading=true;location.reload()});
 navigator.serviceWorker.register('sw.js').then(reg=>{
  const offer=w=>{if(w&&navigator.serviceWorker.controller){waiting=w;bar.style.display='flex'}};
  offer(reg.waiting);
  reg.addEventListener('updatefound',()=>{const nw=reg.installing;if(!nw)return;
   nw.addEventListener('statechange',()=>{if(nw.state==='installed')offer(nw)})});
  reg.update().catch(()=>{});
 }).catch(()=>{});
})();
renderNav();
</script>
'''
assert '</body></html>' in s
s = s.replace('</body></html>', v6 + '</body></html>')
p.write_text(s, encoding='utf-8')
print('index.html', len(s))

sw = """const CACHE='romana-sinhalen-v51';
const ASSETS=['./','index.html','img-data.js','img-data2.js','audio-data.js','audio-data2.js','audio-data3.js','audio-data4.js','audio-data5.js','audio-data6.js','audio-data7.js','audio-data8.js','audio-data9.js','audio-data10.js','audio-data11.js','audio-data12.js','audio-data13.js','audio-data14.js'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(ASSETS)))});
self.addEventListener('message',e=>{if(e.data&&e.data.type==='SKIP_WAITING')self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  if(e.request.method!=='GET')return;
  const url=new URL(e.request.url);
  const isNav=e.request.mode==='navigate'||url.pathname.endsWith('/')||url.pathname.endsWith('index.html')||url.pathname.endsWith('sw.js');
  if(isNav){ /* network-first: never serve an old SPA shell */
    e.respondWith(fetch(e.request).then(r=>{if(r.ok){const cp=r.clone();caches.open(CACHE).then(c=>c.put(e.request,cp))}return r})
      .catch(()=>caches.match(e.request,{ignoreSearch:true})));
    return;
  }
  e.respondWith(caches.match(e.request,{ignoreSearch:true}).then(hit=>{
    const net=fetch(e.request).then(r=>{if(r.ok){const cp=r.clone();caches.open(CACHE).then(c=>c.put(e.request,cp))}return r}).catch(()=>hit);
    return hit||net;
  }));
});
"""
pathlib.Path(__file__).with_name('sw.js').write_text(sw, encoding='utf-8')
print('sw.js v51')
