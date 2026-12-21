const SZ = require(process.argv[2]);
const D = SZ.DAY, T0 = Date.UTC(2026,11,1);
const A = [
 {t:T0, correct:false, diff:2, qid:'a', error:'Conceptual'},
 {t:T0+1000, correct:true, hints:1, diff:2, qid:'b'},
 {t:T0+1*D, correct:true, diff:3, qid:'c'},
 {t:T0+4*D, correct:true, diff:3, qid:'d'},
];
const d4 = SZ.mastery(A, T0+4*D);
const A5 = A.concat([{t:T0+11*D, correct:true, diff:4, novel:true, qid:'e'}]);
const d11 = SZ.mastery(A5, T0+11*D);
const farm = SZ.mastery(Array.from({length:10},(_,i)=>({t:T0+i*1000,correct:true,hints:1,diff:1,qid:'f'+i})), T0+D/2);
const guess = SZ.mastery(Array.from({length:12},(_,i)=>({t:T0+i*D,correct:i%4==0,diff:3,qid:'g'+i})), T0+12*D);
let fails=0; const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m); if(!c)fails++;};
ok(d4.m===65, 'day4 '+JSON.stringify(d4));
ok(d11.m===77, 'day11 '+d11.m+' '+d11.why);
ok(farm.m===55, 'farmer '+farm.m+' raw '+farm.raw);
ok(guess.m<50, 'guesser '+guess.m);
ok(SZ.parseNum('2.5x10^-3')===0.0025 && SZ.parseNum('2.5 × 10^-3')===0.0025 && SZ.parseNum('3e8')===3e8 && isNaN(SZ.parseNum('abc')), 'parseNum');
ok(['100','107','1000','1050','2x100'].every((t,i)=>SZ.parseNum(t)===[100,107,1000,1050,200][i]), 'whole numbers starting with 10 are read as written');
ok(SZ.parseNum('10^3')===1000 && SZ.parseNum('10-3')===1e-3 && Math.abs(SZ.parseNum('2.5×10⁻³')-0.0025)<1e-15 && SZ.parseNum('-10^2')===-100, 'powers of ten, superscripts');
const s = SZ.srsUpdate(null,{correct:true},T0,T0+30*D); ok(Math.abs((s.due-T0)/D-1.05)<0.01,'srs step1 '+((s.due-T0)/D));
const s2 = SZ.srsUpdate({step:5,ease:1,due:T0},{correct:true},T0,T0+30*D); ok(Math.abs((s2.due-T0)/D-10)<0.01,'srs exam compression '+((s2.due-T0)/D));
const dg = SZ.diagnose({}, 2.5e-2, {expected:2.5e-3,tol:0.02}); ok(dg.error==='Powers of 10 or unit prefix','diag pow10');
const dg2 = SZ.diagnose({}, -5, {expected:5,tol:0.02}); ok(dg2.error==='Sign convention','diag sign');
process.exit(fails?1:0);
