const path=process.argv[2];
global.window=global; global.SZ=require(path+'/engine.js');
for (const f of ['c01-03','c04-08','c09-14']) require(path+'/content/'+f+'.js');
const Q=global.SZQ; let bad=0; const ids=new Set(); const per={};
for (const q of Q){
  if(ids.has(q.id)){console.log('dup',q.id);bad++} ids.add(q.id); per[q.ch]=(per[q.ch]||0)+1;
  for(let s=1;s<=300;s++){ const v=q.gen(SZ.rng(s*7919+q.id.length));
    const err=m=>{console.log(q.id,s,m);bad++;};
    if(q.type==='order'){ if(!v.steps||v.steps.length<3) err('steps'); continue;}
    if(v.opts){ if(v.opts.filter(o=>o.ok).length!==1) err('ok count'); const t=v.opts.map(o=>o.t); if(new Set(t).size!==t.length) err('dup opts '+t); if(v.opts.some(o=>!o.ok&&!o.mc)) err('mc tag'); continue;}
    if(!isFinite(v.ans)) err('ans '+v.ans);
    if(!v.units.includes(v.unit)) err('unit');
    if(!v.fopts||v.fopts.length!==4||new Set(v.fopts).size!==4) err('fopts');
    if(!v.text||!v.sol||!v.hints) err('text');
  }
  if(bad>20) break;
}
console.log('templates',Q.length,'per chapter',JSON.stringify(per),'problems',bad);
process.exit(bad?1:0);
