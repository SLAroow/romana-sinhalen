import pathlib
p=pathlib.Path('index.html'); s=p.read_text()
assert 'PAPERS-V7' not in s
code=r'''
/* PAPERS-V7 official exam papers + modelled questions (original, not copied) */
(function(){
const PAPERS=[
 {lv:'A2',t:'ILR A2 Model Test 1 (PDF + පිළිතුරු)',src:'Institutul Limbii Române — නිල',skill:'Reading · Writing · Listening · Speaking',url:'https://www.ilr.ro/wp-content/uploads/ILR%20-%20Aplicatii%20Lingvistice/Exemple%20teste/nivel%20A2/nivel%20A2.pdf',guide:'කියවීම විනාඩි 15, ලිවීම 60, ඇසීම+කතා කිරීම 30 වගේ වෙලාව තියාගෙන කරන්න. පිළිතුරු අග තියෙනවා — ඉවර වෙනකන් බලන්න එපා.'},
 {lv:'A2',t:'ILR A2 Model Test 2 (PDF)',src:'Institutul Limbii Române — නිල',skill:'සියලුම skills',url:'https://www.ilr.ro/wp-content/uploads/ILR%20-%20Aplicatii%20Lingvistice/Exemple%20teste/Test%20A2/NivelA2Test2.pdf',guide:'දෙවෙනි model එක. Test 1 ඉවර කරලා දවස් කීපයකින් මේක වෙලාව තියාගෙන කරන්න.'},
 {lv:'B1',t:'ILR B1 Model Test 1 (PDF + පිළිතුරු)',src:'Institutul Limbii Române — නිල',skill:'Reading · Grammar · Writing · Listening · Speaking',url:'https://www.ilr.ro/wp-content/uploads/ILR%20-%20Aplicatii%20Lingvistice/Exemple%20teste/Nivel%20B1/nivel%20B1.pdf',guide:'Citizenship B1 format එක. කියවීම+ව්‍යාකරණ, ලිවීම (වචන 100 + 150), ඇසීම+කතා කිරීම.'},
 {lv:'B1',t:'ILR B1 Model Test 2 (PDF)',src:'Institutul Limbii Române — නිල',skill:'සියලුම skills',url:'https://www.ilr.ro/wp-content/uploads/ILR%20-%20Aplicatii%20Lingvistice/Exemple%20teste/Test%20B1/NivelB1Test2.pdf',guide:'දෙවෙනි B1 model එක, mock exam එකක් වගේ එක දිගට කරන්න.'},
 {lv:'A2/B1',t:'ILR නිල පිටුව — Audio files (Listening)',src:'Institutul Limbii Române — නිල',skill:'Listening audio A + B',url:'https://www.ilr.ro/exemple-de-teste-pentru-autoevaluare/',guide:'A2/B1 Test 1 සහ 2 වල listening audio (Exerciţiul A/B) මෙතනින් ගන්න. මුලින් text එක නොබලා අහන්න.'},
 {lv:'A2',t:'LOGOS A2 Sample Test (ZIP, audio එක්ක)',src:'Universitatea din Pitești / LOGOS — නිල',skill:'Speaking · Listening · Reading · Writing',url:'https://www.upit.ro/_document/313192/rom_a2.zip',guide:'විශ්වවිද්‍යාල sample එක, oral audio එකත් ඇතුළත්. Download කරලා unzip කරන්න.'},
 {lv:'B1',t:'LOGOS B1 Sample Test (ZIP, audio එක්ක)',src:'Universitatea din Pitești / LOGOS — නිල',skill:'Speaking · Listening · Reading · Writing',url:'https://www.upit.ro/_document/313193/rom_b1.zip',guide:'B1 විශ්වවිද්‍යාල sample එක. ILR format එකට අමතරව වෙනත් centre එකක format එක බලන්න හොඳයි.'},
 {lv:'A2',t:'Free A2 Practice Test (පිළිතුරු එක්ක)',src:'I Learn Romanian — නිල නොවේ, නොමිලේ',skill:'Reading · Writing · Speaking',url:'https://ilearnromanian.com/romanian-a2-practice-test/',guide:'නිල paper එකක් නෙවෙයි, ILR format එකට හදපු practice එකක්. පිළිතුරු සහ model answers තියෙනවා.'}
];
const PQ=[
 // A2 — modelled on ILR A2 task types, original wording
 {lv:'A2',sk:'Reading',q:'„Liftul nu funcționează!” කියන නිවේදනයේ තේරුම?',o:['Lift එක වැඩ කරන්නේ නෑ, පඩිපෙළ පාවිච්චි කරන්න','Lift එක අලුත් එකක්','Lift එකේ යන්න එපා රෑට විතරයි'],a:0,e:'nu funcționează = වැඩ කරන්නේ නෑ. A2 reading එකේ signs/notices ගලපන ප්‍රශ්න එනවා.'},
 {lv:'A2',sk:'Reading',q:'„Plata se face numai cu cardul.” තේරුම?',o:['මුදලින් ගෙවන්න පුළුවන්','ගෙවීම card එකෙන් විතරයි','Card එක නොමිලේ'],a:1,e:'numai = විතරයි, plata = ගෙවීම.'},
 {lv:'A2',sk:'Reading',q:'Paragraph order: හරි පිළිවෙළ තෝරන්න. (1) În final, am ajuns acasă. (2) Dimineața am plecat la gară. (3) Trenul a avut întârziere.',o:['2 → 3 → 1','1 → 2 → 3','3 → 1 → 2'],a:0,e:'මුලින් උදේ පිටත් වුණා, ඊට පස්සේ train එක පරක්කු වුණා, අන්තිමට ගෙදර ආවා. în final = අන්තිමට.'},
 {lv:'A2',sk:'Listening',audio:'Mâine, vineri, jucăm tenis. Sâmbătă ne uităm la un film.',q:'අහන්න: Tenis ගහන්නේ කවදාද?',o:['Sâmbătă','Vineri','Duminică'],a:1,e:'„Mâine, vineri, jucăm tenis” — සිකුරාදා. දවස්/වෙලාවල්/මිල ගණන් A2 listening එකේ නිතර එනවා.'},
 {lv:'A2',sk:'Listening',audio:'Hotelul nostru are o piscină mare. Clienții pot înota dimineața, între orele șapte și zece.',q:'අහන්න: Pool එක පාවිච්චි කරන්න පුළුවන් කවදාද?',o:['මුළු දවසම','උදේ 7–10','රෑට විතරයි'],a:1,e:'dimineața, între orele șapte și zece = උදේ 7ත් 10ත් අතර.'},
 {lv:'A2',sk:'Writing',q:'Postcard එකක් (වචන ~60) ලියද්දී හොඳම ආරම්භය?',o:['Dragă mamă, sunt la mare de două zile și mă simt foarte bine.','Stimate domnule director, vă rog să aprobați cererea.','În concluzie, poluarea este o problemă globală.'],a:0,e:'A2 writing: postcard/message වගේ කෙටි text 2ක්. පවුලට ලියන එක informal — Dragă...'},
 {lv:'A2',sk:'Writing',q:'„Aveți o cameră liberă pentru două nopți?” — මේක ලියන්නේ කාටද?',o:['Hotel එකකට','Doctor කෙනෙක්ට','පාසලකට'],a:0,e:'cameră liberă = හිස් කාමරයක්, două nopți = රෑ දෙකක් — hotel booking එකක්.'},
 {lv:'A2',sk:'Speaking',q:'Examiner: „De cât timp locuiți în România?” හරි උත්තරය?',o:['Locuiesc în România de trei ani.','Locuiesc mâine în România.','Am locuit ieri România.'],a:0,e:'de + කාලය = ඉඳලා. de trei ani = අවුරුදු තුනක ඉඳලා.'},
 {lv:'A2',sk:'Speaking',q:'Role-play hotel reception: මිල අහන්න හරි වාක්‍යය?',o:['Cât costă o cameră pentru o noapte?','Cât costă vremea mâine?','Unde este camera mea ieri?'],a:0,e:'Cât costă...? = කීයද? A2 speaking role-play එකේ නිතර එනවා.'},
 {lv:'A2',sk:'Grammar',q:'Ieri ___ la piață cu prietenii. (a merge)',o:['merg','am mers','voi merge'],a:1,e:'Ieri = ඊයේ, past tense: am mers.'},
 {lv:'A2',sk:'Grammar',q:'Cartea este pe masă. ___ este a mea. (demonstrative)',o:['Acesta','Aceasta','Aceștia'],a:1,e:'cartea feminine singular — aceasta.'},
 {lv:'A2',sk:'Reading',q:'„Program: luni–vineri, 8–16. Sâmbăta închis.” සෙනසුරාදා ගියොත්?',o:['ඇරලා තියෙනවා','වහලා','8ට ඇරෙනවා'],a:1,e:'închis = වහලා.'},
 // B1 — modelled on ILR B1 task types, original wording
 {lv:'B1',sk:'Reading',q:'Text: „Somnul ajută memoria. Oamenii care dorm puțin uită mai ușor.” True/False: නින්ද අඩු අය ලේසියෙන් අමතක කරනවා.',o:['Adevărat (ඇත්ත)','Fals (බොරු)'],a:0,e:'uită mai ușor = ලේසියෙන් අමතක කරනවා. B1 reading එකේ true/false එනවා.'},
 {lv:'B1',sk:'Grammar',q:'L-am căutat pe Bogdan să-___ spun despre întâlnire.',o:['i','îi','le'],a:1,e:'să-i spun = ඔහුට කියන්න. Pronoun forms B1 grammar එකේ ප්‍රධාන කොටසක්.'},
 {lv:'B1',sk:'Grammar',q:'Victor le-a spus ___ lui că programul nu-i convine. (coleg)',o:['colegului','colegul','colegilor'],a:0,e:'a spune cuiva — genitive-dative: colegului (සගයාට).'},
 {lv:'B1',sk:'Grammar',q:'Am ajuns acasă ___ o oră. (පැයක ඉඳලා)',o:['peste','de','după'],a:1,e:'de o oră = පැයක ඉඳලා. peste o oră = තව පැයකින්.'},
 {lv:'B1',sk:'Grammar',q:'O ___ prin regiune vă va convinge. (a se plimba → noun)',o:['plimbare','plimbat','plimbând'],a:0,e:'Word formation: a se plimba → o plimbare (ගමනක්/ඇවිදීමක්).'},
 {lv:'B1',sk:'Listening',audio:'În epoca romană, soldații primeau sare în loc de bani. Astăzi sarea este foarte ieftină.',q:'අහන්න: රෝම කාලේ සොල්දාදුවන්ට ලැබුණේ මොනවද?',o:['බන්','ලුණු','රත්තරන්'],a:1,e:'primeau sare în loc de bani = මුදල් වෙනුවට ලුණු ලැබුණා. B1 listening එකේ එක වචනයක් පුරවන ප්‍රශ්න එනවා.'},
 {lv:'B1',sk:'Listening',audio:'Psihologul spune că părinții cumpără jocuri violente pentru copii, fără să verifice vârsta recomandată.',q:'අහන්න: ප්‍රශ්නය කාගේද කියලා psychologist කියන්නේ?',o:['ළමයින්ගේ','දෙමව්පියන්ගේ','පාසලේ'],a:1,e:'părinții cumpără... fără să verifice = දෙමව්පියෝ check නොකර ගන්නවා.'},
 {lv:'B1',sk:'Writing',q:'Formal letter එකක (වචන ~100) හරි අවසානය?',o:['Cu stimă, Sachith','Pa! Ne vedem!','Salut, ce faci?'],a:0,e:'Cu stimă = ගෞරවයෙන්. B1 writing එකේ formal letter එකක් එනවා.'},
 {lv:'B1',sk:'Writing',q:'Report එකක (වචන ~150) මුලින්ම තියෙන්න ඕනේ?',o:['Propuneri pentru îmbunătățirea spațiului comun','Dragă prietene, ce mai faci?','La mulți ani!'],a:0,e:'Report එකේ අරමුණ මුලින්: propuneri = යෝජනා.'},
 {lv:'B1',sk:'Speaking',q:'Monolog: photo එකක් describe කරද්දී හොඳ ආරම්භය?',o:['În imagine se văd copii care se joacă în parc.','Ieri am mâncat pizza.','Nu știu nimic.'],a:0,e:'În imagine se văd... = පින්තූරයේ පේන්නේ... B1 monolog එකේ standard ආරම්භය.'},
 {lv:'B1',sk:'Grammar',q:'Deși ploua, ___ la plimbare. (a merge, past)',o:['am mers','merg mâine','aș merge ieri'],a:0,e:'Deși = වුණත්. අතීත සිදුවීම: am mers.'},
 {lv:'B1',sk:'Reading',q:'„Taberele sunt pentru tineri, nu doar pentru elevi și studenți.” තේරුම?',o:['කඳවුරු ශිෂ්‍යයන්ට විතරයි','කඳවුරු තරුණයින් හැමෝටම, ශිෂ්‍යයන්ට විතරක් නෙවෙයි','කඳවුරු වහලා'],a:1,e:'nu doar = විතරක් නෙවෙයි.'}
];
const st=document.createElement('style');st.textContent=`
.papergrid{display:grid;gap:var(--sp-3);margin:var(--sp-3) 0}
.papercard{display:flex;align-items:center;gap:var(--sp-3);width:100%;min-height:var(--tap);text-align:left;background:var(--c-bg);border:2px solid var(--c-line);border-radius:var(--r);padding:var(--sp-3);line-height:1.55;overflow-wrap:anywhere}
.papercard b{flex:1}.papercard small{display:block;color:var(--c-mut);font-weight:700}
.paperbadge{flex:0 0 auto;background:var(--c-blue);color:#fff;border-radius:99px;padding:5px 10px;font-size:12px;font-weight:900}
.paperlink{display:flex;align-items:center;justify-content:center;min-height:var(--tap);margin-top:var(--sp-3);background:var(--c-brand);color:#fff;font-weight:900;border-radius:var(--r);text-decoration:none;padding:var(--sp-3)}
.pqopt{display:block;width:100%;min-height:var(--tap);text-align:left;margin-top:var(--sp-2);padding:var(--sp-3);border:2px solid var(--c-line);border-radius:var(--r);background:var(--c-bg);line-height:1.55;overflow-wrap:anywhere;font-weight:700}
.pqopt.ok{border-color:var(--c-brand);background:#eaffdf}.pqopt.no{border-color:var(--c-red);background:#ffecec}
.pqskel{min-height:var(--tap);border-radius:var(--r);background:var(--c-line);opacity:.5;margin-top:var(--sp-2)}
.pqrow{display:flex;flex-wrap:wrap;gap:var(--sp-2);margin:var(--sp-3) 0}
.pqrow button{min-height:var(--tap);padding:0 var(--sp-4);border-radius:99px;border:2px solid var(--c-line);background:var(--c-bg);font-weight:900}
.pqrow button.on{background:var(--c-blue);color:#fff;border-color:var(--c-blue)}`;
document.head.appendChild(st);
let pqFilter='all',pqIdx=0,pqScore=0,pqList=[],pqAnswered=false;
window.pqStart=function(f){pqFilter=f;pqList=PQ.filter(q=>f==='all'||q.lv===f);pqIdx=0;pqScore=0;pqAnswered=false;
 const el=document.getElementById('pqBody');if(el)el.innerHTML='<div class="pqskel"></div><div class="pqskel"></div>';
 setTimeout(pqRender,250)};
window.pqRender=function(){const el=document.getElementById('pqBody');if(!el)return;
 document.querySelectorAll('.pqrow button').forEach(b=>b.classList.toggle('on',b.dataset.f===pqFilter));
 if(!pqList.length){el.innerHTML='<p>මේ filter එකට ප්‍රශ්න නෑ.</p>';return}
 if(pqIdx>=pqList.length){const pct=Math.round(pqScore/pqList.length*100);
  try{const k='paperQuizBest_'+pqFilter;if(pct>+(localStorage.getItem(k)||0))localStorage.setItem(k,pct)}catch(e){}
  el.innerHTML=`<h3>🏁 ලකුණු: ${pqScore}/${pqList.length} (${pct}%)</h3><p>${pct>=70?'Pass මට්ටමේ! දැන් නිල model paper එක වෙලාව තියාගෙන කරන්න.':'තව පුහුණු වෙන්න — වැරදුණු skills වල පාඩම් ආයෙත් බලන්න.'}</p><button class="bigbtn" onclick="pqStart('${pqFilter}')">ආයෙත් කරන්න 🔁</button>`;return}
 const q=pqList[pqIdx];pqAnswered=false;
 el.innerHTML=`<p><b>ප්‍රශ්නය ${pqIdx+1}/${pqList.length}</b> · ${q.lv} · ${q.sk} · ලකුණු ${pqScore}</p>
 ${q.audio?`<button class="bigbtn" style="min-height:var(--tap)" onclick="speak(${JSON.stringify(q.audio)},this)">🔊 අහන්න (Listening)</button>`:''}
 <h3 style="line-height:1.55;overflow-wrap:anywhere">${q.q}</h3>
 ${q.o.map((o,i)=>`<button class="pqopt" onclick="pqAnswer(${i},this)">${o}</button>`).join('')}
 <div id="pqExpl"></div>`};
window.pqAnswer=function(i,btn){if(pqAnswered)return;pqAnswered=true;const q=pqList[pqIdx];
 const opts=document.querySelectorAll('.pqopt');opts[q.a].classList.add('ok');
 if(i===q.a)pqScore++;else btn.classList.add('no');
 document.getElementById('pqExpl').innerHTML=`<p style="line-height:1.55">${i===q.a?'✅ හරි!':'❌ වැරදියි.'} ${q.e}</p><button class="bigbtn" style="min-height:var(--tap)" onclick="pqIdx++;pqRender()">${pqIdx+1>=pqList.length?'ලකුණු බලන්න 🏁':'ඊළඟ ප්‍රශ්නය ▶'}</button>`};
window.paperSheet=function(i){const p=PAPERS[i];
 sheetHTML(`<h2 style="line-height:1.55;overflow-wrap:anywhere">${p.t}</h2>
 <p><span class="paperbadge">${p.lv}</span></p>
 <p><b>Source:</b> ${p.src}</p><p><b>Skills:</b> ${p.skill}</p>
 <p style="line-height:1.55">${p.guide}</p>
 <a class="paperlink" href="${p.url}" target="_blank" rel="noopener">📄 Paper එක අරින්න / Download</a>
 <button class="bigbtn ghost" style="min-height:var(--tap)" onclick="closeSheet()">වහන්න</button>`)};
function papersHTML(){return `<div id="examPapers"><div class="pagehead"><h2>📄 Exam Papers (නිල Model Papers)</h2>
 <p>ILR සහ විශ්වවිද්‍යාල නිල model papers — නොමිලේ. Paper එක ඔබපුවම විස්තර සහ link එක එනවා.</p></div>
 <div class="papergrid">${PAPERS.map((p,i)=>`<button class="papercard" onclick="paperSheet(${i})"><b>${p.t}<small>${p.src}</small></b><span class="paperbadge">${p.lv}</span></button>`).join('')}</div>
 <div class="pagehead"><h2>✍️ Paper ප්‍රශ්න පුහුණුව</h2>
 <p>නිල paper වල ප්‍රශ්න වර්ග වලට හදපු අලුත් ප්‍රශ්න ${PQ.length}ක් (A2 ${PQ.filter(q=>q.lv==='A2').length} + B1 ${PQ.filter(q=>q.lv==='B1').length}) — Reading, Listening, Writing, Speaking, Grammar. පිළිතුර ඔබපුවම සිංහලෙන් පැහැදිලි කිරීම එනවා.</p></div>
 <div class="pqrow"><button data-f="all" onclick="pqStart('all')">සියල්ලම</button><button data-f="A2" onclick="pqStart('A2')">A2 PR Gate</button><button data-f="B1" onclick="pqStart('B1')">B1 Citizenship</button></div>
 <div id="pqBody"><p>මට්ටම තෝරලා පටන් ගන්න 👆</p></div></div>`}
const _renderExamPapers=renderExam;
renderExam=function(){_renderExamPapers();const v=$('examView');
 if(v&&!document.getElementById('examPapers')){const d=document.createElement('div');d.innerHTML=papersHTML();v.appendChild(d.firstChild)}};
})();
'''
marker="renderNav();\n/* initial deep link"
assert marker in s
s=s.replace(marker, code+"\n"+marker)
s=s.replace("APP_VERSION='2027-01-01 · v51'","APP_VERSION='2027-01-01 · v52'")
p.write_text(s)
sw=pathlib.Path('sw.js'); t=sw.read_text().replace('romana-sinhalen-v51','romana-sinhalen-v52'); sw.write_text(t)
print('ok', len(s))
