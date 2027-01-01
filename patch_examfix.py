import pathlib
p=pathlib.Path('index.html'); s=p.read_text()
assert 'EXAMFIX-V8' not in s
old="""if(!S||typeof S!=='object')S={xp:0,gems:20,hearts:5,streak:0,lastDay:'',todayXp:0,today:'',done:{},days:[]};"""
new="""if(!S||typeof S!=='object'||Array.isArray(S))S={};
S=Object.assign({xp:0,gems:20,hearts:5,streak:0,lastDay:'',todayXp:0,today:'',done:{},days:[]},S);
/* EXAMFIX-V8: normalize old/corrupt saved state so exam (level()) never crashes */
if(!S.done||typeof S.done!=='object'||Array.isArray(S.done))S.done={};
if(!Array.isArray(S.days))S.days=[];
['xp','gems','hearts','streak','todayXp'].forEach(k=>{if(typeof S[k]!=='number'||!isFinite(S[k]))S[k]=k==='gems'?20:k==='hearts'?5:0});
if(!S.weak||typeof S.weak!=='object'||Array.isArray(S.weak))S.weak={};
if(!S.examBest||typeof S.examBest!=='object'||Array.isArray(S.examBest))S.examBest={};
if(!S.a2check||typeof S.a2check!=='object'||Array.isArray(S.a2check))S.a2check={};"""
assert old in s; s=s.replace(old,new,1)
guard=r'''
/* EXAMFIX-V8: exam render guard — error state + retry instead of blank section */
(function(){const _re=renderExam;
renderExam=function(){try{_re()}catch(e){const v=$('examView');if(v)v.innerHTML='<div class="pagehead"><h2>📝 විභාග කොටස</h2></div><div class="errbox" role="alert"><p>විභාග කොටස load වුණේ නෑ. ආයෙත් උත්සාහ කරන්න.</p><button class="bigbtn" style="min-height:48px" onclick="renderExam()">🔄 ආයෙත් උත්සාහ කරන්න</button></div>'}}})();
'''
assert '</script>\n</body>' in s
s=s.replace('</script>\n</body>',guard+'</script>\n</body>',1)
s=s.replace("const APP_VERSION='2027-01-01 · v52';","const APP_VERSION='2027-01-01 · v53';",1)
p.write_text(s)
sw=pathlib.Path('sw.js'); t=sw.read_text()
t=t.replace('romana-sinhalen-v52','romana-sinhalen-v53',1); sw.write_text(t)
print('patched')
