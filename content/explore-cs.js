/* Interactive Computer Science explorers: change a control and the picture is worked out again with the same rules Python and MySQL use.
   Uses make() from explore-phy.js (SZXMAKE), the drawing helpers in fig-phy.js and the CS helpers in fig-cs.js (SZFIGCS). */
(function (root) {
  const G = root.SZFIG, H = root.SZFIGCS, make = root.SZXMAKE; if (!G || !H || !make) return;
  const { K, svg, ln, ar, pl, ci, rc, tx } = G;
  const { C, esc, mono, box, cells, table } = H;
  const nums = (a, b) => { const o = []; for (let i = a; i <= b; i++) o.push([String(i), String(i)]); return o; };

  /* ---------- 101 slicing, with Python's own rules for blanks, negatives and out-of-range values ---------- */
  const sliceIdx = (n, a, b, k) => {
    const lo = k > 0 ? 0 : -1, hi = k > 0 ? n : n - 1;
    const fix = (v, d) => { if (v === null) return d; if (v < 0) { v += n; if (v < lo) v = lo; } else if (v > hi) v = hi; return v; };
    const s = fix(a, k > 0 ? lo : hi), e = fix(b, k > 0 ? hi : lo), out = [];
    for (let i = s; k > 0 ? i < e : i > e; i += k) out.push(i);
    return { s, e, out };
  };
  make(101, { title: 'Slice a string', desc: 'Pick start, stop and step. Leave start or stop blank to see what Python fills in.',
    controls: [{ id: 'w', label: 'String', options: [['COMPUTER', '"COMPUTER"'], ['PYTHON', '"PYTHON"'], ['NOTEBOOK', '"NOTEBOOK"']], value: 'COMPUTER' },
      { id: 'a', label: 'start', options: [['b', '(blank)'], ...nums(-10, 10)], value: '2' }, { id: 'b', label: 'stop', options: [['b', '(blank)'], ...nums(-10, 10)], value: '6' },
      { id: 'k', label: 'step', options: [['1', '1'], ['2', '2'], ['3', '3'], ['-1', '−1'], ['-2', '−2'], ['-3', '−3']], value: '1' }],
    draw: ({ w, a, b, k }) => {
      const s = w.split(''), n = s.length, A = a === 'b' ? null : +a, B = b === 'b' ? null : +b, st = +k, { s: i0, e: i1, out } = sliceIdx(n, A, B, st);
      const x0 = 50, cw = 40, res = out.map(i => s[i]).join('');
      let g = tx(x0 - 8, 46, 'index', { a: 'end', z: 10.5, c: K.blue }) + tx(x0 - 8, 122, 'negative', { a: 'end', z: 10.5, c: K.red });
      s.forEach((c, i) => { g += mono(x0 + i * cw + cw / 2, 46, String(i), { a: 'middle', z: 12, c: K.blue }) + mono(x0 + i * cw + cw / 2, 122, String(i - n), { a: 'middle', z: 12, c: K.red }); });
      g += cells(x0, 58, s, { w: cw, h: 40, z: 16, hi: new Set(out) });
      out.forEach((i, j) => { g += ci(x0 + i * cw + cw / 2, 18, 9, { f: C.vio, c: 'none' }) + tx(x0 + i * cw + cw / 2, 22, String(j + 1), { z: 10, c: '#fff', b: 1 }); });
      const ex = `s[${A === null ? '' : A}:${B === null ? '' : B}:${st}]`;
      g += mono(x0, 160, ex, { z: 15, b: 1 }) + mono(x0 + ex.length * 9 + 10, 160, '-> ' + (res ? `'${res}'` : "''  (empty)"), { z: 15, b: 1, c: C.vio });
      const stopX = x0 + i1 * cw + (st > 0 ? 0 : cw);
      g += ln(stopX, 52, stopX, 104, { c: K.orange, w: 2.4, d: '5 4' }) + tx(stopX, 140, 'stop', { z: 10.5, c: K.orange });
      const blanks = (A === null ? ` A blank start means ${st > 0 ? 'the first character (0)' : 'the last character (' + (n - 1) + ')'}.` : '') + (B === null ? ` A blank stop means ${st > 0 ? 'go to the end' : 'go all the way to the first character'}.` : '');
      const info = `Python works out start = <b>${i0}</b> and stop = <b>${i1}</b> (never included), moving ${st > 0 ? 'right' : 'left'} by ${Math.abs(st)}.` + blanks +
        (out.length ? ` Indexes taken: <b>${out.join(', ')}</b> → <b>'${esc(res)}'</b>.` : ' Start is already past stop in that direction, so the result is an empty string. A slice never raises an error, even with out-of-range values.');
      return { svg: svg(Math.max(420, x0 + n * cw + 40), 176, g, 'String slice explorer'), info };
    } });

  /* ---------- 107 stack, step by step ---------- */
  const SCEN = {
    pp: { name: 'push and pop 10, 20, 30, 40', ops: [['push', 10], ['push', 20], ['push', 30], ['pop'], ['push', 40], ['pop'], ['pop'], ['pop'], ['pop']] },
    rev: { name: 'reverse "STACK"', ops: [['push', 'S'], ['push', 'T'], ['push', 'A'], ['push', 'C'], ['push', 'K'], ['pop'], ['pop'], ['pop'], ['pop'], ['pop']] },
    even: { name: 'push the even numbers of [7, 4, 9, 12, 6], then pop all', ops: [['skip', 7], ['push', 4], ['skip', 9], ['push', 12], ['push', 6], ['pop'], ['pop'], ['pop'], ['pop']] }
  };
  make(107, { title: 'Stack, one step at a time', desc: 'Pick a task and move the step slider. Watch the top of the stack.',
    controls: [{ id: 'sc', label: 'Task', options: Object.entries(SCEN).map(([k, v]) => [k, v.name]), value: 'pp' }, { id: 'k', label: 'Step', min: 0, max: 10, step: 1, value: 3 }],
    draw: ({ sc, k }) => {
      const ops = SCEN[sc].ops, n = Math.min(k, ops.length), st = [], out = []; let last = 'The stack starts empty: st = [ ].';
      for (let i = 0; i < n; i++) { const [o, v] = ops[i];
        if (o === 'push') { st.push(v); last = `st.append(${JSON.stringify(v)}) puts ${JSON.stringify(v)} on top.`; }
        else if (o === 'skip') last = `${v} is odd, so it is not pushed.`;
        else if (st.length) { const t = st.pop(); out.push(t); last = `st.pop() removes the top item ${JSON.stringify(t)} and returns it.`; }
        else { out.push('Underflow'); last = 'The stack is empty, so pop would fail: this is underflow. Check st == [ ] before popping.'; } }
      let g = tx(16, 20, 'Steps', { a: 'start', b: 1, z: 11.5 });
      ops.forEach(([o, v], i) => { const y = 38 + i * 19, txt = o === 'push' ? `push(${JSON.stringify(v)})` : o === 'skip' ? `skip ${v}` : 'pop()'; g += (i === n - 1 ? rc(12, y - 13, 120, 18, { rx: 4, f: C.py, c: 'none' }) : '') + mono(20, y, (i < n ? '✓ ' : '  ') + txt, { z: 11.5, c: i < n ? K.ink : K.gray }); });
      const sx = 170, base = 222; g += pl([[sx, 30], [sx, base], [sx + 80, base], [sx + 80, 30]], { c: K.ink, w: 2 });
      st.forEach((v, i) => { const y = base - 30 - i * 30; g += box(sx + 6, y, 68, 26, String(v), { m: 1, f: i === st.length - 1 ? C.pv : '#fff', c: i === st.length - 1 ? C.vio : K.gray }); });
      if (st.length) g += ar(sx + 128, base - 17 - (st.length - 1) * 30, sx + 86, base - 17 - (st.length - 1) * 30, { c: C.vio, s: 7 }) + tx(sx + 132, base - 13 - (st.length - 1) * 30, 'top', { a: 'start', z: 11, c: C.vio });
      else g += tx(sx + 40, base - 14, 'empty', { z: 11, c: K.gray });
      g += tx(310, 20, 'Popped, in order', { a: 'start', b: 1, z: 11.5 }) + (out.length ? cells(310, 30, out.map(String).map(t => t === 'Underflow' ? '!' : t), { w: 34, h: 28, z: 12 }) : tx(310, 50, '(nothing yet)', { a: 'start', z: 11, c: K.gray }));
      if (sc === 'rev' && out.length === 5) g += tx(310, 82, 'KCATS: the word is reversed', { a: 'start', z: 11, c: C.vio });
      g += mono(310, 120, 'st = ' + JSON.stringify(st).replace(/,/g, ', '), { z: 11.5 });
      return { svg: svg(520, 236, g, 'Stack step by step'), info: `Step ${n} of ${ops.length}. ${last}` + (k > ops.length ? ' (The task has finished.)' : '') };
    } });

  /* ---------- 108 topology: what a broken cable does ---------- */
  make(108, { title: 'Break a cable', desc: 'Choose a topology and what fails. Grey computers can no longer reach the server.',
    controls: [{ id: 't', label: 'Topology', options: [['bus', 'Bus'], ['star', 'Star'], ['tree', 'Tree']], value: 'star' }, { id: 'f', label: 'What fails', options: [['none', 'nothing'], ['leaf', 'the cable to computer C'], ['core', 'the backbone cable / central device']], value: 'leaf' }],
    draw: ({ t, f }) => {
      let g = ''; const down = new Set(); const pc = (x, y, name, off) => rc(x - 15, y - 11, 30, 20, { rx: 2, f: off ? '#eef1f4' : C.pb, c: off ? '#c4ccd4' : K.blue, w: 1.3 }) + tx(x, y + 4, name, { z: 10.5, b: 1, c: off ? K.gray : K.ink });
      const cut = (x, y) => ln(x - 6, y - 6, x + 6, y + 6, { c: K.red, w: 3 }) + ln(x + 6, y - 6, x - 6, y + 6, { c: K.red, w: 3 });
      if (t === 'bus') {
        const xs = [60, 140, 220, 300, 380], names = ['S', 'A', 'B', 'C', 'D'];
        if (f === 'leaf') down.add('C'); if (f === 'core') ['A', 'B', 'C', 'D'].forEach(n => down.add(n));
        g += ln(30, 110, 410, 110, { w: 3.5, c: f === 'core' ? '#c4ccd4' : K.ink }) + rc(24, 103, 6, 14, { f: K.ink, c: 'none' }) + rc(410, 103, 6, 14, { f: K.ink, c: 'none' });
        xs.forEach((x, i) => { const up = i % 2 === 0, y = up ? 60 : 160; g += ln(x, 110, x, up ? 71 : 149, { c: down.has(names[i]) ? '#c4ccd4' : K.gray }) + pc(x, y, names[i], down.has(names[i])); });
        if (f === 'leaf') g += cut(300, 130); if (f === 'core') g += cut(100, 110);
      } else if (t === 'star') {
        const cx = 220, cy = 100, names = ['S', 'A', 'B', 'C', 'D', 'E'];
        if (f === 'leaf') down.add('C'); if (f === 'core') names.forEach(n => n !== 'S' && down.add(n));
        names.forEach((nm, i) => { const a = -Math.PI / 2 + i * Math.PI / 3, x = cx + 150 * Math.cos(a), y = cy + 80 * Math.sin(a); g += ln(cx, cy, x, y, { c: down.has(nm) || f === 'core' ? '#c4ccd4' : K.gray }) + pc(x, y, nm, down.has(nm)); if (f === 'leaf' && nm === 'C') g += cut((cx + x) / 2, (cy + y) / 2); });
        g += rc(cx - 24, cy - 12, 48, 24, { rx: 4, f: f === 'core' ? C.pr : C.pv, c: f === 'core' ? K.red : C.vio }) + tx(cx, cy + 4, 'switch', { z: 10 });
      } else {
        if (f === 'leaf') down.add('C'); if (f === 'core') ['D', 'E', 'F'].forEach(n => down.add(n));
        g += ln(60, 50, 380, 50, { w: 3.5 }) + pc(60, 26, 'S', false) + ln(60, 37, 60, 50, { c: K.gray });
        [[140, ['A', 'B', 'C']], [300, ['D', 'E', 'F']]].forEach(([x, ns], j) => { const off = j === 1 && f === 'core'; g += ln(x, 50, x, 92, { c: off ? '#c4ccd4' : K.gray }) + rc(x - 22, 92, 44, 20, { rx: 3, f: C.pv, c: C.vio }) + tx(x, 106, 'hub', { z: 9.5 });
          ns.forEach((nm, i) => { const px = x - 55 + i * 55; g += ln(x, 112, px, 160, { c: down.has(nm) ? '#c4ccd4' : K.gray }) + pc(px, 172, nm, down.has(nm)); if (f === 'leaf' && nm === 'C') g += cut((x + px) / 2, 136); }); });
        if (f === 'core') g += cut(220, 50);
      }
      const lost = [...down].sort();
      const why = { bus: { none: 'All computers share one backbone cable.', leaf: 'Only C is cut off; the backbone still carries data for the rest.', core: 'A break in the backbone stops the whole bus: data cannot get past the break and the cable is no longer properly terminated.' },
        star: { none: 'Every computer has its own cable to the central switch.', leaf: 'Only C is cut off. This is why faults are easy to find in a star.', core: 'If the central switch or hub fails, nothing can talk to anything: the centre is the weak point.' },
        tree: { none: 'Star groups hang from one backbone.', leaf: 'Only C is cut off; its group still works.', core: 'A break in the backbone cuts off the whole group D, E, F from the server.' } }[t][f];
      return { svg: svg(440, 200, g, 'Topology fault explorer'), info: (lost.length ? `Cut off from the server S: <b>${lost.join(', ')}</b>. ` : 'Everyone can reach the server S. ') + why };
    } });

  /* ---------- 111 GROUP BY and HAVING ---------- */
  const EMP = [['Anu', 'Sales', 'Delhi', 30], ['Ravi', 'HR', 'Chennai', 25], ['Sara', 'Sales', 'Chennai', 40], ['Tom', 'IT', 'Delhi', 35], ['Uma', 'HR', 'Delhi', 45], ['Vik', 'Sales', 'Pune', 20], ['Zoya', 'IT', 'Chennai', 50], ['Kiran', 'Sales', 'Delhi', 25]];
  const AGG = { count: ['COUNT(*)', v => v.length], sum: ['SUM(sal)', v => v.reduce((a, b) => a + b, 0)], avg: ['AVG(sal)', v => v.reduce((a, b) => a + b, 0) / v.length], max: ['MAX(sal)', v => Math.max(...v)], min: ['MIN(sal)', v => Math.min(...v)] };
  const HAV = { none: ['', () => true], c1: ['COUNT(*) > 1', v => v.length > 1], c2: ['COUNT(*) > 2', v => v.length > 2], s80: ['SUM(sal) > 80', v => AGG.sum[1](v) > 80], a30: ['AVG(sal) > 30', v => AGG.avg[1](v) > 30], m45: ['MAX(sal) >= 45', v => Math.max(...v) >= 45] };
  const fmt = v => Number.isInteger(v) ? String(v) : v.toFixed(2);
  make(111, { title: 'GROUP BY and HAVING', desc: 'Group the EMP rows, choose an aggregate, then filter the groups.',
    controls: [{ id: 'gb', label: 'GROUP BY', options: [['1', 'dept'], ['2', 'city']], value: '1' }, { id: 'ag', label: 'Aggregate', options: Object.entries(AGG).map(([k, v]) => [k, v[0]]), value: 'sum' }, { id: 'hv', label: 'HAVING', options: Object.entries(HAV).map(([k, v]) => [k, v[0] || '(none)']), value: 'c2' }],
    draw: ({ gb, ag, hv }) => {
      const c = +gb, col = c === 1 ? 'dept' : 'city', rows = EMP.slice().sort((a, b) => a[c].localeCompare(b[c]) || a[0].localeCompare(b[0])), groups = [...new Set(rows.map(r => r[c]))];
      const pal = [K.blue, C.vio, K.green, K.orange];
      let g = tx(16, 18, 'EMP (sal in thousands), sorted into groups', { a: 'start', b: 1, z: 11 }) + table(16, 26, [['name', 58], ['dept', 56], ['city', 70], ['sal', 40]], rows.map(r => [r[0], r[1], r[2], String(r[3])]), { mono: 1, z: 11.5, rh: 21 });
      rows.forEach((r, i) => { g += rc(244, 26 + (i + 1) * 21 + 1, 6, 19, { f: pal[groups.indexOf(r[c])], c: 'none' }); });
      const [an, af] = AGG[ag], [hn, hf] = HAV[hv];
      const q = [`SELECT ${col}, ${an}`, `FROM EMP GROUP BY ${col}`].concat(hn ? [`HAVING ${hn};`] : []); if (!hn) q[1] += ';';
      q.forEach((l, i) => { g += mono(270, 18 + i * 15, l, { z: 11, b: 1, c: i === 2 ? K.orange : K.ink }); });
      const res = groups.map(gr => { const v = rows.filter(r => r[c] === gr).map(r => r[3]); return [gr, fmt(af(v)), hf(v)]; });
      const y0 = 26 + q.length * 15; g += table(270, y0, [[col, 80], [an, 90]], res.map(r => [r[0], r[1]]), { mono: 1, z: 11.5, rh: 21, strike: new Set(res.map((r, i) => r[2] ? -1 : i)) });
      res.forEach((r, i) => { g += rc(264, y0 + (i + 1) * 21 + 1, 5, 19, { f: pal[i], c: 'none' }); if (!r[2]) g += ln(276, y0 + (i + 1.5) * 21, 434, y0 + (i + 1.5) * 21, { c: K.red, w: 1.4 }); });
      const kept = res.filter(r => r[2]);
      const info = `${groups.length} groups by ${col}. ${an} gives one value per group.` + (hn ? ` HAVING ${hn} keeps <b>${kept.length}</b> of them${kept.length ? ': ' + kept.map(r => `${r[0]} (${r[1]})`).join(', ') : ''}. A WHERE clause could not do this, because it runs before the groups exist.` : ' With no HAVING, every group appears.') + (ag === 'avg' ? ' MySQL prints AVG with four decimals, e.g. 28.7500.' : '') + ' Without ORDER BY the order of the groups is not fixed.';
      return { svg: svg(450, 226, g, 'GROUP BY explorer'), info };
    } });
})(typeof window !== 'undefined' ? window : globalThis);
