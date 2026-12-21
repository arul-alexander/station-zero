/* Every numerical question, 40 number sets each: the answer the app shows must be accepted when typed back, in each of the
   ways a student writes it (107, 1.07e2, 1.07x10^2, 1.07×10²). Caught in Dec 2026: 100 was read as 10^0 and marked wrong.
   Run: node tests/answers.test.js "$PWD" */
const fs = require('fs'), path = require('path'), vm = require('vm');
const root = process.argv[2] || path.join(__dirname, '..');
const g = { console, Math, Date, JSON }; g.window = g; g.globalThis = g; g.document = { addEventListener() {}, createElement: () => ({}) }; vm.createContext(g);
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
for (const f of [...html.matchAll(/<script src="([^"]+)"/g)].map(m => m[1]).filter(f => f === 'engine.js' || f.startsWith('content/'))) vm.runInContext(fs.readFileSync(path.join(root, f), 'utf8'), g, { filename: f });
const { SZ, SZQ } = g; let fails = 0, checked = 0, templates = 0;
const ok = (c, m) => { if (!c) { fails++; if (fails <= 25) console.log('FAIL ' + m); } };
const sup = n => String(n).replace(/[-0-9]/g, c => '⁻⁰¹²³⁴⁵⁶⁷⁸⁹'['-0123456789'.indexOf(c)]);
for (const q of SZQ) {
  if (q.gen(SZ.rng(1)).ans === undefined) continue; templates++;
  for (let s = 1; s <= (q.pyq ? 1 : 40); s++) {
    const v = q.gen(SZ.rng(s * 7919)), tol = v.tol || 0.02, exact = q.ch > 300;
    ok(isFinite(v.ans), q.id + ' has no finite answer');
    const forms = [String(v.ans)];
    if (!exact) { const p = v.ans.toPrecision(4), e = v.ans.toExponential(3), m = e.match(/^(.*)e([+-]\d+)$/); forms.push(p, String(+p), e, `${m[1]}x10^${+m[2]}`, `${m[1]} × 10${sup(+m[2])}`); }
    if (v.show && /^[−-]?\d+(\/\d+)?$/.test(v.show)) forms.push(v.show);
    for (const t of forms) { checked++; ok(SZ.close(SZ.parseNum(t), v.ans, tol), `${q.id} seed ${s}: typed ${t}, read as ${SZ.parseNum(t)}, answer ${v.ans}`); }
    if (v.unit && v.unit !== 'none') ok(v.units.includes(v.unit), q.id + ' right unit is not in the list');
    if (v.fopts) ok(new Set(v.fopts).size === v.fopts.length, q.id + ' has duplicate formula options');
  }
}
console.log(`numerical templates ${templates}, typed answers checked ${checked}, failures ${fails}`);
process.exit(fails ? 1 : 0);
