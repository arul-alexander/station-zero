const path=process.argv[2]||require('path').join(__dirname,'..');
global.window=global; global.SZ=require(path+'/engine.js');
for (const f of ['c01-03','c04-08','c09-14','reviews','cs-u1','cs-u23','cs-reviews']) require(path+'/content/'+f+'.js');
const Q=global.SZQ, R=global.SZR; let bad=0; const ids=new Set(); const per={};
for (const q of Q){
  if(ids.has(q.id)){console.log('dup',q.id);bad++} ids.add(q.id); per[q.ch]=(per[q.ch]||0)+1;
  const cs=q.ch>100;
  if(cs&&!R[q.ch+':'+q.leaf]){console.log(q.id,'no review');bad++;}
  if(!q.topic||!q.leaf||!q.skill||!(q.diff>=1&&q.diff<=5)){console.log(q.id,'meta');bad++;}
  for(let s=1;s<=(cs?60:300);s++){ const v=q.gen(SZ.rng(s*7919+q.id.length));
    const err=m=>{console.log(q.id,s,m);bad++;};
    if(!v||!v.text||(cs&&(!v.sol||!v.hints))) {err('text'); continue;}
    if(q.type==='order'){ if(!v.steps||v.steps.length<3||new Set(v.steps).size!==v.steps.length) err('steps'); continue;}
    if(v.opts){ if(v.opts.filter(o=>o.ok).length!==1) err('ok count'); const t=v.opts.map(o=>o.t); if(new Set(t).size!==t.length) err('dup opts '+t); if(v.opts.some(o=>!o.ok&&!o.mc)) err('mc tag'); if(v.opts.length<3) err('few opts'); continue;}
    if(v.out!==undefined){ if(typeof v.out!=='string'||!v.out.trim()) err('out'); if((v.traps||[]).some(t=>!t.mc||t.o===v.out)) err('trap'); continue;}
    if(!v.sol||!v.hints) err('text');
    if(!isFinite(v.ans)) err('ans '+v.ans);
    if(!v.units.includes(v.unit)) err('unit');
    if(!v.fopts||v.fopts.length!==4||new Set(v.fopts).size!==4) err('fopts');
  }
  if(bad>20) break;
}
console.log('templates',Q.length,'per chapter',JSON.stringify(per),'problems',bad);
process.exit(bad?1:0);
