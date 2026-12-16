/* Computer Science diagrams for the review notes, chapters 101-113. Drawn in code as SVG with the shared helpers from fig-phy.js.
   SZF['ch:leaf'] = [{ svg, cap }]. Every Python output shown here was checked by running the code. */
(function (root) {
  const G = root.SZFIG; if (!G) return;
  const F = root.SZF = root.SZF || {};
  const { K, P, svg, ln, ar, pl, pg, pa, ci, rc, tx, lab } = G;
  const add = (keys, w, h, body, cap) => { const f = { svg: svg(w, h, body, cap), cap }; (Array.isArray(keys) ? keys : [keys]).forEach(k => { (F[k] = F[k] || []).push(f); }); };
  const C = { ...K, vio: '#6d3fd8', pv: '#f1ecfb', pb: '#eaf2fb', pgr: '#e7f5ec', py: '#fff4d6', pr: '#fdeaea', row: '#f4f7fa' };
  const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  /* monospace text for code and values; keeps spaces */
  const mono = (x, y, s, o = {}) => `<text x="${P(x)}" y="${P(y)}" fill="${o.c || K.ink}" font-size="${o.z || 12.5}" text-anchor="${o.a || 'start'}" font-family="ui-monospace,Consolas,Menlo,monospace" ${o.b ? 'font-weight="700"' : ''} style="white-space:pre" xml:space="preserve">${esc(s)}</text>`;
  const code = (x, y, lines, o = {}) => { const lh = o.lh || 17, w = o.w || 200, h = lines.length * lh + 12; return rc(x, y, w, h, { rx: 6, f: o.f || '#f6f8fb', c: o.bc || '#c9d4df', w: 1 }) + lines.map((s, i) => mono(x + 10, y + 19 + i * lh, s, { z: o.z || 12, c: o.c })).join(''); };
  const box = (x, y, w, h, t, o = {}) => rc(x, y, w, h, { rx: o.rx === undefined ? 7 : o.rx, f: o.f || '#fff', c: o.c || K.gray, w: o.w || 1.2, d: o.d }) + (Array.isArray(t) ? t : [t]).map((s, i, a) => (o.m ? mono(x + w / 2, y + h / 2 + 4.5 + (i - (a.length - 1) / 2) * 15, s, { a: 'middle', z: o.z || 12, b: o.b, c: o.tc }) : tx(x + w / 2, y + h / 2 + 4.5 + (i - (a.length - 1) / 2) * 15, s, { z: o.z || 12, b: o.b, c: o.tc }))).join('');
  const flow = (x1, y1, x2, y2, t, o = {}) => ar(x1, y1, x2, y2, { c: o.c || K.gray, s: 7, w: o.w || 1.4 }) + (t ? tx((x1 + x2) / 2 + (o.dx || 0), (y1 + y2) / 2 + (o.dy === undefined ? -6 : o.dy), t, { z: o.z || 10.5, c: o.tc || K.ink, a: o.a }) : '');
  /* row of cells, e.g. characters of a string; hi = set of indexes to shade */
  const cells = (x, y, vals, o = {}) => { const w = o.w || 34, h = o.h || 32; return vals.map((v, i) => rc(x + i * w, y, w, h, { f: o.hi && o.hi.has(i) ? (o.hf || C.pv) : '#fff', c: K.ink, w: 1.1 }) + mono(x + i * w + w / 2, y + h / 2 + 5, v, { a: 'middle', z: o.z || 15, b: 1, c: o.hi && o.hi.has(i) ? (o.hc || C.vio) : K.ink })).join(''); };
  /* table: cols [[title, width]], rows [[...]], o.hl = row indexes to highlight, o.mono = monospace cells */
  const table = (x, y, cols, rows, o = {}) => { const rh = o.rh || 22, W = cols.reduce((a, c) => a + c[1], 0); let s = rc(x, y, W, rh, { f: o.hf || C.pv, c: 'none' }); let cx = x;
    cols.forEach(([t, w]) => { s += tx(cx + 7, y + rh / 2 + 4.5, t, { a: 'start', b: 1, z: o.hz || 11.5 }); cx += w; });
    rows.forEach((r, i) => { const yy = y + (i + 1) * rh; s += rc(x, yy, W, rh, { f: o.hl && o.hl.has(i) ? (o.hlf || C.py) : (i % 2 ? '#fff' : C.row), c: 'none' }); let xx = x;
      r.forEach((t, j) => { s += (o.mono && o.mono !== 'head' ? mono(xx + 7, yy + rh / 2 + 4.5, t, { z: o.z || 11.5, c: o.strike && o.strike.has(i) ? K.gray : K.ink }) : tx(xx + 7, yy + rh / 2 + 4.5, t, { a: 'start', z: o.z || 11.5, c: o.strike && o.strike.has(i) ? K.gray : K.ink })); xx += cols[j][1]; }); });
    return s + rc(x, y, W, rh * (rows.length + 1), { c: '#c9d4df', w: 1 }); };
  const tick = (x, y, ok) => ok ? pl([[x - 5, y], [x - 1, y + 4], [x + 6, y - 5]], { c: K.green, w: 2.2 }) : ln(x - 4, y - 4, x + 4, y + 4, { c: K.red, w: 2.2 }) + ln(x + 4, y - 4, x - 4, y + 4, { c: K.red, w: 2.2 });

  root.SZFIGCS = { C, esc, mono, code, box, flow, cells, table, tick };

  /* ---------- 101 Python revision ---------- */
  (() => { /* slicing ruler */
    const s = 'COMPUTER'.split(''), x0 = 70, w = 40;
    let b = tx(x0 - 10, 40, 'index', { a: 'end', z: 11, c: K.blue }) + tx(x0 - 10, 114, 'negative', { a: 'end', z: 11, c: K.red });
    s.forEach((c, i) => { b += mono(x0 + i * w + w / 2, 40, String(i), { a: 'middle', z: 12, c: K.blue }) + mono(x0 + i * w + w / 2, 114, String(i - 8), { a: 'middle', z: 12, c: K.red }); });
    b += cells(x0, 56, s, { w, h: 36, hi: new Set([2, 3, 4, 5]) });
    b += ln(x0 + 2 * w, 50, x0 + 2 * w, 100, { c: C.vio, w: 2.4 }) + ln(x0 + 6 * w, 50, x0 + 6 * w, 100, { c: C.vio, w: 2.4, d: '5 4' });
    b += tx(x0 + 2 * w, 132, 'start 2: included', { c: C.vio, z: 11 }) + tx(x0 + 6 * w + 4, 132, 'stop 6: NOT included', { c: C.vio, z: 11 });
    const ex = [['s[2:6]', "'MPUT'"], ['s[-6:-2]', "'MPUT'"], ['s[1:7:2]', "'OPT'  (index 1, 3, 5)"], ['s[-3:]', "'TER'"], ['s[::-1]', "'RETUPMOC'"]];
    ex.forEach(([a, r], i) => { b += mono(60, 162 + i * 19, a, { z: 12.5, b: 1 }) + mono(160, 162 + i * 19, '-> ' + r, { z: 12.5 }); });
    b += mono(28, 20, 's = "COMPUTER"', { z: 12.5, b: 1 });
    add('101:slicing', 420, 252, b, 'Slicing s[start:stop:step]. Each character has a positive index from the left (starting at 0) and a negative index from the right (starting at −1). The slice includes start and stops just before stop, so s[2:6] gives four characters.');
  })();
  (() => { /* split and join */
    let b = box(14, 40, 150, 36, '"board exam ready"', { m: 1, z: 11.5 }) + flow(164, 58, 214, 58, '.split()', { z: 11, dy: -8 });
    b += ['board', 'exam', 'ready'].map((t, i) => box(218 + i * 64, 40, 60, 36, `'${t}'`, { m: 1, z: 11, f: C.pv, c: C.vio })).join('') + tx(314, 32, 'a list of 3 strings', { z: 10.5, c: C.vio });
    b += flow(314, 76, 314, 112, '"-".join(words)', { a: 'start', dx: 8, dy: 4, z: 11 }) + box(234, 116, 160, 34, '"board-exam-ready"', { m: 1, z: 11.5 });
    b += code(14, 98, ['s.upper()  -> new string', 's.find("x") -> -1', 's  stays the same'], { w: 200, z: 11 });
    b += tx(210, 180, 'String methods return a NEW value.', { z: 11 }) + tx(210, 196, 'The original string never changes (strings are immutable).', { z: 11 });
    add('101:str-methods', 420, 208, b, 'split() breaks a string into a list of words; glue.join(list) puts the pieces back together with the glue between them. Methods such as upper() and replace() return a new string, so s itself is unchanged unless you assign the result back.');
  })();
  (() => { /* aliasing vs copy */
    const lst = (x, y, v, hi) => cells(x, y, v, { w: 30, h: 28, z: 13, hi: hi ? new Set([v.length - 1]) : null, hf: C.py, hc: K.orange });
    const name = (x, y, t) => box(x, y, 34, 26, t, { m: 1, b: 1, f: C.pb, c: K.blue });
    let b = mono(16, 22, 'a = [1, 2, 3]   b = a   c = a[:]   b.append(4)', { z: 12, b: 1 });
    b += name(20, 52, 'a') + name(20, 100, 'b') + ar(54, 65, 150, 84, { c: K.blue, s: 7 }) + ar(54, 113, 150, 96, { c: K.blue, s: 7 }) + lst(154, 76, ['1', '2', '3', '4'], 1);
    b += name(20, 160, 'c') + ar(54, 173, 150, 173, { c: K.blue, s: 7 }) + lst(154, 159, ['1', '2', '3']);
    b += tx(290, 92, 'ONE list, two names', { a: 'start', z: 11.5, b: 1 }) + tx(290, 108, 'a and b both show [1, 2, 3, 4]', { a: 'start', z: 11 });
    b += tx(260, 172, 'a separate copy', { a: 'start', z: 11.5, b: 1 }) + tx(260, 188, 'c stays [1, 2, 3]', { a: 'start', z: 11 });
    add(['101:list-alias', '101:mutability'], 470, 206, b, 'b = a does not copy anything: it puts a second name on the same list, so b.append(4) shows up through a as well. A slice a[:] (or list(a), or a.copy()) builds a new list, so c is not affected.');
  })();
  (() => { /* list methods */
    const rows = [['L.append([1, 2])', '[10, 20, [1, 2]]', '3'], ['L.extend([1, 2])', '[10, 20, 1, 2]', '4'], ['L.insert(1, 15)', '[10, 15, 20]', '3'], ['x = L.pop()', '[10]      x = 20', '1'], ['L.pop(0)', '[20]', '1']];
    let b = mono(14, 22, 'Each line starts again from L = [10, 20]', { z: 12, b: 1 });
    b += table(14, 34, [['call', 150], ['L after the call', 190], ['len(L)', 60]], rows, { mono: 1, hl: new Set([0]) });
    b += tx(214, 186, 'append adds ONE item (even a whole list); extend adds each item.', { z: 11 });
    add('101:list-methods', 428, 198, b, 'The common list methods, each applied to L = [10, 20]. append puts its argument in as a single item, so the length grows by one even for a list; extend adds the items one by one. pop() removes and returns the last item, pop(0) the first.');
  })();
  (() => { /* tuple with list inside */
    let b = mono(16, 22, 't = (1, [2, 3])', { z: 12.5, b: 1 });
    b += rc(30, 40, 170, 56, { rx: 10, f: '#fff', c: K.ink, w: 2 }) + tx(115, 34 + 74, 'tuple: sealed', { z: 10.5, c: K.gray });
    b += box(42, 52, 40, 32, '1', { m: 1, z: 14 }) + box(94, 52, 96, 32, '[2, 3, 4]', { m: 1, z: 12, f: C.py, c: K.orange });
    b += code(220, 34, ['t[1].append(4)  # OK', 't[0] = 5        # TypeError', 's = "cat"; s[0] = "b"  # TypeError'], { w: 252, z: 11 });
    b += table(30, 122, [['mutable (change in place)', 190], ['immutable (any change = new object)', 250]], [['list, dict', 'int, float, str, tuple']], { z: 12 });
    add('101:mutability', 480, 180, b, 'Lists and dictionaries can be changed in place; numbers, strings and tuples cannot. A tuple holding a list cannot have its slots replaced, but the list inside it can still be changed.');
  })();
  (() => { /* dictionary counting */
    let b = code(14, 14, ['d = {}', 'for ch in "banana":', '    d[ch] = d.get(ch, 0) + 1', 'print(d, len(d))'], { w: 250, z: 11.5 });
    const keys = [['b', 1], ['a', 3], ['n', 2]];
    keys.forEach(([k, v], i) => { const y = 108 + i * 34; b += box(30, y, 50, 28, `'${k}'`, { m: 1, f: C.pb, c: K.blue }) + ar(80, y + 14, 120, y + 14, { c: K.gray, s: 6 }) + box(122, y, 40, 28, String(v), { m: 1, f: C.pv, c: C.vio }); });
    b += tx(55, 100, 'key', { z: 10.5, c: K.blue }) + tx(142, 100, 'value', { z: 10.5, c: C.vio });
    b += tx(290, 40, 'Output', { a: 'start', b: 1, z: 11.5 }) + mono(290, 60, "{'b': 1, 'a': 3, 'n': 2} 3", { z: 11.5 });
    b += tx(290, 120, 'get(ch, 0): 0 if the key is new', { a: 'start', z: 11 }) + tx(290, 138, 'd[ch] = ... : new key adds a pair,', { a: 'start', z: 11 }) + tx(290, 154, 'old key replaces the value', { a: 'start', z: 11 }) + tx(290, 178, 'len(d) = number of KEYS (3), not letters (6)', { a: 'start', z: 11, c: K.red });
    add('101:dict', 500, 214, b, 'Counting with a dictionary. d.get(ch, 0) gives 0 for a key not seen yet, so the first "a" stores 1 and later ones add 1. A dictionary keeps one pair per key, so len(d) is 3.');
  })();
  (() => { /* floor division and remainder */
    const X = v => 40 + (v + 5) * 36;
    let b = ln(X(-5), 60, X(2), 60, { c: K.ink, w: 1.4 });
    for (let v = -5; v <= 2; v++) b += ln(X(v), 55, X(v), 65, { w: 1.2 }) + mono(X(v), 82, String(v), { a: 'middle', z: 12 });
    b += ci(X(-3.5), 60, 5, { f: K.red, c: 'none' }) + tx(X(-3.5), 44, '−7 / 2 = −3.5', { z: 11, c: K.red }) + ar(X(-3.5) - 3, 60, X(-4) + 5, 60, { c: C.vio, s: 7, w: 2 }) + ci(X(-4), 60, 5, { f: C.vio, c: 'none' }) + tx(X(-4), 100, '−7 // 2 = −4', { z: 11.5, b: 1, c: C.vio });
    b += tx(X(-0.5), 30, 'floor = round DOWN (to the left)', { z: 11 });
    b += rc(16, 122, 17 * 16, 22, { f: C.row, c: 'none' }); for (let i = 0; i < 17; i++) b += rc(16 + i * 16, 122, 16, 22, { f: i < 15 ? (Math.floor(i / 5) % 2 ? C.vio : K.blue) : K.orange, c: '#fff', w: 1.5 });
    b += tx(16 + 7.5 * 16, 160, '17 = 5 × 3 + 2', { z: 12, b: 1 }) + tx(16 + 7.5 * 16, 176, 'three full fives, 2 left over', { z: 10.5 });
    b += code(306, 112, ['17 // 5 -> 3', '17 % 5  -> 2', '17 / 5  -> 3.4', '-7 % 2  -> 1', '2 ** 3  -> 8'], { w: 140, z: 11.5 });
    add('101:operators', 460, 214, b, '// is floor division: it rounds down to the next whole number on the left, so −7 // 2 is −4, not −3. % gives the remainder, and / always gives a float.');
  })();
  (() => { /* range and random number lines */
    const line = (y, lo, hi, on, open, label, X0 = 172, s = 23) => { const X = v => X0 + (v - lo) * s; let b = ln(X(lo) - 10, y, X(hi) + 10, y, { c: K.gray, w: 1.2 });
      for (let v = lo; v <= hi; v++) b += ln(X(v), y - 4, X(v), y + 4, { c: K.gray, w: 1 }) + mono(X(v), y + 18, String(v), { a: 'middle', z: 10.5, c: K.gray });
      on.forEach(v => { b += ci(X(v), y, 6, { f: C.vio, c: 'none' }); }); open.forEach(v => { b += ci(X(v), y, 6, { f: '#fff', c: K.red, w: 2 }); });
      return b + mono(16, y + 4, label, { z: 12, b: 1 }); };
    let b = line(36, 0, 11, [1, 4, 7], [10], 'range(1, 10, 3)') + tx(446, 40, 'stop 10 is left out', { a: 'start', z: 10.5, c: K.red });
    b += line(90, 0, 11, [1, 2, 3, 4, 5, 6], [], 'randint(1, 6)') + tx(446, 94, 'both ends included', { a: 'start', z: 10.5, c: C.vio });
    b += line(144, 0, 11, [2, 4, 6, 8], [10], 'randrange(2, 10, 2)');
    b += mono(16, 196, 'random()  -> 0 <= x < 1  (a float, never 1)', { z: 12 });
    add(['101:loops', '101:random'], 560, 210, b, 'Which values each call can give. range and randrange stop BEFORE the stop value; randint is the exception and includes both ends. Filled dots are possible values, a ring is the stop value that is never reached.');
  })();
  (() => { /* loop else flow */
    let b = box(150, 10, 150, 30, 'for x in L:', { m: 1 }) + flow(225, 40, 225, 62) + box(150, 64, 150, 30, 'if found: break', { m: 1, z: 11.5 });
    b += flow(300, 79, 360, 79, 'break', { z: 10.5 }) + box(362, 64, 108, 30, 'skip else', { f: C.pr, c: K.red });
    b += pa('M150,79 L110,79 L110,25 L150,25', { c: K.gray, w: 1.3 }) + tx(104, 54, 'next item', { a: 'end', z: 10.5 });
    b += flow(225, 94, 225, 124, 'no break, items finished', { a: 'start', dx: 6, dy: 4 }) + box(150, 126, 150, 30, 'else: runs', { m: 1, f: C.pgr, c: K.green });
    add('101:loops', 480, 166, b, 'The else of a loop runs only when the loop ends normally, after the last item. A break jumps past it. That makes it the "searched everything, found nothing" branch.');
  })();

  /* ---------- 102 Functions ---------- */
  (() => { /* scope frames */
    let b = rc(14, 14, 200, 150, { rx: 10, f: C.pb, c: K.blue, w: 1.4 }) + tx(24, 32, 'global frame', { a: 'start', b: 1, z: 11.5, c: K.blue }) + box(30, 44, 70, 28, 'x = 10', { m: 1 });
    b += rc(30, 86, 170, 66, { rx: 8, f: '#fff', c: K.gray }) + tx(38, 102, 'f() local frame', { a: 'start', z: 10.5, c: K.gray }) + box(44, 112, 70, 28, 'x = 5', { m: 1, f: C.py, c: K.orange });
    b += tx(124, 130, 'new local x', { a: 'start', z: 10.5 });
    b += code(234, 14, ['x = 10', 'def f():', '    x = 5', 'f(); print(x)  # 10'], { w: 196, z: 11.5 });
    b += code(234, 104, ['def g():', '    global x', '    x = 5', 'g(); print(x)  # 5'], { w: 196, z: 11.5 });
    b += tx(220, 206, 'Without global, assigning inside a function makes a local variable.', { z: 11 });
    add(['102:scope', '102:func-errors'], 440, 216, b, 'Each call gets its own local frame. Assigning to x inside f creates a local x, and the global x stays 10. Only a global declaration lets the function change the outer variable; using x = x + 1 without it raises UnboundLocalError.');
  })();
  (() => { /* argument matching */
    let b = mono(30, 30, 'def f(a, b=2, c=3):', { z: 13, b: 1 }) + mono(30, 150, 'f(5, c=9)', { z: 13, b: 1 });
    b += ar(46, 136, 76, 40, { c: K.blue, s: 7 }) + tx(56, 96, 'by position', { z: 10.5, c: K.blue, a: 'end' });
    b += ar(70, 136, 138, 40, { c: C.vio, s: 7 }) + tx(112, 100, 'by name', { z: 10.5, c: C.vio, a: 'start' });
    b += tx(250, 30, 'Result inside f', { a: 'start', b: 1, z: 11.5 }) + table(250, 40, [['param', 60], ['value', 50], ['from', 110]], [['a', '5', 'position'], ['b', '2', 'default'], ['c', '9', 'keyword']], { z: 11.5 });
    b += tx(16, 186, 'Rules: positional arguments first; parameters with defaults come after those without.', { a: 'start', z: 11 });
    add(['102:default-args', '102:keyword-args'], 470, 198, b, 'How a call is matched to the header. Positional arguments fill parameters left to right, keyword arguments fill them by name, and any parameter still empty takes its default. A default is used only when the call gives nothing for it.');
  })();
  (() => { /* passing a list and a number */
    let b = code(14, 14, ['def f(L, n):', '    L.append(n)', '    n = n + 10', 'A = [1]; k = 5', 'f(A, k)', 'print(A, k)  # [1, 5] 5'], { w: 210, z: 11.5 });
    b += box(250, 26, 50, 26, 'A', { m: 1, f: C.pb, c: K.blue }) + box(250, 74, 50, 26, 'L', { m: 1, f: C.py, c: K.orange }) + ar(300, 39, 350, 56, { c: K.gray, s: 6 }) + ar(300, 87, 350, 68, { c: K.gray, s: 6 }) + cells(354, 48, ['1', '5'], { w: 30, h: 26, z: 13, hi: new Set([1]), hf: C.py, hc: K.orange });
    b += tx(354, 92, 'same list object', { a: 'start', z: 10.5 });
    b += box(250, 122, 50, 26, 'k', { m: 1, f: C.pb, c: K.blue }) + box(310, 122, 34, 26, '5', { m: 1 }) + box(250, 160, 50, 26, 'n', { m: 1, f: C.py, c: K.orange }) + box(310, 160, 34, 26, '15', { m: 1 });
    b += tx(354, 140, 'n = n + 10 makes n point to', { a: 'start', z: 10.5 }) + tx(354, 154, 'a new number; k is still 5', { a: 'start', z: 10.5 });
    add('102:mutable-args', 500, 200, b, 'A list argument is the same object inside the function, so append changes it for the caller too. A number is immutable: n = n + 10 makes the local name n point to a new value and leaves the caller\'s k alone.');
  })();
  (() => { /* evaluation order of nested calls */
    let b = code(14, 14, ['def sq(x): return x * x', 'def add(a, b): return a + b', 'print(add(2, sq(3)))'], { w: 240, z: 11.5 });
    b += box(30, 96, 90, 30, 'sq(3)', { m: 1, f: C.py, c: K.orange }) + flow(120, 111, 170, 111, '1st') + box(172, 96, 50, 30, '9', { m: 1 });
    b += box(30, 140, 130, 30, 'add(2, 9)', { m: 1, f: C.pv, c: C.vio }) + flow(160, 155, 210, 155, '2nd') + box(212, 140, 50, 30, '11', { m: 1 });
    b += box(30, 184, 130, 30, 'print(11)', { m: 1 }) + flow(160, 199, 210, 199, '3rd') + tx(214, 203, 'shows 11', { a: 'start', z: 11 });
    b += tx(290, 110, 'Inner brackets first,', { a: 'start', z: 11.5 }) + tx(290, 126, 'like in maths.', { a: 'start', z: 11.5 }) + tx(290, 160, 'print shows a value;', { a: 'start', z: 11.5 }) + tx(290, 176, 'return hands it back.', { a: 'start', z: 11.5 });
    add(['102:calls', '102:return'], 440, 222, b, 'Tracing a nested call. Every argument is worked out before the function receives it, so sq(3) runs first and add gets the number 9. A function with no return statement gives back None.');
  })();
  (() => { /* kinds of functions */
    let b = box(160, 12, 120, 30, 'functions', { b: 1, f: C.pv, c: C.vio });
    [['built-in', ['len(), print()', 'input(), int()'], 20], ['from a module', ['import math', 'math.sqrt(16)'], 160], ['user-defined', ['def area(l, b):', '    return l * b'], 300]].forEach(([t, ex, x]) => { b += ar(220, 42, x + 60, 64, { c: K.gray, s: 6 }) + box(x, 66, 120, 28, t, { b: 1 }) + code(x, 100, ex, { w: 120, z: 10.5 }); });
    b += tx(220, 172, 'header names = parameters    values in the call = arguments', { z: 11 });
    add(['102:func-types', '102:define'], 440, 184, b, 'The three kinds of function in the syllabus. Built-in functions are always available, module functions need an import first, and user-defined functions are written with def name(parameters): followed by an indented body.');
  })();

  /* ---------- 103 Exception handling ---------- */
  (() => { /* try flow */
    let b = box(150, 10, 160, 32, 'try: risky lines', { m: 1, z: 11.5, f: C.pb, c: K.blue }) + flow(230, 42, 230, 62) + pg([[230, 64], [290, 88], [230, 112], [170, 88]], { f: '#fff', c: K.gray, w: 1.2 }) + tx(230, 92, 'error?', { z: 11.5 });
    b += flow(170, 88, 110, 88, 'yes', { z: 10.5 }) + box(14, 72, 96, 32, 'except', { m: 1, f: C.pr, c: K.red }) + tx(62, 120, 'rest of try', { z: 10 }) + tx(62, 132, 'is skipped', { z: 10 });
    b += flow(290, 88, 350, 88, 'no', { z: 10.5 }) + box(352, 72, 96, 32, 'else', { m: 1, f: C.pgr, c: K.green });
    b += flow(62, 104, 200, 156) + flow(400, 104, 262, 156) + box(170, 158, 124, 32, 'finally', { m: 1, f: C.py, c: K.orange }) + tx(232, 206, 'always runs', { z: 10.5, c: K.orange });
    add('103:try-flow', 462, 214, b, 'The path through try, except, else and finally. At the first error the remaining lines of try are skipped and the matching except runs. else runs only if try finished with no error. finally runs in every case.');
  })();
  (() => { /* first matching except */
    let b = code(14, 14, ['try:', '    L = [1, 2]', '    print(L[5])', 'except ValueError:', '    print("A")', 'except IndexError:', '    print("B")', 'except Exception:', '    print("C")'], { w: 190, z: 11.5, lh: 16 });
    const r = [['ValueError?', false, 74], ['IndexError?', true, 106], ['(not checked)', null, 138]];
    b += tx(230, 40, 'L[5] raises IndexError', { a: 'start', b: 1, z: 11.5 });
    r.forEach(([t, ok, y]) => { b += box(230, y - 16, 120, 26, t, { z: 11, c: ok === null ? '#d5dde5' : K.gray, tc: ok === null ? K.gray : K.ink }); if (ok !== null) b += tick(366, y - 3, ok); });
    b += tx(230, 176, 'Output: B', { a: 'start', b: 1, z: 12.5, c: C.vio }) + tx(230, 194, 'checked top to bottom; first match only', { a: 'start', z: 10.5 });
    add(['103:except-match', '103:exc-names'], 430, 200, b, 'Python checks the except blocks from the top and runs only the first one whose name matches the error. Put the general except Exception last, otherwise it would catch everything first.');
  })();
  (() => { /* exception names */
    const rows = [['ValueError', 'int("abc")', 'right type, bad value'], ['TypeError', '"2" + 2', 'wrong type'], ['ZeroDivisionError', '10 / 0', 'divide by zero'], ['IndexError', 'L[99]', 'list or string index'], ['KeyError', 'd["x"]', 'missing dict key'], ['NameError', 'print(y)', 'name not defined'], ['FileNotFoundError', 'open("no.txt")', 'file missing (mode r)'], ['EOFError', 'pickle.load(f)', 'nothing left to read']];
    const b = table(10, 10, [['exception', 150], ['example', 130], ['meaning', 170]], rows, { z: 11.5 });
    add('103:exc-names', 470, 212, b, 'The built-in exceptions that board questions use, with a line of code that raises each one.');
  })();

  /* ---------- 104 Text files ---------- */
  (() => { /* file modes */
    const rows = [['"r"', 'yes, else error', 'no', 'start', 'read'], ['"r+"', 'yes, else error', 'no', 'start', 'read, write'], ['"w"', 'no, creates it', 'YES', 'start', 'write'], ['"w+"', 'no, creates it', 'YES', 'start', 'write, read'], ['"a"', 'no, creates it', 'no', 'end', 'write'], ['"a+"', 'no, creates it', 'no', 'end', 'write, read']];
    let b = table(10, 10, [['mode', 54], ['file must exist?', 130], ['erases old data?', 120], ['pointer at', 80], ['can', 100]], rows, { z: 11.5, hl: new Set([2, 3]), hlf: C.pr });
    b += tx(10, 184, 'Binary files use the same letters with b: "rb", "wb", "ab", "rb+".  w = wipe, a = add.', { a: 'start', z: 11 });
    add(['104:modes', '104:open', '105:bin-modes'], 500, 196, b, 'What each file mode does. Only the w modes wipe the file; the a modes always write at the end; the r modes fail with FileNotFoundError if the file is missing.');
  })();
  (() => { /* seek and tell */
    const s = ['H', 'E', 'L', 'L', 'O', '␣', 'W', 'O', 'R', 'L', 'D', '\\n'], x0 = 40, w = 32;
    let b = mono(16, 22, 'File holds "HELLO WORLD\\n"  (12 characters)', { z: 12, b: 1 });
    s.forEach((c, i) => { b += mono(x0 + i * w + w / 2, 48, String(i), { a: 'middle', z: 11, c: K.blue }); });
    b += cells(x0, 56, s, { w, h: 32, z: 13, hi: new Set([6, 7, 8, 9, 10]) });
    const ptr = (i, y, t, c, a) => ar(x0 + i * w, y, x0 + i * w, 92, { c, s: 7, w: 1.8 }) + tx(x0 + i * w + (a === 'end' ? -4 : 4), y - 4, t, { z: 10.5, c, a: a || 'start' });
    b += ptr(0, 118, 'open: tell() = 0', K.gray) + ptr(5, 140, 'after read(5): tell() = 5', K.orange, 'end') + ptr(6, 166, 'seek(6)', C.vio);
    b += code(40, 178, ['f.read(5)    -> "HELLO"', 'f.seek(6); f.read(5) -> "WORLD", tell() = 11'], { w: 360, z: 11.5 });
    add(['104:seek', '104:read'], 440, 228, b, 'The file pointer is a position counted from 0. Every read moves it forward by the number of characters read. seek(n) jumps to position n counted from the start of the file, and tell() reports where the pointer is now.');
  })();
  (() => { /* read, readline, readlines */
    let b = tx(16, 22, 'poem.txt', { a: 'start', b: 1, z: 11.5 }) + code(16, 30, ['Twinkle twinkle', 'little star', 'how I wonder'], { w: 160, z: 11.5 });
    const r = [['f.read()', 'ONE string: "Twinkle twinkle\\nlittle star\\nhow I wonder\\n"'], ['f.readline()', '"Twinkle twinkle\\n"  (one line, with its \\n)'], ['f.readlines()', '["Twinkle twinkle\\n", "little star\\n", "how I wonder\\n"]'], ['f.read().split()', '["Twinkle", "twinkle", "little", "star", "how", "I", "wonder"]']];
    r.forEach(([a, v], i) => { const y = 112 + i * 26; b += mono(16, y, a, { z: 11.5, b: 1, c: C.vio }) + mono(150, y, v, { z: 10.5 }); });
    b += tx(200, 50, 'Each call starts from a freshly opened file.', { a: 'start', z: 11 }) + tx(200, 68, 'readline = one line; readlines = a list.', { a: 'start', z: 11 });
    add(['104:readline', '104:read', '104:words'], 560, 210, b, 'What the reading methods return for the same three line file. read() gives one string, readline() the next line including its newline, readlines() a list of lines, and read().split() a list of words.');
  })();
  (() => { /* line loop test */
    const lines = [['The sun is up', true], ['the bus is late', false], ['Two cats', true], ['Tomorrow', true], ['  Then', false]];
    let b = code(14, 14, ['count = 0', 'for line in f:', '    if line[0] == "T":', '        count += 1', 'print(count)   # 3'], { w: 220, z: 11.5 });
    b += tx(260, 24, 'line[0] of each line', { a: 'start', b: 1, z: 11.5 });
    lines.forEach(([t, ok], i) => { const y = 46 + i * 24; b += mono(270, y, '"' + t + '"', { z: 11.5 }) + tick(440, y - 4, ok); });
    b += tx(260, 176, 'Case matters: "t" is not "T". A leading', { a: 'start', z: 10.5 }) + tx(260, 190, 'space makes line[0] a space.', { a: 'start', z: 10.5 });
    add(['104:line-loop', '104:words'], 470, 204, b, 'Counting lines that start with T. The test compares the first character exactly, so lines starting with a small t or with a space are not counted.');
  })();
  (() => { /* write vs writelines */
    let b = code(14, 14, ['f.write("Hi")', 'f.write("there")', 'f.writelines(["a", "b"])'], { w: 220, z: 11.5 }) + flow(240, 44, 290, 44) + box(292, 28, 150, 32, 'Hithereab', { m: 1 });
    b += code(14, 92, ['f.write("Hi\\n")', 'f.writelines(["a\\n", "b\\n"])'], { w: 220, z: 11.5 }) + flow(240, 112, 290, 112) + code(292, 86, ['Hi', 'a', 'b'], { w: 150, z: 11.5, f: '#fff' });
    b += tx(16, 172, 'Neither method adds a newline. Put \\n in the text yourself.', { a: 'start', z: 11 });
    add('104:write', 460, 184, b, 'write() writes exactly the string it is given and writelines() writes every string of a list, one after the other. Neither adds a line break, so the lines run together unless each string ends with \\n.');
  })();
  (() => { /* absolute vs relative path */
    let b = box(20, 14, 60, 26, 'C:\\', { m: 1, b: 1 }) + box(110, 56, 80, 26, 'school', { m: 1 }) + box(220, 98, 80, 26, 'cs', { m: 1, f: C.pb, c: K.blue }) + box(330, 140, 90, 26, 'marks.txt', { m: 1, f: C.py, c: K.orange });
    b += pl([[50, 40], [50, 69], [110, 69]], { c: K.gray, w: 1.2 }) + pl([[150, 82], [150, 111], [220, 111]], { c: K.gray, w: 1.2 }) + pl([[260, 124], [260, 153], [330, 153]], { c: K.gray, w: 1.2 });
    b += tx(306, 106, 'current folder', { a: 'start', z: 10.5, c: K.blue });
    b += mono(16, 194, 'absolute: C:\\school\\cs\\marks.txt   (from the root)', { z: 11.5 }) + mono(16, 214, 'relative: marks.txt                (from cs)', { z: 11.5 });
    add('104:text-ideas', 440, 226, b, 'An absolute path starts at the root of the drive and works from anywhere. A relative path starts from the current folder, so from cs the file is just marks.txt. In Python strings write the backslashes as \\\\ or use a raw string r"...".');
  })();

  /* ---------- 105 Binary files ---------- */
  (() => { /* dump and load */
    let b = box(14, 40, 110, 34, "[1, 'Anu', 92]", { m: 1, z: 11, f: C.pb, c: K.blue }) + tx(69, 30, 'Python object', { z: 10.5 });
    b += flow(124, 57, 224, 57, 'pickle.dump(rec, f)', { z: 10.5, dy: -8 }) + tx(174, 76, '"wb" or "ab"', { z: 10, c: K.gray });
    b += rc(228, 26, 110, 62, { rx: 8, f: C.py, c: K.orange }) + mono(283, 52, '80 04 95 ...', { a: 'middle', z: 11 }) + tx(283, 72, 'stu.dat (bytes)', { z: 10.5 });
    b += flow(338, 57, 438, 57, 'pickle.load(f)', { z: 10.5, dy: -8 }) + tx(388, 76, '"rb"', { z: 10, c: K.gray }) + box(442, 40, 110, 34, "[1, 'Anu', 92]", { m: 1, z: 11, f: C.pb, c: K.blue });
    b += tx(174, 110, 'pickling (serialisation)', { z: 10.5, c: C.vio }) + tx(388, 110, 'unpickling', { z: 10.5, c: C.vio });
    b += tx(283, 140, 'Three dump() calls store three objects; you need three load() calls to get them back.', { z: 11 });
    b += tx(283, 158, 'A load() after the last object raises EOFError.', { z: 11 });
    add(['105:pickle', '105:pickle-ideas'], 566, 172, b, 'pickle.dump turns a Python object into bytes and writes it to a file opened in a binary mode; pickle.load reads the next object back unchanged. The file is not human-readable.');
  })();
  (() => { /* EOF loop */
    let b = code(14, 14, ['f = open("stu.dat", "rb")', 'try:', '    while True:', '        rec = pickle.load(f)', '        if rec[2] > 90:', '            print(rec)', 'except EOFError:', '    f.close()'], { w: 230, z: 11.5, lh: 16 });
    b += box(276, 20, 110, 30, 'load next', { m: 1 }) + flow(331, 50, 331, 72) + pg([[331, 74], [390, 96], [331, 118], [272, 96]], { f: '#fff', c: K.gray, w: 1.2 }) + tx(331, 100, 'got one?', { z: 11 });
    b += pa('M272,96 L256,96 L256,35 L276,35', { c: K.green, w: 1.4 }) + tx(252, 70, 'yes', { a: 'end', z: 10, c: K.green });
    b += flow(331, 118, 331, 144, 'no: EOFError', { a: 'start', dx: 6, dy: 4 }) + box(276, 146, 110, 30, 'except: close', { m: 1, f: C.pr, c: K.red });
    add(['105:eof-loop', '105:update'], 410, 184, b, 'Reading every record from a binary file. load() sits in an endless loop; when no records are left it raises EOFError, and the except block ends the loop cleanly. EOFError here is the normal end, not a mistake.');
  })();
  (() => { /* update cycle */
    let b = box(14, 30, 120, 44, ['1. read all', 'records ("rb")'], { z: 11, f: C.pb, c: K.blue }) + flow(134, 52, 174, 52) + box(176, 30, 130, 44, ['2. change the', 'record in memory'], { z: 11, f: C.py, c: K.orange }) + flow(306, 52, 346, 52) + box(348, 30, 130, 44, ['3. write ALL back', '("wb")'], { z: 11, f: C.pgr, c: K.green });
    b += tx(246, 104, 'Skip step 3 and the file still holds the old marks.', { z: 11, c: K.red });
    add('105:update', 492, 116, b, 'Updating a record in a binary file: read the records, change the one you want in the list in memory, then write everything back with "wb". The change is only saved by step 3.');
  })();

  /* ---------- 106 CSV files ---------- */
  (() => { /* csv text vs table vs reader */
    let b = tx(16, 20, 'marks.csv (plain text)', { a: 'start', b: 1, z: 11.5 }) + code(16, 28, ['Roll,Name,Marks', '1,Anu,92', '2,Ben,78'], { w: 160, z: 11.5 });
    b += tx(200, 20, 'csv.reader gives each row as a list of STRINGS', { a: 'start', b: 1, z: 11.5 });
    const rr = [["['Roll', 'Name', 'Marks']", 'next(r) skips it', true], ["['1', 'Anu', '92']", '', false], ["['2', 'Ben', '78']", '', false]];
    rr.forEach(([t, n, hd], i) => { const y = 46 + i * 22; b += mono(200, y, t, { z: 11.5, c: hd ? K.gray : K.ink }) + (n ? tx(420, y, n, { a: 'start', z: 10.5, c: K.gray }) : ''); });
    b += code(16, 112, ['import csv', 'f = open("marks.csv", newline="")', 'r = csv.reader(f)', 'next(r)', 'total = 0', 'for row in r:', '    total += int(row[2])', 'print(total)   # 170'], { w: 280, z: 11.5, lh: 16 });
    b += tx(316, 140, 'Without int(), "92" + "78"', { a: 'start', z: 11 }) + tx(316, 156, 'would join as text.', { a: 'start', z: 11 }) + tx(316, 196, 'Writing: csv.writer(f)', { a: 'start', z: 11 }) + tx(316, 212, 'writerow([1, "Anu", 92])', { a: 'start', z: 11 }) + tx(316, 228, 'writerows(list of lists)', { a: 'start', z: 11 });
    add(['106:reader', '106:writer', '106:search', '106:csv-ideas'], 530, 256, b, 'A CSV file is plain text with one record per line and commas between fields. csv.reader returns each line as a list of strings, the first one usually being the header. Convert with int() before adding or comparing numbers. Open with newline="" so writing does not leave blank rows.');
  })();

  /* ---------- 107 Stack ---------- */
  (() => { /* plates */
    const stack = (x, items, top, lbl) => { let s = pl([[x, 50], [x, 182], [x + 70, 182], [x + 70, 50]], { c: K.ink, w: 2 }); items.forEach((t, i) => { s += box(x + 6, 152 - i * 30, 58, 26, t, { m: 1, f: i === items.length - 1 ? C.pv : '#fff', c: i === items.length - 1 ? C.vio : K.gray }); }); if (top) s += tx(x + 35, 142 - (items.length - 1) * 30 - 2, 'top', { z: 10, c: C.vio }); return s + tx(x + 35, 202, lbl, { z: 10.5 }); };
    let b = stack(20, ['10', '20'], 1, 'st = [10, 20]') + flow(98, 120, 140, 120, 'push 30', { z: 10.5, dy: -8 });
    b += stack(146, ['10', '20', '30'], 1, 'st.append(30)') + flow(224, 120, 266, 120, 'pop', { z: 10.5, dy: -8 }) + stack(272, ['10', '20'], 1, 'st.pop() -> 30') + tx(306, 40, '30 leaves first', { z: 10.5, c: K.orange });
    b += code(368, 64, ['st[-1]   # peek: 20', 'if st == []:', '    "Underflow"'], { w: 160, z: 11 });
    add(['107:push-pop', '107:stack-ideas', '107:stack-func'], 540, 212, b, 'A stack is a list used at one end only (LIFO: last in, first out). append pushes onto the top, pop() removes the top item and returns it, st[-1] reads it. Popping an empty stack is underflow, so check st == [] first.');
  })();
  (() => { /* reverse with a stack */
    const w = 30;
    let b = tx(16, 22, 'push S, T, A, C, K', { a: 'start', b: 1, z: 11.5 }) + cells(16, 32, 'STACK'.split(''), { w, h: 28, z: 13 }) + flow(170, 46, 210, 46);
    b += pl([[214, 18], [214, 182], [270, 182], [270, 18]], { c: K.ink, w: 2 }); 'STACK'.split('').forEach((c, i) => { b += box(220, 152 - i * 30, 44, 26, c, { m: 1, f: i === 4 ? C.pv : '#fff', c: i === 4 ? C.vio : K.gray }); });
    b += flow(276, 46, 316, 46) + tx(320, 22, 'pop five times', { a: 'start', b: 1, z: 11.5 }) + cells(320, 32, 'KCATS'.split(''), { w, h: 28, z: 13, hi: new Set([0]) });
    b += tx(320, 100, 'In forward, out backward:', { a: 'start', z: 11 }) + tx(320, 116, 'a stack reverses order.', { a: 'start', z: 11 });
    add('107:stack-use', 480, 192, b, 'Pushing the letters of STACK and then popping them all gives KCATS: the last letter pushed is the first popped. That is why a stack is used to reverse a string, to undo actions and for the browser back button.');
  })();

  /* ---------- 108 Networks ---------- */
  const pc = (x, y, t, o = {}) => rc(x - 13, y - 10, 26, 18, { rx: 2, f: o.f || C.pb, c: o.c || K.blue, w: 1.2 }) + ln(x - 6, y + 11, x + 6, y + 11, { c: o.c || K.blue, w: 1.6 }) + (t ? tx(x, y + 26, t, { z: 10 }) : '');
  (() => { /* topologies */
    let b = '';
    /* bus */
    b += ln(20, 70, 160, 70, { w: 3 }) + rc(14, 64, 6, 12, { f: K.ink, c: 'none' }) + rc(160, 64, 6, 12, { f: K.ink, c: 'none' }); [40, 80, 120, 150].forEach((x, i) => { const up = i % 2 === 0; b += ln(x, 70, x, up ? 46 : 94, { c: K.gray }) + pc(x, up ? 36 : 104); });
    b += tx(90, 140, 'Bus', { b: 1, z: 12 }) + tx(90, 156, 'one backbone cable;', { z: 10 }) + tx(90, 168, 'a break stops all', { z: 10 });
    /* star */
    const cx = 260, cy = 74; b += rc(cx - 18, cy - 10, 36, 20, { rx: 3, f: C.pv, c: C.vio }) + tx(cx, cy + 4, 'switch', { z: 8.5 });
    for (let i = 0; i < 6; i++) { const a = Math.PI / 6 + i * Math.PI / 3, x = cx + 62 * Math.cos(a), y = cy + 44 * Math.sin(a); b += ln(cx + 18 * Math.cos(a), cy + 10 * Math.sin(a), x - 10 * Math.cos(a), y - 8 * Math.sin(a), { c: K.gray }) + pc(x, y); }
    b += tx(cx, 140, 'Star', { b: 1, z: 12 }) + tx(cx, 156, 'all to a central device;', { z: 10 }) + tx(cx, 168, 'one cable fault = one node', { z: 10 });
    /* tree */
    const tx0 = 430; b += ln(tx0 - 70, 40, tx0 + 70, 40, { w: 3 }); [tx0 - 40, tx0 + 40].forEach(x => { b += ln(x, 40, x, 62, { c: K.gray }) + rc(x - 15, 62, 30, 16, { rx: 3, f: C.pv, c: C.vio }); [-22, 0, 22].forEach(d => { b += ln(x, 78, x + d, 96, { c: K.gray }) + rc(x + d - 8, 96, 16, 12, { rx: 2, f: C.pb, c: K.blue, w: 1 }); }); });
    b += tx(tx0, 140, 'Tree', { b: 1, z: 12 }) + tx(tx0, 156, 'stars hung on a bus', { z: 10 }) + tx(tx0, 168, '(hierarchical)', { z: 10 });
    add('108:topology', 520, 180, b, 'The three topologies in the syllabus. Bus uses the least cable but a single break stops the network. Star joins every node to a central switch or hub, so one cable fault cuts off only that node and faults are easy to find. Tree joins several stars to a bus.');
  })();
  (() => { /* hub vs switch vs router */
    let b = '';
    const lan = (x, dev, to, lbl) => { let s = rc(x + 50, 30, 50, 22, { rx: 3, f: C.pv, c: C.vio }) + tx(x + 75, 45, dev, { z: 10.5 }); [x + 15, x + 55, x + 95, x + 135].forEach((px, i) => { const hit = to === 'all' ? i > 0 : i === to; s += (hit ? ar(x + 75, 52, px, 92, { c: K.orange, s: 6, w: 1.6 }) : ln(x + 75, 52, px, 92, { c: '#d5dde5' })) + pc(px, 104, i === 0 ? 'from' : ''); }); return s + tx(x + 75, 150, lbl, { z: 10.5 }); };
    b += tx(90, 18, 'Hub', { b: 1, z: 12 }) + lan(14, 'hub', 'all', 'sends to every port');
    b += tx(270, 18, 'Switch', { b: 1, z: 12 }) + lan(194, 'switch', 2, 'sends only to the right port');
    b += tx(446, 18, 'Router', { b: 1, z: 12 }) + ci(406, 80, 26, { f: C.pb, c: K.blue }) + tx(406, 84, 'LAN 1', { z: 10 }) + ci(486, 80, 26, { f: C.pgr, c: K.green }) + tx(486, 84, 'LAN 2', { z: 10 }) + ci(446, 80, 11, { f: C.py, c: K.orange }) + tx(446, 124, 'joins networks', { z: 10.5 }) + tx(446, 138, '(by IP address)', { z: 10 });
    b += tx(270, 178, 'Repeater: regenerates a weak signal on a long cable.   Modem: digital ↔ analog.', { z: 10.5 }) + tx(270, 196, 'Gateway: joins networks that use different protocols.', { z: 10.5 });
    add(['108:devices', '108:device-compare'], 540, 206, b, 'A hub repeats every message to all its ports. A switch learns which computer is on which port (by MAC address) and forwards only there. A router connects different networks, such as a school LAN to the Internet, using IP addresses.');
  })();
  (() => { /* network types */
    const ring = (r, f, c) => ci(100, 104, r, { f, c, w: 1.4 });
    let b = ring(92, '#f7f4fd', C.vio) + ring(66, C.pb, K.blue) + ring(42, C.pgr, K.green) + ring(18, C.py, K.orange);
    b += tx(100, 108, 'PAN', { b: 1, z: 10.5 }) + tx(100, 78, 'LAN', { b: 1, z: 11 }) + tx(100, 54, 'MAN', { b: 1, z: 11 }) + tx(100, 29, 'WAN', { b: 1, z: 11 });
    const rows = [['PAN', 'around one person (a few metres)', 'phone to earbuds'], ['LAN', 'a room, building or campus', 'school computer lab'], ['MAN', 'a city or town', 'cable TV network'], ['WAN', 'countries and continents', 'the Internet']];
    b += table(206, 50, [['type', 44], ['covers', 186], ['example', 130]], rows, { z: 11 });
    add('108:net-types', 576, 204, b, 'Networks by area covered: PAN around a person, LAN within a building or campus, MAN across a city, WAN across countries. The Internet is the largest WAN.');
  })();
  (() => { /* circuit vs packet switching */
    const nodes = [[60, 50], [160, 30], [160, 100], [260, 60], [360, 50]];
    const net = (y0, hi) => { let s = ''; [[0, 1], [0, 2], [1, 3], [2, 3], [3, 4], [1, 2]].forEach(([a, c]) => { const on = hi && hi.some(([p, q]) => (p === a && q === c)); s += ln(nodes[a][0], nodes[a][1] + y0, nodes[c][0], nodes[c][1] + y0, { c: on ? K.orange : '#cfd8e1', w: on ? 3.5 : 1.4 }); }); nodes.forEach(([x, y]) => { s += ci(x, y + y0, 7, { f: '#fff', c: K.gray }); }); return s; };
    let b = tx(16, 22, 'Circuit switching: one path reserved for the whole call', { a: 'start', b: 1, z: 11.5 }) + net(14, [[0, 1], [1, 3], [3, 4]]);
    b += tx(16, 160, 'Packet switching: packets share links, may take different routes', { a: 'start', b: 1, z: 11.5 }) + net(150);
    [[[60, 200], [160, 180], [260, 210], [360, 200]], [[60, 200], [160, 250], [260, 210], [360, 200]]].forEach((path, k) => { path.slice(0, -1).forEach((p, i) => { const q = path[i + 1], mx = (p[0] + q[0]) / 2, my = (p[1] + q[1]) / 2; b += rc(mx - 7, my - 5 - k * 0, 14, 10, { rx: 2, f: k ? C.vio : K.blue, c: 'none' }); }); });
    b += tx(400, 70, 'telephone', { a: 'start', z: 10.5 }) + tx(400, 210, 'Internet', { a: 'start', z: 10.5 });
    add('108:switching', 470, 270, b, 'Circuit switching sets up one dedicated path before talking and keeps it for the whole call, like an old telephone line. Packet switching cuts data into packets that travel independently over shared links and are put back in order at the destination, as on the Internet.');
  })();
  (() => { /* email and web protocols */
    let b = pc(40, 50, 'sender') + flow(60, 50, 150, 50, 'SMTP (send)', { z: 10.5, tc: K.blue }) + rc(152, 32, 80, 36, { rx: 5, f: C.py, c: K.orange }) + tx(192, 54, 'mail server', { z: 10.5 }) + flow(232, 50, 322, 50, 'POP3 (receive)', { z: 10.5, tc: C.vio }) + pc(344, 50, 'receiver');
    b += pc(40, 130, 'browser') + flow(60, 124, 150, 124, 'HTTP(S)', { z: 10.5 }) + flow(150, 140, 60, 140, 'web page', { z: 10.5, dy: 14 }) + rc(152, 112, 80, 36, { rx: 5, f: C.pgr, c: K.green }) + tx(192, 134, 'web server', { z: 10.5 });
    const rows = [['FTP', 'file transfer'], ['TELNET', 'remote login'], ['PPP', 'direct link between two points'], ['VoIP', 'voice calls over the Internet'], ['TCP/IP', 'base protocol of the Internet']];
    b += table(16, 176, [['protocol', 80], ['used for', 240]], rows, { z: 11 });
    add(['108:protocols', '108:fullforms'], 400, 316, b, 'Where each protocol works. SMTP Sends mail to the server, POP3 lets the receiver Pick it up. HTTP carries web pages between browser and web server, and HTTPS is its secure version.');
  })();
  (() => { /* MAC vs IP */
    let b = tx(16, 24, 'MAC address: burnt into the network card (physical)', { a: 'start', b: 1, z: 11.5 });
    ['00', '1A', '2B', '3C', '4D', '5E'].forEach((h, i) => { b += box(16 + i * 52, 34, 40, 30, h, { m: 1, f: i < 3 ? C.pb : C.pv, c: i < 3 ? K.blue : C.vio }) + (i < 5 ? mono(16 + i * 52 + 46, 54, ':', { a: 'middle', z: 13 }) : ''); });
    b += tx(94, 80, 'maker (OUI)', { z: 10, c: K.blue }) + tx(250, 80, 'card number', { z: 10, c: C.vio }) + tx(340, 54, '6 hex pairs = 48 bits', { a: 'start', z: 10.5 });
    b += tx(16, 116, 'IP address (IPv4): given by the network (logical)', { a: 'start', b: 1, z: 11.5 });
    ['192', '168', '1', '25'].forEach((h, i) => { b += box(16 + i * 64, 126, 50, 30, h, { m: 1, f: C.pgr, c: K.green }) + (i < 3 ? mono(16 + i * 64 + 57, 148, '.', { a: 'middle', z: 14, b: 1 }) : ''); });
    b += tx(290, 146, '4 numbers, each 0 to 255 = 32 bits', { a: 'start', z: 10.5 }) + tx(16, 182, '192.168.1.300 is NOT valid (300 > 255).', { a: 'start', z: 11, c: K.red });
    add('108:address', 500, 194, b, 'A MAC address is the fixed physical address of a network card, written as six hexadecimal pairs; the first three identify the manufacturer. An IPv4 address is a logical address assigned by the network: four numbers from 0 to 255.');
  })();
  (() => { /* transmission media */
    const rows = [['twisted pair', 'copper pairs twisted', 'about 100 m', 'LAN cabling, cheapest'], ['coaxial', 'copper core + braid', 'a few hundred m', 'cable TV'], ['optical fibre', 'glass, carries light', 'many km', 'fastest, no interference'], ['infrared', 'line of sight, no walls', 'a few metres', 'TV remote'], ['radio waves', 'passes through walls', 'building to city', 'Wi-Fi, FM'], ['microwave', 'line of sight towers', 'tens of km per hop', 'tower to tower'], ['satellite', 'via orbiting satellite', 'continents', 'remote areas, TV']];
    let b = table(10, 10, [['medium', 100], ['how', 160], ['range', 120], ['typical use', 170]], rows, { z: 11, hl: new Set([2]), hlf: C.pgr });
    b += tx(10, 200, 'Wired: first three rows. Wireless: last four. Choose optical fibre for the fastest wired link.', { a: 'start', z: 11 });
    add(['108:wired', '108:wireless'], 570, 212, b, 'Transmission media compared. Ranges are typical values used in textbook answers, not hard limits. For a case study, twisted pair inside a building, optical fibre for long fast links, radio or satellite where cables are not possible.');
  })();
  (() => { /* URL parts */
    const parts = [['https', '://', K.blue, 'protocol'], ['www.cbse.gov.in', '', K.green, 'domain name'], ['/newsite/', '', C.vio, 'path (folder)'], ['syllabus.html', '', K.orange, 'file']];
    let x = 20; let b = '';
    parts.forEach(([t, sep, c, l]) => { const w = t.length * 8.4 + 10; b += rc(x, 30, w, 30, { rx: 4, f: '#fff', c, w: 1.6 }) + mono(x + 5, 50, t, { z: 14, c }) + tx(x + w / 2, 80, l, { z: 10.5, c }); x += w + 2; if (sep) { b += mono(x, 50, sep, { z: 14 }); x += 28; } });
    b += tx(16, 114, 'The domain name is just www.cbse.gov.in.', { a: 'start', z: 11 }) + tx(16, 132, '.in is the top level (country) domain; gov.in is the level below it.', { a: 'start', z: 11 });
    b += tx(16, 158, 'HTML: how the page looks (fixed tags).', { a: 'start', z: 11 }) + tx(16, 176, 'XML: what the data means (your own tags).', { a: 'start', z: 11 });
    add('108:web', 480, 188, b, 'The parts of a URL. The protocol says how to fetch, the domain name says which server, and the path and file name say which page on that server.');
  })();
  (() => { /* campus case study */
    const blk = [['ADMIN', 60, 40, 30], ['SCIENCE', 330, 40, 120], ['ARTS', 60, 190, 40], ['SPORTS', 330, 190, 15]];
    let b = '';
    const ctr = i => [blk[i][1] + 55, blk[i][2] + 25];
    [[1, 0, '80 m'], [1, 2, '150 m'], [1, 3, '60 m']].forEach(([a, c, d]) => { const [x1, y1] = ctr(a), [x2, y2] = ctr(c); b += ln(x1, y1, x2, y2, { c: K.blue, w: 2.4 }) + lab((x1 + x2) / 2, (y1 + y2) / 2 + 4, d, { z: 10.5 }); });
    const [r1, r2] = [ctr(1), ctr(2)]; b += rc((r1[0] + r2[0]) / 2 - 30, (r1[1] + r2[1]) / 2 + 14, 60, 16, { rx: 3, f: C.py, c: K.orange }) + tx((r1[0] + r2[0]) / 2, (r1[1] + r2[1]) / 2 + 26, 'repeater', { z: 9.5 });
    blk.forEach(([n, x, y, c], i) => { b += rc(x, y, 110, 50, { rx: 6, f: i === 1 ? C.pv : '#fff', c: i === 1 ? C.vio : K.gray, w: i === 1 ? 2 : 1.2 }) + tx(x + 55, y + 22, n, { b: 1, z: 11.5 }) + tx(x + 55, y + 38, c + ' computers', { z: 10 }); });
    b += lab(385, 112, 'server here (most computers)', { z: 10.5, c: C.vio, b: 1 });
    const tips = ['Server: block with the MOST computers', 'Layout: star from the server block', 'Repeater: on any run over about 100 m', 'Switch: in EVERY block', 'Medium: optical fibre between blocks', 'Link to another city: WAN'];
    tips.forEach((t, i) => { b += tx(i < 3 ? 16 : 250, 270 + (i % 3) * 20, '• ' + t, { a: 'start', z: 11 }); });
    add('108:case', 470, 330, b, 'A sample campus with the usual board answers. The server goes in the block with the most computers (Science), blocks are cabled in a star from there, a repeater sits on the 150 m run, and every block gets its own switch. The block names and numbers here are made up for practice.');
  })();

  /* ---------- 109 Database concepts ---------- */
  const STU = [['Roll', 'Name', 'Class', 'Marks'], ['1', 'Anu', '12A', '92'], ['2', 'Ben', '12B', '78'], ['3', 'Chitra', '12A', '85'], ['4', 'Dev', '12B', '64']];
  (() => { /* relation anatomy */
    const cols = STU[0].map((t, i) => [t, i === 1 ? 90 : 70]);
    let b = table(100, 50, cols, STU.slice(1), { mono: 'head', z: 12, rh: 26, hl: new Set([1]) });
    b += rc(100, 50, 70, 26 * 5, { c: K.orange, w: 2.4, f: 'none' }) + tx(135, 40, 'primary key', { z: 10.5, c: K.orange, b: 1 });
    b += ar(70, 115, 98, 115, { c: K.orange, s: 6 }) + tx(66, 112, 'tuple', { a: 'end', z: 11, b: 1, c: K.orange }) + tx(66, 126, '(row)', { a: 'end', z: 10 });
    b += ar(290, 24, 290, 48, { c: C.vio, s: 6 }) + tx(290, 18, 'attribute (column)', { z: 11, b: 1, c: C.vio });
    b += tx(410, 90, 'degree = 4', { a: 'start', b: 1, z: 12.5, c: C.vio }) + tx(410, 106, '(columns)', { a: 'start', z: 10.5 }) + tx(410, 140, 'cardinality = 4', { a: 'start', b: 1, z: 12.5, c: K.orange }) + tx(410, 156, '(rows; heading not counted)', { a: 'start', z: 10.5 });
    b += tx(100, 204, 'Domain of Class = the allowed values, e.g. {12A, 12B}.', { a: 'start', z: 11 });
    add(['109:degree', '109:terms'], 580, 216, b, 'The parts of a relation (table). Degree counts attributes (columns) and cardinality counts tuples (rows); the heading is not a row. Roll is the primary key because it is unique and never empty.');
  })();
  (() => { /* candidate, primary, alternate */
    let b = rc(16, 30, 300, 120, { rx: 60, f: C.pb, c: K.blue }) + tx(166, 50, 'candidate keys (each can identify a row)', { z: 11, b: 1, c: K.blue });
    b += rc(40, 66, 120, 60, { rx: 30, f: C.py, c: K.orange, w: 2 }) + tx(100, 92, 'AdmNo', { z: 12, b: 1 }) + tx(100, 108, 'primary key', { z: 10.5, c: K.orange });
    b += rc(176, 66, 120, 60, { rx: 30, f: '#fff', c: K.gray }) + tx(236, 92, 'Aadhaar', { z: 12, b: 1 }) + tx(236, 108, 'alternate key', { z: 10.5 });
    b += tx(340, 60, 'Primary key:', { a: 'start', b: 1, z: 11 }) + tx(340, 76, 'unique, NOT NULL,', { a: 'start', z: 11 }) + tx(340, 92, 'only one per table', { a: 'start', z: 11 }) + tx(340, 120, 'candidate = primary', { a: 'start', z: 11 }) + tx(340, 136, '+ alternate', { a: 'start', z: 11 });
    add('109:keys', 480, 162, b, 'Every column (or set of columns) that could identify a row uniquely is a candidate key. One is chosen as the primary key; the others become alternate keys.');
  })();
  (() => { /* foreign key */
    let b = tx(16, 20, 'EMP (child)', { a: 'start', b: 1, z: 11.5 }) + table(16, 28, [['eno', 50], ['ename', 80], ['dno', 50]], [['101', 'Ravi', '10'], ['102', 'Sara', '20'], ['103', 'Tom', '10'], ['104', 'Uma', '50']], { mono: 1, z: 11.5, strike: new Set([3]) });
    b += tx(300, 20, 'DEPT (parent)', { a: 'start', b: 1, z: 11.5 }) + table(300, 28, [['dno', 50], ['dname', 90]], [['10', 'Sales'], ['20', 'HR'], ['30', 'IT']], { mono: 1, z: 11.5 });
    b += rc(146, 28, 50, 110, { c: K.orange, w: 2 }) + rc(300, 28, 50, 88, { c: K.blue, w: 2 });
    b += ar(196, 61, 298, 61, { c: K.orange, s: 7 }) + ar(196, 83, 298, 83, { c: K.orange, s: 7 }) + ar(196, 105, 298, 63, { c: K.orange, s: 7 });
    b += tick(214, 127, false) + tx(226, 131, 'no dept 50: rejected', { a: 'start', z: 10.5, c: K.red });
    b += tx(16, 166, 'foreign key EMP.dno → primary key DEPT.dno.  Values may repeat (two staff in dept 10),', { a: 'start', z: 11 }) + tx(16, 182, 'but each must exist in DEPT. DEPT 10 cannot be deleted while EMP rows still refer to it.', { a: 'start', z: 11 });
    add('109:foreign', 470, 194, b, 'A foreign key links a child table to the primary key of a parent table. It may repeat and may be NULL, but any value it holds must already exist in the parent table.');
  })();
  (() => { /* cartesian product */
    let b = tx(16, 20, 'A: 2 columns, 3 rows', { a: 'start', b: 1, z: 11 }) + table(16, 28, [['x', 40], ['y', 40]], [['1', 'p'], ['2', 'q'], ['3', 'r']], { mono: 1, z: 11.5 });
    b += tx(16, 150, 'B: 2 columns, 2 rows', { a: 'start', b: 1, z: 11 }) + table(16, 158, [['m', 40], ['n', 40]], [['a', 'k'], ['b', 'l']], { mono: 1, z: 11.5 });
    b += mono(56, 136, '×', { z: 20, b: 1, a: 'middle' }) + flow(104, 120, 186, 120);
    const R = []; [['1', 'p'], ['2', 'q'], ['3', 'r']].forEach(a => [['a', 'k'], ['b', 'l']].forEach(c => R.push([...a, ...c])));
    b += tx(190, 20, 'SELECT * FROM A, B;', { a: 'start', b: 1, z: 11 }) + table(190, 28, [['x', 36], ['y', 36], ['m', 36], ['n', 36]], R, { mono: 1, z: 11.5 });
    b += tx(352, 80, 'degree = 2 + 2 = 4', { a: 'start', b: 1, z: 12, c: C.vio }) + tx(352, 104, 'cardinality = 3 × 2 = 6', { a: 'start', b: 1, z: 12, c: K.orange }) + tx(352, 136, 'columns add,', { a: 'start', z: 11 }) + tx(352, 152, 'rows multiply', { a: 'start', z: 11 });
    add(['109:cartesian', '112:product'], 520, 232, b, 'The Cartesian product pairs every row of A with every row of B. The result has all the columns of both tables (2 + 2) and every combination of rows (3 × 2).');
  })();
  (() => { /* DDL vs DML */
    let b = box(16, 16, 200, 30, 'DDL: the structure', { b: 1, f: C.pv, c: C.vio }) + box(250, 16, 230, 30, 'DML: the data (rows)', { b: 1, f: C.pb, c: K.blue });
    b += code(16, 54, ['CREATE TABLE', 'ALTER TABLE ... ADD / DROP', 'DROP TABLE'], { w: 200, z: 11.5 }) + code(250, 54, ['SELECT', 'INSERT INTO', 'UPDATE ... SET', 'DELETE FROM'], { w: 230, z: 11.5 });
    b += table(16, 140, [['pair people mix up', 150], ['changes', 340]], [['ALTER vs UPDATE', 'ALTER: columns (structure)   UPDATE: values in rows'], ['DROP vs DELETE', 'DROP: the whole table   DELETE: rows, table stays']], { z: 11 });
    add(['109:ddl-dml', '110:commands', '109:dbms'], 520, 214, b, 'DDL commands define or change the table structure; DML commands read or change the rows. ALTER and DROP work on the table itself, UPDATE and DELETE work on its data.');
  })();

  /* ---------- 110 SQL: create and change ---------- */
  (() => { /* constraints and types */
    let b = code(16, 14, ['CREATE TABLE STUDENT (', '  Roll  INT PRIMARY KEY,', '  Name  VARCHAR(20) NOT NULL,', '  Email VARCHAR(30) UNIQUE,', '  Marks DECIMAL(5,2)', ');'], { w: 290, z: 11.5 });
    b += cells(330, 24, ['A', 'n', 'u', '', '', '', '', '', '', ''], { w: 20, h: 22, z: 11.5, hi: new Set([0, 1, 2]) }) + tx(330, 62, 'CHAR(10): always 10 places (padded)', { a: 'start', z: 10.5 });
    b += cells(330, 74, ['A', 'n', 'u'], { w: 20, h: 22, z: 11.5, hi: new Set([0, 1, 2]) }) + tx(330, 112, 'VARCHAR(10): only the 3 used', { a: 'start', z: 10.5 });
    const rows = [['PRIMARY KEY', 'unique + not empty', 'one per table'], ['NOT NULL', 'must have a value', 'repeats allowed'], ['UNIQUE', 'no two rows the same', 'NULL allowed']];
    b += table(16, 140, [['constraint', 100], ['means', 130], ['note', 100]], rows, { z: 11 });
    b += tx(366, 166, 'DECIMAL(5,2): 5 digits in all,', { a: 'start', z: 10.5 }) + tx(366, 182, '2 after the point, e.g. 123.45', { a: 'start', z: 10.5 });
    add(['110:constraints', '110:types'], 540, 236, b, 'Constraints are rules on a column. PRIMARY KEY means unique and never NULL; NOT NULL only forbids empty values; UNIQUE only forbids repeats. CHAR(n) always takes n places, VARCHAR(n) takes only what is stored.');
  })();
  (() => { /* UPDATE, DELETE, ALTER effects */
    const T = (x, y, rows, o = {}) => table(x, y, [['Roll', 46], ['Name', 64], ['Marks', 56]].concat(o.extra ? [[o.extra, 60]] : []), rows, { mono: 1, z: 11.5, rh: 21, hl: o.hl, strike: o.strike });
    let b = mono(16, 18, "UPDATE STU SET Marks = Marks + 5 WHERE Name = 'Ben';", { z: 11, b: 1 }) + T(16, 26, [['1', 'Anu', '92'], ['2', 'Ben', '83'], ['3', 'Chitra', '85']], { hl: new Set([1]) }) + tx(200, 80, 'only the matching row changes (78 → 83)', { a: 'start', z: 10.5 });
    b += mono(16, 132, 'DELETE FROM STU WHERE Marks < 80;', { z: 11, b: 1 }) + T(16, 140, [['1', 'Anu', '92'], ['2', 'Ben', '78'], ['3', 'Chitra', '85']], { strike: new Set([1]) }) + ln(22, 192.5, 180, 192.5, { c: K.red, w: 1.6 }) + tx(200, 188, 'Ben (78) is removed.', { a: 'start', z: 10.5 }) + tx(200, 204, 'With no WHERE, every row goes.', { a: 'start', z: 10.5, c: K.red });
    b += mono(16, 246, 'ALTER TABLE STU ADD Grade CHAR(1);', { z: 11, b: 1 }) + T(16, 254, [['1', 'Anu', '92', 'NULL'], ['2', 'Ben', '78', 'NULL']], { extra: 'Grade' }) + tx(250, 290, 'degree 3 → 4; new column is NULL', { a: 'start', z: 10.5 });
    add(['110:update', '110:delete', '110:alter', '110:insert'], 520, 324, b, 'What the three changing commands do. UPDATE changes values in the rows that match WHERE, DELETE removes whole rows that match (all rows without WHERE), and ALTER TABLE changes the structure, here adding a column that starts empty (NULL).');
  })();

  /* ---------- 111 SQL queries ---------- */
  (() => { /* clause order pipeline */
    const st = [['FROM', 'pick the table'], ['WHERE', 'filter ROWS'], ['GROUP BY', 'make groups'], ['HAVING', 'filter GROUPS'], ['SELECT', 'columns, aggregates'], ['ORDER BY', 'sort the result']];
    let b = tx(16, 20, 'Written: SELECT ... FROM ... WHERE ... GROUP BY ... HAVING ... ORDER BY', { a: 'start', z: 11, b: 1 }) + tx(16, 38, 'Worked out in this order:', { a: 'start', z: 11 });
    st.forEach(([c, d], i) => { const x = 16 + i * 86; b += box(x, 50, 78, 30, c, { m: 1, b: 1, z: 11.5, f: i === 1 || i === 3 ? C.py : C.pv, c: i === 1 || i === 3 ? K.orange : C.vio }) + tx(x + 39, 98, d, { z: 9.5 }); if (i < 5) b += ar(x + 78, 65, x + 86, 65, { c: K.gray, s: 5 }); });
    b += tx(16, 128, 'WHERE cannot use COUNT/SUM/AVG (groups do not exist yet). HAVING can.', { a: 'start', z: 11, c: K.red });
    add(['111:where', '111:group', '111:having', '111:order', '111:write', '111:sql-errors'], 540, 140, b, 'The order in which SQL works out a query, which explains the rules: WHERE filters single rows before grouping, so it cannot use aggregate functions; HAVING filters whole groups after grouping; ORDER BY sorts last.');
  })();
  (() => { /* group by and having worked example */
    const rows = [['Anu', 'Sales', '30'], ['Ravi', 'HR', '25'], ['Sara', 'Sales', '40'], ['Tom', 'IT', '35'], ['Uma', 'HR', '45'], ['Vik', 'Sales', '20']];
    const sorted = rows.slice().sort((a, b) => a[1].localeCompare(b[1]));
    let b = tx(16, 18, 'EMP (salary in thousands)', { a: 'start', b: 1, z: 11 }) + table(16, 26, [['name', 60], ['dept', 60], ['sal', 46]], sorted, { mono: 1, z: 11.5, rh: 21 });
    const grp = { HR: [0, 1], IT: [2], Sales: [3, 4, 5] }, col = { HR: C.pb, IT: C.pgr, Sales: C.pv };
    Object.entries(grp).forEach(([g, ix]) => { b += rc(186, 26 + (ix[0] + 1) * 21 + 1, 6, ix.length * 21 - 2, { f: col[g] === C.pv ? C.vio : col[g] === C.pb ? K.blue : K.green, c: 'none' }); });
    b += mono(210, 18, 'SELECT dept, COUNT(*), SUM(sal)', { z: 11, b: 1 }) + mono(210, 33, 'FROM EMP GROUP BY dept', { z: 11, b: 1 }) + mono(210, 48, 'HAVING COUNT(*) > 1;', { z: 11, b: 1, c: K.orange });
    b += table(210, 60, [['dept', 60], ['COUNT(*)', 72], ['SUM(sal)', 72]], [['HR', '2', '70'], ['IT', '1', '35'], ['Sales', '3', '90']], { mono: 1, z: 11.5, rh: 21, strike: new Set([1]) }) + ln(216, 113, 404, 113, { c: K.red, w: 1.4 });
    b += tx(210, 160, 'IT has one employee, so HAVING drops it.', { a: 'start', z: 10.5, c: K.orange }) + tx(210, 178, 'Result: HR 2 70, Sales 3 90', { a: 'start', z: 11, b: 1 });
    add(['111:group', '111:having', '111:aggregate'], 420, 190, b, 'GROUP BY puts rows with the same dept together, and each aggregate (COUNT, SUM, AVG, MAX, MIN) gives one value per group. HAVING then keeps only the groups that pass its test.');
  })();
  (() => { /* aggregates and NULL */
    let b = tx(16, 18, 'Marks column', { a: 'start', b: 1, z: 11 }) + table(16, 26, [['Name', 70], ['Marks', 60]], [['Anu', '80'], ['Ben', 'NULL'], ['Chitra', '60'], ['Dev', '70']], { mono: 1, z: 11.5, hl: new Set([1]), hlf: C.pr });
    const r = [['COUNT(*)', '4', 'counts rows'], ['COUNT(Marks)', '3', 'skips NULL'], ['SUM(Marks)', '210', ''], ['AVG(Marks)', '70', '210 / 3, not / 4'], ['MAX(Marks)', '80', ''], ['MIN(Marks)', '60', '']];
    r.forEach(([f, v, n], i) => { const y = 36 + i * 21; b += mono(180, y, f, { z: 11.5, b: 1 }) + mono(290, y, v, { z: 11.5, c: C.vio, b: 1 }) + tx(330, y, n, { a: 'start', z: 10.5 }); });
    b += tx(16, 172, 'NULL means "no value". Test it with IS NULL / IS NOT NULL, never with = NULL.', { a: 'start', z: 11, c: K.red });
    add(['111:aggregate', '111:null'], 470, 184, b, 'Aggregate functions skip NULL values. COUNT(*) counts every row, but COUNT(Marks) and AVG(Marks) only see the three real marks, so the average is 210 / 3 = 70.');
  })();
  (() => { /* LIKE patterns */
    const names = ['Anil', 'Ananya', 'Arun', 'Mira', 'Amit'];
    const pats = [["LIKE 'A%'", n => /^A/.test(n), 'starts with A'], ["LIKE '%a'", n => /a$/.test(n), 'ends with a'], ["LIKE '_r%'", n => /^.r/.test(n), '2nd letter r'], ["LIKE 'A___'", n => /^A...$/.test(n), 'A + exactly 3 more']];
    let b = tx(16, 20, '%  any number of characters (even none)      _  exactly one character', { a: 'start', z: 11, b: 1 });
    names.forEach((n, j) => { b += mono(170 + j * 64, 48, n, { a: 'middle', z: 11.5, b: 1 }); });
    pats.forEach(([p, fn, d], i) => { const y = 74 + i * 26; b += mono(16, y, p, { z: 11.5, c: C.vio, b: 1 }) + names.map((n, j) => tick(170 + j * 64, y - 4, fn(n))).join('') + tx(484, y, d, { a: 'start', z: 10.5 }); });
    b += tx(16, 186, 'Case: MySQL compares text without case by default, so these also match small a.', { a: 'start', z: 10.5, c: K.gray });
    add('111:like', 590, 196, b, 'Pattern matching with LIKE. % stands for any run of characters and _ for exactly one, so \'A___\' means A followed by exactly three characters.');
  })();
  (() => { /* BETWEEN and IN */
    const X = v => 40 + (v - 50) * 8;
    let b = mono(16, 22, 'WHERE Marks BETWEEN 60 AND 80', { z: 12, b: 1 }) + ln(X(50), 50, X(90), 50, { c: K.gray, w: 1.2 });
    for (let v = 50; v <= 90; v += 10) b += ln(X(v), 45, X(v), 55, { c: K.gray }) + mono(X(v), 72, String(v), { a: 'middle', z: 11 });
    b += ln(X(60), 50, X(80), 50, { c: C.vio, w: 5 }) + ci(X(60), 50, 6, { f: C.vio, c: 'none' }) + ci(X(80), 50, 6, { f: C.vio, c: 'none' }) + tx(X(70), 92, 'both ends included', { z: 10.5, c: C.vio });
    b += mono(16, 122, "WHERE City IN ('Delhi', 'Chennai')", { z: 12, b: 1 }) + tx(16, 142, "same as City = 'Delhi' OR City = 'Chennai'", { a: 'start', z: 11 });
    b += mono(16, 172, 'NOT BETWEEN, NOT IN, NOT LIKE reverse the test', { z: 11.5 });
    add(['111:between-in', '111:logic'], 420, 184, b, 'BETWEEN a AND b includes both end values. IN tests against a list and is a short way of writing several OR conditions.');
  })();
  (() => { /* DISTINCT and ORDER BY */
    let b = table(16, 26, [['City', 90]], [['Delhi'], ['Pune'], ['Delhi'], ['Agra'], ['Pune']], { mono: 1, z: 11.5 }) + tx(16, 18, 'City', { a: 'start', z: 11, b: 1 });
    b += flow(112, 80, 152, 80) + mono(156, 18, 'SELECT DISTINCT City', { z: 11, b: 1 }) + mono(156, 32, 'ORDER BY City DESC;', { z: 11, b: 1 }) + table(156, 42, [['City', 90]], [['Pune'], ['Delhi'], ['Agra']], { mono: 1, z: 11.5 });
    b += tx(270, 70, 'DISTINCT removes repeats.', { a: 'start', z: 11 }) + tx(270, 88, 'ORDER BY sorts: ASC is the', { a: 'start', z: 11 }) + tx(270, 104, 'default, DESC is reverse.', { a: 'start', z: 11 });
    add(['111:distinct', '111:order'], 440, 166, b, 'DISTINCT keeps one copy of each value, and ORDER BY sorts the result, ascending unless DESC is written.');
  })();

  /* ---------- 112 Joins ---------- */
  (() => { /* equi join and natural join */
    let b = tx(16, 18, 'EMP', { a: 'start', b: 1, z: 11 }) + table(16, 26, [['ename', 60], ['dno', 40]], [['Ravi', '10'], ['Sara', '20'], ['Tom', '10']], { mono: 1, z: 11.5 });
    b += tx(150, 18, 'DEPT', { a: 'start', b: 1, z: 11 }) + table(150, 26, [['dno', 40], ['dname', 60]], [['10', 'Sales'], ['20', 'HR'], ['30', 'IT']], { mono: 1, z: 11.5 });
    b += mono(16, 136, 'SELECT * FROM EMP, DEPT', { z: 11, b: 1 }) + mono(16, 151, 'WHERE EMP.dno = DEPT.dno;', { z: 11, b: 1 }) + table(16, 160, [['ename', 60], ['dno', 40], ['dno', 40], ['dname', 60]], [['Ravi', '10', '10', 'Sales'], ['Sara', '20', '20', 'HR'], ['Tom', '10', '10', 'Sales']], { mono: 1, z: 11.5 });
    b += tx(16, 266, 'Equi-join: dno appears TWICE.', { a: 'start', z: 10.5 }) + tx(16, 282, 'Dept 30 has no match, so it is left out.', { a: 'start', z: 10.5 });
    b += mono(290, 136, 'SELECT * FROM EMP', { z: 11, b: 1 }) + mono(290, 151, 'NATURAL JOIN DEPT;', { z: 11, b: 1 }) + table(290, 160, [['dno', 40], ['ename', 60], ['dname', 60]], [['10', 'Ravi', 'Sales'], ['20', 'Sara', 'HR'], ['10', 'Tom', 'Sales']], { mono: 1, z: 11.5 });
    b += tx(290, 266, 'Natural join: common column', { a: 'start', z: 10.5 }) + tx(290, 282, 'shown ONCE, matched by name.', { a: 'start', z: 10.5 });
    b += tx(300, 60, 'Write table.column when', { a: 'start', z: 10.5 }) + tx(300, 74, 'both tables have the column.', { a: 'start', z: 10.5 });
    add(['112:equi', '112:natural', '112:join-write', '112:join-on', '112:join-ideas'], 500, 296, b, 'Joining on the common column dno. An equi-join keeps both dno columns; a natural join matches columns with the same name automatically and shows the common column once. Rows without a match (dept 30) do not appear in either.');
  })();
  (() => { /* join then group */
    let b = mono(16, 20, 'SELECT dname, COUNT(*) FROM EMP, DEPT', { z: 11.5, b: 1 }) + mono(16, 36, 'WHERE EMP.dno = DEPT.dno GROUP BY dname;', { z: 11.5, b: 1 });
    b += box(16, 52, 110, 30, '1. join rows', { f: C.pb, c: K.blue }) + flow(126, 67, 156, 67) + box(158, 52, 120, 30, '2. group by dname', { f: C.pv, c: C.vio }) + flow(278, 67, 308, 67) + box(310, 52, 100, 30, '3. count', { f: C.py, c: K.orange });
    b += table(16, 96, [['dname', 70], ['COUNT(*)', 80]], [['Sales', '2'], ['HR', '1']], { mono: 1, z: 11.5 });
    b += tx(190, 120, 'Using the EMP and DEPT rows above.', { a: 'start', z: 10.5 });
    add('112:join-group', 430, 170, b, 'A join can be followed by GROUP BY: first the matching rows are joined, then grouped, then each group is counted. Row order in the output may vary.');
  })();

  /* ---------- 113 Python and MySQL ---------- */
  (() => { /* connector flow */
    const st = [['import mysql.connector', ''], ['con = mysql.connector.connect(', 'host, user, passwd, database)'], ['cur = con.cursor()', ''], ['cur.execute(query)', ''], ['fetchone() / fetchall()', 'for SELECT'], ['con.commit()', 'for INSERT, UPDATE, DELETE'], ['con.close()', '']];
    let b = '';
    st.forEach(([c, n], i) => { const y = 12 + i * 40; b += rc(16, y, 270, 30, { rx: 6, f: i === 5 ? C.py : i === 4 ? C.pb : '#f6f8fb', c: i === 5 ? K.orange : i === 4 ? K.blue : '#c9d4df' }) + mono(26, y + (n && i === 1 ? 13 : 19), c, { z: 11 }) + (n && i === 1 ? mono(26, y + 26, '  ' + n, { z: 11 }) : '') + (n && i !== 1 ? tx(296, y + 19, n, { a: 'start', z: 11, c: i === 5 ? K.orange : K.blue }) : ''); if (i < 6) b += ar(150, y + 30, 150, y + 40, { c: K.gray, s: 5 }); });
    b += tx(296, 71, 'check: con.is_connected()', { a: 'start', z: 10.5 });
    b += tx(296, 246, 'No commit = the change is lost.', { a: 'start', z: 11, b: 1, c: K.red });
    add(['113:connect', '113:cursor', '113:commit'], 500, 292, b, 'The steps of every Python-MySQL program. connect() opens the link, cursor() gives the object that runs queries, execute() sends SQL. A SELECT is read with the fetch methods; an INSERT, UPDATE or DELETE is only saved after con.commit().');
  })();
  (() => { /* fetch methods on a result set */
    let b = tx(16, 18, 'Result set of SELECT * FROM STU (4 rows)', { a: 'start', b: 1, z: 11 });
    const R = ["(1, 'Anu', 92)", "(2, 'Ben', 78)", "(3, 'Chitra', 85)", "(4, 'Dev', 64)"], col = [C.pb, C.pv, C.pv, C.pgr];
    R.forEach((r, i) => { b += rc(16, 28 + i * 26, 170, 22, { f: col[i], c: 'none' }) + mono(24, 43 + i * 26, r, { z: 11.5 }); });
    b += mono(206, 43, 'cur.fetchone()    -> (1, ...)  a tuple', { z: 11 }) + mono(206, 82, 'cur.fetchmany(2)  -> [(2, ...), (3, ...)]', { z: 11 }) + mono(206, 121, 'cur.fetchall()    -> [(4, ...)]  rest', { z: 11 });
    b += tx(16, 160, 'Each fetch continues where the last one stopped.', { a: 'start', z: 10.5 }) + tx(16, 176, 'With nothing left: fetchone() gives None, fetchall() gives [].', { a: 'start', z: 10.5 });
    b += tx(16, 194, 'cur.rowcount: rows fetched so far (SELECT) or rows changed (UPDATE, DELETE).', { a: 'start', z: 10.5 });
    add(['113:fetch', '113:rows'], 520, 206, b, 'The fetch methods read the result set in order, like a file pointer. fetchone returns one row as a tuple, fetchmany(n) a list of up to n tuples, and fetchall a list of all the remaining rows.');
  })();
  (() => { /* parameterised query */
    let b = code(16, 14, ['r = int(input("Roll: "))', 'q = "SELECT * FROM STU WHERE Roll = {}".format(r)', 'cur.execute(q)', '', 'q = "UPDATE STU SET Marks = %s WHERE Roll = %s"', 'cur.execute(q, (95, r))', 'con.commit()'], { w: 420, z: 11 });
    b += tx(16, 160, 'The values go into the placeholders {} or %s, in order.', { a: 'start', z: 10.5 }) + tx(16, 176, 'With format, text values need quotes in the SQL: \'{}\'.', { a: 'start', z: 10.5 });
    add('113:params', 452, 188, b, 'Putting Python values into a query, either with str.format and {} or with %s placeholders and a tuple passed to execute. Remember commit() after a change.');
  })();
})(typeof window !== 'undefined' ? window : globalThis);
