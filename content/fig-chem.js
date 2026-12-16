/* Chemistry diagrams for the review notes. Drawn in code as SVG (sharp on any screen, offline), using the shared helpers from fig-phy.js.
   SZF['ch:leaf'] = [{ svg, cap }], chapters 201-210. Graph shapes are computed from the equations; data values are NCERT figures. */
(function (root) {
  const G = root.SZFIG; if (!G) return;
  const F = root.SZF = root.SZF || {};
  const { K, P, svg, ln, ar, dbl, pl, pg, pa, ci, rc, tx, lab, sb, sp, axes, plot, arc, rad, head } = G;
  const add = (key, w, h, body, cap) => { (F[key] = F[key] || []).push({ svg: svg(w, h, body, cap), cap }); };
  const C = { ...K, teal: '#0b8a6b', amber: '#d97706', pale: '#eef6f2', paleb: '#eaf2fb', palep: '#f3ecfb' };
  /* benzene ring: vertex i at angle -90 + 60 i (0 = top). sub(i, label) draws a bond out of vertex i with a label */
  const V = (cx, cy, r, i) => [cx + r * Math.cos(rad(-90 + 60 * i)), cy + r * Math.sin(rad(-90 + 60 * i))];
  const ring = (cx, cy, r = 24, o = {}) => pg([0, 1, 2, 3, 4, 5].map(i => V(cx, cy, r, i)), { c: o.c || K.ink, w: 1.6 }) + (o.kek ? '' : ci(cx, cy, r * 0.58, { c: o.c || K.ink, w: 1.2 }));
  const sub = (cx, cy, r, i, label, o = {}) => { const [x, y] = V(cx, cy, r, i), [x2, y2] = V(cx, cy, r + (o.L || 16), i), [xt, yt] = V(cx, cy, r + (o.L || 16) + (o.g || 12), i); return ln(x, y, x2, y2) + tx(xt, yt + 4.5, label, { z: o.z || 12.5, c: o.c, a: o.a }); };
  const box = (x, y, w, h, t, o = {}) => rc(x, y, w, h, { rx: 7, f: o.f || '#fff', c: o.c || K.gray, w: 1.2 }) + (Array.isArray(t) ? t : [t]).map((s, i, a) => tx(x + w / 2, y + h / 2 + 4.5 + (i - (a.length - 1) / 2) * 15, s, { z: o.z || 12, b: o.b, c: o.tc })).join('');
  const flow = (x1, y1, x2, y2, t, o = {}) => ar(x1, y1, x2, y2, { c: o.c || K.gray, s: 7, w: 1.3 }) + (t ? tx((x1 + x2) / 2 + (o.dx || 0), (y1 + y2) / 2 + (o.dy === undefined ? -6 : o.dy), t, { z: o.z || 10.5, c: o.tc || K.ink, a: o.a }) : '');


  /* horizontal bar chart: rows [label, value, colour, note]; value axis from lo to hi mapped to x0..x1 */
  const hbars = (rows, o) => { const { x0, x1, y0, rh = 22, lo = 0, hi, fmt = v => String(v) } = o, X = v => x0 + (v - lo) / (hi - lo) * (x1 - x0); let s = ln(X(Math.max(lo, 0)), y0 - 6, X(Math.max(lo, 0)), y0 + rows.length * rh - 4, { c: K.gray, w: 1 });
    rows.forEach(([l, v, c, n], i) => { const y = y0 + i * rh, a = X(Math.max(lo, 0)), b = X(v); s += rc(Math.min(a, b), y, Math.abs(b - a), rh - 7, { f: c || K.blue, c: 'none', o: 0.85 }) + tx(x0 - 8, y + rh / 2, l, { a: 'end', z: 11.5 }) + tx(v >= 0 ? b + 5 : b - 5, y + rh / 2, fmt(v), { a: v >= 0 ? 'start' : 'end', z: 11, b: 1 }) + (n ? tx(o.nx || x1 + 10, y + rh / 2, n, { a: 'start', z: 10.5, c: K.gray }) : ''); });
    return s; };
  /* wedge (towards viewer) and hashed (away) bonds for 3D structures */
  const wedge = (x1, y1, x2, y2, w = 4.5) => { const L = Math.hypot(x2 - x1, y2 - y1), nx = -(y2 - y1) / L * w, ny = (x2 - x1) / L * w; return pg([[x1, y1], [x2 + nx, y2 + ny], [x2 - nx, y2 - ny]], { f: K.ink }); };
  const hash = (x1, y1, x2, y2, w = 4.5) => { const L = Math.hypot(x2 - x1, y2 - y1), nx = -(y2 - y1) / L, ny = (x2 - x1) / L; let s = ''; for (let i = 1; i <= 6; i++) { const t = i / 6, x = x1 + (x2 - x1) * t, y = y1 + (y2 - y1) * t, h = w * t; s += ln(x + nx * h, y + ny * h, x - nx * h, y - ny * h, { w: 1.2 }); } return s; };
  /* orbital box with 0, 1, 2 electrons, or L = a ligand electron pair (red) */
  const obox = (x, y, e, w = 16, h = 20) => { let s = rc(x, y, w, h, { f: e === 'L' ? '#fde9e7' : '#fff', c: K.ink, w: 1 }); const up = (xx, c) => ar(xx, y + h - 4, xx, y + 3, { c, s: 5, w: 1.3 }), dn = xx => ar(xx, y + 3, xx, y + h - 4, { c: e === 'L' ? K.red : K.blue, s: 5, w: 1.3 }); if (e === 1) s += up(x + w / 2, K.blue); if (e === 2) s += up(x + w * 0.32, K.blue) + dn(x + w * 0.68); if (e === 'L') s += up(x + w * 0.32, K.red) + dn(x + w * 0.68); return s; };
  const orow = (x, y, es, w = 16) => es.map((e, i) => obox(x + i * w, y, e, w)).join('');
  /* reaction map: arrow from a centre box (cx, cy, half sizes hw, hh) to a target box */
  const spoke = (cx, cy, hw, hh, x, y, w, h, t, r, o = {}) => { const dx = x + w / 2 - cx, dy = y + h / 2 - cy, k1 = Math.min(hw / Math.abs(dx || 1e-9), hh / Math.abs(dy || 1e-9)), k2 = Math.min(w / 2 / Math.abs(dx || 1e-9), h / 2 / Math.abs(dy || 1e-9)); const x1 = cx + dx * k1 * 1.04, y1 = cy + dy * k1 * 1.04, x2 = cx + dx * (1 - k2 * 1.06), y2 = cy + dy * (1 - k2 * 1.06);
    return (o.inv ? ar(x2, y2, x1, y1, { c: K.gray, s: 7, w: 1.2 }) : ar(x1, y1, x2, y2, { c: K.gray, s: 7, w: 1.2 })) + box(x, y, w, h, t, { z: o.z || 11, f: o.f }) + (r ? lab((x1 + x2) / 2 + (o.rx || 0), (y1 + y2) / 2 + 4 + (o.ry || 0), r, { z: o.rz || 10, c: o.rc || C.teal }) : ''); };

  /* ---------- 201 Solutions ---------- */
  (() => { /* Raoult's law, ideal solution */
    const x0 = 60, y0 = 190, W = 260, H = 150, X = x => x0 + x * W, Y = p => y0 - p * H / 100, pA = 80, pB = 35;
    let b = ln(X(1), y0, X(1), y0 - H, { c: K.gray, w: 1 }) + axes(x0, y0, W + 20, H + 20, '', 'p');
    b += pl([[X(0), Y(0)], [X(1), Y(pA)]], { c: K.blue, w: 2 }) + pl([[X(0), Y(pB)], [X(1), Y(0)]], { c: K.red, w: 2 }) + pl([[X(0), Y(pB)], [X(1), Y(pA)]], { c: C.teal, w: 2.6 });
    b += tx(X(1) + 6, Y(pA) + 4, `p°${sb('A')}`, { a: 'start', z: 12 }) + tx(x0 - 6, Y(pB) + 4, `p°${sb('B')}`, { a: 'end', z: 12 });
    b += tx(X(0.7), Y(pA * 0.7) + 24, `p${sb('A')} = p°${sb('A')}x${sb('A')}`, { c: K.blue, z: 11.5 }) + tx(X(0.3), Y(pB * 0.7) + 22, `p${sb('B')} = p°${sb('B')}x${sb('B')}`, { c: K.red, z: 11.5 }) + tx(X(0.3), Y(pB + 45 * 0.3) - 22, `p${sb('total')} = p${sb('A')} + p${sb('B')}`, { c: C.teal, z: 12, b: 1 });
    b += tx(x0, y0 + 16, `x${sb('A')} = 0`, { z: 11 }) + tx(X(1), y0 + 16, `x${sb('A')} = 1`, { z: 11 }) + tx(X(0.5), y0 + 32, `mole fraction of A →   (x${sb('B')} = 1 − x${sb('A')})`, { z: 11 });
    add('201:raoult', 380, 236, b, 'Raoult\'s law for two volatile liquids: each partial pressure is a straight line through zero, and the total vapour pressure is a straight line joining p°<sub>B</sub> to p°<sub>A</sub>. An ideal solution follows these lines at every composition.');
  })();
  (() => { /* positive and negative deviation */
    let b = '';
    const panel = (ox, title, sign, col) => {
      const x0 = ox + 30, y0 = 170, W = 150, H = 120, X = x => x0 + x * W, Y = p => y0 - p * H / 100, pA = 75, pB = 40;
      let s = axes(x0, y0, W + 14, H + 14, '', 'p') + ln(X(1), y0, X(1), y0 - H, { c: K.gray, w: 1 });
      s += pl([[X(0), Y(pB)], [X(1), Y(pA)]], { c: K.gray, w: 1.2, d: '5 4' });
      s += plot(x => pB + (pA - pB) * x + sign * 70 * x * (1 - x), 0, 1, X, Y, { c: col, w: 2.4 });
      s += tx(ox + 105, 26, title, { b: 1, z: 12.5, c: col }) + tx(X(0.5), y0 + 16, `x${sb('A')} →`, { z: 11 });
      return s;
    };
    b += panel(0, 'Positive deviation', 1, K.red) + panel(210, 'Negative deviation', -1, K.blue);
    b += tx(105, 205, 'A-B weaker than A-A, B-B', { z: 11 }) + tx(105, 220, `ΔH${sb('mix')} > 0, ΔV${sb('mix')} > 0`, { z: 11 }) + tx(105, 235, 'ethanol + water: min-boiling azeotrope', { z: 10.5, c: K.gray });
    b += tx(315, 205, 'A-B stronger than A-A, B-B', { z: 11 }) + tx(315, 220, `ΔH${sb('mix')} < 0, ΔV${sb('mix')} < 0`, { z: 11 }) + tx(315, 235, 'HNO₃ + water: max-boiling azeotrope', { z: 10.5, c: K.gray });
    add('201:deviation', 420, 245, b, 'Dashed line: ideal (Raoult) behaviour. Weaker attractions in the mixture let molecules escape more easily, so the vapour pressure is higher than ideal (positive deviation). Stronger attractions, as in chloroform + acetone with hydrogen bonding, give lower vapour pressure (negative deviation).');
  })();
  (() => { /* boiling point elevation */
    const x0 = 50, y0 = 185, W = 300, H = 150, X = t => x0 + t * W, Y = p => y0 - p * H;
    let b = axes(x0, y0, W + 15, H + 15, 'T', 'p');
    const f = (t, s) => 0.08 * Math.exp(2.6 * (t - s)) ;
    b += plot(t => f(t, 0), 0, 1, X, Y, { c: K.blue }) + plot(t => f(t, 0.12), 0.12, 1, X, Y, { c: K.red });
    const p1 = 0.62, tb = Math.log(p1 / 0.08) / 2.6, tbs = tb + 0.12;
    b += ln(x0, Y(p1), X(tbs), Y(p1), { c: K.gray, w: 1, d: '4 4' }) + tx(x0 - 6, Y(p1) + 4, '1 atm', { a: 'end', z: 11 });
    b += ln(X(tb), Y(p1), X(tb), y0, { c: K.blue, w: 1, d: '4 4' }) + ln(X(tbs), Y(p1), X(tbs), y0, { c: K.red, w: 1, d: '4 4' });
    b += tx(X(tb), y0 + 16, `T${sp('o')}${sb('b')}`, { z: 12, c: K.blue }) + tx(X(tbs), y0 + 16, `T${sb('b')}`, { z: 12, c: K.red }) + dbl(X(tb), y0 - 22, X(tbs), y0 - 22, { c: K.ink }) + tx((X(tb) + X(tbs)) / 2, y0 - 28, `ΔT${sb('b')}`, { z: 12, b: 1 });
    b += tx(X(0.5), Y(f(0.5, 0)) - 8, 'pure solvent', { c: K.blue, z: 11.5, a: 'end' }) + tx(X(0.9) + 6, Y(f(0.9, 0.12)) + 22, 'solution', { c: K.red, z: 11.5, a: 'start' });
    add('201:elevation', 380, 215, b, 'A non-volatile solute lowers the vapour pressure at every temperature, so the solution must be heated further before its vapour pressure reaches 1 atm. ΔT<sub>b</sub> = K<sub>b</sub> m (× i for electrolytes).');
  })();
  (() => { /* freezing point depression */
    const x0 = 50, y0 = 185, W = 300, H = 150, X = t => x0 + t * W, Y = p => y0 - p * H;
    let b = axes(x0, y0, W + 15, H + 15, 'T', 'p');
    const liq = t => 0.25 * Math.exp(1.4 * (t - 0.5)), sol = t => 0.06 * Math.exp(5.5 * (t - 0.32)), sln = t => liq(t) * 0.6;
    const tf = 0.5 + Math.log(sol(0.5) / 0.25) / 1.4; /* intersection of liquid and solid curves */
    let ts = 0.5; for (let i = 0; i < 60; i++) ts = ts - (sol(ts) - sln(ts)) / (5.5 * sol(ts) - 1.4 * sln(ts));
    let tl = 0.5; for (let i = 0; i < 60; i++) tl = tl - (sol(tl) - liq(tl)) / (5.5 * sol(tl) - 1.4 * liq(tl));
    b += plot(sol, 0.05, tl + 0.04, X, Y, { c: K.gray }) + plot(liq, tl - 0.03, 1, X, Y, { c: K.blue }) + plot(sln, ts - 0.03, 1, X, Y, { c: K.red });
    b += ln(X(tl), Y(liq(tl)), X(tl), y0, { c: K.blue, w: 1, d: '4 4' }) + ln(X(ts), Y(sln(ts)), X(ts), y0, { c: K.red, w: 1, d: '4 4' });
    b += tx(X(tl), y0 + 16, `T${sp('o')}${sb('f')}`, { z: 12, c: K.blue }) + tx(X(ts) - 4, y0 + 16, `T${sb('f')}`, { z: 12, c: K.red }) + dbl(X(ts), y0 + 26, X(tl), y0 + 26) + tx((X(ts) + X(tl)) / 2, y0 + 42, `ΔT${sb('f')}`, { z: 12, b: 1 });
    b += tx(X(0.18), Y(sol(0.18)) - 10, 'solid solvent', { z: 11, c: K.gray }) + tx(X(0.9), Y(liq(0.9)) - 8, 'liquid solvent', { z: 11, c: K.blue, a: 'end' }) + tx(X(0.93), Y(sln(0.93)) + 16, 'solution', { z: 11, c: K.red, a: 'end' });
    add('201:depression', 380, 232, b, 'The solution freezes where its (lower) vapour pressure curve meets the vapour pressure curve of the solid solvent, which is at a lower temperature. ΔT<sub>f</sub> = K<sub>f</sub> m (× i for electrolytes).');
  })();
  (() => { /* osmosis and reverse osmosis */
    let b = '';
    const tube = (ox, rev) => {
      let s = pa(`M${ox},40 L${ox},190 L${ox + 160},190 L${ox + 160},40`, { w: 2 }) + ln(ox + 80, 70, ox + 80, 190, { c: C.amber, w: 3, d: '3 3' });
      const hl = rev ? 95 : 120, hr = rev ? 120 : 80;
      s += rc(ox + 2, hl, 77, 188 - hl, { f: C.paleb, c: 'none' }) + rc(ox + 81, hr, 77, 188 - hr, { f: '#fde9e7', c: 'none' });
      s += tx(ox + 40, 180, 'solvent', { z: 11 }) + tx(ox + 120, 180, 'solution', { z: 11 }) + tx(ox + 80, 205, 'semipermeable membrane', { z: 10.5, c: C.amber });
      for (let i = 0; i < 6; i++) s += ci(ox + 92 + (i % 3) * 22, 140 + Math.floor(i / 3) * 20 + (rev ? 0 : 0), 3.5, { f: K.red, c: 'none' });
      if (!rev) s += ar(ox + 60, 150, ox + 100, 150, { c: K.blue, s: 8 }) + dbl(ox + 150, 80, ox + 150, 120) + tx(ox + 156, 104, 'h', { a: 'start', i: 1 }) + tx(ox + 80, 28, 'Osmosis', { b: 1, z: 13 });
      else s += ar(ox + 100, 150, ox + 60, 150, { c: K.blue, s: 8 }) + ar(ox + 120, 55, ox + 120, 98, { c: K.red, s: 9, w: 2.4 }) + tx(ox + 126, 70, 'P > π', { a: 'start', z: 12, c: K.red }) + rc(ox + 82, 98, 76, 6, { f: K.gray, c: 'none' }) + tx(ox + 80, 28, 'Reverse osmosis', { b: 1, z: 13 });
      return s;
    };
    b += tube(20, false) + tube(230, true);
    add('201:osmotic', 420, 215, b, 'Solvent flows through the membrane into the solution until the extra hydrostatic pressure (height h) balances it: that pressure is the osmotic pressure, π = CRT (× i). Pushing on the solution with more than π drives solvent back out: reverse osmosis, used to desalinate sea water.');
  })();
  (() => { /* van't Hoff factor bars */
    const d = [['glucose', 1, K.gray], ['KCl', 2, K.blue], ['K₂SO₄', 3, K.blue], ['K₄[Fe(CN)₆]', 5, K.blue], ['CH₃COOH in benzene', 0.5, K.red]];
    const x0 = 70, y0 = 182, bw = 46, gap = 26, Y = v => y0 - v * 24;
    let b = ln(x0 - 10, y0, x0 + d.length * (bw + gap), y0, { w: 1.3 }) + ln(x0 - 10, Y(1), x0 + d.length * (bw + gap), Y(1), { c: K.gray, w: 1, d: '4 4' }) + tx(x0 - 14, Y(1) + 4, 'i = 1', { a: 'end', z: 11 });
    d.forEach(([n, v, c], k) => { const x = x0 + k * (bw + gap); b += rc(x, Y(v), bw, y0 - Y(v), { f: c, c: 'none', o: 0.85 }) + tx(x + bw / 2, Y(v) - 6, String(v), { b: 1, z: 12.5 }) + tx(x + bw / 2, y0 + 15, n.length > 12 ? n.split(' ')[0] : n, { z: 10.5 }) + (n.length > 12 ? tx(x + bw / 2, y0 + 28, n.split(' ').slice(1).join(' '), { z: 10.5 }) : ''); });
    b += tx(205, 26, 'Ideal i (complete dissociation or dimerisation)', { b: 1, z: 12 });
    add('201:vanthoff', 420, 228, b, 'i = number of particles after dissociation or association ÷ particles taken. Electrolytes give i > 1 (abnormally low molar mass); acetic acid pairs up as dimers in benzene, so i is about 0.5 (abnormally high molar mass). Real values are a little less than ideal because of ion pairing.');
  })();
  (() => { /* Henry's law */
    const x0 = 55, y0 = 175, W = 260, H = 140, X = x => x0 + x * W, Y = p => y0 - p * H;
    let b = axes(x0, y0, W + 15, H + 15, `x (mole fraction of gas in solution)`, 'p');
    b += pl([[X(0), Y(0)], [X(0.45), Y(1)]], { c: K.red, w: 2.2 }) + pl([[X(0), Y(0)], [X(1), Y(0.62)]], { c: K.blue, w: 2.2 });
    b += tx(X(0.47), Y(0.95), `gas 1: larger K${sb('H')}`, { a: 'start', z: 11.5, c: K.red }) + tx(X(0.97), Y(0.62) - 8, `gas 2: smaller K${sb('H')}`, { a: 'end', z: 11.5, c: K.blue });
    b += tx(X(0.74), Y(0.12) + 5, `p = K${sb('H')} x`, { z: 13, b: 1 });
    add('201:henry', 360, 205, b, 'At constant temperature the partial pressure of a gas is proportional to its mole fraction in the solution; the slope is K<sub>H</sub>. A larger K<sub>H</sub> means lower solubility at the same pressure. K<sub>H</sub> rises with temperature, so gases dissolve less in warm water.');
  })();

  /* ---------- 202 Electrochemistry ---------- */
  (() => { /* Daniell cell */
    let b = '';
    const beaker = (x, sol, metal, col, lbl) => pa(`M${x},90 L${x},200 L${x + 110},200 L${x + 110},90`, { w: 2 }) + rc(x + 2, 115, 106, 83, { f: col, c: 'none', o: 0.5 }) + rc(x + 45, 70, 20, 110, { f: metal, c: K.ink, w: 1.2 }) + tx(x + 55, 215, sol, { z: 11 }) + tx(x < 200 ? x + 50 : x + 70, 62, lbl, { z: 11.5, b: 1, a: x < 200 ? 'end' : 'start' });
    b += beaker(30, 'ZnSO₄(aq)', '#9aa6b2', '#dfe8f0', 'Zn anode (−)') + beaker(260, 'CuSO₄(aq)', '#c97a40', '#bfe0f5', 'Cu cathode (+)');
    b += pa('M110,135 L110,100 Q205,60 300,100 L300,135', { w: 9, c: '#e9d7a8' }) + pa('M110,135 L110,100 Q205,60 300,100 L300,135', { w: 1.2 }) + tx(205, 118, 'salt bridge', { z: 10.5 }) + tx(205, 132, '(KCl in agar)', { z: 10.5 });
    b += ln(85, 70, 85, 30) + ln(85, 30, 185, 30) + ci(205, 30, 18, { f: '#fff' }) + tx(205, 35, 'V', { b: 1, z: 14 }) + ln(225, 30, 325, 30) + ln(325, 30, 325, 70);
    b += ar(115, 20, 175, 20, { c: K.blue, s: 7 }) + tx(145, 14, 'e⁻', { c: K.blue, z: 12 }) + ar(235, 20, 295, 20, { c: K.blue, s: 7 });
    b += tx(85, 240, 'Zn → Zn²⁺ + 2e⁻', { z: 11.5, c: K.red }) + tx(315, 240, 'Cu²⁺ + 2e⁻ → Cu', { z: 11.5, c: K.blue }) + tx(200, 262, 'Zn(s) | Zn²⁺(aq) || Cu²⁺(aq) | Cu(s)     E°cell = 0.34 − (−0.76) = 1.10 V', { z: 11.5, b: 1 });
    add('202:cell-rep', 432, 272, b, 'Daniell cell. Oxidation at the zinc anode (negative), reduction at the copper cathode (positive). Electrons flow through the wire from Zn to Cu; the salt bridge completes the circuit and keeps both solutions neutral. Notation: anode on the left, cathode on the right, || for the salt bridge.');
  })();
  (() => { /* molar conductivity vs root c */
    const x0 = 55, y0 = 180, W = 270, H = 150, X = x => x0 + x * W, Y = v => y0 - v * H;
    let b = axes(x0, y0, W + 15, H + 15, '√c', 'Λm');
    b += plot(x => 0.78 - 0.32 * x, 0, 0.95, X, Y, { c: K.blue }) + pl([[X(0), Y(0.78)], [X(0.1), Y(0.78 - 0.032)]], { c: K.blue, w: 1.2, d: '4 4' });
    b += plot(x => 0.95 / (1 + 22 * x), 0.012, 0.95, X, Y, { c: K.red });
    b += tx(X(0.6), Y(0.6) - 8, 'KCl (strong electrolyte)', { c: K.blue, z: 11.5, a: 'start' }) + tx(X(0.25), Y(0.15) - 6, 'CH₃COOH (weak electrolyte)', { c: K.red, z: 11.5, a: 'start' });
    b += tx(x0 - 6, Y(0.78) + 4, 'Λ°m', { a: 'end', z: 12, c: K.blue }) + tx(X(0.5), y0 + 30, 'strong: Λm = Λ°m − A√c, extrapolate to get Λ°m;  weak: use Kohlrausch\'s law', { z: 10.5 });
    add('202:conductance', 380, 220, b, 'Molar conductivity rises on dilution for every electrolyte. For a strong electrolyte it rises gently and linearly with √c, so Λ°m is the intercept. A weak electrolyte ionises much more on dilution, so Λm shoots up near zero concentration and Λ°m cannot be read from the graph.');
    add('202:kohlrausch', 380, 220, b, 'Kohlrausch\'s law: Λ°m = ν₊λ°₊ + ν₋λ°₋. For acetic acid, Λ°m = Λ°m(CH₃COONa) + Λ°m(HCl) − Λ°m(NaCl), found from strong electrolytes because the weak acid\'s curve cannot be extrapolated.');
  })();
  (() => { /* Nernst: E vs log Q */
    const x0 = 70, y0 = 160, W = 260, H = 120, X = q => x0 + (q + 3) / 6 * W, Y = e => y0 - (e - 0.9) / 0.4 * H;
    let b = ln(x0, y0, x0 + W + 10, y0, { w: 1.3 }) + ar(x0, y0 + 10, x0, y0 - H - 12, { s: 8, w: 1.3 }) + tx(x0 + W + 8, y0 + 17, 'log Q', { a: 'end', i: 1 }) + tx(x0 + 7, y0 - H - 4, 'E cell', { a: 'start', i: 1 });
    b += plot(q => 1.10 - 0.0295 * q, -3, 3, X, Y, { c: K.teal || C.teal }) + ln(X(0), y0, X(0), Y(1.10), { c: K.gray, w: 1, d: '4 4' }) + ln(x0, Y(1.10), X(0), Y(1.10), { c: K.gray, w: 1, d: '4 4' });
    b += tx(x0 - 6, Y(1.10) + 4, 'E°', { a: 'end', z: 12 }) + tx(X(0), y0 + 15, '0', { z: 11 }) ;
    b += tx(X(0.3), Y(1.18), 'slope = −0.059/n', { a: 'start', z: 12, b: 1 }) + tx(200, 200, 'E = E° − (0.059/n) log Q   at 298 K', { z: 12.5, b: 1 });
    b += tx(200, 218, 'For Zn + Cu²⁺ → Zn²⁺ + Cu:  Q = [Zn²⁺]/[Cu²⁺], n = 2', { z: 11 });
    add('202:nernst', 400, 228, b, 'More product ions (larger Q) lower the cell emf; more reactant ions raise it. When Q = 1 (log Q = 0), E = E°. At equilibrium E = 0, which gives E° = (0.059/n) log K<sub>c</sub>.');
  })();
  (() => { /* G-E-K triangle */
    let b = '';
    const pos = { G: [200, 40], E: [70, 190], K: [330, 190] };
    b += box(150, 20, 100, 40, 'ΔG°', { b: 1, z: 15, f: C.pale }) + box(20, 170, 100, 40, 'E°cell', { b: 1, z: 15, f: C.paleb }) + box(280, 170, 100, 40, 'K', { b: 1, z: 15, f: C.palep });
    b += dbl(150, 60, 90, 170, { c: K.gray }) + dbl(250, 60, 310, 170, { c: K.gray }) + dbl(120, 190, 280, 190, { c: K.gray });
    b += tx(92, 110, 'ΔG° = −nFE°', { z: 12, a: 'end' }) + tx(308, 110, 'ΔG° = −2.303RT log K', { z: 12, a: 'start' }) + tx(200, 182, 'E° = (0.059/n) log K', { z: 12 });
    b += tx(200, 236, 'Spontaneous: ΔG° < 0  ⇔  E° > 0  ⇔  K > 1', { z: 12.5, b: 1, c: C.teal });
    add('202:gibbs', 484, 248, `<g transform="translate(25,0)">${b}</g>`, 'The three measures of how far a cell reaction goes are linked. Use F = 96 500 C mol⁻¹ and give ΔG in J mol⁻¹ (n is the number of electrons in the balanced equation).');
  })();
  (() => { /* electrolysis of brine */
    let b = pa('M70,60 L70,200 L330,200 L330,60', { w: 2 }) + rc(72, 90, 256, 108, { f: '#dfeef9', c: 'none' });
    b += rc(110, 40, 20, 140, { f: '#555', c: 'none' }) + rc(270, 40, 20, 140, { f: '#555', c: 'none' }) + ln(120, 40, 120, 20) + ln(280, 40, 280, 20) + ln(120, 20, 180, 20) + ln(220, 20, 280, 20) + ln(185, 12, 185, 28, { w: 2.5 }) + ln(195, 16, 195, 24, { w: 2.5 }) + ln(180, 20, 185, 20) + ln(195, 20, 220, 20);
    b += tx(120, 225, 'anode (+)', { z: 11.5 }) + tx(280, 225, 'cathode (−)', { z: 11.5 }) + tx(200, 190, 'NaCl(aq)', { z: 11 });
    for (let i = 0; i < 5; i++) b += ci(140 + (i % 2) * 6, 160 - i * 18, 4, { c: '#7fa83a' }) + ci(258 - (i % 2) * 6, 160 - i * 18, 4, { c: K.blue });
    b += tx(150, 75, 'Cl₂', { a: 'start', c: '#5d7f20', b: 1 }) + tx(250, 75, 'H₂', { a: 'end', c: K.blue, b: 1 });
    b += tx(200, 248, 'Anode: 2Cl⁻ → Cl₂ + 2e⁻ (O₂ needs an overpotential)', { z: 11 }) + tx(200, 264, 'Cathode: 2H₂O + 2e⁻ → H₂ + 2OH⁻   (solution becomes NaOH)', { z: 11 });
    add('202:electrolysis', 400, 272, b, 'Electrolysis of aqueous NaCl. At the cathode water is reduced rather than Na⁺ (much more negative E°). At the anode O₂ should form on E° grounds, but its overpotential is high, so Cl⁻ is oxidised to Cl₂.');
  })();
  (() => { /* H2-O2 fuel cell */
    let b = rc(110, 50, 180, 150, { f: '#eef4f8' }) + rc(125, 60, 18, 130, { f: '#555', c: 'none' }) + rc(257, 60, 18, 130, { f: '#555', c: 'none' }) + tx(200, 130, 'conc. NaOH(aq)', { z: 11.5 });
    b += ar(40, 100, 122, 100, { c: K.blue }) + tx(40, 92, 'H₂ in', { a: 'start', c: K.blue, b: 1 }) + ar(360, 100, 278, 100, { c: K.red }) + tx(360, 92, 'O₂ in', { a: 'end', c: K.red, b: 1 });
    b += ar(278, 170, 360, 170, { c: K.gray }) + tx(360, 186, 'water out', { a: 'end', z: 11 });
    b += ln(134, 60, 134, 30) + ln(266, 60, 266, 30) + ln(134, 30, 266, 30) + ci(200, 30, 12, { f: '#fff' }) + tx(200, 35, 'L', { z: 12 }) + ar(150, 20, 182, 20, { c: K.blue, s: 6 }) + tx(166, 14, 'e⁻', { z: 11, c: K.blue });
    b += tx(134, 218, 'Anode: 2H₂ + 4OH⁻ → 4H₂O + 4e⁻', { z: 11 }) + tx(266, 236, 'Cathode: O₂ + 2H₂O + 4e⁻ → 4OH⁻', { z: 11 }) + tx(200, 256, 'Overall: 2H₂ + O₂ → 2H₂O', { z: 12, b: 1 });
    add('202:batteries', 400, 266, b, 'Hydrogen-oxygen fuel cell (used in the Apollo missions). Hydrogen and oxygen bubble through porous carbon electrodes (with a Pt or Pd catalyst) into concentrated NaOH solution; the energy of combustion becomes electricity directly, at about 70% efficiency and without pollution.');
  })();
  (() => { /* rusting */
    let b = rc(30, 150, 360, 40, { f: '#a9b4be', c: 'none' }) + tx(210, 178, 'iron', { z: 12, c: '#fff', b: 1 });
    b += pa('M80,150 Q210,60 340,150 Z', { f: '#d6ecfa', c: K.blue, w: 1.2 }) + tx(210, 96, 'water drop with dissolved O₂, CO₂', { z: 11 });
    b += rc(185, 146, 50, 8, { f: '#b5562a', c: 'none' }) + tx(210, 210, 'anode spot: Fe → Fe²⁺ + 2e⁻', { z: 11.5, c: K.red });
    b += lab(70, 132, 'cathode', { z: 11, c: K.blue }) + lab(350, 132, 'cathode', { z: 11, c: K.blue }) + ar(200, 165, 120, 165, { c: '#fff', s: 6 }) + tx(160, 162, 'e⁻', { z: 10, c: '#fff' });
    b += tx(210, 230, 'cathode: O₂ + 4H⁺ + 4e⁻ → 2H₂O;   then Fe²⁺ is oxidised to rust, Fe₂O₃·xH₂O', { z: 11 });
    add('202:corrosion', 420, 240, b, 'Rusting is an electrochemical cell on the metal surface. Iron dissolves where it acts as the anode, and oxygen is reduced at cathode regions nearby. Coating with zinc (more negative E°) protects iron even when scratched: sacrificial protection.');
  })();

  /* ---------- 203 Chemical kinetics ---------- */
  (() => { /* concentration vs time with tangent */
    const x0 = 50, y0 = 175, W = 300, H = 140, X = t => x0 + t * W, Y = c => y0 - c * H;
    let b = axes(x0, y0, W + 15, H + 15, 't', 'concentration');
    b += plot(t => Math.exp(-3 * t), 0, 1, X, Y, { c: K.red }) + plot(t => 1 - Math.exp(-3 * t), 0, 1, X, Y, { c: K.blue });
    const t1 = 0.3, c1 = Math.exp(-0.9), s = -3 * c1; b += pl([[X(t1 - 0.15), Y(c1 - 0.15 * s)], [X(t1 + 0.18), Y(c1 + 0.18 * s)]], { c: K.ink, w: 1.4 }) + ci(X(t1), Y(c1), 3.5, { f: K.ink, c: 'none' });
    b += tx(X(t1) + 10, Y(c1) - 6, 'slope = −d[R]/dt (instantaneous rate)', { a: 'start', z: 11 });
    b += tx(X(0.95), Y(0.08), '[R]', { c: K.red, b: 1, a: 'end' }) + tx(X(0.95), Y(0.8), '[P]', { c: K.blue, b: 1, a: 'end' });
    b += tx(200, 205, 'For aA + bB → cC:  rate = −(1/a)d[A]/dt = −(1/b)d[B]/dt = +(1/c)d[C]/dt', { z: 11.5 });
    add('203:rate-expr', 400, 215, b, 'Average rate = −Δ[R]/Δt over an interval; the instantaneous rate is the slope of the tangent at one moment. Dividing by the stoichiometric coefficients gives one rate for the whole reaction.');
  })();
  (() => { /* zero vs first order: four mini graphs */
    let b = '';
    const mini = (ox, oy, xl, yl, fn, col, title) => { const x0 = ox + 28, y0 = oy + 92, W = 120, H = 75; return axes(x0, y0, W + 8, H + 8, xl, yl) + plot(fn, 0, 1, t => x0 + t * W, v => y0 - v * H, { c: col }) + tx(x0 + W, oy < 100 ? oy + 22 : y0 - 8, title, { z: 11.5, b: 1, c: col, a: 'end' }); };
    b += tx(110, 18, 'Zero order', { b: 1, z: 13 }) + tx(310, 18, 'First order', { b: 1, z: 13 });
    b += mini(20, 26, 't', '[R]', t => 0.9 - 0.8 * t, K.blue, 'slope = −k') + mini(220, 26, 't', 'ln[R]', t => 0.9 - 0.8 * t, K.red, 'slope = −k');
    b += mini(20, 136, '[R]₀', 't½', t => 0.1 + 0.8 * t, K.blue, 't½ = [R]₀/2k') + mini(220, 136, '[R]₀', 't½', () => 0.5, K.red, 't½ = 0.693/k');
    b += tx(200, 270, 'unit of k: zero order mol L⁻¹ s⁻¹;  first order s⁻¹', { z: 11.5 });
    add('203:zero-pseudo', 400, 280, b, 'Learn these four shapes. A zero order reaction loses the same amount per second until it stops, so its half-life grows with the starting concentration. A first order reaction loses the same fraction per second, so its half-life is constant.');
    add('203:order', 400, 280, b, 'The order is found by experiment from the rate law, not from the balanced equation. Graph tests: a straight [R]-t plot means zero order; a straight ln[R]-t plot means first order.');
  })();
  (() => { /* first order decay with half-lives */
    const x0 = 50, y0 = 175, W = 300, H = 140, X = t => x0 + t * W / 4, Y = c => y0 - c * H;
    let b = axes(x0, y0, W + 15, H + 15, 't', '[R]');
    b += plot(t => Math.pow(0.5, t), 0, 4, X, Y, { c: K.red });
    [1, 2, 3].forEach(n => { const c = Math.pow(0.5, n); b += ln(X(n), y0, X(n), Y(c), { c: K.gray, w: 1, d: '4 4' }) + ln(x0, Y(c), X(n), Y(c), { c: K.gray, w: 1, d: '4 4' }) + tx(X(n), y0 + 15, `${n}t½`, { z: 11 }); });
    b += tx(x0 - 6, Y(1) + 4, '[R]₀', { a: 'end', z: 11 }) + tx(x0 - 6, Y(0.5) + 4, '½', { a: 'end', z: 11 }) + tx(x0 - 6, Y(0.25) + 4, '¼', { a: 'end', z: 11 }) + tx(x0 - 6, Y(0.125) + 4, '⅛', { a: 'end', z: 11 });
    b += tx(250, 60, 'k = (2.303/t) log([R]₀/[R])', { z: 12.5, b: 1 }) + tx(250, 80, 't½ = 0.693/k (independent of [R]₀)', { z: 12 }) + tx(250, 100, '99.9% complete ≈ 10 t½', { z: 11.5, c: K.gray });
    add('203:first-order', 380, 200, b, 'First order decay: each half-life halves whatever is left. After n half-lives the fraction left is (½)ⁿ. Radioactive decay and the decomposition of N₂O₅ are first order.');
    add('203:half-life', 380, 200, b, 'For first order reactions the half-life does not depend on the starting concentration. For a zero order reaction t½ = [R]₀/2k, so it does.');
  })();
  (() => { /* Arrhenius plot */
    const x0 = 60, y0 = 175, W = 270, H = 140, X = u => x0 + u * W, Y = v => y0 - v * H;
    let b = ln(x0, y0, x0 + W + 12, y0, { w: 1.3 }) + ar(x0, y0 + 8, x0, y0 - H - 12, { s: 8, w: 1.3 }) + tx(x0 + W + 10, y0 + 17, '1/T', { a: 'end', i: 1 }) + tx(x0 + 7, y0 - H - 4, 'log k', { a: 'start', i: 1 });
    b += plot(u => 0.95 - 0.85 * u, 0.04, 1, X, Y, { c: K.red }) + ln(X(0), Y(0.95), X(0.04), Y(0.95 - 0.034), { c: K.red, d: '4 4', w: 1.2 }) + tx(x0 - 6, Y(0.95) + 4, 'log A', { a: 'end', z: 11.5 });
    b += tx(X(0.45), Y(0.62), 'slope = −Ea/(2.303R)', { a: 'start', z: 12, b: 1 });
    b += tx(200, 205, 'k = A e^(−Ea/RT);   log(k₂/k₁) = [Ea/(2.303R)] (T₂ − T₁)/(T₁T₂)', { z: 11.5 });
    add('203:arrhenius', 400, 215, b, 'Plotting log k against 1/T gives a straight line; a steeper line means a larger activation energy. For many reactions a 10 K rise roughly doubles the rate constant.');
  })();
  (() => { /* energy profile with catalyst + Maxwell-Boltzmann */
    let b = '';
    const x0 = 30, y0 = 190, W = 180;
    b += axes(x0, y0, W + 10, 160, 'reaction coordinate', 'energy');
    const prof = (h, col, d) => plot(s => 0.55 - 0.25 * s + h * Math.exp(-Math.pow((s - 0.5) / 0.17, 2)), 0, 1, s => x0 + 8 + s * W, v => y0 - v * 150, { c: col, d });
    b += prof(0.62, K.red) + prof(0.3, K.blue, '6 4');
    b += tx(x0 + 20, y0 - 0.55 * 150 - 8, 'R', { b: 1 }) + tx(x0 + W - 4, y0 - 0.3 * 150 - 8, 'P', { b: 1 }) + tx(x0 + 98, 26, `uncatalysed`, { c: K.red, z: 10.5 }) + tx(x0 + 98, 128, 'catalysed', { c: K.blue, z: 10.5 });
    const mx = 250, my = 190, MW = 160, mb = (T, col) => plot(e => Math.sqrt(e) * Math.exp(-e / T) / Math.pow(T, 1.5) * 2.2, 0, 6, e => mx + e / 6 * MW, v => my - v * 120, { c: col });
    b += axes(mx, my, MW + 10, 150, 'kinetic energy', 'fraction') + mb(1, K.blue) + mb(1.45, K.red);
    const ea = mx + 3.6 / 6 * MW; b += ln(ea, my, ea, my - 100, { c: K.ink, w: 1.2, d: '4 4' }) + tx(ea + 3, my - 90, 'Ea', { a: 'start', z: 11.5 }) + ln(mx + 104, my - 142, mx + 118, my - 142, { c: K.blue, w: 2.2 }) + tx(mx + 122, my - 138, 'T', { c: K.blue, z: 11, a: 'start' }) + ln(mx + 104, my - 126, mx + 118, my - 126, { c: K.red, w: 2.2 }) + tx(mx + 122, my - 122, 'T + 10 K', { c: K.red, z: 11, a: 'start' });
    add('203:collision', 430, 215, b, 'Left: a catalyst gives an alternative path with a lower activation energy; ΔH and the equilibrium are unchanged. Right: at a higher temperature the energy distribution spreads out, and the area beyond E<sub>a</sub> (molecules able to react) roughly doubles; that fraction is e<sup>−Ea/RT</sup>.');
  })();

  /* ---------- 204 d- and f-block ---------- */
  (() => { /* E°(M2+/M) across the 3d series */
    const d = [['Ti', -1.63], ['V', -1.18], ['Cr', -0.90], ['Mn', -1.18], ['Fe', -0.44], ['Co', -0.28], ['Ni', -0.25], ['Cu', 0.34], ['Zn', -0.76]];
    const x0 = 60, y0 = 70, bw = 30, gap = 10, Y = v => y0 - v * 72;
    let b = ln(x0 - 10, y0, x0 + d.length * (bw + gap), y0, { w: 1.3 }) + tx(x0 - 14, y0 + 4, '0 V', { a: 'end', z: 11 });
    d.forEach(([m, v], k) => { const x = x0 + k * (bw + gap), hl = m === 'Mn' || m === 'Zn' || m === 'Cu'; b += rc(x, Math.min(y0, Y(v)), bw, Math.abs(Y(v) - y0), { f: v > 0 ? K.red : hl ? C.amber : K.blue, c: 'none', o: 0.85 }) + tx(x + bw / 2, v > 0 ? y0 + 15 : y0 - 6, m, { b: 1, z: 12 }) + tx(x + bw / 2, v > 0 ? Y(v) - 5 : Y(v) + 14, (v > 0 ? '+' : '') + v.toFixed(2), { z: 10.5 }); });
    b += tx(230, 22, 'E° (M²⁺/M) in volts', { b: 1, z: 12.5 });
    b += tx(20, 222, 'Cu: the only positive value, so Cu does not free H₂ from dilute acids.', { a: 'start', z: 11.5, c: K.red });
    b += tx(20, 240, 'Mn and Zn: more negative than the trend (stable d⁵ Mn²⁺, d¹⁰ Zn²⁺).', { a: 'start', z: 11.5, c: C.amber });
    b += tx(20, 258, 'Ni: less negative than expected, from the very negative ΔhydH of Ni²⁺.', { a: 'start', z: 11.5, c: K.gray });
    add('204:e-values', 440, 268, b, 'Standard electrode potentials E°(M²⁺/M) of the 3d metals (NCERT values). The general trend becomes less negative across the series; the exceptions are explained by half-filled and filled d subshells and by hydration enthalpy.');
  })();
  (() => { /* oxidation states Sc to Zn */
    const m = ['Sc', 'Ti', 'V', 'Cr', 'Mn', 'Fe', 'Co', 'Ni', 'Cu', 'Zn'], st = [[3], [2, 3, 4], [2, 3, 4, 5], [2, 3, 4, 5, 6], [2, 3, 4, 5, 6, 7], [2, 3, 4, 6], [2, 3, 4], [2, 3, 4], [1, 2], [2]];
    const x0 = 70, y0 = 200, dx = 36, dy = 22, X = i => x0 + i * dx, Y = n => y0 - n * dy;
    let b = '';
    for (let n = 1; n <= 7; n++) b += ln(x0 - 14, Y(n), X(9) + 14, Y(n), { c: K.light, w: 1 }) + tx(x0 - 22, Y(n) + 4, '+' + n, { a: 'end', z: 11 });
    m.forEach((e, i) => { b += tx(X(i), y0 + 20, e, { b: 1, z: 12 }); st[i].forEach(n => { b += ci(X(i), Y(n), 6, { f: n === 2 ? K.blue : C.teal, c: 'none' }); }); });
    b += pl(st.map((a, i) => [X(i), Y(Math.max(...a))]), { c: K.red, w: 1.6, d: '5 4' }) + tx(X(4), Y(7) - 12, 'Mn +7 = all 3d + 4s electrons', { z: 11, c: K.red });
    b += ci(X(6.6), 30, 6, { f: K.blue, c: 'none' }) + tx(X(6.6) + 10, 34, '+2 (loss of 4s²)', { a: 'start', z: 10.5 });
    add('204:oxidation-states', 470, 230, b, 'Oxidation states of the 3d metals (NCERT table). The highest state rises to +7 at manganese, which uses all its 3d and 4s electrons, then falls as the d electrons pair up. Highest states appear in oxides and fluorides (MnO₄⁻, CrO₄²⁻).');
  })();
  (() => { /* Cr and Cu anomalous configurations */
    let b = tx(140, 22, 'expected', { b: 1, z: 12, c: K.gray }) + tx(360, 22, 'actual (more stable)', { b: 1, z: 12, c: C.teal });
    const row = (y, el, exp, act, e1, e2) => tx(20, y + 14, el, { a: 'start', b: 1, z: 13 }) + orow(80, y, exp.slice(0, 5)) + obox(172, y, exp[5]) + tx(120, y + 36, e1, { z: 11 }) + orow(300, y, act.slice(0, 5)) + obox(392, y, act[5]) + tx(340, y + 36, e2, { z: 11, c: C.teal });
    b += tx(120, 46, '3d', { z: 10.5, c: K.gray }) + tx(180, 46, '4s', { z: 10.5, c: K.gray }) + tx(340, 46, '3d', { z: 10.5, c: K.gray }) + tx(400, 46, '4s', { z: 10.5, c: K.gray });
    b += row(52, 'Cr', [1, 1, 1, 1, 0, 2], [1, 1, 1, 1, 1, 1], '[Ar] 3d⁴ 4s²', '[Ar] 3d⁵ 4s¹') + row(112, 'Cu', [2, 2, 2, 2, 1, 2], [2, 2, 2, 2, 2, 1], '[Ar] 3d⁹ 4s²', '[Ar] 3d¹⁰ 4s¹');
    b += ar(212, 62, 290, 62, { c: K.gray, s: 7 }) + ar(212, 122, 290, 122, { c: K.gray, s: 7 }) + tx(210, 182, 'Half-filled (d⁵) and completely filled (d¹⁰) subshells have extra exchange energy.', { z: 11 });
    add('204:config', 430, 195, b, 'Chromium and copper break the filling order: one 4s electron moves into 3d to give a half-filled or full 3d subshell. Ions lose 4s electrons first, so Fe²⁺ is [Ar]3d⁶ and Cu²⁺ is [Ar]3d⁹.');
  })();
  (() => { /* spin-only magnetic moment */
    const rows = [['n = 0', 0, K.gray, 'Sc³⁺, Ti⁴⁺, Zn²⁺, Cu⁺ (diamagnetic)'], ['n = 1', 1.73, K.blue, 'Ti³⁺, Cu²⁺, V⁴⁺'], ['n = 2', 2.83, K.blue, 'V³⁺, Ni²⁺'], ['n = 3', 3.87, K.blue, 'Cr³⁺, Co²⁺, V²⁺'], ['n = 4', 4.90, K.blue, 'Fe²⁺, Mn³⁺, Cr²⁺'], ['n = 5', 5.92, C.teal, 'Mn²⁺, Fe³⁺ (maximum)']];
    let b = tx(250, 22, 'μ = √(n(n + 2)) BM, n = number of unpaired electrons', { b: 1, z: 12.5 }) + hbars(rows, { x0: 70, x1: 250, y0: 40, rh: 26, hi: 6, fmt: v => v ? v.toFixed(2) + ' BM' : '0', nx: 320 });
    add('204:magnetic', 560, 205, b, 'Spin-only magnetic moments. Count unpaired d electrons in the ion (remove 4s electrons first), then use μ = √(n(n+2)). Example: Co²⁺ is 3d⁷ with 3 unpaired electrons, μ = √15 ≈ 3.87 BM.');
  })();
  const tet = (cx, cy, M, col, ch) => { let s = ln(cx, cy, cx, cy - 34, { w: 2 }) + ln(cx, cy, cx - 30, cy + 18, { w: 2 }) + wedge(cx, cy, cx + 28, cy + 22, 5) + hash(cx, cy, cx + 6, cy + 30, 4); s += ['O', 'O', 'O', 'O'].map((o, i) => tx([cx, cx - 38, cx + 37, cx + 8][i], [cy - 39, cy + 26, cy + 30, cy + 44][i], o, { z: 12.5, b: 1, c: K.red })).join(''); return s + ci(cx, cy, 13, { f: col, c: 'none' }) + tx(cx, cy + 4.5, M, { z: 12, b: 1, c: '#fff' }) + tx(cx + 30, cy - 34, ch, { z: 12, b: 1 }); };
  (() => { /* manganate, permanganate and the preparation route */
    let b = tet(90, 80, 'Mn', '#2a9d5c', '2−') + tx(90, 145, 'manganate MnO₄²⁻', { z: 11.5 }) + tx(90, 160, 'green, paramagnetic', { z: 10.5, c: K.gray });
    b += tet(260, 80, 'Mn', '#7b2d8b', '−') + tx(260, 145, 'permanganate MnO₄⁻', { z: 11.5 }) + tx(260, 160, 'purple, diamagnetic', { z: 10.5, c: K.gray });
    b += box(350, 40, 80, 30, 'MnO₂', { b: 1 }) + flow(390, 70, 390, 98, 'fuse: KOH, O₂', { dx: 6, a: 'start', dy: 4 }) + box(350, 100, 80, 30, 'K₂MnO₄', { b: 1, f: C.pale }) + flow(390, 130, 390, 158, 'electrolytic oxidation', { dx: 6, a: 'start', dy: 4 }) + box(350, 160, 80, 30, 'KMnO₄', { b: 1, f: C.palep });
    b += tx(260, 210, 'acidic:   MnO₄⁻ + 8H⁺ + 5e⁻ → Mn²⁺ + 4H₂O', { z: 11.5 }) + tx(260, 228, 'neutral or faintly alkaline:   MnO₄⁻ + 2H₂O + 3e⁻ → MnO₂ + 4OH⁻', { z: 11.5 });
    add('204:kmno4', 560, 238, b, 'Both ions are tetrahedral. Manganese is +6 (one unpaired electron) in manganate and +7 (no d electrons) in permanganate; the intense purple colour comes from charge transfer, not d-d transitions. Industrially MnO₂ is fused with KOH and then oxidised electrolytically.');
  })();
  (() => { /* chromate, dichromate equilibrium */
    let b = tet(80, 80, 'Cr', '#d8a300', '2−') + tx(80, 145, 'chromate CrO₄²⁻', { z: 11.5 }) + tx(80, 160, 'yellow, tetrahedral', { z: 10.5, c: K.gray });
    const cx1 = 300, cx2 = 400, cy = 80;
    b += ln(cx1, cy, cx1 - 30, cy - 26, { w: 2 }) + ln(cx1, cy, cx1 - 34, cy + 16, { w: 2 }) + ln(cx1, cy, cx1 + 4, cy + 36, { w: 2 }) + ln(cx2, cy, cx2 + 30, cy - 26, { w: 2 }) + ln(cx2, cy, cx2 + 34, cy + 16, { w: 2 }) + ln(cx2, cy, cx2 - 4, cy + 36, { w: 2 });
    b += ln(cx1, cy, 350, 52, { w: 2 }) + ln(350, 52, cx2, cy, { w: 2 }) + tx(350, 44, 'O', { b: 1, c: K.red }) + tx(350, 78, '126°', { z: 10.5 });
    [[cx1 - 36, cy - 28], [cx1 - 42, cy + 22], [cx1 + 6, cy + 50], [cx2 + 36, cy - 28], [cx2 + 42, cy + 22], [cx2 - 6, cy + 50]].forEach(([x, y]) => { b += tx(x, y, 'O', { b: 1, z: 12.5, c: K.red }); });
    b += ci(cx1, cy, 13, { f: '#e07a1f', c: 'none' }) + tx(cx1, cy + 4.5, 'Cr', { z: 12, b: 1, c: '#fff' }) + ci(cx2, cy, 13, { f: '#e07a1f', c: 'none' }) + tx(cx2, cy + 4.5, 'Cr', { z: 12, b: 1, c: '#fff' }) + tx(440, 40, '2−', { b: 1, z: 12 });
    b += tx(350, 152, 'dichromate Cr₂O₇²⁻', { z: 11.5 }) + tx(350, 167, 'orange: two tetrahedra sharing one O', { z: 10.5, c: K.gray });
    b += tx(250, 200, '2CrO₄²⁻ + 2H⁺  ⇌  Cr₂O₇²⁻ + H₂O', { z: 13, b: 1 }) + tx(250, 218, 'add acid: orange;  add alkali: yellow  (Cr stays +6)', { z: 11.5 });
    b += tx(250, 238, 'oxidising agent in acid: Cr₂O₇²⁻ + 14H⁺ + 6e⁻ → 2Cr³⁺ + 7H₂O', { z: 11.5 });
    add('204:k2cr2o7', 500, 248, b, 'Chromate and dichromate interconvert with pH; chromium is +6 in both. Prepared by fusing chromite ore (FeCr₂O₄) with sodium carbonate in air, acidifying to sodium dichromate and then adding KCl.');
  })();
  (() => { /* lanthanoid contraction */
    const r = [['La', 103], ['Ce', 101], ['Pr', 99], ['Nd', 98], ['Pm', 97], ['Sm', 96], ['Eu', 95], ['Gd', 94], ['Tb', 92], ['Dy', 91], ['Ho', 90], ['Er', 89], ['Tm', 88], ['Yb', 87], ['Lu', 86]];
    const x0 = 60, y0 = 180, W = 330, X = i => x0 + 10 + i * (W - 20) / 14, Y = v => y0 - (v - 82) * 5.8;
    let b = axes(x0, y0, W + 10, 150, '', 'r (Ln³⁺)/pm');
    b += pl(r.map(([, v], i) => [X(i), Y(v)]), { c: K.purple, w: 2 }) + r.map(([e, v], i) => ci(X(i), Y(v), 3.5, { f: K.purple, c: 'none' }) + tx(X(i), y0 + 15, e, { z: 10 })).join('');
    [85, 90, 95, 100, 105].forEach(v => { b += tx(x0 - 5, Y(v) + 4, String(v), { a: 'end', z: 10 }) + ln(x0, Y(v), x0 + 4, Y(v), { w: 1 }); });
    b += tx(410, 60, 'Consequences', { a: 'start', b: 1, z: 12 }) + ['Zr (160 pm) ≈ Hf (159 pm):', 'same size, hard to separate', 'basicity of Ln(OH)₃ falls', 'from La(OH)₃ to Lu(OH)₃'].map((t, i) => tx(410, 80 + i * 16, t, { a: 'start', z: 11 })).join('');
    b += tx(225, 222, 'Poor shielding by 4f electrons: nuclear pull rises steadily', { z: 11 });
    add('204:contraction', 590, 232, b, 'Lanthanoid contraction: the ionic radius of Ln³⁺ falls steadily from La³⁺ to Lu³⁺ because each added 4f electron shields the growing nuclear charge poorly (approximate radii). As a result the 4d and 5d elements of the same group have almost equal sizes.');
  })();
  (() => { /* colours of aqueous ions */
    const d = [['Sc³⁺', 'd⁰', '#ffffff', 'colourless'], ['Ti³⁺', 'd¹', '#8e5ab5', 'purple'], ['V³⁺', 'd²', '#2a9d5c', 'green'], ['Cr³⁺', 'd³', '#8a5cb8', 'violet'], ['Mn²⁺', 'd⁵', '#f4c6d6', 'pale pink'], ['Fe²⁺', 'd⁶', '#a7d9a0', 'pale green'], ['Fe³⁺', 'd⁵', '#e9c94a', 'yellow'], ['Co²⁺', 'd⁷', '#e78fb3', 'pink'], ['Ni²⁺', 'd⁸', '#3fae6a', 'green'], ['Cu²⁺', 'd⁹', '#3d8fd6', 'blue'], ['Zn²⁺', 'd¹⁰', '#ffffff', 'colourless']];
    let b = '';
    d.forEach(([ion, e, c, n], i) => { const x = 20 + (i % 6) * 92, y = 20 + Math.floor(i / 6) * 92; b += rc(x + 18, y, 46, 46, { f: c, c: K.gray, rx: 8, w: 1 }) + tx(x + 41, y + 62, ion + '  ' + e, { z: 11.5, b: 1 }) + tx(x + 41, y + 76, n, { z: 10.5, c: K.gray }); });
    b += tx(470, 150, 'd⁰ and d¹⁰: no d-d', { z: 11, a: 'start' }) + tx(470, 165, 'transition, colourless', { z: 11, a: 'start' });
    add('204:colour', 580, 200, b, 'Colours of some 3d ions in water (NCERT). An ion with partly filled d orbitals absorbs part of visible light for a d-d transition and shows the complementary colour. Sc³⁺, Ti⁴⁺, Zn²⁺ and Cu⁺ have no such transition and are colourless.');
  })();

  /* ---------- 205 Coordination compounds ---------- */
  (() => { /* crystal field splitting, octahedral and tetrahedral */
    const lv = (x, y, n, c = K.ink) => { let s = ''; for (let i = 0; i < n; i++) s += ln(x + i * 26, y, x + i * 26 + 20, y, { c, w: 2.4 }); return s; };
    let b = tx(150, 20, 'Octahedral', { b: 1, z: 13 }) + tx(430, 20, 'Tetrahedral', { b: 1, z: 13 });
    b += lv(20, 110, 5) + tx(80, 132, 'free ion', { z: 10.5, c: K.gray });
    b += ln(150, 110, 280, 110, { c: K.gray, w: 1, d: '4 4' }) + lv(190, 62, 2, K.red) + lv(178, 142, 3, K.blue) + tx(282, 66, `e${sb('g')}`, { a: 'start', b: 1, c: K.red }) + tx(282, 146, `t${sb('2g')}`, { a: 'start', b: 1, c: K.blue });
    b += dbl(170, 62, 170, 142) + tx(164, 106, 'Δo', { a: 'end', b: 1 }) + tx(300, 90, '+0.6 Δo', { a: 'start', z: 10.5 }) + tx(300, 130, '−0.4 Δo', { a: 'start', z: 10.5 });
    b += lv(340, 110, 5) + tx(400, 132, 'free ion', { z: 10.5, c: K.gray }) + ln(470, 110, 590, 110, { c: K.gray, w: 1, d: '4 4' }) + lv(488, 86, 3, K.red) + lv(500, 130, 2, K.blue) + tx(570, 90, `t${sb('2')}`, { a: 'start', b: 1, c: K.red }) + tx(570, 134, 'e', { a: 'start', b: 1, c: K.blue });
    b += dbl(478, 86, 478, 130) + tx(472, 112, 'Δt', { a: 'end', b: 1 });
    b += tx(150, 185, 'ligands approach along the axes:', { z: 11 }) + tx(150, 200, `e${sb('g')} (d${sb('x²−y²')}, d${sb('z²')}) pushed up`, { z: 11 }) + tx(450, 185, 'Δt = (4/9) Δo, always small,', { z: 11 }) + tx(450, 200, 'so tetrahedral complexes are high spin', { z: 11 });
    add('205:cft', 620, 210, b, 'Crystal field splitting. In an octahedral field the two e<sub>g</sub> orbitals point at the ligands and rise; the three t<sub>2g</sub> orbitals fall. The tetrahedral pattern is inverted and much smaller.');
  })();
  (() => { /* weak vs strong field d4 + spectrochemical series */
    const lv = (x, y, es, c) => es.map((e, i) => ln(x + i * 30, y, x + i * 30 + 22, y, { c, w: 2.4 }) + (e >= 1 ? ar(x + i * 30 + (e === 2 ? 7 : 11), y - 3, x + i * 30 + (e === 2 ? 7 : 11), y - 20, { s: 5, w: 1.3, c: K.ink }) : '') + (e === 2 ? ar(x + i * 30 + 15, y - 20, x + i * 30 + 15, y - 3, { s: 5, w: 1.3 }) : '')).join('');
    let b = tx(120, 20, 'weak field ligand: Δo < P', { b: 1, z: 12 }) + tx(400, 20, 'strong field ligand: Δo > P', { b: 1, z: 12 });
    b += lv(80, 75, [1, 1], K.red) + lv(65, 120, [1, 1, 0], K.blue) + tx(120, 145, `high spin d⁴: t${sb('2g')}³ e${sb('g')}¹, 4 unpaired`, { z: 11 });
    b += lv(360, 60, [0, 0], K.red) + lv(345, 125, [2, 1, 1], K.blue) + tx(400, 145, `low spin d⁴: t${sb('2g')}⁴ e${sb('g')}⁰, 2 unpaired`, { z: 11 });
    b += ar(30, 185, 560, 185, { c: K.purple, s: 8 }) + tx(295, 178, 'spectrochemical series: Δo increases →', { z: 11, c: K.purple, b: 1 });
    b += tx(295, 205, 'I⁻ < Br⁻ < SCN⁻ < Cl⁻ < S²⁻ < F⁻ < OH⁻ < C₂O₄²⁻ < H₂O < NCS⁻ < edta⁴⁻ < NH₃ < en < CN⁻ < CO', { z: 11 });
    add('205:cft', 590, 215, b, 'P is the pairing energy. A weak field ligand gives a small Δo, so the fourth electron goes up into e<sub>g</sub> (high spin); a strong field ligand gives a large Δo, so it pairs in t<sub>2g</sub> (low spin). Only d⁴ to d⁷ ions show this choice.');
  })();
  (() => { /* valence bond theory boxes */
    const rows = [
      ['[Co(NH₃)₆]³⁺', [2, 2, 2, 'L', 'L'], ['L'], ['L', 'L', 'L'], [0, 0, 0, 0, 0], 'd²sp³, octahedral', 'inner orbital, diamagnetic'],
      ['[CoF₆]³⁻', [2, 1, 1, 1, 1], ['L'], ['L', 'L', 'L'], ['L', 'L', 0, 0, 0], 'sp³d², octahedral', 'outer orbital, 4 unpaired'],
      ['[Ni(CN)₄]²⁻', [2, 2, 2, 2, 'L'], ['L'], ['L', 'L', 0], null, 'dsp², square planar', 'diamagnetic'],
      ['[NiCl₄]²⁻', [2, 2, 2, 1, 1], ['L'], ['L', 'L', 'L'], null, 'sp³, tetrahedral', 'paramagnetic, 2 unpaired']];
    let b = tx(165, 22, '3d', { z: 11, c: K.gray }) + tx(237, 22, '4s', { z: 11, c: K.gray }) + tx(285, 22, '4p', { z: 11, c: K.gray }) + tx(365, 22, '4d', { z: 11, c: K.gray });
    rows.forEach(([n, d, s4, p, d4, h, m], i) => { const y = 32 + i * 46; b += tx(100, y + 15, n, { a: 'end', b: 1, z: 12 }) + orow(125, y, d) + orow(229, y, s4) + orow(261, y, p) + (d4 ? orow(325, y, d4) : '') + tx(420, y + 9, h, { a: 'start', z: 11.5, b: 1 }) + tx(420, y + 24, m, { a: 'start', z: 10.5, c: K.gray }); });
    b += obox(125, 222, 'L') + tx(147, 236, 'electron pair donated by a ligand', { a: 'start', z: 10.5 }) + obox(360, 222, 2) + tx(382, 236, "metal's own electrons", { a: 'start', z: 10.5 });
    add('205:vbt', 600, 250, b, 'Valence bond picture. Strong field ligands (NH₃ with Co³⁺, CN⁻) force the metal electrons to pair, freeing inner d orbitals (d²sp³, dsp²). Weak ligands (F⁻, Cl⁻) leave the electrons unpaired, so outer 4d orbitals or sp³ are used. Unpaired electrons decide the magnetism.');
  })();
  (() => { /* geometrical isomerism */
    const sq = (cx, cy, L) => { let s = ln(cx - 34, cy, cx + 34, cy, { w: 1.6 }) + ln(cx, cy - 34, cx, cy + 34, { w: 1.6 }) + ci(cx, cy, 13, { f: '#9aa6b2', c: 'none' }) + tx(cx, cy + 4.5, 'Pt', { z: 11.5, b: 1, c: '#fff' }); const P2 = [[cx - 48, cy + 4], [cx, cy - 40], [cx + 48, cy + 4], [cx, cy + 50]]; return s + L.map((l, i) => tx(P2[i][0], P2[i][1], l, { z: 11.5, b: 1, c: l === 'Cl' ? '#2a9d5c' : K.blue })).join(''); };
    let b = sq(70, 90, ['Cl', 'Cl', 'NH₃', 'NH₃']) + tx(70, 165, 'cis', { b: 1 }) + sq(210, 90, ['Cl', 'NH₃', 'Cl', 'NH₃']) + tx(210, 165, 'trans', { b: 1 }) + tx(140, 20, '[Pt(NH₃)₂Cl₂], square planar', { b: 1, z: 12 });
    const oc = (cx, cy, L) => { const P2 = [[cx, cy - 46], [cx - 40, cy + 8], [cx + 20, cy + 22], [cx + 40, cy - 8], [cx - 20, cy - 22], [cx, cy + 46]]; let s = pg([P2[1], P2[2], P2[3], P2[4]], { c: K.gray, w: 1 }) + P2.map(([x, y]) => ln(cx, cy, x, y, { w: 1.4 })).join('') + ci(cx, cy, 11, { f: '#c77d4a', c: 'none' }) + tx(cx, cy + 4, 'Co', { z: 10.5, b: 1, c: '#fff' }); return s + P2.map(([x, y], i) => ci(x, y, 7, { f: L[i] ? K.blue : '#2a9d5c', c: 'none' })).join(''); };
    b += tx(470, 20, '[Co(NH₃)₃(NO₂)₃], octahedral', { b: 1, z: 12 }) + oc(400, 90, [1, 1, 1, 0, 0, 0]) + tx(400, 165, 'fac (one face)', { b: 1 }) + oc(540, 90, [1, 1, 0, 1, 0, 0]) + tx(540, 165, 'mer (around a meridian)', { b: 1 });
    b += ci(330, 188, 6, { f: K.blue, c: 'none' }) + tx(340, 192, 'NH₃', { a: 'start', z: 10.5 }) + ci(400, 188, 6, { f: '#2a9d5c', c: 'none' }) + tx(410, 192, 'NO₂⁻', { a: 'start', z: 10.5 });
    add('205:isomerism', 620, 200, b, 'Geometrical isomers. Square planar MA₂B₂ has cis and trans forms (cis-platin is the anticancer drug). Octahedral MA₃B₃ has fac and mer forms. Tetrahedral complexes show no geometrical isomerism. Optical isomers occur in cis-[CoCl₂(en)₂]⁺ and [Co(en)₃]³⁺.');
  })();
  (() => { /* colour by d-d transition */
    let b = tx(230, 20, '[Ti(H₂O)₆]³⁺, d¹', { b: 1, z: 13 });
    b += ln(40, 70, 120, 70, { c: K.red, w: 2.4 }) + ln(40, 140, 160, 140, { c: K.blue, w: 2.4 }) + tx(130, 74, `e${sb('g')}`, { a: 'start', c: K.red, b: 1 }) + tx(170, 144, `t${sb('2g')}`, { a: 'start', c: K.blue, b: 1 }) + ar(60, 137, 60, 118, { s: 5, w: 1.4 });
    b += ar(230, 70, 200, 102, { c: '#1fa6a0', s: 7 }) + tx(236, 64, 'absorbs blue-green light', { a: 'start', z: 11, c: '#1fa6a0' }) + tx(236, 79, 'λmax about 498 nm', { a: 'start', z: 11, c: '#1fa6a0' });
    b += ar(100, 134, 100, 76, { c: K.ink, w: 1.2, d: '3 3', s: 6 }) + tx(108, 108, 'e⁻ promoted', { a: 'start', z: 10.5 }) + tx(108, 122, 'ΔE = Δo', { a: 'start', z: 10.5 });
    b += rc(320, 100, 60, 50, { f: '#8e5ab5', c: 'none', rx: 8 }) + tx(350, 170, 'seen: violet', { z: 11.5, b: 1 }) + tx(230, 200, 'No ligands, no splitting: anhydrous CuSO₄ is white; CuSO₄·5H₂O is blue.', { z: 11 });
    add('205:colour-cft', 470, 210, b, 'Colour comes from a d-d transition: the complex absorbs light of energy Δo and we see the complementary colour. Changing the ligand changes Δo and so the colour; [Ni(H₂O)₆]²⁺ is green but [Ni(en)₃]²⁺ is violet.');
  })();
  (() => { /* ligand types */
    const card = (x, y, t, l, n) => rc(x, y, 225, 86, { f: '#fff', c: K.gray, rx: 8, w: 1 }) + tx(x + 112, y + 20, t, { b: 1, z: 12, c: C.teal }) + l.map((s, i) => tx(x + 112, y + 40 + i * 15, s, { z: 11 })).join('') + (n ? tx(x + 112, y + 79, n, { z: 10, c: K.gray }) : '');
    let b = card(10, 10, 'Monodentate', ['NH₃, H₂O, Cl⁻, CN⁻, CO'], 'one donor atom') + card(245, 10, 'Didentate', ['en: H₂N–CH₂–CH₂–NH₂', 'ox: C₂O₄²⁻'], 'two donor atoms, ring = chelate');
    b += card(10, 106, 'Hexadentate', ['EDTA⁴⁻: 2 N + 4 O donors'], 'one ligand fills all 6 sites') + card(245, 106, 'Ambidentate', ['NO₂⁻ (nitrito-N) / ONO⁻ (nitrito-O)', 'SCN⁻ (S) / NCS⁻ (N)'], 'two possible donor atoms');
    b += tx(240, 214, 'Coordination number = donor atoms bonded to the metal:', { z: 11 }) + tx(240, 230, '[Co(en)₃]³⁺ has coordination number 6, not 3.', { z: 11 });
    add('205:terms', 480, 240, b, 'Ligands are classified by how many donor atoms bind the metal. Chelating ligands (en, ox, EDTA) form rings and give more stable complexes. Ambidentate ligands cause linkage isomerism.');
  })();
  (() => { /* naming steps */
    const steps = ['1. Cation first, then anion', '2. Ligands in alphabetical order', '   (di, tri, tetra not counted)', '3. Anionic ligands end in -o:', '   chlorido, cyanido, oxalato', '4. Metal, -ate if the complex is', '   an anion; oxidation state (III)'];
    let b = rc(10, 10, 250, 150, { f: '#fff', c: K.gray, rx: 8, w: 1 }) + steps.map((s, i) => tx(22, 32 + i * 18, s, { a: 'start', z: 11 })).join('');
    const ex = [['K₃[Fe(CN)₆]', 'potassium hexacyanidoferrate(III)'], ['[Co(NH₃)₅Cl]Cl₂', 'pentaamminechloridocobalt(III) chloride'], ['[Pt(NH₃)₂Cl(NO₂)]', 'diamminechloridonitrito-N-platinum(II)']];
    ex.forEach(([f, n], i) => { b += tx(285, 36 + i * 46, f, { a: 'start', b: 1, z: 12 }) + tx(285, 52 + i * 46, n, { a: 'start', z: 11, c: C.teal }); });
    add('205:nomenclature', 560, 172, b, 'IUPAC naming in four steps, with board-favourite examples. Neutral ligands keep their names except aqua (H₂O), ammine (NH₃), carbonyl (CO) and nitrosyl (NO). Iron in an anion becomes ferrate, copper cuprate, silver argentate.');
  })();

  /* ---------- 206 Haloalkanes and haloarenes ---------- */
  const cH = (cx, cy, dir, o = {}) => /* carbon with three H as an umbrella opening towards dir (-1 left, +1 right) */
    ln(cx, cy, cx + 12 * dir, cy - 24) + ln(cx, cy, cx + 12 * dir, cy + 24) + wedge(cx, cy, cx + 26 * dir, cy + 6) + tx(cx + 16 * dir, cy - 28, 'H', { z: 11 }) + tx(cx + 16 * dir, cy + 38, 'H', { z: 11 }) + tx(cx + 36 * dir, cy + 12, 'H', { z: 11 }) + ci(cx, cy, 9, { f: '#fff', c: K.ink, w: 1.2 }) + tx(cx, cy + 4, 'C', { z: 11.5, b: 1 });
  (() => { /* SN2 and SN1 */
    let b = tx(300, 18, 'SN2: one step, back-side attack, inversion of configuration', { b: 1, z: 12.5, c: K.blue });
    b += tx(28, 84, 'HO⁻', { z: 12, b: 1, c: K.blue }) + pa('M40,70 Q60,50 84,72', { c: K.blue, w: 1.3 }) + head(70, 56, 84, 72, K.blue, 6) + cH(100, 80, -1) + ln(109, 80, 140, 80) + tx(156, 84, 'Br', { z: 12, b: 1, c: '#a0522d' });
    b += ar(178, 80, 212, 80, { s: 7 }) + tx(384, 46, '‡', { z: 13 });
    b += tx(240, 84, 'HO', { z: 12, b: 1, c: K.blue }) + ln(256, 80, 288, 80, { d: '3 3' }) + ln(300, 80, 300, 56) + ln(300, 80, 300, 104) + wedge(300, 80, 290, 100) + ci(300, 80, 9, { f: '#fff', c: K.ink, w: 1.2 }) + tx(300, 84, 'C', { z: 11.5, b: 1 }) + ln(310, 80, 342, 80, { d: '3 3' }) + tx(356, 84, 'Br', { z: 12, b: 1, c: '#a0522d' }) + tx(300, 50, 'H', { z: 11 }) + tx(300, 118, 'H', { z: 11 }) + tx(282, 108, 'H', { z: 11 }) + pa('M228,50 L224,50 L224,112 L228,112', { w: 1.2 }) + pa('M372,50 L376,50 L376,112 L372,112', { w: 1.2 });
    b += ar(388, 80, 422, 80, { s: 7 }) + tx(445, 84, 'HO', { z: 12, b: 1, c: K.blue }) + ln(460, 80, 491, 80) + cH(500, 80, 1) + tx(565, 84, '+ Br⁻', { z: 12 });
    b += tx(300, 140, 'rate = k[RX][OH⁻];   reactivity CH₃X > 1° > 2° > 3° (crowding blocks the back side)', { z: 11 });
    b += tx(300, 172, 'SN1: two steps through a flat carbocation, racemisation', { b: 1, z: 12.5, c: K.red });
    b += box(20, 188, 120, 30, '(CH₃)₃C–Br', { b: 1 }) + flow(140, 203, 230, 203, 'slow', { tc: K.red }) + box(230, 188, 140, 30, '(CH₃)₃C⁺ + Br⁻', { b: 1, f: '#fde9e7' }) + flow(370, 203, 450, 203, 'fast, OH⁻') + box(450, 188, 130, 30, '(CH₃)₃C–OH', { b: 1 });
    b += tx(300, 240, 'planar sp² carbocation: OH⁻ attacks from either face → racemic mixture', { z: 11 }) + tx(300, 258, 'rate = k[RX];   reactivity 3° > 2° > 1° > CH₃X (carbocation stability); polar protic solvent helps', { z: 11 });
    add('206:sn', 600, 268, b, 'SN2 happens in one step with the nucleophile entering opposite the leaving group, so the product is inverted (Walden inversion). SN1 first forms a carbocation, which is flat, so a chiral substrate gives a mostly racemic product. Allylic and benzylic halides react fast by SN1.');
  })();
  (() => { /* enantiomers of butan-2-ol */
    const en = (cx, cy, m) => ln(cx, cy, cx, cy - 36) + tx(cx, cy - 42, 'OH', { z: 12, b: 1, c: K.red }) + ln(cx, cy, cx - 36 * m, cy + 18) + tx(cx - 52 * m, cy + 26, 'CH₃', { z: 12 }) + wedge(cx, cy, cx + 30 * m, cy + 22) + tx(cx + 52 * m, cy + 32, 'C₂H₅', { z: 12 }) + hash(cx, cy, cx + 6 * m, cy + 34) + tx(cx + 8 * m, cy + 50, 'H', { z: 12 }) + tx(cx - 12 * m, cy + 2, 'C*', { z: 11.5, b: 1, a: m > 0 ? 'end' : 'start' });
    let b = en(110, 90, 1) + en(330, 90, -1) + ln(220, 30, 220, 150, { c: K.gray, w: 1.2, d: '6 4' }) + tx(220, 22, 'mirror', { z: 10.5, c: K.gray });
    b += tx(110, 170, '(+) or (−)', { z: 11 }) + tx(330, 170, 'the other', { z: 11 }) + tx(220, 196, 'C* bears four different groups: chiral, non-superimposable mirror images', { z: 11 }) + tx(220, 214, '50:50 mixture = racemic, optically inactive (external compensation)', { z: 11, c: K.gray });
    add('206:optical', 440, 224, b, 'Butan-2-ol has one chiral carbon, so it exists as two enantiomers that rotate plane polarised light equally in opposite directions. Wedge = towards you, hashed = away. Retention or inversion of configuration is judged from such drawings.');
  })();
  (() => { /* Saytzeff elimination */
    let b = box(20, 70, 150, 40, ['CH₃–CH₂–CHBr–CH₃', '2-bromobutane'], { z: 11.5 }) + flow(170, 80, 300, 40, 'alc. KOH, Δ', { dy: -10, dx: -18 }) + flow(170, 100, 300, 140, '', {});
    b += box(300, 20, 200, 40, ['CH₃–CH=CH–CH₃', 'but-2-ene, about 80% (major)'], { z: 11.5, f: C.pale }) + box(300, 120, 200, 40, ['CH₂=CH–CH₂–CH₃', 'but-1-ene, about 20%'], { z: 11.5 });
    b += tx(260, 192, 'Saytzeff (Zaitsev) rule: the more substituted alkene is the major product.', { z: 11.5 }) + tx(260, 210, 'aqueous KOH: substitution (alcohol);  alcoholic KOH: elimination (alkene)', { z: 11, c: K.gray });
    add('206:elimination', 520, 220, b, 'β-Elimination (dehydrohalogenation): H is lost from the β-carbon and X from the α-carbon. The H is removed preferentially from the carbon with fewer hydrogens, giving the more substituted, more stable alkene.');
  })();
  (() => { /* chlorobenzene reaction map */
    const cx = 300, cy = 140;
    let b = ring(cx, cy, 26) + sub(cx, cy, 26, 0, 'Cl', { c: '#2a9d5c' });
    b += spoke(cx, cy, 34, 44, 20, 20, 170, 40, ['o- and p-dichlorobenzene'], 'Cl₂, anhyd. FeCl₃', { rx: 10 }) + spoke(cx, cy, 34, 44, 410, 20, 170, 40, ['o- and p-chloronitrobenzene'], 'conc. HNO₃ + H₂SO₄', { rx: -10 });
    b += spoke(cx, cy, 34, 44, 20, 200, 170, 40, ['o- and p-chlorotoluene'], 'CH₃Cl, anhyd. AlCl₃', { rx: 10, ry: 6 }) + spoke(cx, cy, 34, 44, 410, 200, 170, 40, ['phenol'], 'NaOH, 623 K, 300 atm; H⁺', { rx: -10, ry: 6 });
    b += tx(cx, 262, 'Cl is deactivating but o, p-directing; C–Cl has partial double bond character (resonance, sp² carbon),', { z: 11 }) + tx(cx, 278, 'so nucleophilic substitution is hard unless –NO₂ groups sit at the o- or p-position.', { z: 11 });
    add('206:haloarenes', 600, 288, b, 'Chlorobenzene undergoes electrophilic substitution at the ortho and para positions (para usually major). Replacing Cl by OH needs drastic conditions (Dow process) because the C–Cl bond is strengthened by resonance.');
  })();
  (() => { /* named reactions grid */
    const d = [['Wurtz', '2RX + 2Na → R–R + 2NaX', 'dry ether'], ['Wurtz–Fittig', 'ArX + RX + 2Na → Ar–R + 2NaX', 'dry ether'], ['Fittig', '2ArX + 2Na → Ar–Ar + 2NaX', 'dry ether'], ['Finkelstein', 'R–Cl + NaI → R–I + NaCl', 'dry acetone; NaCl precipitates'], ['Swarts', 'R–Br + AgF → R–F + AgBr', 'also Hg₂F₂, CoF₂, SbF₃'], ['Sandmeyer', 'ArN₂⁺Cl⁻ + CuCl/HCl → ArCl + N₂', 'CuBr/HBr gives ArBr']];
    let b = '';
    d.forEach(([n, r, c], i) => { const x = 10 + (i % 2) * 290, y = 10 + Math.floor(i / 2) * 76; b += rc(x, y, 280, 68, { f: '#fff', c: K.gray, rx: 8, w: 1 }) + tx(x + 140, y + 20, n, { b: 1, z: 12, c: C.teal }) + tx(x + 140, y + 40, r, { z: 11.5 }) + tx(x + 140, y + 57, c, { z: 10.5, c: K.gray }); });
    add('206:named', 580, 240, b, 'Name reactions for haloalkanes and haloarenes. Wurtz joins two alkyl groups; Fittig joins two aryl groups; Finkelstein and Swarts exchange one halogen for another; Sandmeyer puts a halogen on a benzene ring via a diazonium salt.');
  })();
  (() => { /* ambident nucleophiles */
    let b = tx(140, 20, 'cyanide  :C≡N:⁻', { b: 1, z: 12.5 }) + tx(420, 20, 'nitrite  O=N–O⁻', { b: 1, z: 12.5 });
    b += box(90, 34, 100, 30, 'R–X', { b: 1 }) + flow(110, 64, 60, 104, 'KCN', { dx: -14, a: 'end' }) + flow(170, 64, 220, 104, 'AgCN', { dx: 14, a: 'start' }) + box(10, 106, 110, 44, ['R–C≡N', 'alkyl cyanide'], { f: C.pale }) + box(160, 106, 120, 44, ['R–N≡C', 'isocyanide'], { f: C.palep });
    b += box(370, 34, 100, 30, 'R–X', { b: 1 }) + flow(390, 64, 340, 104, 'KNO₂', { dx: -14, a: 'end' }) + flow(450, 64, 500, 104, 'AgNO₂', { dx: 14, a: 'start' }) + box(290, 106, 110, 44, ['R–O–N=O', 'alkyl nitrite'], { f: C.pale }) + box(440, 106, 120, 44, ['R–NO₂', 'nitroalkane'], { f: C.palep });
    b += tx(285, 180, 'Ionic K salts attack through the atom carrying the charge (C of CN⁻, O of NO₂⁻);', { z: 11 }) + tx(285, 196, 'covalent Ag salts leave only the lone pair on N free.', { z: 11 });
    add('206:ambident', 570, 206, b, 'An ambident nucleophile can attack through two different atoms. The metal salt decides the product, a favourite 1-mark question.');
  })();
  (() => { /* alcohol to haloalkane */
    const cx = 270, cy = 110;
    let b = box(cx - 40, cy - 18, 80, 36, 'R–OH', { b: 1, z: 13, f: C.pale });
    b += spoke(cx, cy, 40, 18, 10, 10, 160, 40, ['R–Cl + H₂O'], 'HCl, anhyd. ZnCl₂', { rx: 14 }) + spoke(cx, cy, 40, 18, 380, 10, 160, 40, ['R–Cl + POCl₃ + HCl'], 'PCl₅', { rx: -6 });
    b += spoke(cx, cy, 40, 18, 10, 170, 160, 40, ['R–Br (or R–I)'], 'red P + Br₂ (I₂)', { rx: 14 }) + spoke(cx, cy, 40, 18, 380, 170, 160, 40, ['R–Cl + SO₂↑ + HCl↑'], 'SOCl₂ (best)', { rx: -6 });
    b += tx(270, 238, 'SOCl₂ is preferred: both by-products are gases, leaving pure R–Cl.  Reactivity of ROH: 3° > 2° > 1°.', { z: 11 });
    add('206:preparation', 550, 248, b, 'Haloalkanes from alcohols. Aryl halides cannot be made this way because the C–O bond in phenol has partial double bond character. Alkenes add HX by Markovnikov\'s rule (HBr with peroxide gives the anti-Markovnikov product).');
  })();

  /* ---------- 207 Alcohols, phenols and ethers ---------- */
  (() => { /* pKa of phenols */
    const rows = [['ethanol', 15.9, K.gray], ['o-cresol', 10.2, K.blue], ['p-cresol', 10.2, K.blue], ['m-cresol', 10.1, K.blue], ['phenol', 10.0, C.teal], ['m-nitrophenol', 8.3, K.red], ['o-nitrophenol', 7.2, K.red], ['p-nitrophenol', 7.1, K.red]];
    let b = tx(260, 20, 'pKa (lower pKa = stronger acid)', { b: 1, z: 12.5 }) + hbars(rows, { x0: 110, x1: 430, y0: 34, rh: 23, hi: 16, fmt: v => v.toFixed(1) });
    b += tx(260, 232, 'Electron-withdrawing –NO₂ at o/p stabilises the phenoxide ion by resonance;', { z: 11 }) + tx(260, 248, 'electron-releasing –CH₃ destabilises it. Phenoxide is resonance-stabilised, ethoxide is not.', { z: 11 });
    add('207:acidity', 520, 258, b, 'Acid strength of alcohols and phenols (NCERT pKa values). Phenol is about a million times more acidic than ethanol. Order for nitrophenols: p ≈ o > m, because –NO₂ withdraws electrons by resonance only from the o and p positions.');
  })();
  (() => { /* phenol reaction map */
    const cx = 300, cy = 150;
    let b = ring(cx, cy, 26) + sub(cx, cy, 26, 0, 'OH', { c: K.red });
    const o = { rz: 9.5 };
    b += spoke(cx, cy, 36, 46, 10, 10, 175, 40, ['2,4,6-tribromophenol', '(white ppt)'], 'Br₂ water', { ...o, rx: 22 }) + spoke(cx, cy, 36, 46, 212, 10, 176, 34, ['o- and p-bromophenol'], 'Br₂ in CS₂, 273 K', { ...o, ry: -6 }) + spoke(cx, cy, 36, 46, 415, 10, 175, 40, ['o- and p-nitrophenol', '(steam separates o-)'], 'dil. HNO₃, 298 K', { ...o, rx: -22 });
    b += spoke(cx, cy, 36, 46, 10, 128, 150, 40, ['picric acid', '(2,4,6-trinitro)'], 'conc. HNO₃', o) + spoke(cx, cy, 36, 46, 440, 128, 150, 40, ['benzene'], 'Zn dust, Δ', o);
    b += spoke(cx, cy, 36, 46, 30, 246, 200, 40, ['salicylic acid', '(Kolbe)'], 'NaOH, CO₂; H⁺', { ...o, rx: 18 }) + spoke(cx, cy, 36, 46, 370, 246, 200, 40, ['salicylaldehyde', '(Reimer–Tiemann)'], 'CHCl₃, aq. NaOH; H⁺', { ...o, rx: -18 });
    add('207:phenol-reactions', 600, 296, b, 'The –OH group activates the ring strongly (o, p-directing), so phenol brominates without a catalyst. In water, Br₂ gives the white trisubstituted precipitate; in a non-polar solvent at low temperature, only monobromophenols form. o-Nitrophenol is steam volatile (intramolecular H-bond).');
  })();
  (() => { /* routes to phenol */
    const cx = 290, cy = 120;
    let b = ring(cx, cy, 24) + sub(cx, cy, 24, 0, 'OH', { c: K.red });
    const o = { inv: 1, rz: 9.5 };
    b += spoke(cx, cy, 36, 44, 10, 10, 160, 40, ['chlorobenzene'], 'NaOH, 623 K, 300 atm; H⁺', { ...o, rx: 20 }) + spoke(cx, cy, 36, 44, 410, 10, 160, 40, ['benzenesulphonic acid'], 'fuse NaOH; H⁺', { ...o, rx: -10 });
    b += spoke(cx, cy, 36, 44, 10, 190, 160, 40, ['benzenediazonium chloride'], 'warm water', { ...o, rx: 20 }) + spoke(cx, cy, 36, 44, 410, 190, 160, 40, ['cumene'], 'O₂; then dil. H⁺', { ...o, rx: -14 });
    b += tx(290, 252, 'Cumene route (industrial) also gives acetone as a by-product.', { z: 11 });
    add('207:phenol-prep', 580, 262, b, 'Four routes to phenol. The cumene (isopropylbenzene) process makes most of the world\'s phenol: cumene is oxidised to cumene hydroperoxide, which acid splits into phenol and acetone.');
  })();
  (() => { /* Williamson: correct and wrong routes */
    let b = tx(270, 18, 'Target: (CH₃)₃C–O–CH₃ (tert-butyl methyl ether)', { b: 1, z: 12.5 });
    b += box(10, 34, 250, 34, '(CH₃)₃C–O⁻Na⁺ + CH₃–Br', { b: 1, f: C.pale }) + flow(135, 68, 135, 96, 'SN2 at CH₃', { dx: 8, a: 'start', dy: 4 }) + box(10, 98, 250, 34, '(CH₃)₃C–O–CH₃ ✓', { b: 1, f: C.pale, tc: C.teal });
    b += box(280, 34, 250, 34, '(CH₃)₃C–Br + CH₃O⁻Na⁺', { b: 1, f: '#fde9e7' }) + flow(405, 68, 405, 96, 'base removes β-H', { dx: 8, a: 'start', dy: 4 }) + box(280, 98, 250, 34, '(CH₃)₂C=CH₂ (elimination) ✗', { b: 1, f: '#fde9e7', tc: K.red });
    b += tx(270, 160, 'R–X + R′–O⁻Na⁺ → R–O–R′ + NaX', { z: 13, b: 1 }) + tx(270, 180, 'the halide must be primary (or methyl); the alkoxide may be bulky', { z: 11.5 });
    b += tx(270, 200, 'aryl ethers: C₆H₅O⁻Na⁺ + CH₃Br → anisole (never C₆H₅Br + CH₃O⁻)', { z: 11, c: K.gray });
    add('207:williamson', 540, 210, b, 'Williamson synthesis is an SN2 reaction of an alkoxide with an alkyl halide. With a tertiary halide the alkoxide acts as a base and an alkene forms instead, so always put the bulky group on the alkoxide.');
  })();
  (() => { /* cleavage of ethers by HI */
    const r = [['C₆H₅–O–CH₃ + HI', 'C₆H₅–OH + CH₃–I', 'aryl–O bond is strong (partial double bond); I⁻ attacks CH₃'], ['CH₃–O–C₂H₅ + HI', 'CH₃–I + C₂H₅–OH', 'SN2: I⁻ attacks the smaller alkyl group'], ['(CH₃)₃C–O–CH₃ + HI', '(CH₃)₃C–I + CH₃–OH', 'SN1: the stable tert-butyl carbocation forms']];
    let b = '';
    r.forEach(([a, p2, n], i) => { const y = 14 + i * 62; b += box(10, y, 190, 34, a, { b: 1 }) + flow(200, y + 17, 260, y + 17, '') + box(260, y, 190, 34, p2, { b: 1, f: C.pale }) + tx(230, y + 50, n, { z: 10.5, c: K.gray }); });
    add('207:ether-cleavage', 460, 200, b, 'Ethers are cleaved by hot concentrated HI (HI > HBr > HCl). Protonation of the ether O comes first; then the mechanism (SN1 or SN2) decides which fragment becomes the iodide. Anisole never gives iodobenzene.');
  })();
  (() => { /* dehydration mechanism */
    let b = box(10, 20, 130, 34, 'CH₃CH₂–OH', { b: 1 }) + flow(140, 37, 200, 37, '+H⁺, fast') + box(200, 20, 150, 34, 'CH₃CH₂–OH₂⁺', { b: 1 }) + flow(350, 37, 410, 37, 'slow', { tc: K.red }) + box(410, 20, 130, 34, ['CH₃CH₂⁺', '+ H₂O'], { b: 1, f: '#fde9e7', z: 11 });
    b += flow(475, 54, 475, 86, '−H⁺, fast', { dx: 8, a: 'start', dy: 4 }) + box(410, 88, 130, 34, 'CH₂=CH₂', { b: 1, f: C.pale });
    b += tx(10, 110, 'step 1: protonation', { a: 'start', z: 11 }) + tx(10, 126, 'step 2: carbocation (rate-determining)', { a: 'start', z: 11 }) + tx(10, 142, 'step 3: loss of H⁺ from the β-carbon', { a: 'start', z: 11 });
    const c = [['1° ethanol', 'conc. H₂SO₄, 443 K'], ['2° alcohol', '85% H₃PO₄, 440 K'], ['3° alcohol', '20% H₃PO₄, 358 K']];
    c.forEach(([a, x], i) => { b += tx(70 + i * 180, 176, a, { b: 1, z: 11.5 }) + tx(70 + i * 180, 192, x, { z: 11 }); });
    b += tx(275, 214, 'ease of dehydration: 3° > 2° > 1° (carbocation stability).  Ethanol at 413 K gives ethoxyethane.', { z: 11, c: K.gray });
    add('207:dehydration', 550, 224, b, 'Acid-catalysed dehydration of alcohols goes through a carbocation, so tertiary alcohols dehydrate under the mildest conditions. At a lower temperature (413 K) with excess ethanol, a second ethanol molecule attacks instead, giving diethyl ether.');
  })();
  (() => { /* Lucas test tubes */
    const tube = (x, f, t, n) => pa(`M${x},30 L${x},130 Q${x + 18},150 ${x + 36},130 L${x + 36},30`, { w: 1.6 }) + pa(`M${x + 1},70 L${x + 1},130 Q${x + 18},148 ${x + 35},130 L${x + 35},70 Z`, { f, c: 'none', o: 0.9 }) + tx(x + 18, 168, t, { b: 1, z: 12 }) + tx(x + 18, 184, n, { z: 10.5, c: K.gray });
    let b = tube(40, '#c7ccd2', '3°', 'cloudy at once') + tube(190, '#dfe3e8', '2°', 'cloudy in about 5 min') + tube(340, '#eef6fb', '1°', 'stays clear (cold)');
    b += tx(215, 210, 'Lucas reagent: conc. HCl + anhydrous ZnCl₂. Turbidity = insoluble alkyl chloride.', { z: 11 });
    add('207:lucas', 430, 220, b, 'Lucas test distinguishes 1°, 2° and 3° alcohols by how fast they form the alkyl chloride, which is insoluble and makes the solution cloudy. The speed follows carbocation stability.');
  })();
  (() => { /* oxidation of alcohols */
    let b = box(10, 20, 90, 34, '1° RCH₂OH', { b: 1, z: 11.5 }) + flow(100, 37, 220, 37, 'PCC or CrO₃ (anhyd.)', { z: 10 }) + box(220, 20, 90, 34, 'RCHO', { b: 1, f: C.pale }) + flow(310, 37, 420, 37, 'KMnO₄ / K₂Cr₂O₇, H⁺', { z: 10 }) + box(420, 20, 90, 34, 'RCOOH', { b: 1, f: C.pale });
    b += box(10, 80, 90, 34, '2° R₂CHOH', { b: 1, z: 11.5 }) + flow(100, 97, 220, 97, 'CrO₃ or K₂Cr₂O₇, H⁺', { z: 10 }) + box(220, 80, 90, 34, 'R₂C=O', { b: 1, f: C.pale });
    b += box(10, 140, 90, 34, '3° R₃COH', { b: 1, z: 11.5 }) + flow(100, 157, 220, 157, 'mild oxidants', { z: 10 }) + box(220, 140, 120, 34, 'no reaction', { tc: K.gray });
    b += tx(260, 200, 'Hot Cu at 573 K: 1° → aldehyde, 2° → ketone, 3° → alkene (dehydration).', { z: 11 });
    add('207:oxidation', 520, 210, b, 'Oxidation stops at the aldehyde only with a mild reagent such as PCC; stronger oxidants go on to the carboxylic acid. Tertiary alcohols have no H on the carbinol carbon, so they resist oxidation.');
  })();
  (() => { /* boiling points */
    const rows = [['propane (44)', 231, K.gray], ['methoxymethane (46)', 248, K.blue], ['ethanol (46)', 351, K.red], ['n-pentane (72)', 309.1, K.gray], ['ethoxyethane (74)', 307.6, K.blue], ['butan-1-ol (74)', 390, K.red]];
    let b = tx(250, 20, 'boiling point / K   (molar mass in brackets)', { b: 1, z: 12.5 }) + hbars(rows.slice(0, 3), { x0: 150, x1: 430, y0: 34, rh: 24, lo: 200, hi: 400 }) + hbars(rows.slice(3), { x0: 150, x1: 430, y0: 120, rh: 24, lo: 200, hi: 400 });
    b += tx(250, 205, 'Alcohols: intermolecular H-bonds, much higher boiling points.', { z: 11 }) + tx(250, 221, 'Ethers: no O–H, so close to alkanes; but they H-bond with water (soluble).', { z: 11 });
    add('207:physical', 500, 230, b, 'Compare molecules of similar molar mass: the alkane, the ether and the alcohol. Only the alcohol has an O–H group to hydrogen bond with its neighbours. Solubility in water falls as the alkyl group grows.');
  })();
  (() => { /* making alcohols */
    const cx = 280, cy = 120;
    let b = box(cx - 45, cy - 18, 90, 36, 'alcohol', { b: 1, z: 13, f: C.pale });
    const o = { inv: 1, rz: 9.5 };
    b += spoke(cx, cy, 45, 18, 10, 10, 190, 40, ['alkene', 'H₂O, H⁺ (Markovnikov)'], '', o) + spoke(cx, cy, 45, 18, 370, 10, 190, 40, ['alkene', 'B₂H₆; H₂O₂, OH⁻ (anti-Mark.)'], '', o);
    b += spoke(cx, cy, 45, 18, 10, 190, 170, 40, ['aldehyde, ketone, acid, ester'], 'H₂/Pd, NaBH₄, LiAlH₄', { ...o, rx: 20 }) + spoke(cx, cy, 45, 18, 390, 190, 170, 40, ['carbonyl + RMgX'], 'then H₂O', { ...o, rx: -14 });
    b += tx(280, 252, 'Grignard: HCHO → 1°;  other aldehydes → 2°;  ketones → 3° alcohol', { z: 11 });
    add('207:prep-alcohol', 570, 262, b, 'Main routes to alcohols. Hydroboration-oxidation adds water against Markovnikov\'s rule. Carboxylic acids need the strong reducing agent LiAlH₄; NaBH₄ reduces aldehydes and ketones only.');
  })();

  /* ---------- 208 Aldehydes, ketones and carboxylic acids ---------- */
  const co = (cx, cy, o = {}) => /* planar carbonyl, O up */ ln(cx - 3, cy - 9, cx - 3, cy - 32) + ln(cx + 3, cy - 9, cx + 3, cy - 32) + tx(cx, cy - 37, o.O || 'O', { b: 1, c: K.red }) + ln(cx, cy, cx - 26, cy + 18) + ln(cx, cy, cx + 26, cy + 18) + tx(cx - 34, cy + 30, o.r1 || 'R', { z: 12 }) + tx(cx + 34, cy + 30, o.r2 || 'R′', { z: 12 }) + ci(cx, cy, 9, { f: '#fff', c: K.ink, w: 1.2 }) + tx(cx, cy + 4, 'C', { z: 11.5, b: 1 });
  (() => { /* nucleophilic addition */
    let b = tx(30, 98, 'Nu⁻', { b: 1, c: K.blue, z: 12 }) + pa('M44,86 Q66,66 84,84', { c: K.blue, w: 1.3 }) + head(70, 70, 84, 84, K.blue, 6) + co(100, 90) + pa('M104,70 Q122,60 112,46', { c: K.red, w: 1.2 }) + head(116, 56, 112, 46, K.red, 6);
    b += tx(100, 150, 'planar, sp²', { z: 10.5, c: K.gray }) + ar(150, 88, 200, 88, { s: 7 }) + tx(175, 80, 'slow', { z: 10, c: K.red });
    b += ln(260, 90, 260, 58) + tx(262, 52, 'O⁻', { b: 1, c: K.red }) + ln(260, 90, 226, 90) + tx(214, 94, 'Nu', { b: 1, c: K.blue, z: 12 }) + wedge(260, 90, 284, 108) + hash(260, 90, 254, 118) + tx(296, 120, 'R′', { z: 12 }) + tx(250, 132, 'R', { z: 12 }) + ci(260, 90, 9, { f: '#fff', c: K.ink, w: 1.2 }) + tx(260, 94, 'C', { z: 11.5, b: 1 }) + tx(262, 150, 'tetrahedral', { z: 10.5, c: K.gray });
    b += ar(320, 88, 370, 88, { s: 7 }) + tx(345, 80, '+H⁺', { z: 10.5 }) + ln(430, 90, 430, 58) + tx(432, 52, 'OH', { b: 1, c: K.red }) + ln(430, 90, 396, 90) + tx(384, 94, 'Nu', { b: 1, c: K.blue, z: 12 }) + wedge(430, 90, 454, 108) + hash(430, 90, 424, 118) + tx(466, 120, 'R′', { z: 12 }) + tx(420, 132, 'R', { z: 12 }) + ci(430, 90, 9, { f: '#fff', c: K.ink, w: 1.2 }) + tx(430, 94, 'C', { z: 11.5, b: 1 });
    b += tx(250, 178, 'Reactivity: HCHO > CH₃CHO > CH₃COCH₃ (alkyl groups crowd the C and push electrons in)', { z: 10.5 });
    b += tx(250, 196, 'HCN → cyanohydrin;  NaHSO₃ → bisulphite adduct;  ROH → acetal;  NH₂–Z → C=N–Z', { z: 10.5, c: K.gray });
    add('208:addition', 500, 206, b, 'Nucleophilic addition to the carbonyl group. The nucleophile attacks the partly positive carbon from above or below the flat C=O; the carbon becomes tetrahedral and the alkoxide picks up a proton. Aldehydes react faster than ketones.');
  })();
  (() => { /* tests decision tree */
    let b = box(180, 8, 160, 32, 'carbonyl compound?', { b: 1 }) + flow(260, 40, 260, 62, '') + box(130, 62, 260, 32, '2,4-DNP: orange-yellow ppt (both)', { f: C.pale });
    b += flow(200, 94, 110, 124, '') + flow(320, 94, 410, 124, '') + box(10, 124, 200, 46, ['Tollens\': silver mirror', 'Fehling: red ppt (aliphatic)'], { f: C.pale, z: 11 }) + box(310, 124, 200, 46, ['no mirror, no red ppt'], { f: '#fff', z: 11 });
    b += flow(110, 170, 110, 192, '') + box(40, 192, 140, 30, 'aldehyde', { b: 1, tc: C.teal }) + flow(410, 170, 410, 192, '') + box(340, 192, 140, 30, 'ketone', { b: 1, tc: K.blue });
    b += tx(260, 246, 'Iodoform (I₂ + NaOH): yellow CHI₃ ppt for CH₃CO– and CH₃CH(OH)– groups', { z: 11 }) + tx(260, 264, 'Carboxylic acid: NaHCO₃ gives brisk effervescence of CO₂ (phenols do not)', { z: 11 });
    add('208:tests', 520, 274, b, 'Distinguishing tests. Benzaldehyde gives Tollens\' test but not Fehling\'s test. Acetaldehyde and methyl ketones (and ethanol, propan-2-ol) give the iodoform test; formaldehyde and benzaldehyde do not.');
  })();
  (() => { /* aldol and Cannizzaro */
    let b = tx(140, 18, 'Aldol (has α-H, dilute NaOH)', { b: 1, z: 12, c: C.teal }) + box(20, 30, 240, 30, '2 CH₃CHO', { b: 1 }) + flow(140, 60, 140, 86, 'dil. NaOH', { dx: 8, a: 'start', dy: 4 }) + box(20, 86, 240, 40, ['CH₃–CH(OH)–CH₂–CHO', '3-hydroxybutanal (aldol)'], { z: 11.5, f: C.pale });
    b += flow(140, 126, 140, 152, 'Δ, −H₂O', { dx: 8, a: 'start', dy: 4 }) + box(20, 152, 240, 40, ['CH₃–CH=CH–CHO', 'but-2-enal'], { z: 11.5, f: C.pale });
    b += tx(410, 18, 'Cannizzaro (no α-H, conc. NaOH)', { b: 1, z: 12, c: K.red }) + box(290, 30, 240, 30, '2 HCHO', { b: 1 }) + flow(410, 60, 410, 86, 'conc. NaOH, Δ', { dx: 8, a: 'start', dy: 4 }) + box(290, 86, 240, 40, ['CH₃OH  +  HCOO⁻Na⁺', 'reduced + oxidised'], { z: 11.5, f: '#fde9e7' });
    b += tx(410, 150, 'self oxidation-reduction', { z: 11 }) + tx(410, 166, '(disproportionation); also', { z: 11 }) + tx(410, 182, 'C₆H₅CHO → C₆H₅CH₂OH + C₆H₅COO⁻', { z: 11 });
    b += tx(275, 214, 'Two different aldehydes with α-H give a mixture of four products (cross aldol).', { z: 11, c: K.gray });
    add('208:aldol', 550, 224, b, 'Aldol condensation needs at least one α-hydrogen: the enolate ion attacks a second carbonyl molecule; heating removes water to give an α,β-unsaturated aldehyde. Aldehydes with no α-hydrogen (HCHO, C₆H₅CHO) instead undergo Cannizzaro\'s reaction with concentrated alkali.');
    add('208:cannizzaro', 550, 224, b, 'Cannizzaro reaction: with concentrated alkali, one molecule of an aldehyde without α-hydrogen is reduced to the alcohol and another is oxidised to the carboxylate salt.');
  })();
  (() => { /* reduction of C=O */
    const cx = 280, cy = 115;
    let b = box(cx - 45, cy - 18, 90, 36, '>C=O', { b: 1, z: 14, f: C.pale });
    b += spoke(cx, cy, 45, 18, 10, 10, 180, 44, ['>CH₂', 'Clemmensen'], 'Zn-Hg, conc. HCl', { rx: 20 }) + spoke(cx, cy, 45, 18, 370, 10, 180, 44, ['>CH₂', 'Wolff-Kishner'], 'NH₂NH₂; KOH, glycol, Δ', { rx: -20 });
    b += spoke(cx, cy, 45, 18, 10, 180, 180, 44, ['>CH–OH', '1° (aldehyde) or 2° (ketone)'], 'NaBH₄ or LiAlH₄', { rx: 20 }) + spoke(cx, cy, 45, 18, 370, 180, 180, 44, ['>CH–OH'], 'H₂ / Ni, Pt or Pd', { rx: -20 });
    add('208:reduction', 560, 234, b, 'Reduction of aldehydes and ketones. Clemmensen (acidic) and Wolff-Kishner (basic) reductions remove the oxygen completely to give the hydrocarbon; hydride reagents and catalytic hydrogenation stop at the alcohol.');
  })();
  (() => { /* pKa of carboxylic acids */
    const rows = [['CF₃COOH', 0.23, K.red], ['CCl₃COOH', 0.64, K.red], ['CHCl₂COOH', 1.26, K.red], ['FCH₂COOH', 2.58, C.amber], ['ClCH₂COOH', 2.87, C.amber], ['BrCH₂COOH', 2.90, C.amber], ['HCOOH', 3.75, C.teal], ['C₆H₅COOH', 4.19, C.teal], ['CH₃COOH', 4.76, K.blue], ['CH₃CH₂COOH', 4.88, K.blue]];
    let b = tx(250, 20, 'pKa (lower = stronger acid)', { b: 1, z: 12.5 }) + hbars(rows, { x0: 120, x1: 400, y0: 32, rh: 22, hi: 5.5, fmt: v => v.toFixed(2) });
    b += tx(250, 270, 'More (and more electronegative, nearer) halogens: stronger acid (−I effect).', { z: 11 }) + tx(250, 286, 'Alkyl groups (+I) weaken the acid. Acids are stronger than phenols and alcohols.', { z: 11 });
    add('208:acidity', 500, 296, b, 'Acid strength of carboxylic acids (NCERT pKa values). Electron-withdrawing groups stabilise the carboxylate ion and increase acidity; the effect falls off with distance and is largest for fluorine. HCOOH is stronger than CH₃COOH.');
  })();
  (() => { /* making aldehydes and ketones */
    const cx = 290, cy = 130;
    let b = box(cx - 70, cy - 20, 140, 40, ['aldehydes and', 'ketones'], { b: 1, f: C.pale });
    const o = { inv: 1, rz: 9.5, z: 10.5 };
    b += spoke(cx, cy, 70, 20, 10, 10, 165, 44, ['RCOCl → RCHO', 'Rosenmund'], 'H₂, Pd-BaSO₄', { ...o, rx: 20 }) + spoke(cx, cy, 70, 20, 207, 4, 165, 44, ['RCN → RCHO', 'Stephen'], 'SnCl₂, HCl; H₃O⁺', { ...o, ry: -2 }) + spoke(cx, cy, 70, 20, 405, 10, 165, 44, ['RCN or ester → RCHO'], 'DIBAL-H; H₂O', { ...o, rx: -20 });
    b += spoke(cx, cy, 70, 20, 10, 210, 165, 44, ['toluene → C₆H₅CHO', 'Etard'], 'CrO₂Cl₂; H₃O⁺', { ...o, rx: 20 }) + spoke(cx, cy, 70, 20, 207, 216, 165, 44, ['benzene → C₆H₅CHO', 'Gattermann-Koch'], 'CO, HCl, AlCl₃', { ...o, ry: 6 }) + spoke(cx, cy, 70, 20, 405, 210, 165, 44, ['RCOCl → RCOR′'], 'R′₂Cd', { ...o, rx: -20 });
    add('208:prep', 580, 266, b, 'Board-favourite preparations. Rosenmund uses a poisoned catalyst so the aldehyde is not reduced further. Grignard reagents with nitriles and Friedel-Crafts acylation give ketones; ozonolysis of alkenes gives both.');
  })();
  (() => { /* reactions of carboxylic acids */
    const cx = 290, cy = 130;
    let b = box(cx - 50, cy - 18, 100, 36, 'R–COOH', { b: 1, z: 13, f: C.pale });
    const o = { rz: 9.5, z: 10.5 };
    b += spoke(cx, cy, 50, 18, 10, 10, 160, 36, ['R–COCl'], 'SOCl₂ or PCl₅', { ...o, rx: 18 }) + spoke(cx, cy, 50, 18, 210, 4, 160, 36, ['R–COOR′ (ester)'], 'R′OH, H⁺', { ...o, ry: -2 }) + spoke(cx, cy, 50, 18, 410, 10, 160, 36, ['R–CONH₂'], 'NH₃; Δ', { ...o, rx: -18 });
    b += spoke(cx, cy, 50, 18, 10, 214, 160, 36, ['R–H (one C less)'], 'NaOH + CaO, Δ', { ...o, rx: 18 }) + spoke(cx, cy, 50, 18, 210, 220, 160, 36, ['R–CH(X)–COOH'], 'X₂, red P (HVZ)', { ...o, ry: 6 }) + spoke(cx, cy, 50, 18, 410, 214, 160, 36, ['R–CH₂OH'], 'LiAlH₄; H₂O', { ...o, rx: -18 });
    b += spoke(cx, cy, 50, 18, 10, 112, 120, 36, ['R–R'], 'Kolbe electrolysis', { ...o, ry: -10 }) + spoke(cx, cy, 50, 18, 450, 112, 120, 36, ['RCOO⁻Na⁺ + CO₂'], 'NaHCO₃', { ...o, ry: -10 });
    add('208:acid-reactions', 580, 262, b, 'Reactions of the carboxyl group. HVZ needs an α-hydrogen. Decarboxylation with soda lime loses one carbon. On a benzene ring, –COOH is deactivating and meta-directing, and benzoic acid gives no Friedel-Crafts reaction.');
  })();
  (() => { /* making carboxylic acids */
    const cx = 290, cy = 120;
    let b = box(cx - 50, cy - 18, 100, 36, 'R–COOH', { b: 1, z: 13, f: C.pale });
    const o = { inv: 1, rz: 9.5, z: 10.5 };
    b += spoke(cx, cy, 50, 18, 10, 10, 165, 40, ['1° alcohol, aldehyde'], 'KMnO₄ or K₂Cr₂O₇, H⁺', { ...o, rx: 22 }) + spoke(cx, cy, 50, 18, 405, 10, 165, 40, ['alkylbenzene → C₆H₅COOH'], 'KMnO₄, KOH; H⁺', { ...o, rx: -22 });
    b += spoke(cx, cy, 50, 18, 10, 192, 165, 40, ['nitrile or amide'], 'H⁺ or OH⁻, H₂O', { ...o, rx: 22 }) + spoke(cx, cy, 50, 18, 405, 192, 165, 40, ['RMgX (one C more)'], 'dry ice CO₂; H₃O⁺', { ...o, rx: -22 });
    b += tx(290, 254, 'Any alkyl side chain on benzene, however long, is oxidised to –COOH.', { z: 11 });
    add('208:acid-prep', 580, 262, b, 'Main routes to carboxylic acids. Grignard reagent with carbon dioxide adds one carbon; hydrolysis of nitriles also adds one carbon relative to the alkyl halide used to make the nitrile.');
  })();
  (() => { /* acetic acid dimer */
    const C1 = (x, y) => ci(x, y, 9, { f: '#fff', w: 1.2 }) + tx(x, y + 4, 'C', { z: 11.5, b: 1 });
    let b = tx(46, 74, 'H₃C', { z: 12, a: 'end' }) + ln(50, 70, 101, 70) + ln(116, 62, 136, 40) + ln(110, 58, 130, 36) + tx(140, 36, 'O', { b: 1, c: K.red }) + ln(114, 78, 136, 100) + tx(142, 110, 'O', { b: 1, c: K.red }) + ln(151, 106, 168, 106) + tx(176, 110, 'H', { z: 12 }) + C1(110, 70);
    b += tx(354, 74, 'CH₃', { z: 12, a: 'start' }) + ln(299, 70, 350, 70) + ln(284, 78, 264, 100) + ln(290, 82, 270, 104) + tx(258, 110, 'O', { b: 1, c: K.red }) + ln(286, 62, 264, 40) + tx(258, 36, 'O', { b: 1, c: K.red }) + ln(232, 32, 249, 32) + tx(224, 36, 'H', { z: 12 }) + C1(290, 70);
    b += ln(184, 106, 250, 106, { c: K.blue, d: '3 3', w: 1.6 }) + ln(150, 32, 216, 32, { c: K.blue, d: '3 3', w: 1.6 }) + tx(200, 64, 'H-bonds', { z: 10.5, c: K.blue });
    b += tx(200, 140, 'Two strong hydrogen bonds hold a cyclic dimer together,', { z: 11 }) + tx(200, 156, 'even in the vapour: acids boil higher than alcohols of similar mass.', { z: 11 });
    add('208:physical', 400, 166, b, 'Carboxylic acids exist as hydrogen-bonded dimers, which is why their boiling points are higher than those of aldehydes, ketones and even alcohols of comparable molar mass. Small acids are miscible with water because they hydrogen bond with it.');
  })();

  /* ---------- 209 Amines ---------- */
  (() => { /* pKb */
    const rows = [['(C₂H₅)₂NH', 3.00, C.teal], ['(C₂H₅)₃N', 3.25, C.teal], ['(CH₃)₂NH', 3.27, K.blue], ['C₂H₅NH₂', 3.29, C.teal], ['CH₃NH₂', 3.38, K.blue], ['(CH₃)₃N', 4.22, K.blue], ['C₆H₅CH₂NH₂', 4.70, K.gray], ['NH₃', 4.75, K.gray], ['C₆H₅NHCH₃', 9.30, K.red], ['C₆H₅NH₂', 9.38, K.red]];
    let b = tx(250, 20, 'pKb in water (lower pKb = stronger base)', { b: 1, z: 12.5 }) + hbars(rows, { x0: 120, x1: 400, y0: 32, rh: 22, hi: 10, fmt: v => v.toFixed(2) });
    b += tx(250, 270, 'ethyl: 2° > 3° > 1° > NH₃;   methyl: 2° > 1° > 3° > NH₃ (solvation and crowding)', { z: 11 }) + tx(250, 286, 'aryl amines are far weaker: the N lone pair is delocalised into the ring', { z: 11 });
    add('209:basicity', 500, 296, b, 'Basic strength of amines (NCERT pKb values). In the gas phase the order is simply 3° > 2° > 1° > NH₃ (+I effect); in water, hydrogen bonding of the ammonium ions and steric crowding change the order. Electron-withdrawing groups on the ring lower basicity further.');
  })();
  (() => { /* Hinsberg and carbylamine */
    let b = tx(150, 18, 'Hinsberg test: C₆H₅SO₂Cl', { b: 1, z: 12 }) + box(80, 28, 140, 30, 'amine + C₆H₅SO₂Cl', { z: 11 });
    b += flow(110, 58, 50, 88, '') + flow(150, 58, 150, 88, '') + flow(190, 58, 250, 88, '');
    b += box(4, 88, 92, 74, ['1°', 'sulphonamide', 'soluble in KOH'], { z: 10.5, f: C.pale }) + box(104, 88, 92, 74, ['2°', 'sulphonamide', 'insoluble in KOH'], { z: 10.5, f: C.paleb }) + box(204, 88, 92, 74, ['3°', 'no reaction'], { z: 10.5 });
    b += tx(150, 182, '1° product has an acidic N–H, so it dissolves in alkali', { z: 10, c: K.gray });
    b += tx(430, 18, 'Carbylamine test (1° only)', { b: 1, z: 12 }) + box(330, 40, 200, 34, 'R–NH₂ or Ar–NH₂', { b: 1 }) + flow(430, 74, 430, 110, 'CHCl₃, alc. KOH, Δ', { dx: 8, a: 'start', dy: 4 }) + box(330, 110, 200, 40, ['R–NC (isocyanide)', 'foul smell'], { f: '#fde9e7', z: 11.5 });
    b += tx(430, 182, '2° and 3° amines do not respond', { z: 10, c: K.gray });
    add('209:tests', 540, 194, b, 'Tests to tell 1°, 2° and 3° amines apart. Hinsberg\'s reagent (benzenesulphonyl chloride) gives a sulphonamide whose solubility in alkali tells 1° from 2°; 3° amines do not react. The carbylamine test identifies primary amines.');
  })();
  (() => { /* diazonium map */
    const cx = 300, cy = 160;
    let b = box(cx - 60, cy - 20, 120, 40, 'C₆H₅N₂⁺Cl⁻', { b: 1, z: 12.5, f: C.pale });
    const o = { rz: 9.5, z: 11 };
    const t = [[10, 10, 'C₆H₅Cl', 'CuCl, HCl'], [215, 4, 'C₆H₅Br', 'CuBr, HBr'], [420, 10, 'C₆H₅CN', 'CuCN, KCN'], [10, 140, 'C₆H₅I', 'KI'], [470, 140, 'C₆H₅F', 'HBF₄; Δ'], [10, 270, 'C₆H₆', 'H₃PO₂ or C₂H₅OH'], [215, 280, 'C₆H₅OH', 'warm H₂O'], [420, 270, 'p-hydroxyazobenzene', 'phenol, OH⁻']];
    t.forEach(([x, y, p2, r]) => { b += spoke(cx, cy, 60, 20, x, y, x > 400 && y === 140 ? 120 : 170, 36, [p2], r, { ...o, rx: x < 100 ? 18 : x > 400 ? -18 : 0, ry: y < 50 ? -2 : y > 250 ? 6 : -10 }); });
    b += tx(300, 336, 'Sandmeyer: Cu(I) salts;  Gattermann: Cu powder + HX.  Made from aniline + NaNO₂ + HCl at 273-278 K.', { z: 10.5 });
    add('209:diazonium', 600, 346, b, 'Benzenediazonium chloride is a gateway compound: N₂ is an excellent leaving group, so it can be replaced by Cl, Br, CN, I, F, H or OH. In coupling reactions the N₂ is kept and an azo dye forms. It is used cold because it decomposes on warming.');
  })();
  (() => { /* azo coupling */
    const azo = (x, y, g, col) => ring(x, y, 22) + ln(x + 22 * 0.866, y, x + 46, y) + tx(x + 54, y + 4.5, 'N', { b: 1, c: K.blue }) + ln(x + 62, y - 2, x + 82, y - 2) + ln(x + 62, y + 2, x + 82, y + 2) + tx(x + 90, y + 4.5, 'N', { b: 1, c: K.blue }) + ln(x + 98, y, x + 122 - 22 * 0.866 + 22 * 0.866 - 2, y) + ring(x + 142, y, 22) + ln(x + 142 + 22 * 0.866, y, x + 142 + 22 * 0.866 + 16, y) + tx(x + 142 + 22 * 0.866 + 20, y + 4.5, g, { b: 1, a: 'start', c: col });
    let b = tx(250, 20, 'C₆H₅N₂⁺Cl⁻ couples at the para position', { b: 1, z: 12.5 });
    b += azo(40, 70, 'OH', K.red) + tx(110, 110, '+ phenol, in alkali (pH 9-10)', { z: 11 }) + rc(400, 56, 28, 28, { f: '#f08a24', c: 'none', rx: 5 }) + tx(414, 100, 'orange', { z: 11 }) + tx(250, 128, 'p-hydroxyazobenzene', { b: 1, z: 11.5 });
    b += azo(40, 170, 'NH₂', K.blue) + tx(110, 210, '+ aniline, in weak acid', { z: 11 }) + rc(400, 156, 28, 28, { f: '#f3cf2c', c: 'none', rx: 5 }) + tx(414, 200, 'yellow', { z: 11 }) + tx(250, 228, 'p-aminoazobenzene', { b: 1, z: 11.5 });
    add('209:coupling', 470, 238, b, 'Coupling: the diazonium ion is a weak electrophile and attacks the para position of a strongly activated ring (phenol or aniline). The –N=N– azo link joins two rings in a long conjugated system, so these products are coloured dyes.');
  })();
  (() => { /* aniline: protection then substitution */
    let b = box(10, 20, 90, 34, 'aniline', { b: 1 }) + flow(100, 37, 190, 37, '(CH₃CO)₂O', { z: 10 }) + box(190, 20, 110, 34, 'acetanilide', { b: 1, f: C.pale }) + flow(300, 37, 390, 37, 'Br₂, CH₃COOH', { z: 10 }) + box(390, 20, 150, 34, 'p-bromoacetanilide', { b: 1, f: C.pale, z: 11.5 });
    b += flow(465, 54, 465, 82, 'H⁺ or OH⁻, H₂O', { dx: 8, a: 'start', dy: 4, z: 9.5 }) + box(390, 82, 150, 34, 'p-bromoaniline', { b: 1, f: C.pale, tc: C.teal });
    b += tx(10, 80, 'Protection: –NHCOCH₃ is a', { a: 'start', z: 11 }) + tx(10, 96, 'milder activator than –NH₂, so', { a: 'start', z: 11 }) + tx(10, 112, 'only one Br enters (para).', { a: 'start', z: 11 });
    b += box(10, 140, 250, 50, ['without protection: Br₂ water', '→ 2,4,6-tribromoaniline (white ppt)'], { z: 11, f: '#fde9e7' }) + box(280, 140, 250, 50, ['nitration (HNO₃ + H₂SO₄): anilinium ion', 'p 51%, m 47%, o 2%'], { z: 11, f: '#fde9e7' });
    b += tx(270, 214, 'No Friedel-Crafts: –NH₂ forms a salt with AlCl₃ (deactivates the ring).', { z: 11, c: K.gray });
    add('209:aniline-reactions', 550, 224, b, 'Aniline is so strongly activated that it reacts at all three o/p positions. Acetylation tames it. In strong acid, aniline is protonated to the anilinium ion, which is meta-directing, so a large amount of m-nitroaniline forms.');
  })();
  (() => { /* making amines */
    const cx = 290, cy = 130;
    let b = box(cx - 50, cy - 18, 100, 36, 'R–NH₂', { b: 1, z: 13, f: C.pale });
    const o = { inv: 1, rz: 9.5, z: 10.5 };
    b += spoke(cx, cy, 50, 18, 10, 10, 165, 44, ['R–NO₂ / Ar–NO₂'], 'Sn, HCl or H₂/Pd', { ...o, rx: 22 }) + spoke(cx, cy, 50, 18, 207, 4, 165, 44, ['R–C≡N (one C more)'], 'LiAlH₄ or H₂/Ni', { ...o, ry: -2 }) + spoke(cx, cy, 50, 18, 405, 10, 165, 44, ['R–CONH₂'], 'LiAlH₄; H₂O', { ...o, rx: -22 });
    b += spoke(cx, cy, 50, 18, 10, 210, 165, 44, ['R–CONH₂ (one C less)', 'Hoffmann bromamide'], 'Br₂ + 4NaOH', { ...o, rx: 22 }) + spoke(cx, cy, 50, 18, 207, 216, 165, 44, ['phthalimide + R–X', 'Gabriel (1° only)'], 'KOH; R–X; NaOH', { ...o, ry: 6 }) + spoke(cx, cy, 50, 18, 405, 210, 165, 44, ['R–X + NH₃', 'mixture of 1°, 2°, 3°'], 'ammonolysis', { ...o, rx: -22 });
    add('209:prep', 580, 266, b, 'Preparation of amines. Gabriel synthesis gives pure primary aliphatic amines but not aniline (aryl halides do not react with the phthalimide anion). Hoffmann bromamide degradation removes one carbon; reducing a nitrile adds one.');
  })();
  (() => { /* nitrous acid */
    let b = box(10, 20, 150, 34, 'R–NH₂ (1° aliphatic)', { b: 1, z: 11 }) + flow(160, 37, 260, 37, 'NaNO₂ + HCl') + box(260, 20, 110, 34, '[R–N₂⁺]', { z: 11 }) + flow(370, 37, 420, 37, 'H₂O') + box(420, 14, 130, 46, ['R–OH + N₂↑', 'quantitative N₂'], { z: 11, f: C.pale });
    b += box(10, 90, 150, 34, 'Ar–NH₂ (aniline)', { b: 1, z: 11 }) + flow(160, 107, 300, 107, 'NaNO₂ + HCl, 273-278 K', { z: 10 }) + box(300, 90, 140, 34, 'C₆H₅N₂⁺Cl⁻', { b: 1, z: 11, f: C.pale }) + tx(448, 111, 'stable when cold', { a: 'start', z: 10.5, c: K.gray });
    b += tx(280, 152, 'Aliphatic diazonium salts are unstable; aromatic ones are stabilised by resonance with the ring.', { z: 10.5 });
    add('209:nitrous', 560, 162, b, 'Nitrous acid (made in situ from NaNO₂ and HCl) turns primary amines into diazonium salts. The aliphatic salt falls apart at once, releasing nitrogen gas, which is used to estimate amino acids and proteins.');
  })();

  /* ---------- 210 Biomolecules ---------- */
  /* Haworth ring for D-glucopyranose: up[] gives, for C1..C4, whether OH points up */
  const haworth = (x, y, alpha) => {
    const P2 = { C5: [x + 25, y], O: [x + 85, y], C1: [x + 115, y + 30], C2: [x + 85, y + 60], C3: [x + 25, y + 60], C4: [x - 5, y + 30] };
    let s = pl([P2.C5, P2.O, P2.C1], { w: 1.6 }) + pl([P2.C1, P2.C2, P2.C3, P2.C4], { w: 4 }) + pl([P2.C4, P2.C5], { w: 1.6 }) + tx(P2.O[0], P2.O[1] - 5, 'O', { b: 1, c: K.red, z: 12 });
    const v = (p, up, top, Lu = 22) => { const lu = up ? 'OH' : 'H', ld = up ? 'H' : 'OH'; return ln(p[0], p[1], p[0], p[1] - Lu) + ln(p[0], p[1], p[0], p[1] + 22) + tx(p[0], p[1] - Lu - 4, lu, { z: 10.5, c: lu === 'OH' ? K.red : K.ink }) + tx(p[0], p[1] + 34, ld, { z: 10.5, c: ld === 'OH' ? K.red : K.ink }); };
    s += ln(P2.C5[0], P2.C5[1], P2.C5[0], P2.C5[1] - 22) + tx(P2.C5[0], P2.C5[1] - 26, 'CH₂OH', { z: 10.5 });
    s += v(P2.C1, !alpha) + v(P2.C2, false, 0, 14) + v(P2.C3, true, 0, 14) + v(P2.C4, false);
    return s + tx(x + 55, y + 114, (alpha ? 'α' : 'β') + '-D-glucopyranose', { b: 1, z: 11.5 }) + tx(x + 55, y + 129, alpha ? 'C1–OH down (trans to CH₂OH)' : 'C1–OH up (same side as CH₂OH)', { z: 10, c: K.gray });
  };
  (() => { /* glucose: Fischer and Haworth */
    const fx = 70, fy = 36, rows = [['H', 'OH'], ['HO', 'H'], ['H', 'OH'], ['H', 'OH']];
    let b = tx(fx, fy, 'CHO', { b: 1, z: 12 }) + ln(fx, fy + 5, fx, fy + 22 + 4 * 26);
    rows.forEach(([l, r], i) => { const y = fy + 26 + i * 26; b += ln(fx - 28, y, fx + 28, y) + tx(fx - 32, y + 4, l, { a: 'end', z: 11, c: l === 'HO' ? K.red : K.ink }) + tx(fx + 32, y + 4, r, { a: 'start', z: 11, c: r === 'OH' ? K.red : K.ink }) + tx(fx + 9, y - 4, String(i + 2), { z: 8.5, c: K.gray, a: 'start' }); });
    b += tx(fx, fy + 4 * 26 + 40, 'CH₂OH', { b: 1, z: 12 }) + tx(fx, fy + 4 * 26 + 62, 'D-(+)-glucose', { b: 1, z: 11.5 }) + tx(fx, fy + 4 * 26 + 77, 'open chain (Fischer)', { z: 10, c: K.gray });
    b += haworth(185, 68, true) + haworth(350, 68, false) + tx(345, 16, 'ring forms when C5–OH adds to the C1 aldehyde', { z: 10.5 });
    b += tx(255, 236, 'α and β differ only at C1 (anomers). Right-side OH in Fischer points down in Haworth.', { z: 10.5 });
    add('210:glucose', 510, 246, b, 'Glucose exists mainly as a six-membered ring (pyranose) formed when the C5 hydroxyl adds to the aldehyde group. The new chiral centre at C1 gives the α and β anomers. The open-chain form cannot explain why glucose fails the Schiff\'s test and gives no bisulphite adduct.');
  })();
  (() => { /* disaccharides */
    const d = [['Sucrose', 'α-D-glucose C1 – β-D-fructose C2', 'non-reducing (both reducing groups used)', 'hydrolysis gives invert sugar (sign of rotation flips)', K.red], ['Maltose', 'α-D-glucose C1 – C4 of glucose', 'reducing (free C1 on second unit)', 'from starch by diastase', C.teal], ['Lactose', 'β-D-galactose C1 – C4 of glucose', 'reducing', 'milk sugar', C.teal]];
    let b = '';
    d.forEach(([n, l, r, x, c], i) => { const y = 10 + i * 72; b += rc(10, y, 500, 64, { f: '#fff', c: K.gray, rx: 8, w: 1 }) + tx(24, y + 22, n, { a: 'start', b: 1, z: 13 }) + tx(120, y + 22, l, { a: 'start', z: 11.5 }) + tx(120, y + 40, r, { a: 'start', z: 11.5, c, b: 1 }) + tx(120, y + 56, x, { a: 'start', z: 10.5, c: K.gray }); });
    b += tx(260, 236, 'All monosaccharides are reducing sugars (they reduce Tollens\' and Fehling\'s reagents).', { z: 11 });
    add('210:reducing', 520, 246, b, 'A sugar is reducing if it has a free aldehyde or ketone group (a free hemiacetal carbon). In sucrose the glycosidic bond joins C1 of glucose to C2 of fructose, so neither reducing group is free.');
  })();
  (() => { /* polysaccharides as beads */
    const bead = (x, y, c) => ci(x, y, 6, { f: c, c: 'none' });
    let b = tx(20, 30, 'Amylose', { a: 'start', b: 1, z: 12 }) + tx(20, 46, '15-20% of starch', { a: 'start', z: 10.5, c: K.gray });
    for (let i = 0; i < 18; i++) b += bead(150 + i * 16, 36, K.blue);
    b += tx(440, 40, 'α(1→4), linear', { a: 'start', z: 10.5 });
    b += tx(20, 100, 'Amylopectin', { a: 'start', b: 1, z: 12 }) + tx(20, 116, '80-85% of starch', { a: 'start', z: 10.5, c: K.gray });
    for (let i = 0; i < 18; i++) b += bead(150 + i * 16, 110, K.blue);
    [3, 9, 14].forEach(k => { for (let j = 1; j <= 4; j++) b += bead(150 + k * 16 + j * 12, 110 - j * 12, '#4f9fe0'); b += ln(150 + k * 16, 110, 150 + k * 16 + 6, 104, { c: K.red, w: 2 }); });
    b += tx(440, 104, 'α(1→4) chain with', { a: 'start', z: 10.5 }) + tx(440, 118, 'α(1→6) branches', { a: 'start', z: 10.5, c: K.red });
    b += tx(20, 170, 'Cellulose', { a: 'start', b: 1, z: 12 }) + tx(20, 186, 'plant cell walls', { a: 'start', z: 10.5, c: K.gray });
    for (let i = 0; i < 18; i++) b += bead(150 + i * 16, 176, C.teal);
    b += tx(440, 180, 'β(1→4), linear', { a: 'start', z: 10.5 }) + tx(270, 220, 'Glycogen (animal starch) is like amylopectin but even more branched.', { z: 11 });
    add('210:polysaccharides', 560, 230, b, 'Each bead is one D-glucose unit. Starch is a mixture of amylose (water soluble, blue with iodine) and amylopectin. Cellulose has β links, which humans cannot digest; cows can, thanks to gut bacteria.');
  })();
  (() => { /* zwitterion */
    let b = box(10, 40, 150, 40, ['H₃N⁺–CHR–COOH', 'cation'], { z: 11.5, f: C.paleb }) + flow(160, 52, 200, 52, 'OH⁻', { z: 10 }) + flow(200, 68, 160, 68, 'H⁺', { dy: 14, z: 10 });
    b += box(200, 40, 150, 40, ['H₃N⁺–CHR–COO⁻', 'zwitterion'], { z: 11.5, f: C.pale, b: 1 }) + flow(350, 52, 390, 52, 'OH⁻', { z: 10 }) + flow(390, 68, 350, 68, 'H⁺', { dy: 14, z: 10 }) + box(390, 40, 150, 40, ['H₂N–CHR–COO⁻', 'anion'], { z: 11.5, f: '#fde9e7' });
    b += tx(85, 104, 'low pH', { z: 10.5, c: K.gray }) + tx(275, 104, 'isoelectric point: no net charge', { z: 10.5, c: K.gray }) + tx(465, 104, 'high pH', { z: 10.5, c: K.gray });
    b += tx(275, 136, 'Amino acids are amphoteric, high-melting, water-soluble solids because they exist as dipolar ions.', { z: 11 }) + tx(275, 154, 'Essential amino acids (10) must come from food; the body makes the non-essential ones.', { z: 11, c: K.gray });
    add('210:amino-acids', 550, 164, b, 'In water an α-amino acid exists mostly as a zwitterion (dipolar ion): the –COOH gives its proton to the –NH₂. Adding acid or base shifts it to the cation or the anion. All naturally occurring α-amino acids except glycine are optically active (mostly L-form).');
  })();
  (() => { /* peptide bond */
    let b = box(10, 20, 150, 34, 'H₂N–CH₂–COOH', { b: 1, z: 11.5 }) + tx(185, 42, '+', { z: 14 }) + box(210, 20, 170, 34, 'H₂N–CH(CH₃)–COOH', { b: 1, z: 11.5 }) + tx(85, 70, 'glycine', { z: 10.5, c: K.gray }) + tx(295, 70, 'alanine', { z: 10.5, c: K.gray });
    b += flow(195, 76, 195, 104, '−H₂O', { dx: 8, a: 'start', dy: 4 });
    b += tx(60, 130, 'H₂N–CH₂–', { a: 'start', z: 13, b: 1 }) + rc(132, 113, 70, 24, { f: '#fde9e7', c: K.red, rx: 5, w: 1.2 }) + tx(167, 130, 'CO–NH', { z: 13, b: 1, c: K.red }) + tx(205, 130, '–CH(CH₃)–COOH', { a: 'start', z: 13, b: 1 });
    b += tx(167, 156, 'peptide (amide) bond', { z: 11, c: K.red }) + tx(195, 180, 'glycylalanine (Gly-Ala), a dipeptide; written from the free –NH₂ end', { z: 11 });
    add('210:peptide', 400, 190, b, 'A peptide bond is an amide link formed when the –COOH of one amino acid condenses with the –NH₂ of the next, losing water. Gly-Ala and Ala-Gly are different dipeptides. More than ten amino acids make a polypeptide; above about a hundred, a protein.');
  })();
  (() => { /* levels of protein structure */
    let b = '';
    const t = (x, n, d) => tx(x, 20, n, { b: 1, z: 12 }) + tx(x, 182, d[0], { z: 10 }) + tx(x, 196, d[1], { z: 10, c: K.gray });
    for (let i = 0; i < 7; i++) b += ci(30 + i * 14, 100, 6, { f: ['#4f9fe0', '#e07a1f', '#2a9d5c', '#d1495b', '#7b4fb8', '#4f9fe0', '#e0b01f'][i], c: 'none' });
    b += t(72, 'Primary', ['sequence of amino acids', 'peptide bonds']);
    let hel = []; for (let k = 0; k <= 160; k++) { const u = k / 160; hel.push([186 + 18 * Math.cos(u * 8 * Math.PI), 46 + u * 110]); } b += pl(hel, { c: K.blue, w: 2 });
    b += pl([[222, 60], [236, 76], [222, 92], [236, 108], [222, 124], [236, 140]], { c: C.teal, w: 2 }) + pl([[252, 60], [266, 76], [252, 92], [266, 108], [252, 124], [266, 140]], { c: C.teal, w: 2 }) + [76, 108, 140].map(y => ln(238, y, 252, y - 1, { c: K.gray, d: '2 2', w: 1 })).join('');
    b += t(225, 'Secondary', ['α-helix, β-pleated sheet', 'H-bonds']);
    b += pa('M320,90 C320,50 380,40 395,70 C410,100 360,90 360,115 C360,140 410,140 400,110 C395,90 340,150 330,120 C325,105 345,100 340,85', { c: K.purple, w: 2.2 });
    b += t(365, 'Tertiary', ['overall 3D folding', 'H-bonds, S–S, ionic']);
    b += pa('M460,80 c0,-25 40,-25 40,0 c0,25 -40,25 -40,0 Z', { f: '#cfe3f7', c: K.blue }) + pa('M504,80 c0,-25 40,-25 40,0 c0,25 -40,25 -40,0 Z', { f: '#fde0d0', c: '#e07a1f' }) + pa('M460,124 c0,-25 40,-25 40,0 c0,25 -40,25 -40,0 Z', { f: '#fde0d0', c: '#e07a1f' }) + pa('M504,124 c0,-25 40,-25 40,0 c0,25 -40,25 -40,0 Z', { f: '#cfe3f7', c: K.blue });
    b += t(502, 'Quaternary', ['subunits together', 'haemoglobin: 4 chains']);
    add('210:protein-structure', 580, 206, b, 'The four levels of protein structure. Primary is the amino acid sequence (any change can change the function, as in sickle cell anaemia). Secondary is local coiling (α-helix) or pleating (β-sheet). Tertiary is the whole chain\'s fold: fibrous or globular. Quaternary is how several chains fit together.');
  })();
  (() => { /* denaturation */
    let hel = []; for (let k = 0; k <= 160; k++) { const u = k / 160; hel.push([60 + u * 110, 80 + 18 * Math.sin(u * 9 * Math.PI)]); }
    let b = pl(hel, { c: K.blue, w: 2.2 }) + tx(115, 130, 'native protein', { b: 1, z: 11.5 }) + tx(115, 145, 'folded, active', { z: 10.5, c: K.gray });
    b += ar(200, 80, 280, 80, { c: K.red, s: 8 }) + tx(240, 70, 'heat or pH', { z: 11, c: K.red });
    b += pa('M300,70 C320,110 330,40 350,85 S380,60 395,100 S420,50 440,90', { c: K.blue, w: 2.2 }) + tx(370, 130, 'denatured', { b: 1, z: 11.5 }) + tx(370, 145, 'unfolded, activity lost', { z: 10.5, c: K.gray });
    b += tx(250, 178, '2° and 3° structures are destroyed (H-bonds break); the 1° sequence stays intact.', { z: 11 }) + tx(250, 196, 'Examples: boiling an egg (albumin coagulates); curdling of milk by lactic acid.', { z: 11, c: K.gray });
    add('210:denaturation', 500, 206, b, 'Denaturation: a change in temperature or pH unfolds a globular protein, so it loses its biological activity. Peptide bonds are not broken, so the primary structure remains.');
  })();
  (() => { /* DNA base pairing */
    let b = pl([[60, 30], [60, 190]], { c: '#8a6d3b', w: 5 }) + pl([[330, 30], [330, 190]], { c: '#8a6d3b', w: 5 }) + tx(60, 208, 'sugar-phosphate', { z: 10, c: K.gray }) + tx(330, 208, 'backbone', { z: 10, c: K.gray });
    const pair = (y, a, t, n, ca, ct) => rc(64, y - 12, 100, 24, { f: ca, c: 'none', rx: 4 }) + tx(114, y + 4.5, a, { b: 1, z: 12, c: '#fff' }) + rc(226, y - 12, 100, 24, { f: ct, c: 'none', rx: 4 }) + tx(276, y + 4.5, t, { b: 1, z: 12, c: '#fff' }) + Array.from({ length: n }, (_, i) => ln(168, y - (n - 1) * 4 + i * 8, 222, y - (n - 1) * 4 + i * 8, { c: K.gray, d: '3 3', w: 1.2 })).join('') + tx(195, y - (n - 1) * 4 - 6, n + ' H-bonds', { z: 9.5, c: K.gray });
    b += pair(55, 'A', 'T', 2, '#d1495b', '#2a9d5c') + pair(100, 'G', 'C', 3, '#1f6fb2', '#e0a31f') + pair(145, 'C', 'G', 3, '#e0a31f', '#1f6fb2') + pair(186, 'T', 'A', 2, '#2a9d5c', '#d1495b');
    b += tx(360, 40, 'DNA: A, G, C, T; sugar = 2-deoxyribose', { a: 'start', z: 11 }) + tx(360, 58, 'RNA: A, G, C, U; sugar = ribose', { a: 'start', z: 11 }) + tx(360, 90, 'A pairs with T (2 H-bonds)', { a: 'start', z: 11 }) + tx(360, 108, 'G pairs with C (3 H-bonds)', { a: 'start', z: 11 });
    b += tx(360, 140, 'nucleoside = base + sugar', { a: 'start', z: 11, c: C.teal }) + tx(360, 158, 'nucleotide = base + sugar + phosphate', { a: 'start', z: 11, c: C.teal }) + tx(360, 176, 'linked by 3′–5′ phosphodiester bonds', { a: 'start', z: 11, c: C.teal });
    add('210:nucleic', 600, 218, b, 'DNA is a double helix of two antiparallel strands held together by hydrogen bonds between complementary bases. Cytosine is found in both DNA and RNA; thymine only in DNA and uracil only in RNA. RNA is usually single-stranded.');
  })();
  (() => { /* classification of carbohydrates */
    let b = box(190, 10, 160, 32, 'Carbohydrates', { b: 1, f: C.pale });
    b += flow(230, 42, 90, 70, '') + flow(270, 42, 270, 70, '') + flow(310, 42, 450, 70, '');
    b += box(10, 70, 160, 54, ['Monosaccharides', 'glucose, fructose', 'cannot be hydrolysed'], { z: 10.5 }) + box(190, 70, 160, 54, ['Oligosaccharides', '2-10 units', 'sucrose, maltose, lactose'], { z: 10.5 }) + box(370, 70, 160, 54, ['Polysaccharides', 'many units', 'starch, cellulose, glycogen'], { z: 10.5 });
    b += box(10, 140, 250, 44, ['aldose (–CHO): glucose', 'ketose (>C=O): fructose'], { z: 10.5, f: C.paleb }) + box(280, 140, 250, 44, ['sugars: sweet, crystalline, soluble', 'non-sugars: polysaccharides'], { z: 10.5, f: C.palep });
    add('210:carb-class', 540, 194, b, 'Carbohydrates are optically active polyhydroxy aldehydes or ketones, or compounds that give these on hydrolysis. Classify by the number of units released on hydrolysis, and by the carbonyl group (aldose or ketose).');
  })();
  (() => { /* lock and key */
    const enz = (x, y) => pa(`M${x},${y} L${x + 40},${y} L${x + 50},${y + 18} L${x + 70},${y + 18} L${x + 80},${y} L${x + 120},${y} L${x + 120},${y + 60} L${x},${y + 60} Z`, { f: '#cfe3f7', c: K.blue, w: 1.6 });
    const subs = (x, y) => pa(`M${x + 2},${y} L${x + 28},${y} L${x + 38},${y - 18} L${x - 8},${y - 18} Z`, { f: '#fde0d0', c: '#e07a1f', w: 1.6 });
    let b = enz(20, 90) + subs(62, 70) + tx(80, 170, 'enzyme + substrate', { z: 11 }) + ar(160, 110, 200, 110, { s: 7 });
    b += enz(210, 90) + subs(252, 108) + tx(270, 170, 'enzyme-substrate complex', { z: 11 }) + ar(350, 110, 390, 110, { s: 7 });
    b += enz(400, 90) + pa('M430,60 L446,60 L452,48 L436,48 Z', { f: '#fde0d0', c: '#e07a1f', w: 1.6 }) + pa('M470,60 L486,60 L478,44 Z', { f: '#fde0d0', c: '#e07a1f', w: 1.6 }) + tx(460, 170, 'enzyme + products', { z: 11 });
    b += tx(270, 30, 'active site fits the substrate like a key in a lock', { b: 1, z: 12 }) + tx(270, 196, 'Enzymes are mostly globular proteins; they lower the activation energy and are highly specific.', { z: 10.5, c: K.gray });
    add('210:enzymes', 540, 206, b, 'Enzymes are biological catalysts. The substrate binds at the active site; the reaction happens and the products leave, freeing the enzyme. Example: maltase converts maltose into glucose.');
  })();
  (() => { /* vitamins table */
    const d = [['A', 'xerophthalmia, night blindness'], ['B₁ (thiamine)', 'beri beri'], ['B₂ (riboflavin)', 'cheilosis, digestive disorders'], ['B₆ (pyridoxine)', 'convulsions'], ['B₁₂', 'pernicious anaemia'], ['C (ascorbic acid)', 'scurvy (bleeding gums)'], ['D', 'rickets, osteomalacia'], ['E', 'increased fragility of RBCs, muscular weakness'], ['K', 'increased blood clotting time']];
    let b = tx(20, 20, 'Vitamin', { a: 'start', b: 1, z: 12 }) + tx(170, 20, 'Deficiency disease', { a: 'start', b: 1, z: 12 });
    d.forEach(([v, x], i) => { const y = 30 + i * 22, fat = /^[ADEK]$/.test(v); b += rc(10, y, 520, 20, { f: i % 2 ? '#fff' : '#f4f7fa', c: 'none' }) + tx(20, y + 14.5, v, { a: 'start', z: 11.5, b: 1, c: fat ? '#e07a1f' : K.blue }) + tx(170, y + 14.5, x, { a: 'start', z: 11.5 }); });
    b += tx(20, 248, 'fat soluble (stored in the body)', { a: 'start', z: 11, c: '#e07a1f', b: 1 }) + tx(300, 248, 'water soluble (supply daily; not B₁₂)', { a: 'start', z: 11, c: K.blue, b: 1 });
    add('210:vitamins', 540, 258, b, 'Vitamins and their deficiency diseases (NCERT table). A, D, E and K are fat soluble and stored in liver and fat; B group and C are water soluble and must be supplied regularly, except B₁₂, which is stored in the liver.');
  })();

  /* ---------- extra summary figures ---------- */
  const table = (x, y, cols, rows, o = {}) => { const rh = o.rh || 22; let s = rc(x, y, cols.reduce((a, c) => a + c[1], 0), rh, { f: o.hf || C.pale, c: 'none' }); let cx = x; cols.forEach(([t, w]) => { s += tx(cx + 8, y + rh / 2 + 4.5, t, { a: 'start', b: 1, z: o.z || 11.5 }); cx += w; });
    rows.forEach((r, i) => { const yy = y + (i + 1) * rh; s += rc(x, yy, cols.reduce((a, c) => a + c[1], 0), rh, { f: i % 2 ? '#fff' : '#f4f7fa', c: 'none' }); let xx = x; r.forEach((t, j) => { s += tx(xx + 8, yy + rh / 2 + 4.5, t, { a: 'start', z: o.z || 11.5, b: j === 0 ? 1 : 0 }); xx += cols[j][1]; }); }); return s; };
  (() => { /* concentration terms */
    const b = table(10, 10, [['term', 120], ['definition', 250], ['changes with T?', 140]], [['molarity M', 'mol solute / L of solution', 'yes (volume)'], ['molality m', 'mol solute / kg of solvent', 'no'], ['mole fraction x', 'n(A) / total moles', 'no'], ['mass %', 'mass solute / mass solution × 100', 'no'], ['ppm', 'parts per million (by mass)', 'no']]) + tx(265, 160, 'Colligative property formulas use molality, because it does not change with temperature.', { z: 11 });
    ['201:molarity', '201:molality', '201:mole-fraction'].forEach(k => add(k, 530, 172, b, 'Ways to express concentration. Anything based on volume (molarity) changes slightly with temperature because liquids expand; anything based only on masses or moles does not.'));
  })();
  (() => { /* relative lowering of vapour pressure */
    const pot = (x, n, t) => { let s = pa(`M${x},70 L${x},170 L${x + 150},170 L${x + 150},70`, { w: 2 }) + rc(x + 2, 100, 146, 68, { f: '#dfeef9', c: 'none' }) + ln(x + 2, 100, x + 148, 100, { c: K.blue, w: 1.2 }); for (let i = 0; i < 5; i++) s += ar(x + 20 + i * 28, 96, x + 20 + i * 28, 96 - (i < n ? 34 : 0) - 0.01, { c: K.blue, s: i < n ? 7 : 0.1, w: i < n ? 1.4 : 0.01 }); return s + tx(x + 75, 192, t, { b: 1, z: 12 }); };
    let b = pot(20, 5, 'pure solvent: p°') + pot(240, 3, 'solution: p (lower)');
    [[270, 104], [320, 104], [360, 104], [300, 130], [350, 150]].forEach(([x, y]) => { b += ci(x, y, 5, { f: K.red, c: 'none' }); });
    b += tx(210, 222, '(p° − p)/p° = x(solute) = n₂/(n₁ + n₂)', { b: 1, z: 13 }) + tx(210, 240, 'Solute particles take up part of the surface, so fewer solvent molecules escape.', { z: 11 });
    add('201:rlvp', 420, 250, b, 'Raoult\'s law for a non-volatile solute: the relative lowering of vapour pressure equals the mole fraction of the solute. It depends only on the number of solute particles, not on their kind.');
  })();
  (() => { /* the four colligative properties */
    const d = [['Relative lowering of v.p.', `(p° − p)/p° = x${sb('2')}`, 'gives molar mass of solute'], ['Boiling point elevation', `ΔT${sb('b')} = K${sb('b')} m`, `K${sb('b')}: ebullioscopic constant`], ['Freezing point depression', `ΔT${sb('f')} = K${sb('f')} m`, `K${sb('f')}: cryoscopic constant`], ['Osmotic pressure', 'π = CRT', 'best for polymers, proteins']];
    let b = '';
    d.forEach(([n, f, x], i) => { const X0 = 10 + (i % 2) * 260, Y0 = 10 + Math.floor(i / 2) * 84; b += rc(X0, Y0, 250, 76, { f: '#fff', c: K.gray, rx: 8, w: 1 }) + tx(X0 + 125, Y0 + 22, n, { b: 1, z: 12, c: C.teal }) + tx(X0 + 125, Y0 + 45, f, { z: 13, b: 1 }) + tx(X0 + 125, Y0 + 64, x, { z: 10.5, c: K.gray }); });
    b += tx(265, 192, 'For electrolytes multiply by van\'t Hoff factor i. All four depend only on the number of particles.', { z: 11 });
    add('201:colligative', 530, 202, b, 'The four colligative properties. Each can be used to find the molar mass of a solute; osmotic pressure is preferred for large molecules because it is measured at room temperature and gives a large reading even for dilute solutions.');
  })();
  (() => { /* electrochemical series ladder */
    const d = [['Li⁺/Li', -3.05], ['K⁺/K', -2.93], ['Mg²⁺/Mg', -2.36], ['Al³⁺/Al', -1.66], ['Zn²⁺/Zn', -0.76], ['Fe²⁺/Fe', -0.44], ['H⁺/H₂', 0], ['Cu²⁺/Cu', 0.34], ['Ag⁺/Ag', 0.80], ['Cl₂/Cl⁻', 1.36], ['F₂/F⁻', 2.87]];
    const Y = v => 140 - v * 36; let b = ar(150, Y(-3.3), 150, Y(3.2), { c: K.gray, s: 8 });
    d.forEach(([n, v], i) => { const y = Y(v), L = i % 2 ? 1 : -1; b += ln(144, y, 156, y, { w: 1.6 }) + tx(L < 0 ? 138 : 162, y + 4, `${n}  ${v > 0 ? '+' : ''}${v.toFixed(2).replace('-', '−')}`, { a: L < 0 ? 'end' : 'start', z: 10.5, c: v < 0 ? K.blue : v > 0 ? K.red : K.ink }); });
    b += tx(300, 40, 'higher E°: stronger oxidising agent,', { a: 'start', z: 11, c: K.red }) + tx(300, 55, 'species on the left is reduced', { a: 'start', z: 11, c: K.red }) + tx(300, 230, 'lower E°: stronger reducing agent,', { a: 'start', z: 11, c: K.blue }) + tx(300, 245, 'metal is oxidised', { a: 'start', z: 11, c: K.blue });
    b += rc(296, 110, 250, 58, { f: C.pale, c: 'none', rx: 8 }) + tx(421, 132, 'E°cell = E°cathode − E°anode', { b: 1, z: 12.5 }) + tx(421, 154, 'both as reduction potentials', { z: 10.5, c: K.gray });
    add('202:cell-emf', 560, 262, b, 'Part of the electrochemical series (standard reduction potentials, volts, NCERT). In a cell, the couple with the higher E° is the cathode. Example: Zn-Cu cell, E° = 0.34 − (−0.76) = 1.10 V. A metal above hydrogen (negative E°) displaces H₂ from dilute acids.');
  })();
  (() => { /* Faraday's laws */
    let b = rc(10, 10, 250, 110, { f: '#fff', c: K.gray, rx: 8, w: 1 }) + tx(135, 32, 'First law', { b: 1, z: 12, c: C.teal }) + tx(135, 58, 'm = Z I t', { b: 1, z: 15 }) + tx(135, 82, 'm = (M / nF) × I × t', { z: 12 }) + tx(135, 104, 'Q = I t (coulombs)', { z: 11, c: K.gray });
    b += rc(270, 10, 250, 110, { f: '#fff', c: K.gray, rx: 8, w: 1 }) + tx(395, 32, 'Second law', { b: 1, z: 12, c: C.teal }) + tx(395, 58, 'm₁ / m₂ = E₁ / E₂', { b: 1, z: 15 }) + tx(395, 82, 'same charge, different cells', { z: 12 }) + tx(395, 104, 'E = M / n (equivalent mass)', { z: 11, c: K.gray });
    b += tx(265, 146, '1 F = charge on 1 mol of electrons = 96 487 C mol⁻¹ (use 96 500)', { b: 1, z: 12 }) + tx(265, 166, 'Ag⁺ + e⁻ → Ag needs 1 F;  Cu²⁺ + 2e⁻ → Cu needs 2 F;  Al³⁺ + 3e⁻ → Al needs 3 F', { z: 11 });
    add('202:faraday', 530, 176, b, 'Faraday\'s laws of electrolysis. Write the electrode reaction first: the number of electrons in it (n) tells you how many faradays deposit one mole of product.');
  })();
  (() => { /* Werner: primary and secondary valence */
    let b = tx(250, 20, '[Co(NH₃)₆]Cl₃', { b: 1, z: 14 });
    const cx = 160, cy = 126;
    for (let i = 0; i < 6; i++) { const a = rad(i * 60), x = cx + 58 * Math.cos(a), y = cy + 58 * Math.sin(a); b += ln(cx, cy, x, y, { c: K.blue, w: 2 }) + tx(x + 18 * Math.cos(a), y + 18 * Math.sin(a) + 4, 'NH₃', { z: 11, c: K.blue }); }
    b += ci(cx, cy, 16, { f: '#c77d4a', c: 'none' }) + tx(cx, cy + 5, 'Co', { b: 1, c: '#fff', z: 12 }) + pa(`M${cx - 88},${cy - 88} L${cx - 96},${cy - 88} L${cx - 96},${cy + 88} L${cx - 88},${cy + 88}`, { w: 1.4 }) + pa(`M${cx + 88},${cy - 88} L${cx + 96},${cy - 88} L${cx + 96},${cy + 88} L${cx + 88},${cy + 88}`, { w: 1.4 });
    [[290, 96], [290, 130], [290, 164]].forEach(([x, y]) => { b += tx(x, y, 'Cl⁻', { b: 1, c: '#2a9d5c', z: 13 }); });
    b += tx(330, 98, 'primary valence = 3', { a: 'start', z: 11.5, c: '#2a9d5c', b: 1 }) + tx(330, 114, 'ionisable, gives 3 AgCl', { a: 'start', z: 11, c: '#2a9d5c' });
    b += tx(330, 152, 'secondary valence = 6', { a: 'start', z: 11.5, c: K.blue, b: 1 }) + tx(330, 168, 'directional, fixes the shape', { a: 'start', z: 11, c: K.blue });
    add('205:werner', 500, 228, b, 'Werner\'s theory. Primary valence (oxidation state) is satisfied by negative ions and is ionisable; secondary valence (coordination number) is satisfied by ligands and points in fixed directions. With AgNO₃, CoCl₃·6NH₃ gives 3 mol AgCl, CoCl₃·5NH₃ gives 2 and CoCl₃·4NH₃ gives 1.');
  })();
  (() => { /* oxidation number of the central metal */
    const b = table(10, 10, [['complex', 150], ['working', 230], ['metal', 90]], [['K₃[Fe(CN)₆]', '3(+1) + x + 6(−1) = 0', 'Fe +3'], ['[Co(NH₃)₅Cl]Cl₂', 'x + 5(0) + (−1) = +2', 'Co +3'], ['[Ni(CO)₄]', 'x + 4(0) = 0', 'Ni 0'], ['[Pt(en)₂Cl₂]²⁺', 'x + 2(0) + 2(−1) = +2', 'Pt +4'], ['K₂[Zn(OH)₄]', '2(+1) + x + 4(−1) = 0', 'Zn +2']], { rh: 24 }) + tx(245, 172, 'Neutral ligands (NH₃, H₂O, CO, en) count 0; first find the charge on the complex ion.', { z: 11 });
    add('205:oxidation-number', 490, 182, b, 'To find the oxidation number of the metal, set the sum of all charges equal to the charge on the complex ion. Ions outside the square brackets tell you that charge.');
  })();
  (() => { /* lanthanoids vs actinoids */
    const b = table(10, 10, [['', 150], ['lanthanoids (4f)', 175], ['actinoids (5f)', 175]], [['common state', '+3 (also +2, +4)', '+3, and many more (to +7)'], ['radioactive?', 'only promethium', 'all'], ['size trend', 'lanthanoid contraction', 'actinoid contraction (larger)'], ['oxo ions', 'none', 'UO₂²⁺, PuO₂²⁺'], ['chemistry', 'very similar to each other', 'more varied, harder to study']], { rh: 24 }) + tx(255, 172, 'Actinoids show more oxidation states because 5f, 6d and 7s energies are close.', { z: 11 });
    add('204:f-block', 510, 182, b, 'Comparison of the two f-block series. Ce⁴⁺ is a good oxidising agent (wants +3); Eu²⁺ and Yb²⁺ are reducing agents. Mischmetal (a lanthanoid alloy with iron) is used in lighter flints.');
  })();
  (() => { /* classifying amines */
    let b = '';
    [['1° primary', 'R–NH₂', 'CH₃NH₂, aniline'], ['2° secondary', 'R–NH–R′', '(CH₃)₂NH'], ['3° tertiary', 'R–N(R′)–R″', '(CH₃)₃N']].forEach(([n, f, e], i) => { const x = 10 + i * 170; b += rc(x, 10, 160, 90, { f: '#fff', c: K.gray, rx: 8, w: 1 }) + tx(x + 80, 32, n, { b: 1, z: 12, c: C.teal }) + tx(x + 80, 58, f, { b: 1, z: 14 }) + tx(x + 80, 84, e, { z: 11, c: K.gray }); });
    b += tx(255, 124, 'Count the carbon groups on N (not on carbon, unlike alcohols).', { z: 11 }) + tx(255, 140, 'N is sp³ with a lone pair, so amines are pyramidal.', { z: 11 });
    add('209:classify', 510, 150, b, 'Amines are classified by how many hydrogens of ammonia are replaced. tert-Butylamine, (CH₃)₃C–NH₂, is a primary amine even though its carbon is tertiary.');
  })();
  (() => { /* classifying halides */
    let b = '';
    [['alkyl (sp³ C–X)', 'CH₃CH₂Cl', '1°, 2°, 3° by the C bearing X'], ['allylic', 'CH₂=CH–CH₂–X', 'X on the C next to C=C'], ['benzylic', 'C₆H₅–CH₂–X', 'X on the C next to the ring'], ['vinylic', 'CH₂=CH–X', 'X on a C=C carbon (sp²)'], ['aryl', 'C₆H₅–X', 'X on the ring (sp²)']].forEach(([n, f, e], i) => { const x = 10 + (i % 3) * 180, y = 10 + Math.floor(i / 3) * 88; b += rc(x, y, 170, 80, { f: i > 2 ? '#fde9e7' : '#fff', c: K.gray, rx: 8, w: 1 }) + tx(x + 85, y + 22, n, { b: 1, z: 12, c: i > 2 ? K.red : C.teal }) + tx(x + 85, y + 46, f, { b: 1, z: 12.5 }) + tx(x + 85, y + 66, e, { z: 10.5, c: K.gray }); });
    b += tx(450, 120, 'sp² C–X: partial double', { z: 11, c: K.red }) + tx(450, 136, 'bond, resists substitution', { z: 11, c: K.red });
    add('206:classify', 560, 190, b, 'Classifying organic halides by the carbon that carries the halogen. Allylic and benzylic halides react fast (stable carbocations); vinylic and aryl halides are slow because of the stronger sp² C–X bond.');
  })();

  root.SZFIGC = { C, V, ring, sub, box, flow, hbars, wedge, hash, obox, orow, spoke };
})(typeof window !== 'undefined' ? window : this);
