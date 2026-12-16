/* Physics diagrams for the review notes. Drawn in code as SVG so they stay sharp on any screen and work offline.
   SZF['ch:leaf'] = [{ svg, cap }]. Geometry (ray diagrams, field lines, graphs) is computed, not sketched by hand. */
(function (root) {
  const F = root.SZF = root.SZF || {};
  const K = { ink: '#1d2b3a', blue: '#1f6fb2', red: '#d1495b', green: '#2a9d5c', orange: '#e07a1f', gray: '#8a9aab', light: '#dfe8f0', purple: '#7b4fb8', sky: '#d8ecfa', mint: '#dff3e6' };
  const P = n => Math.round(n * 10) / 10;
  const A = o => Object.entries(o).filter(([, v]) => v !== undefined && v !== null && v !== false).map(([k, v]) => `${k}="${v}"`).join(' ');
  const svg = (w, h, body, label) => `<svg viewBox="0 0 ${w} ${h}" role="img" aria-label="${label.replace(/<[^>]+>/g, '').replace(/"/g, '')}" font-family="system-ui,-apple-system,Segoe UI,Roboto,sans-serif" font-size="13">${body}</svg>`;
  const ln = (x1, y1, x2, y2, o = {}) => `<line ${A({ x1: P(x1), y1: P(y1), x2: P(x2), y2: P(y2), stroke: o.c || K.ink, 'stroke-width': o.w || 1.6, 'stroke-dasharray': o.d, 'stroke-linecap': 'round' })}/>`;
  const head = (x1, y1, x2, y2, c, s = 9) => { const a = Math.atan2(y2 - y1, x2 - x1), b = 0.42; return `<polygon points="${P(x2)},${P(y2)} ${P(x2 - s * Math.cos(a - b))},${P(y2 - s * Math.sin(a - b))} ${P(x2 - s * Math.cos(a + b))},${P(y2 - s * Math.sin(a + b))}" fill="${c}"/>`; };
  const ar = (x1, y1, x2, y2, o = {}) => { const c = o.c || K.ink, s = o.s || 9, L = Math.hypot(x2 - x1, y2 - y1), k = (L - s * 0.7) / L; return ln(x1, y1, x1 + (x2 - x1) * k, y1 + (y2 - y1) * k, o) + head(x1, y1, x2, y2, c, s); };
  const dbl = (x1, y1, x2, y2, o = {}) => ar((x1 + x2) / 2, (y1 + y2) / 2, x1, y1, { s: 7, w: 1.1, ...o }) + ar((x1 + x2) / 2, (y1 + y2) / 2, x2, y2, { s: 7, w: 1.1, ...o });
  const pts = a => a.map(p => P(p[0]) + ',' + P(p[1])).join(' ');
  const pl = (a, o = {}) => `<polyline ${A({ points: pts(a), fill: o.f || 'none', stroke: o.c || K.ink, 'stroke-width': o.w || 1.6, 'stroke-dasharray': o.d, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' })}/>`;
  const pg = (a, o = {}) => `<polygon ${A({ points: pts(a), fill: o.f || 'none', stroke: o.c || 'none', 'stroke-width': o.w || 1.4, 'fill-opacity': o.o })}/>`;
  const pa = (d, o = {}) => `<path ${A({ d, fill: o.f || 'none', stroke: o.c === undefined ? K.ink : o.c, 'stroke-width': o.w || 1.6, 'stroke-dasharray': o.d, 'fill-opacity': o.o, 'stroke-linecap': 'round' })}/>`;
  const ci = (x, y, r, o = {}) => `<circle ${A({ cx: P(x), cy: P(y), r, fill: o.f || 'none', stroke: o.c === undefined ? K.ink : o.c, 'stroke-width': o.w || 1.4, 'stroke-dasharray': o.d })}/>`;
  const rc = (x, y, w, h, o = {}) => `<rect ${A({ x: P(x), y: P(y), width: P(w), height: P(h), rx: o.rx, fill: o.f || 'none', stroke: o.c === undefined ? K.ink : o.c, 'stroke-width': o.w || 1.4, 'stroke-dasharray': o.d, 'fill-opacity': o.o })}/>`;
  const tx = (x, y, s, o = {}) => `<text ${A({ x: P(x), y: P(y), fill: o.c || K.ink, 'font-size': o.z, 'text-anchor': o.a || 'middle', 'font-weight': o.b ? 700 : undefined, 'font-style': o.i ? 'italic' : undefined })}>${s}</text>`;
  const sb = s => `<tspan baseline-shift="sub" font-size="10">${s}</tspan>`;
  const sp = s => `<tspan baseline-shift="super" font-size="10">${s}</tspan>`;
  const lab = (x, y, t, o = {}) => { const w = t.replace(/<[^>]+>/g, '').length * (o.z || 13) * 0.56 + 8, a = o.a || 'middle', x0 = a === 'middle' ? x - w / 2 : a === 'end' ? x - w : x - 4; return rc(x0, y - (o.z || 13) + 1, w, (o.z || 13) + 5, { f: '#f7fafc', c: 'none', rx: 3, o: 0.9 }) + tx(x, y, t, o); };
  const add = (key, w, h, body, cap) => { (F[key] = F[key] || []).push({ svg: svg(w, h, body, cap), cap }); };
  const charge = (x, y, s, r = 11) => ci(x, y, r, { f: s > 0 ? K.red : K.blue, c: 'none' }) + tx(x, y + 5, s > 0 ? '+' : '−', { c: '#fff', z: 16, b: 1 });
  const dot = (x, y, r = 3, c = K.ink) => ci(x, y, r, { f: c, c: 'none' });
  /* arrow head part way along a polyline */
  const mid = (a, c = K.ink, frac = 0.5, s = 8) => {
    let L = 0; const seg = []; for (let i = 1; i < a.length; i++) { const l = Math.hypot(a[i][0] - a[i - 1][0], a[i][1] - a[i - 1][1]); seg.push(l); L += l; }
    let t = L * frac;
    for (let i = 1; i < a.length; i++) { if (t <= seg[i - 1] || i === a.length - 1) { const [x1, y1] = a[i - 1], [x2, y2] = a[i], k = Math.min(1, t / (seg[i - 1] || 1)); const x = x1 + (x2 - x1) * k, y = y1 + (y2 - y1) * k, d = seg[i - 1] || 1; return head(x - (x2 - x1) / d * 5, y - (y2 - y1) / d * 5, x + (x2 - x1) / d * 3, y + (y2 - y1) / d * 3, c, s); } t -= seg[i - 1]; }
    return '';
  };
  /* circuit parts along a straight wire from (x1,y1) to (x2,y2) */
  const along = (x1, y1, x2, y2) => { const L = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / L, uy = (y2 - y1) / L; return { L, ux, uy, nx: -uy, ny: ux }; };
  const res = (x1, y1, x2, y2, o = {}) => { const { L, ux, uy, nx, ny } = along(x1, y1, x2, y2), zl = Math.min(o.len || 36, L - 8), s = (L - zl) / 2, a = [[x1, y1], [x1 + ux * s, y1 + uy * s]];
    for (let i = 1; i <= 6; i++) { const t = s + zl * (i - 0.5) / 6, h = (i % 2 ? 1 : -1) * 6; a.push([x1 + ux * t + nx * h, y1 + uy * t + ny * h]); }
    a.push([x1 + ux * (s + zl), y1 + uy * (s + zl)], [x2, y2]); return pl(a, o); };
  const cell = (x1, y1, x2, y2, o = {}) => { const { L, ux, uy, nx, ny } = along(x1, y1, x2, y2), mx = (x1 + x2) / 2, my = (y1 + y2) / 2, g = 4;
    const ax = mx - ux * g, ay = my - uy * g, bx = mx + ux * g, by = my + uy * g;
    return ln(x1, y1, ax, ay) + ln(bx, by, x2, y2) + ln(ax + nx * 13, ay + ny * 13, ax - nx * 13, ay - ny * 13, { w: 1.8 }) + ln(bx + nx * 6, by + ny * 6, bx - nx * 6, by - ny * 6, { w: 4 }); };
  const cap = (x1, y1, x2, y2, o = {}) => { const { ux, uy, nx, ny } = along(x1, y1, x2, y2), mx = (x1 + x2) / 2, my = (y1 + y2) / 2, g = 4;
    const ax = mx - ux * g, ay = my - uy * g, bx = mx + ux * g, by = my + uy * g;
    return ln(x1, y1, ax, ay) + ln(bx, by, x2, y2) + ln(ax + nx * 11, ay + ny * 11, ax - nx * 11, ay - ny * 11, { w: 2.6 }) + ln(bx + nx * 11, by + ny * 11, bx - nx * 11, by - ny * 11, { w: 2.6 }); };
  const meter = (x1, y1, x2, y2, s) => { const { ux, uy } = along(x1, y1, x2, y2), mx = (x1 + x2) / 2, my = (y1 + y2) / 2;
    return ln(x1, y1, mx - ux * 11, my - uy * 11) + ln(mx + ux * 11, my + uy * 11, x2, y2) + ci(mx, my, 11, { f: '#fff' }) + tx(mx, my + 4.5, s, { b: 1 }); };
  const diode = (x1, y1, x2, y2) => { const { ux, uy, nx, ny } = along(x1, y1, x2, y2), mx = (x1 + x2) / 2, my = (y1 + y2) / 2, s = 9;
    const bx = mx - ux * s, by = my - uy * s, tx2 = mx + ux * s, ty = my + uy * s;
    return ln(x1, y1, bx, by) + ln(tx2, ty, x2, y2) + pg([[bx + nx * 9, by + ny * 9], [bx - nx * 9, by - ny * 9], [tx2, ty]], { f: K.ink }) + ln(tx2 + nx * 9, ty + ny * 9, tx2 - nx * 9, ty - ny * 9, { w: 2.2 }); };
  const coilH = (x1, x2, y, n = 4, c = K.ink) => { const r = (x2 - x1) / (2 * n); let d = `M${x1},${y}`; for (let i = 0; i < n; i++) d += ` a${P(r)},${P(r * 1.3)} 0 0 1 ${P(2 * r)},0`; return pa(d, { c, w: 1.8 }); };
  const acSrc = (x, y, r = 13) => ci(x, y, r, { f: '#fff' }) + pa(`M${x - 7},${y} q3.5,-7 7,0 t7,0`, { w: 1.6 });
  const axes = (x0, y0, w, h, xl, yl, o = {}) => ar(x0 - (o.nx || 0), y0, x0 + w, y0, { s: 8, w: 1.3 }) + ar(x0, y0 + (o.ny || 0), x0, y0 - h, { s: 8, w: 1.3 }) + tx(x0 + w - 2, y0 + 17, xl, { a: 'end', i: 1 }) + tx(x0 + 7, y0 - h + 6, yl, { a: 'start', i: 1 });
  const plot = (fn, a, b, X, Y, o = {}, n = 160) => { const r = []; for (let i = 0; i <= n; i++) { const x = a + (b - a) * i / n, y = fn(x); if (isFinite(y)) r.push([X(x), Y(y)]); } return pl(r, { w: 2.2, ...o }); };
  const arc = (cx, cy, r, a1, a2, o = {}) => { const p = a => [cx + r * Math.cos(a), cy - r * Math.sin(a)], [x1, y1] = p(a1), [x2, y2] = p(a2); return pa(`M${P(x1)},${P(y1)} A${r},${r} 0 0 ${a2 > a1 ? 0 : 1} ${P(x2)},${P(y2)}`, { w: 1.2, ...o }); };
  const rad = d => d * Math.PI / 180;
  /* field line tracer for point charges, used for the field line pictures */
  function trace(qs, x, y, dir, box, start) {
    const a = [[x, y]];
    for (let i = 0; i < 2500; i++) {
      let ex = 0, ey = 0;
      for (const q of qs) { const dx = x - q.x, dy = y - q.y, r2 = dx * dx + dy * dy, r = Math.sqrt(r2); if (q !== start && r < 10) return { a, end: 'q' }; ex += q.q * dx / (r2 * r); ey += q.q * dy / (r2 * r); }
      const m = Math.hypot(ex, ey) || 1; x += dir * 1.5 * ex / m; y += dir * 1.5 * ey / m;
      if (i % 3 === 0) a.push([x, y]);
      if (x < box[0] || x > box[2] || y < box[1] || y > box[3]) return { a, end: 'box' };
    }
    return { a, end: 'max' };
  }
  function fieldLines(qs, box, n) {
    let out = '';
    for (const q of qs) for (let k = 0; k < n; k++) {
      const th = 2 * Math.PI * (k + 0.5) / n, dir = q.q > 0 ? 1 : -1;
      const t = trace(qs, q.x + 12 * Math.cos(th), q.y + 12 * Math.sin(th), dir, box, q);
      if (q.q < 0 && t.end === 'q') continue; /* already drawn from the + charge */
      const a = q.q < 0 ? t.a.slice().reverse() : t.a;
      out += pl(a, { c: K.gray, w: 1.3 }) + mid(a, K.gray, 0.45, 7);
    }
    return out + qs.map(q => charge(q.x, q.y, q.q)).join('');
  }

  /* ================= Chapter 1 ================= */
  add('1:field-lines', 420, 220,
    rc(4, 4, 202, 212, { c: K.light, rx: 8 }) + rc(214, 4, 202, 212, { c: K.light, rx: 8 }) +
    fieldLines([{ x: 75, y: 105, q: 1 }, { x: 135, y: 105, q: -1 }], [6, 6, 204, 214], 14) +
    fieldLines([{ x: 280, y: 105, q: 1 }, { x: 350, y: 105, q: 1 }], [216, 6, 414, 214], 12) +
    lab(105, 205, 'Unlike charges (dipole)', { z: 12 }) + lab(315, 205, 'Like charges', { z: 12 }) + dot(315, 105, 3.5, K.orange) + lab(315, 128, 'neutral point', { z: 11, c: K.orange }),
    'Field lines start on + and end on −. They never cross, and they are packed closer where the field is stronger. Between two like charges the lines push apart, leaving a neutral point where E = 0.');
  add('1:dipole-field', 400, 200,
    charge(150, 130, -1) + charge(210, 130, 1) + ln(161, 130, 199, 130, { w: 2.4 }) + ar(160, 154, 200, 154, { c: K.purple, w: 2 }) + tx(180, 172, 'p (− to +)', { c: K.purple, z: 12 }) +
    ln(180, 130, 330, 130, { d: '4 4', c: K.gray }) + dot(330, 130, 3.5) + ar(330, 130, 380, 130, { c: K.red, w: 2.4 }) + tx(345, 118, 'axial point', { z: 12 }) + tx(258, 122, 'r', { i: 1, c: K.gray }) +
    ln(180, 130, 180, 40, { d: '4 4', c: K.gray }) + dot(180, 40, 3.5) + ar(180, 40, 135, 40, { c: K.red, w: 2.4 }) + tx(190, 28, 'equatorial point', { z: 12, a: 'start' }) + tx(188, 90, 'r', { i: 1, c: K.gray, a: 'start' }) +
    tx(250, 62, `E${sb('axial')} = 2kp / r${sp('3')}, along p`, { a: 'start', z: 12.5 }) + tx(250, 82, `E${sb('eq')} = kp / r${sp('3')}, opposite p`, { a: 'start', z: 12.5 }),
    'At the same distance r, the field on the axis is twice the field on the equatorial line and points the other way. Both fall as 1/r³, faster than the 1/r² of a single charge.');
  (() => {
    let b = ''; for (let y = 30; y <= 170; y += 35) b += ar(20, y, 380, y, { c: K.light, w: 1.4, s: 8 });
    const cx = 190, cy = 100, a = 60, th = rad(35), px = cx + a * Math.cos(th), py = cy - a * Math.sin(th), nx = cx - a * Math.cos(th), ny = cy + a * Math.sin(th);
    b += tx(372, 22, 'E', { b: 1, i: 1, c: K.gray }) + ln(nx, ny, px, py, { w: 2.6 });
    b += ar(px + 8, py, px + 60, py, { c: K.red, w: 2.4 }) + tx(px + 66, py + 5, 'qE', { a: 'start', b: 1, c: K.red }) + ar(nx - 8, ny, nx - 60, ny, { c: K.blue, w: 2.4 }) + tx(nx - 66, ny + 5, '−qE', { a: 'end', b: 1, c: K.blue }) + charge(px, py, 1) + charge(nx, ny, -1);
    b += ln(cx, cy, cx + 45, cy, { d: '3 3', c: K.gray }) + arc(cx, cy, 30, 0, th, { c: K.orange }) + tx(cx + 37, cy - 6, 'θ', { c: K.orange, b: 1 });
    add('1:dipole-torque', 400, 200, b, 'In a uniform field the two forces are equal and opposite, so the net force is zero. They form a couple: τ = pE sin θ, turning p to line up with E. Potential energy U = −pE cos θ is least when p is along E.');
  })();
  add('1:gauss', 400, 200,
    pa('M50,100 C50,40 140,22 205,42 C265,60 258,135 212,162 C160,192 58,172 50,100 Z', { f: K.sky, c: K.blue, w: 2 }) + tx(70, 50, 'S', { b: 1, i: 1, c: K.blue, z: 16 }) +
    charge(115, 92, 1) + tx(115, 120, `q${sb('1')}`, { i: 1 }) + charge(185, 120, -1) + tx(185, 148, `q${sb('2')}`, { i: 1 }) +
    charge(330, 70, 1) + tx(330, 98, `q${sb('3')} (outside)`, { i: 1, z: 12 }) +
    ar(318, 74, 30, 150, { c: K.gray, w: 1.3 }) + tx(250, 70, 'enters', { z: 11, c: K.gray }) + tx(52, 132, 'leaves', { z: 11, c: K.gray, a: 'end' }) +
    tx(300, 160, `Φ = (q${sb('1')} + q${sb('2')}) / ε${sb('0')}`, { b: 1, z: 14 }),
    'The total flux through any closed surface depends only on the charge inside it: Φ = q<sub>in</sub>/ε<sub>0</sub>. A charge outside sends in as many lines as it takes out, so it adds nothing to the net flux, though it does change E on the surface.');
  (() => {
    let b = rc(4, 4, 150, 192, { c: K.light, rx: 8 }) + rc(162, 4, 150, 192, { c: K.light, rx: 8 }) + rc(320, 4, 176, 192, { c: K.light, rx: 8 });
    b += ln(60, 18, 60, 168, { c: K.red, w: 4 }) + tx(70, 26, 'λ', { a: 'start', b: 1, c: K.red }) + pa('M28,60 a32,8 0 1 0 64,0 a32,8 0 1 0 -64,0', { c: K.blue, d: '4 3' }) + pa('M28,130 a32,8 0 1 0 64,0', { c: K.blue, d: '4 3' }) + ln(28, 60, 28, 130, { c: K.blue, d: '4 3' }) + ln(92, 60, 92, 130, { c: K.blue, d: '4 3' });
    b += ar(64, 95, 140, 95, { c: K.ink }) + ar(56, 95, 12, 95, { c: K.ink }) + tx(78, 186, `E = λ / 2πε${sb('0')}r`, { z: 12.5 });
    b += pg([[222, 46], [252, 24], [252, 150], [222, 172]], { f: '#f6d4da', c: K.red }) + tx(237, 98, 'σ', { b: 1, c: K.red, z: 15 });
    for (const y of [55, 98, 141]) { b += ar(258, y, 300, y) + ar(216, y + 6, 174, y + 6); }
    b += tx(237, 186, `E = σ / 2ε${sb('0')}`, { z: 12.5 });
    const x0 = 340, y0 = 160, R = 380; b += axes(x0, y0, 145, 135, 'r', 'E');
    b += ln(x0, y0, R, y0, { c: K.red, w: 2.4 }) + plot(x => 120 * Math.pow((R - x0) / (x - x0), 2), R, 480, x => x, y => y0 - y, { c: K.red }) + ln(R, y0, R, y0 - 120, { c: K.gray, d: '3 3' });
    b += tx(R, y0 + 16, 'R', { i: 1 }) + tx(x0 + 18, y0 - 8, 'E = 0', { z: 11 }) + tx(420, 60, `kq / r${sp('2')}`, { z: 12, a: 'start' }) + tx(408, 192, 'Charged shell', { z: 12.5 });
    add('1:gauss-apps', 500, 200, b, 'Pick the Gaussian surface that matches the symmetry: a cylinder for a long wire (E ∝ 1/r), a pillbox for a plane sheet (E does not depend on distance), a sphere for a shell (E = 0 inside, as if all charge were at the centre outside).');
  })();
  add('1:coulomb', 380, 120,
    charge(120, 60, 1) + tx(120, 92, `q${sb('1')}`, { i: 1 }) + charge(260, 60, 1) + tx(260, 92, `q${sb('2')}`, { i: 1 }) + ar(108, 60, 50, 60, { c: K.red, w: 2.4 }) + ar(272, 60, 330, 60, { c: K.red, w: 2.4 }) +
    tx(70, 48, `F${sb('12')}`, { c: K.red }) + tx(310, 48, `F${sb('21')}`, { c: K.red }) + dbl(131, 100, 249, 100, { c: K.gray }) + tx(190, 114, 'r', { i: 1, c: K.gray }) + tx(190, 30, `F = k q${sb('1')}q${sb('2')} / r${sp('2')}`, { b: 1 }),
    'The forces are equal and opposite (Newton\'s third law) and act along the line joining the charges. Like charges repel, unlike charges attract.');

  /* ================= Chapter 2 ================= */
  (() => {
    let b = charge(100, 100, 1);
    for (let k = 0; k < 8; k++) { const t = k * Math.PI / 4; b += ar(100 + 14 * Math.cos(t), 100 + 14 * Math.sin(t), 100 + 88 * Math.cos(t), 100 + 88 * Math.sin(t), { c: K.gray, w: 1.3, s: 7 }); }
    for (const r of [32, 52, 74]) b += ci(100, 100, r, { c: K.blue, d: '5 4' });
    for (const y of [45, 100, 155]) b += ar(230, y, 405, y, { c: K.gray, w: 1.3 });
    [[265, 'V₁'], [315, 'V₂'], [365, 'V₃']].forEach(([x, v]) => { b += ln(x, 22, x, 178, { c: K.blue, d: '5 4' }) + tx(x, 194, v, { c: K.blue }); });
    b += tx(400, 37, 'E', { b: 1, i: 1, c: K.gray, a: 'end' }) + tx(100, 194, 'Point charge: spheres', { z: 12 });
    add('2:equipotential', 420, 200, b, 'Equipotential surfaces (dashed) are always at right angles to the field lines, so no work is done moving a charge along one. V falls in the direction of E: here V₁ > V₂ > V₃. Closer surfaces mean a stronger field (E = −dV/dr).');
  })();
  (() => {
    const x0 = 50, y0 = 160, R = 120; let b = axes(x0, y0, 300, 140, 'r', 'V');
    b += ln(x0, y0 - 110, R, y0 - 110, { c: K.blue, w: 2.4 }) + plot(x => 110 * (R - x0) / (x - x0), R, 345, x => x, y => y0 - y, { c: K.blue }) + ln(R, y0, R, y0 - 110, { c: K.gray, d: '3 3' });
    b += tx(R, y0 + 16, 'R', { i: 1 }) + tx(85, y0 - 118, 'kq / R inside', { z: 12 }) + tx(230, 100, 'kq / r', { z: 12 });
    add('2:potential', 360, 180, b, 'For a charged conducting sphere, V is constant inside and equal to its surface value kq/R, because E = 0 inside. Outside, V = kq/r as for a point charge. Potential is a scalar: add the values from each charge with signs.');
  })();
  (() => {
    let b = rc(140, 25, 8, 150, { f: '#f6d4da', c: K.red }) + rc(244, 25, 8, 150, { f: '#d6e6f5', c: K.blue });
    for (let y = 35; y <= 165; y += 26) { b += tx(134, y + 5, '+', { c: K.red, b: 1, z: 15 }) + tx(262, y + 5, '−', { c: K.blue, b: 1, z: 15 }); }
    for (let y = 45; y <= 155; y += 22) b += ar(152, y, 240, y, { c: K.ink, w: 1.4, s: 7 });
    b += dbl(148, 188, 244, 188, { c: K.gray }) + tx(196, 199, 'd', { i: 1 }) + tx(144, 18, 'area A', { z: 12 }) + tx(196, 18, 'E', { i: 1, b: 1 });
    b += tx(285, 80, `C = ε${sb('0')}A / d`, { a: 'start', b: 1, z: 15 }) + tx(285, 108, `E = σ / ε${sb('0')}`, { a: 'start', z: 13 }) + tx(285, 132, 'V = Ed', { a: 'start', z: 13 });
    add('2:capacitance', 420, 205, b, 'Opposite charges ±Q sit on the inner faces of the plates. The field between them is uniform (σ/ε₀) and almost zero outside. C depends only on the geometry: larger area or smaller gap gives larger C.');
    let c = rc(140, 25, 8, 150, { f: '#f6d4da', c: K.red }) + rc(244, 25, 8, 150, { f: '#d6e6f5', c: K.blue }) + rc(170, 25, 52, 150, { f: K.mint, c: K.green });
    for (let y = 35; y <= 165; y += 26) { c += tx(134, y + 5, '+', { c: K.red, b: 1, z: 15 }) + tx(262, y + 5, '−', { c: K.blue, b: 1, z: 15 }) + tx(178, y + 5, '−', { c: K.green, b: 1 }) + tx(214, y + 5, '+', { c: K.green, b: 1 }); }
    for (let y = 45; y <= 155; y += 22) { c += ar(150, y, 168, y, { s: 6, w: 1.4 }) + ar(224, y, 242, y, { s: 6, w: 1.4 }); }
    for (const y of [60, 140]) c += ar(184, y, 208, y, { s: 6, w: 1.4, c: K.green });
    c += tx(196, 18, 'dielectric K', { z: 12, c: K.green }) + tx(196, 104, `E${sb('0')}/K`, { z: 11, c: K.green }) + tx(285, 80, `C = Kε${sb('0')}A / d`, { a: 'start', b: 1, z: 15 }) + tx(285, 108, `E = E${sb('0')} / K`, { a: 'start', z: 13 });
    add('2:dielectric', 420, 190, c, 'The field polarises the dielectric. Induced charges on its faces oppose the applied field, so the field inside drops to E₀/K. With the battery removed, Q stays the same, V drops, and C rises K times.');
  })();
  add('2:cap-combination', 440, 170,
    ln(20, 70, 45, 70) + cap(45, 70, 85, 70) + ln(85, 70, 105, 70) + cap(105, 70, 145, 70) + ln(145, 70, 165, 70) + cap(165, 70, 205, 70) + ln(205, 70, 220, 70) +
    tx(65, 100, `C${sb('1')}`, { i: 1 }) + tx(125, 100, `C${sb('2')}`, { i: 1 }) + tx(185, 100, `C${sb('3')}`, { i: 1 }) + tx(120, 128, 'Series: same Q on each', { z: 12.5 }) + tx(120, 150, `1/C = 1/C${sb('1')} + 1/C${sb('2')} + 1/C${sb('3')}`, { z: 12.5, b: 1 }) +
    ln(245, 70, 265, 70) + ln(265, 25, 265, 115) + ln(400, 25, 400, 115) + ln(400, 70, 425, 70) +
    [25, 70, 115].map((y, i) => ln(265, y, 312, y) + cap(312, y, 352, y) + ln(352, y, 400, y) + tx(372, y - 8, `C${sb(i + 1)}`, { i: 1, a: 'start', z: 12 })).join('') +
    tx(335, 140, 'Parallel: same V across each', { z: 12.5 }) + tx(335, 160, `C = C${sb('1')} + C${sb('2')} + C${sb('3')}`, { z: 12.5, b: 1 }),
    'Capacitors combine the opposite way to resistors. In series, the total is smaller than the smallest one. In parallel, the values simply add.');

  /* ================= Chapter 3 ================= */
  (() => {
    let b = rc(30, 55, 330, 70, { rx: 34, f: '#eef3f7', c: K.gray });
    const e = [[70, 80], [110, 105], [150, 75], [190, 100], [230, 82], [270, 108], [310, 78], [95, 98], [210, 112], [290, 92]];
    e.forEach(([x, y], i) => { b += dot(x, y, 4.5, K.blue) + (i % 3 === 0 ? ar(x - 4, y, x - 26, y, { c: K.blue, s: 6, w: 1.4 }) : ''); });
    b += ar(130, 28, 270, 28, { c: K.red, w: 2.2 }) + tx(282, 33, 'E', { b: 1, i: 1, c: K.red, a: 'start' }) + ar(130, 150, 270, 150, { c: K.ink, w: 2.2 }) + tx(282, 155, 'I', { b: 1, i: 1, a: 'start' }) + tx(70, 150, `v${sb('d')} ←`, { c: K.blue, b: 1 });
    add('3:drift', 390, 170, b, 'Free electrons drift against E with a tiny average speed (about 1 mm/s) between collisions, so the current points along E. v<sub>d</sub> = eEτ/m and I = neAv<sub>d</sub>. The current starts at once because the field spreads through the wire at nearly the speed of light.');
  })();
  (() => {
    let b = axes(30, 160, 160, 140, 'T', 'ρ') + plot(t => 30 + 60 * t + 8 * t * t, 0, 1.3, t => 30 + t * 110, y => 160 - y, { c: K.red }) + tx(110, 185, 'Metal (copper)', { z: 12 });
    b += axes(230, 160, 160, 140, 'T', 'ρ') + plot(t => 6 + 120 * Math.exp(-3.2 * t), 0.08, 1.3, t => 230 + t * 110, y => 160 - y, { c: K.blue }) + tx(310, 185, 'Semiconductor (silicon)', { z: 12 });
    add('3:resistivity', 400, 195, b, 'In a metal, heating shortens the relaxation time τ, so ρ rises. In a semiconductor, heating frees many more charge carriers (n rises), which beats the effect of τ, so ρ falls. Alloys such as nichrome change very little with T.');
  })();
  (() => {
    let b = ln(30, 40, 190, 40) + res(80, 40, 140, 40) + tx(110, 30, 'R', { i: 1 }) + ln(190, 40, 190, 150) + ln(30, 150, 190, 150) + ar(150, 40, 175, 40, { s: 7 }) + tx(162, 58, 'I', { i: 1 });
    b += ln(30, 40, 30, 70) + cell(30, 70, 30, 96) + res(30, 96, 30, 136, { len: 26 }) + ln(30, 136, 30, 150) + rc(10, 62, 40, 82, { d: '4 3', c: K.gray }) + tx(56, 87, 'E', { i: 1, a: 'start' }) + tx(56, 121, 'r', { i: 1, a: 'start' });
    const x0 = 250, y0 = 160; b += axes(x0, y0, 160, 140, 'I', 'V') + ln(x0, 50, 385, y0, { c: K.red, w: 2.4 }) + tx(x0 - 6, 54, 'E', { a: 'end', i: 1 }) + tx(372, y0 + 16, 'E/r', { i: 1 }) + tx(330, 82, 'slope = −r', { z: 12, c: K.red });
    add('3:emf-internal', 420, 185, b, 'Some of the emf is used up inside the cell: V = E − Ir. On open circuit (I = 0) the voltmeter reads E. The graph of V against I is a straight line; its intercept is E and its slope is −r.');
  })();
  add('3:kirchhoff', 380, 230,
    ln(40, 40, 340, 40) + ln(40, 170, 340, 170) + res(40, 40, 190, 40) + res(190, 40, 340, 40) + tx(115, 26, `R${sb('1')}`, { i: 1 }) + tx(265, 26, `R${sb('2')}`, { i: 1 }) +
    ln(40, 40, 40, 90) + cell(40, 90, 40, 120) + ln(40, 120, 40, 170) + tx(24, 110, `E${sb('1')}`, { i: 1, a: 'end' }) +
    ln(340, 40, 340, 90) + cell(340, 90, 340, 120) + ln(340, 120, 340, 170) + tx(356, 110, `E${sb('2')}`, { i: 1, a: 'start' }) +
    res(190, 40, 190, 170) + tx(204, 110, `R${sb('3')}`, { i: 1, a: 'start' }) + dot(190, 40, 4) + dot(190, 170, 4) +
    ar(70, 56, 100, 56, { c: K.red, s: 7 }) + tx(85, 72, `I${sb('1')}`, { c: K.red, i: 1 }) + ar(310, 56, 280, 56, { c: K.blue, s: 7 }) + tx(295, 72, `I${sb('2')}`, { c: K.blue, i: 1 }) + ar(175, 125, 175, 150, { c: K.purple, s: 7 }) + tx(170, 142, `I${sb('1')} + I${sb('2')}`, { c: K.purple, i: 1, a: 'end', z: 12 }) +
    tx(190, 200, 'Junction rule: current in = current out (charge conserved)', { z: 12 }) + tx(190, 220, 'Loop rule: Σ emf = Σ IR round any loop (energy conserved)', { z: 12 }),
    'Mark a current in each branch, apply the junction rule at one junction, then the loop rule round enough loops to get as many equations as unknowns. A negative answer only means the current flows the other way.');
  add('3:bridge', 420, 235,
    res(60, 110, 190, 30) + res(190, 30, 320, 110) + res(60, 110, 190, 190) + res(190, 190, 320, 110) + meter(190, 30, 190, 190, 'G') +
    tx(110, 60, 'P', { i: 1, b: 1 }) + tx(270, 60, 'Q', { i: 1, b: 1 }) + tx(110, 170, 'R', { i: 1, b: 1 }) + tx(270, 170, 'S', { i: 1, b: 1 }) +
    [[60, 110, 'A', -14, 4], [190, 30, 'B', 0, -8], [320, 110, 'C', 14, 4], [190, 190, 'D', 14, 16]].map(([x, y, s, dx, dy]) => dot(x, y, 3.5) + tx(x + dx, y + dy, s, { b: 1 })).join('') +
    ln(60, 110, 60, 215) + ln(320, 110, 320, 215) + ln(60, 215, 175, 215) + cell(175, 215, 205, 215) + ln(205, 215, 320, 215) +
    tx(330, 160, 'Balanced:', { a: 'start', z: 12 }) + tx(330, 178, 'P/Q = R/S', { a: 'start', z: 13, b: 1 }),
    'When the four resistances satisfy P/Q = R/S, B and D are at the same potential and the galvanometer shows no deflection. The balance does not depend on the cell or on G, which is why the bridge measures an unknown resistance accurately.');

  /* ================= Chapter 4 ================= */
  (() => {
    let b = ci(110, 100, 8, { f: '#fff', w: 1.8 }) + dot(110, 100, 3);
    for (const r of [26, 46, 68]) { b += ci(110, 100, r, { c: K.blue }) + head(110 + 6, 100 - r, 110 - 4, 100 - r, K.blue, 8) + head(110 - 6, 100 + r, 110 + 4, 100 + r, K.blue, 8); }
    b += tx(110, 186, 'current out of the page (·)', { z: 12 }) + tx(205, 70, `B = μ${sb('0')}I / 2πr`, { a: 'start', b: 1, z: 14 }) + tx(205, 100, 'Right-hand rule: thumb along I,', { a: 'start', z: 12 }) + tx(205, 117, 'fingers curl along B.', { a: 'start', z: 12 });
    add('4:b-wire', 400, 195, b, 'The field lines of a long straight wire are circles around it. B falls as 1/r and is tangent to the circle at every point. Current out of the page gives anticlockwise lines; into the page gives clockwise lines.');
  })();
  add('4:b-loop', 420, 200,
    ln(30, 100, 380, 100, { d: '4 4', c: K.gray }) + pa('M130,40 a18,60 0 1 0 0,120 a18,60 0 1 0 0,-120', { c: K.orange, w: 2.4 }) + ci(130, 40, 6, { f: '#fff', c: K.orange }) + dot(130, 40, 2, K.orange) + ci(130, 160, 6, { f: '#fff', c: K.orange }) + tx(130, 164.5, '×', { c: K.orange, z: 12, b: 1 }) +
    ar(130, 100, 180, 100, { c: K.blue, w: 2.4 }) + tx(155, 92, 'B', { c: K.blue, b: 1, i: 1 }) + dot(290, 100, 3.5) + ar(290, 100, 320, 100, { c: K.blue, w: 2.2 }) + tx(290, 120, 'P', { b: 1 }) + dbl(130, 128, 290, 128, { c: K.gray }) + tx(210, 142, 'x', { i: 1 }) + tx(100, 75, 'R', { i: 1 }) + ln(130, 100, 130, 42, { c: K.gray, d: '2 3' }) +
    tx(30, 182, `Centre: B = μ${sb('0')}I / 2R`, { a: 'start', z: 12.5 }) + tx(200, 182, `Axis: B = μ${sb('0')}IR${sp('2')} / 2(R${sp('2')} + x${sp('2')})${sp('3/2')}`, { a: 'start', z: 12.5 }),
    'Seen edge on, the loop carries current out of the page at the top and into it at the bottom. Curl the fingers of the right hand with the current: the thumb gives B along the axis. The field is strongest at the centre and falls with distance x.');
  (() => {
    let b = ''; for (let x = 80; x <= 320; x += 24) { b += ci(x, 55, 7, { f: '#fff', c: K.orange }) + dot(x, 55, 2, K.orange) + ci(x, 145, 7, { f: '#fff', c: K.orange }) + tx(x, 149.5, '×', { c: K.orange, z: 11, b: 1 }); }
    for (const y of [78, 100, 122]) b += ar(90, y, 315, y, { c: K.blue, w: 1.8 });
    b += pa('M325,90 C400,10 0,10 75,90', { c: K.blue, d: '4 4', w: 1.2 }) + pa('M325,110 C400,190 0,190 75,110', { c: K.blue, d: '4 4', w: 1.2 }) + tx(200, 15, 'weak field outside', { z: 11, c: K.blue });
    b += tx(200, 200, `Inside: B = μ${sb('0')}nI (uniform), n = turns per metre`, { z: 13, b: 1 });
    add('4:b-solenoid', 400, 210, b, 'A long solenoid seen in section: current comes out of the page in the top row and goes in along the bottom row. Inside, the field is strong, uniform and along the axis. Outside it is nearly zero. B does not depend on the length or the radius.');
  })();
  (() => {
    let b = ''; for (let x = 20; x <= 270; x += 30) for (let y = 20; y <= 200; y += 30) b += tx(x, y + 4, '×', { c: K.light, z: 14 });
    b += ci(150, 105, 70, { c: K.blue, d: '5 4' }) + charge(150, 175, 1, 9) + ar(160, 175, 215, 175, { c: K.ink, w: 2.4 }) + tx(222, 180, 'v', { i: 1, b: 1, a: 'start' }) + ar(150, 163, 150, 125, { c: K.red, w: 2.4 }) + tx(158, 140, 'F', { c: K.red, b: 1, i: 1, a: 'start' }) + dot(150, 105, 2.5, K.gray);
    b += tx(292, 50, 'B into the page (×)', { a: 'start', z: 12 }) + tx(292, 80, 'F = qvB, always ⊥ v', { a: 'start', z: 12 }) + tx(292, 110, 'r = mv / qB', { a: 'start', z: 13, b: 1 }) + tx(292, 140, 'T = 2πm / qB', { a: 'start', z: 13, b: 1 }) + tx(292, 160, '(T does not depend on v)', { a: 'start', z: 11 });
    add('4:charge-in-b', 440, 210, b, 'The magnetic force is always perpendicular to the velocity, so it changes direction but not speed and does no work. The charge moves in a circle. A velocity component along B would turn the circle into a helix.');
  })();
  add('4:force-wire', 400, 200,
    ln(60, 20, 60, 160, { w: 3 }) + ln(120, 20, 120, 160, { w: 3 }) + ar(60, 110, 60, 60, { s: 9 }) + ar(120, 110, 120, 60, { s: 9 }) + ar(64, 135, 85, 135, { c: K.red, w: 2.2 }) + ar(116, 135, 95, 135, { c: K.red, w: 2.2 }) + tx(52, 85, 'I₁', { a: 'end', i: 1 }) + tx(128, 85, 'I₂', { a: 'start', i: 1 }) + tx(90, 185, 'Same direction: attract', { z: 12.5 }) +
    ln(260, 20, 260, 160, { w: 3 }) + ln(320, 20, 320, 160, { w: 3 }) + ar(260, 110, 260, 60, { s: 9 }) + ar(320, 60, 320, 110, { s: 9 }) + ar(256, 135, 230, 135, { c: K.red, w: 2.2 }) + ar(324, 135, 350, 135, { c: K.red, w: 2.2 }) + tx(290, 185, 'Opposite: repel', { z: 12.5 }) +
    dbl(60, 30, 120, 30, { c: K.gray }) + tx(90, 24, 'd', { i: 1 }) + tx(200, 100, `F/l = μ${sb('0')}I${sb('1')}I${sb('2')} / 2πd`, { z: 12.5, b: 1 }),
    'Each wire sits in the field of the other. Parallel currents attract and antiparallel currents repel, the opposite of electric charges. This force defines the ampere.');
  add('4:galvanometer', 440, 175,
    ln(20, 80, 50, 80) + ln(50, 45, 50, 115) + ln(150, 45, 150, 115) + ln(150, 80, 185, 80) + meter(50, 45, 150, 45, 'G') + ln(50, 115, 75, 115) + res(75, 115, 125, 115) + ln(125, 115, 150, 115) + tx(100, 135, 'S (small)', { z: 12 }) +
    tx(100, 18, 'Ammeter: shunt S in parallel', { z: 12.5, b: 1 }) + tx(100, 160, `S = I${sb('g')}G / (I − I${sb('g')})`, { z: 12.5 }) +
    ln(240, 80, 270, 80) + meter(270, 80, 320, 80, 'G') + res(320, 80, 410, 80, { len: 50 }) + ln(410, 80, 425, 80) + tx(365, 104, 'R (large)', { z: 12 }) +
    tx(330, 18, 'Voltmeter: large R in series', { z: 12.5, b: 1 }) + tx(330, 160, `R = V / I${sb('g')} − G`, { z: 12.5 }),
    'A galvanometer gives full deflection at a tiny current I<sub>g</sub>. A small shunt in parallel carries most of the current, so an ammeter has very low resistance. A large series resistor makes a voltmeter with very high resistance.');
  (() => {
    let b = ''; for (const y of [40, 160]) b += ar(30, y, 390, y, { c: K.light, w: 1.4 });
    b += tx(382, 32, 'B', { b: 1, i: 1, c: K.gray }) + rc(140, 60, 140, 80, { c: K.orange, w: 2.4 }) + ar(140, 120, 140, 80, { c: K.orange, s: 8 }) + ar(280, 80, 280, 120, { c: K.orange, s: 8 }) + tx(130, 100, 'I', { i: 1, c: K.orange, a: 'end' });
    b += tx(210, 100, 'area A, N turns', { z: 12 }) + tx(210, 190, 'τ = NIAB sin θ  (θ between B and the normal to the coil)', { z: 12.5, b: 1 });
    add('4:loop-torque', 420, 200, b, 'In a uniform field the forces on the two sides form a couple, so the coil turns until its plane is perpendicular to B. The magnetic moment m = NIA, and τ = m × B. A radial field in a galvanometer keeps sin θ = 1.');
  })();

  /* ================= Chapter 5 ================= */
  (() => {
    const cx = 190, cy = 115, sx = 125, sy = 90, H = 1.2;
    let b = ar(cx - 160, cy, cx + 165, cy, { s: 8, w: 1.2 }) + ar(cx, cy + 105, cx, cy - 105, { s: 8, w: 1.2 }) + tx(cx + 162, cy + 17, 'H', { a: 'end', i: 1 }) + tx(cx + 8, cy - 96, 'B', { a: 'start', i: 1 });
    const loop = (hc, w, c, d) => plot(h => Math.tanh((h + hc) / w), H, -H, h => cx + h / H * sx, y => cy - y * sy, { c, d }) + plot(h => Math.tanh((h - hc) / w), -H, H, h => cx + h / H * sx, y => cy - y * sy, { c, d });
    b += loop(0.35, 0.25, K.red) + loop(0.07, 0.22, K.green, '5 3');
    const br = Math.tanh(0.35 / 0.25);
    b += dot(cx, cy - br * sy, 4, K.red) + lab(cx - 8, cy - br * sy - 6, 'retentivity', { a: 'end', z: 11.5, c: K.red }) + dot(cx - 0.35 / H * sx, cy, 4, K.red) + tx(cx - 0.35 / H * sx - 6, cy + 18, 'coercivity', { a: 'end', z: 11.5, c: K.red });
    b += tx(20, 236, 'Steel: wide loop, for permanent magnets', { a: 'start', z: 12, c: K.red }) + tx(20, 254, 'Soft iron: narrow loop, for electromagnets and transformer cores', { a: 'start', z: 12, c: K.green });
    add('5:materials', 400, 262, b, 'A hysteresis loop shows B lagging behind H. Retentivity is the B left when H = 0; coercivity is the reverse H needed to remove it. The area of the loop is the energy lost per cycle, so cores need a narrow loop. Diamagnets have small negative χ, paramagnets small positive χ, ferromagnets very large χ.');
  })();

  /* ================= Chapter 6 ================= */
  (() => {
    let b = ''; for (let x = 70; x <= 380; x += 30) for (let y = 70; y <= 140; y += 30) b += tx(x, y + 4, '×', { c: K.light, z: 13 });
    b += ln(40, 50, 380, 50, { w: 2.6 }) + ln(40, 160, 380, 160, { w: 2.6 }) + res(40, 50, 40, 160) + tx(28, 109, 'R', { i: 1, a: 'end' });
    b += ln(230, 42, 230, 168, { w: 5, c: K.orange }) + ar(238, 105, 290, 105, { w: 2.4 }) + tx(298, 110, 'v', { b: 1, i: 1, a: 'start' }) + ar(220, 135, 220, 80, { c: K.red, s: 8 }) + tx(212, 112, 'I', { c: K.red, i: 1, a: 'end' });
    b += ar(238, 140, 205, 140, { c: K.blue, w: 2, s: 8 }) + tx(196, 145, 'F', { c: K.blue, b: 1, i: 1, a: 'end' }) + dbl(250, 50, 250, 160, { c: K.gray }) + tx(256, 72, 'l', { i: 1, a: 'start' }) + tx(370, 30, 'B into the page', { a: 'end', z: 12 });
    b += tx(210, 195, `ε = Blv · I = Blv / R · F = B${sp('2')}l${sp('2')}v / R`, { z: 13, b: 1 });
    add('6:motional', 420, 205, b, 'As the rod moves, the area of the circuit and so the flux grow, giving ε = Blv. The induced current runs so that the force on the rod (F = IlB) opposes the motion: you must push to keep it moving, and that work becomes heat in R.');
  })();
  add('6:lenz', 460, 190,
    rc(30, 80, 55, 40, { f: '#d6e6f5', c: K.blue }) + rc(85, 80, 55, 40, { f: '#f6d4da', c: K.red }) + tx(57, 105, 'S', { b: 1, c: K.blue }) + tx(112, 105, 'N', { b: 1, c: K.red }) + ar(60, 64, 120, 64, { w: 2.2 }) + tx(90, 56, 'moving in', { z: 11 }) +
    [205, 222, 239, 256, 273, 290].map(x => pa(`M${x},60 a10,40 0 1 0 0,80 a10,40 0 1 0 0,-80`, { c: K.orange, w: 2 })).join('') + tx(186, 104, 'N', { b: 1, c: K.red, a: 'end', z: 15 }) +
    ln(205, 140, 205, 168) + ln(290, 140, 290, 168) + meter(205, 168, 290, 168, 'G') +
    tx(310, 70, 'Near face of the coil', { a: 'start', z: 12 }) + tx(310, 86, 'becomes N and repels.', { a: 'start', z: 12 }) + tx(310, 112, 'Current anticlockwise', { a: 'start', z: 12 }) + tx(310, 128, 'seen from the magnet.', { a: 'start', z: 12 }),
    'The induced current always opposes the change that causes it. Pushing a N pole in makes the near face N, so you work against a repulsion; pulling it out makes the face S, which attracts. Lenz\'s law is conservation of energy.');
  (() => {
    let b = axes(40, 100, 330, 80, 't', 'ε', { ny: 80 }) + plot(t => Math.sin(t), 0, 4 * Math.PI, t => 40 + t * 25, y => 100 - y * 65, { c: K.blue });
    b += ln(40, 35, 360, 35, { c: K.gray, d: '3 3' }) + tx(36, 39, `ε${sb('0')}`, { a: 'end', i: 1 }) + tx(210, 194, `ε = NBAω sin ωt, · ε${sb('0')} = NBAω`, { z: 13, b: 1 });
    add('6:generator', 400, 205, b, 'As the coil turns at ω in a uniform field, the flux NBA cos ωt changes, and the emf is its rate of change: NBAω sin ωt. The emf is largest when the plane of the coil is parallel to B, where the flux is zero but changing fastest.');
  })();

  /* ================= Chapter 7 ================= */
  (() => {
    let b = axes(40, 100, 330, 80, 't', 'i', { ny: 80 }) + plot(t => Math.sin(t), 0, 4 * Math.PI, t => 40 + t * 25, y => 100 - y * 65, { c: K.blue });
    const r = 65 / Math.SQRT2; b += ln(40, 35, 360, 35, { c: K.gray, d: '3 3' }) + tx(36, 39, `I${sb('0')}`, { a: 'end', i: 1 }) + ln(40, 100 - r, 360, 100 - r, { c: K.red, d: '6 3', w: 1.6 }) + tx(364, 100 - r + 4, `I${sb('rms')}`, { a: 'start', c: K.red, i: 1 });
    b += tx(210, 194, `I${sb('rms')} = I${sb('0')} / √2 ≈ 0.707 I${sb('0')} · Average over a cycle = 0`, { z: 13, b: 1 });
    add('7:rms', 430, 205, b, 'The rms value is the steady current that gives the same heating in a resistor. Meters read rms values: 230 V mains has a peak of about 325 V.');
  })();
  (() => {
    const x0 = 50, y0 = 170, sx = 110, sy = 50; let b = axes(x0, y0, 310, 155, 'f', 'X');
    b += plot(f => f, 0, 2.7, f => x0 + f * sx, y => y0 - y * sy, { c: K.green }) + plot(f => 1 / f, 0.36, 2.7, f => x0 + f * sx, y => y0 - y * sy, { c: K.orange });
    b += ln(x0 + sx, y0, x0 + sx, y0 - sy, { c: K.gray, d: '3 3' }) + tx(x0 + sx, y0 + 16, `f${sb('0')}`, { i: 1 }) + tx(300, 112, `X${sb('L')} = 2πfL`, { a: 'start', c: K.green, b: 1 }) + tx(110, 40, `X${sb('C')} = 1 / 2πfC`, { a: 'start', c: K.orange, b: 1 });
    add('7:reactance', 380, 190, b, 'An inductor opposes fast changes, so X<sub>L</sub> grows with frequency; it passes DC freely. A capacitor blocks DC, and X<sub>C</sub> falls as frequency rises. They are equal at the resonant frequency f<sub>0</sub> = 1/(2π√(LC)).');
  })();
  add('7:lcr', 400, 175,
    ln(40, 40, 360, 40) + res(60, 40, 140, 40) + ln(160, 40, 165, 40) + coilH(170, 240, 40, 4) + cap(250, 40, 330, 40) + ln(40, 40, 40, 140) + ln(360, 40, 360, 140) + ln(40, 140, 187, 140) + acSrc(200, 140) + ln(213, 140, 360, 140) +
    tx(100, 24, 'R', { i: 1, b: 1 }) + tx(205, 24, 'L', { i: 1, b: 1 }) + tx(290, 24, 'C', { i: 1, b: 1 }) + tx(200, 168, 'v = V₀ sin ωt', { z: 12 }) + ar(70, 60, 110, 60, { c: K.red, s: 7 }) + tx(90, 76, 'same i through all three', { z: 11.5, c: K.red, a: 'start' }),
    'In a series LCR circuit the same current flows through every part, but the voltages are out of step, so they add as phasors, not as numbers. Z = √(R² + (X<sub>L</sub> − X<sub>C</sub>)²).');
  add('7:phasor', 380, 235,
    ar(60, 150, 330, 150, { c: K.orange, w: 1.6 }) + tx(336, 155, 'I', { a: 'start', c: K.orange, b: 1, i: 1 }) + ar(60, 150, 200, 150, { c: K.blue, w: 3 }) + tx(130, 170, `V${sb('R')} = IR`, { c: K.blue }) +
    ar(60, 150, 60, 40, { c: K.green, w: 3 }) + tx(52, 50, `V${sb('L')}`, { a: 'end', c: K.green, b: 1 }) + ar(60, 150, 60, 205, { c: K.purple, w: 3 }) + tx(52, 205, `V${sb('C')}`, { a: 'end', c: K.purple, b: 1 }) +
    ln(200, 150, 200, 90, { d: '4 3', c: K.gray }) + tx(208, 124, `V${sb('L')} − V${sb('C')}`, { a: 'start', z: 12, c: K.gray }) + ar(60, 150, 200, 90, { c: K.red, w: 3 }) + tx(120, 108, 'V', { c: K.red, b: 1, i: 1 }) + arc(60, 150, 40, 0, Math.atan2(60, 140), { c: K.ink }) + tx(108, 143, 'φ', { b: 1 }) +
    tx(230, 30, `tan φ = (X${sb('L')} − X${sb('C')}) / R`, { z: 12.5, b: 1 }),
    'V<sub>R</sub> is in phase with the current, V<sub>L</sub> leads it by 90° and V<sub>C</sub> lags it by 90°. The supply voltage is their phasor sum: V = √(V<sub>R</sub>² + (V<sub>L</sub> − V<sub>C</sub>)²). When X<sub>L</sub> > X<sub>C</sub> the current lags the voltage by φ.');
  (() => {
    const x0 = 50, y0 = 175, sx = 115, sy = 34; let b = axes(x0, y0, 320, 160, 'ω', 'I');
    const I = R => w => 1 / Math.sqrt(R * R + Math.pow(w - 1 / w, 2));
    b += plot(I(0.25), 0.12, 2.7, w => x0 + w * sx, y => y0 - y * sy, { c: K.red }) + plot(I(0.6), 0.12, 2.7, w => x0 + w * sx, y => y0 - y * sy, { c: K.blue });
    b += ln(x0 + sx, y0, x0 + sx, y0 - 4 * sy, { c: K.gray, d: '3 3' }) + tx(x0 + sx, y0 + 16, `ω${sb('0')}`, { i: 1 }) + tx(x0 + sx + 12, y0 - 4 * sy + 8, 'small R: sharp', { a: 'start', z: 12, c: K.red }) + tx(x0 + 1.55 * sx, y0 - 1.45 * sy - 8, 'large R: flat', { a: 'start', z: 12, c: K.blue });
    add('7:resonance', 400, 195, b, 'At ω₀ = 1/√(LC) the reactances cancel, Z = R and the current is largest, in phase with the voltage. A smaller R gives a sharper peak (higher quality factor Q = ω₀L/R). Radio tuning uses this.');
  })();
  (() => {
    let b = rc(110, 30, 160, 140, { c: '#9aa7b3', w: 14 });
    for (let i = 0; i < 5; i++) b += pa(`M94,${62 + i * 14} a16,5 0 0 0 32,0`, { c: K.orange, w: 2.2 });
    for (let i = 0; i < 9; i++) b += pa(`M254,${52 + i * 10} a16,5 0 0 0 32,0`, { c: K.blue, w: 2.2 });
    b += ln(94, 62, 40, 62) + ln(94, 118, 40, 118) + acSrc(40, 90) + ln(40, 62, 40, 77) + ln(40, 103, 40, 118) + ln(286, 52, 350, 52) + ln(286, 132, 350, 132) + res(350, 52, 350, 132) ;
    b += tx(70, 150, `N${sb('p')}, V${sb('p')}`, { i: 1 }) + tx(318, 156, `N${sb('s')}, V${sb('s')}`, { i: 1 }) + tx(190, 196, `V${sb('s')}/V${sb('p')} = N${sb('s')}/N${sb('p')} = I${sb('p')}/I${sb('s')}`, { b: 1, z: 13.5 }) + tx(190, 100, 'laminated', { z: 11, c: K.gray }) + tx(190, 114, 'iron core', { z: 11, c: K.gray });
    add('7:transformer', 390, 205, b, 'The same changing flux links both coils, so the emf per turn is equal. More turns on the secondary steps the voltage up and the current down (step-up). Losses come from copper resistance, eddy currents (cut by laminating the core), hysteresis and flux leakage.');
  })();

  /* ================= Chapter 8 ================= */
  (() => {
    const bands = [['Radio', 110, '#5b7fa6', 'broadcast'], ['Micro', 70, '#5e9f8f', 'radar, ovens'], ['IR', 70, '#b5574b', 'remotes, heat'], ['', 30, 'url(#szvis)', 'sight'], ['UV', 55, '#7b4fb8', 'sterilising'], ['X-ray', 55, '#4d5a8c', 'bone images'], ['Gamma', 50, '#2d3550', 'cancer therapy']];
    let x = 20, k = 0, b = '<defs><linearGradient id="szvis"><stop offset="0" stop-color="#e03131"/><stop offset=".2" stop-color="#f08c00"/><stop offset=".4" stop-color="#f2c14e"/><stop offset=".6" stop-color="#2f9e44"/><stop offset=".8" stop-color="#1c7ed6"/><stop offset="1" stop-color="#7048e8"/></linearGradient></defs>';
    for (const [n, w, c, use] of bands) { b += rc(x, 40, w, 40, { f: c, c: '#fff', w: 1 }) + (n ? tx(x + w / 2, 65, n, { c: '#fff', z: 12, b: 1 }) : '') + tx(x + w / 2, k % 2 ? 112 : 98, use, { z: 10.5 }); x += w; k++; }
    b += tx(185, 30, 'visible', { z: 11 }) + ar(60, 132, 440, 132, { c: K.red, w: 1.6 }) + tx(250, 148, 'frequency and photon energy increase →', { z: 12, c: K.red }) + ar(440, 160, 60, 160, { c: K.blue, w: 1.6 }) + tx(250, 176, '← wavelength increases', { z: 12, c: K.blue });
    add('8:spectrum', 480, 184, b, 'Learn the order and one use of each band. All travel at c in vacuum; only frequency and wavelength change. Visible light runs from about 400 nm (violet) to 700 nm (red).');
  })();
  add('8:displacement', 420, 190,
    ln(30, 100, 180, 100, { w: 2 }) + ln(240, 100, 390, 100, { w: 2 }) + rc(180, 40, 7, 120, { f: '#f6d4da', c: K.red }) + rc(233, 40, 7, 120, { f: '#d6e6f5', c: K.blue }) +
    ar(70, 100, 130, 100, { c: K.ink, w: 2.4 }) + tx(100, 88, `i${sb('c')}`, { i: 1, b: 1 }) + ar(290, 100, 350, 100, { c: K.ink, w: 2.4 }) + tx(320, 88, `i${sb('c')}`, { i: 1, b: 1 }) +
    [62, 100, 138].map(y => ar(190, y, 230, y, { c: K.purple, d: '4 3', s: 7 })).join('') + tx(210, 30, `i${sb('d')}`, { c: K.purple, i: 1, b: 1 }) +
    tx(210, 182, `i${sb('d')} = ε${sb('0')} dΦ${sb('E')}/dt  equals  i${sb('c')} in the wires`, { z: 13, b: 1 }),
    'While the capacitor charges, no charge crosses the gap, but the electric field there changes. That changing field acts as a displacement current, so the current is continuous all round the circuit. Maxwell added it to Ampère\'s law; it is why EM waves exist.');

  /* ================= Chapter 9 ================= */
  (() => {
    const y = 110, xL = 180, f = 50, xo = 60, h = 40, u = xo - xL, v = 1 / (1 / f + 1 / u), xi = xL + v, hi = h * v / u;
    let b = ln(15, y, 365, y, { c: K.gray, w: 1 }) + pa(`M${xL},35 Q${xL + 16},${y} ${xL},185 Q${xL - 16},${y} ${xL},35 Z`, { f: K.sky, c: K.blue, w: 1.4 });
    for (const [x, s] of [[xL - f, 'F'], [xL + f, 'F'], [xL - 2 * f, '2F'], [xL + 2 * f, '2F']]) b += ln(x, y - 4, x, y + 4) + tx(x, y + 18, s, { z: 11 });
    b += ar(xo, y, xo, y - h, { w: 2.6, c: K.ink }) + ar(xi, y, xi, y - hi, { w: 2.6, c: K.red });
    b += pl([[xo, y - h], [xL, y - h], [340, y - h + (340 - xL) * h / f]], { c: K.orange }) + mid([[xL, y - h], [xi, y - hi]], K.orange);
    b += pl([[xo, y - h], [340, y - h + (340 - xo) * h / (xL - xo)]], { c: K.green }) + mid([[xo, y - h], [xL, y]], K.green);
    const yl = y - h + (xL - xo) * h / (xL - f - xo); b += pl([[xo, y - h], [xL, yl], [340, yl]], { c: K.purple }) + mid([[xL, yl], [340, yl]], K.purple);
    b += tx(xo, y - h - 8, 'object', { z: 11 }) + tx(xi + 4, y - hi + 16, 'image', { z: 11, c: K.red, a: 'start' });
    add('9:lens', 380, 200, b, 'Three easy rays: parallel to the axis then through F; through the centre undeviated; through F then parallel. With the object beyond 2F, the image is real, inverted, smaller and between F and 2F. Lens formula 1/v − 1/u = 1/f, magnification m = v/u.');
  })();
  (() => {
    const y = 110, xm = 300, f = 50, xo = 140, h = 45, u = xo - xm, v = 1 / (1 / -f - 1 / u), xi = xm + v, hi = -h * v / u;
    let b = ln(15, y, 310, y, { c: K.gray, w: 1 }) + pa(`M${xm - 7},28 Q${xm + 8},${y} ${xm - 7},192`, { c: K.blue, w: 3 });
    for (const [x, s] of [[xm - f, 'F'], [xm - 2 * f, 'C'], [xm, 'P']]) b += ln(x, y - 4, x, y + 4) + tx(x - (s === 'P' ? 10 : 0), y + 18, s, { z: 11 });
    b += ar(xo, y, xo, y - h, { w: 2.6 }) + ar(xi, y, xi, y - hi, { w: 2.6, c: K.red });
    const s1 = h / f; b += pl([[xo, y - h], [xm, y - h], [175, y - h + (xm - 175) * s1]], { c: K.orange }) + mid([[xm, y - h], [xi, y - hi]], K.orange);
    const ym = y - h + (xm - xo) * h / (xm - f - xo); b += pl([[xo, y - h], [xm, ym], [175, ym]], { c: K.green }) + mid([[xm, ym], [175, ym]], K.green);
    b += tx(xo, y - h - 8, 'object', { z: 11 }) + lab(xi + 6, y - hi + 20, 'image', { z: 11, c: K.red, a: 'start' }) + tx(330, 60, 'concave', { z: 11, a: 'start', c: K.blue }) + tx(330, 74, 'mirror', { z: 11, a: 'start', c: K.blue });
    add('9:mirror', 380, 200, b, 'With the object beyond C, a concave mirror forms a real, inverted, smaller image between C and F. Use 1/v + 1/u = 1/f with f = R/2, measuring all distances from the pole; distances in front of the mirror are negative.');
  })();
  (() => {
    const x = 170, y = 105, i = rad(50), r = Math.asin(Math.sin(i) / 1.5);
    let b = rc(15, y, 310, 95, { f: K.sky, c: 'none' }) + ln(15, y, 325, y, { w: 1.6 }) + ln(x, 15, x, 195, { d: '4 4', c: K.gray }) + tx(25, 30, `Air, n${sb('1')}`, { a: 'start', z: 12 }) + tx(25, 190, `Glass, n${sb('2')}`, { a: 'start', z: 12 });
    const ix = x - 120 * Math.sin(i), iy = y - 120 * Math.cos(i), rx2 = x + 100 * Math.sin(r), ry2 = y + 100 * Math.cos(r);
    b += pl([[ix, iy], [x, y]], { c: K.orange, w: 2.2 }) + mid([[ix, iy], [x, y]], K.orange) + pl([[x, y], [rx2, ry2]], { c: K.orange, w: 2.2 }) + mid([[x, y], [rx2, ry2]], K.orange);
    b += pa(`M${x},${y - 40} A40,40 0 0 0 ${P(x - 40 * Math.sin(i))},${P(y - 40 * Math.cos(i))}`, { w: 1.2 }) + tx(x - 13, y - 48, 'i', { i: 1, b: 1 }) + pa(`M${x},${y + 40} A40,40 0 0 0 ${P(x + 40 * Math.sin(r))},${P(y + 40 * Math.cos(r))}`, { w: 1.2 }) + tx(x + 10, y + 58, 'r', { i: 1, b: 1 });
    b += tx(250, 60, `n${sb('1')} sin i = n${sb('2')} sin r`, { z: 13, b: 1 });
    add('9:refraction', 340, 200, b, 'Light bends towards the normal when it enters a denser medium (it slows down) and away from it when it leaves. The frequency stays the same; the speed and wavelength drop by the factor n.');
  })();
  (() => {
    const y = 80, sx = 300, sy = 190, n = 1.5, c = Math.asin(1 / n);
    let b = rc(10, y, 400, 120, { f: K.sky, c: 'none' }) + ln(10, y, 410, y, { w: 1.6 }) + tx(20, 30, 'Air (rarer)', { a: 'start', z: 12 }) + tx(20, 194, 'Glass (denser)', { a: 'start', z: 12 }) + dot(sx, sy, 4, K.orange) + tx(sx + 8, sy + 4, 'source', { a: 'start', z: 11 });
    const rays = [[rad(25), K.green, 'i < c: refracts'], [c, K.orange, 'i = c: grazes'], [rad(62), K.red, 'i > c: total internal reflection']];
    rays.forEach(([a, col, lab], k) => {
      const px = sx - (sy - y) * Math.tan(a); b += ln(px, y - 45, px, y + 40, { d: '3 3', c: K.gray, w: 1 }) + pl([[sx, sy], [px, y]], { c: col, w: 2 }) + mid([[sx, sy], [px, y]], col);
      if (k === 0) { const r = Math.asin(n * Math.sin(a)); b += pl([[px, y], [px - 60 * Math.sin(r), y - 60 * Math.cos(r)]], { c: col, w: 2 }); }
      if (k === 1) b += pl([[px, y], [px - 70, y - 1.5]], { c: col, w: 2 });
      if (k === 2) b += pl([[px, y], [px - 70 * Math.sin(a), y + 70 * Math.cos(a)]], { c: col, w: 2 }) + mid([[px, y], [px - 70 * Math.sin(a), y + 70 * Math.cos(a)]], col);
      b += tx(405, 18 + k * 17, lab, { a: 'end', z: 11.5, c: col });
    });
    add('9:tir', 420, 205, b, 'Total internal reflection needs two things: light going from denser to rarer, and an angle of incidence greater than the critical angle c, where sin c = 1/n (about 42° for glass). It explains optical fibres, the sparkle of diamond and mirages.');
  })();
  (() => {
    const T = [180, 40], L = [100, 178.6], R = [260, 178.6], e = [140, 109.3], x = [220, 109.3], d1 = [Math.cos(rad(-18.6)), Math.sin(rad(-18.6))], d2 = [d1[0], -d1[1]];
    let b = pg([T, L, R], { f: K.sky, c: K.blue }) + pl([[e[0] - 110 * d1[0], e[1] - 110 * d1[1]], e], { c: K.orange, w: 2.2 }) + mid([[e[0] - 110 * d1[0], e[1] - 110 * d1[1]], e], K.orange) + pl([e, x], { c: K.orange, w: 2.2 }) + pl([x, [x[0] + 110 * d2[0], x[1] + 110 * d2[1]]], { c: K.orange, w: 2.2 }) + mid([x, [x[0] + 110 * d2[0], x[1] + 110 * d2[1]]], K.orange);
    b += ln(e[0], e[1], e[0] + 170 * d1[0], e[1] + 170 * d1[1], { d: '4 4', c: K.gray }) + ln(e[0] - 45 * 0.866, e[1] - 45 * 0.5, e[0] + 45 * 0.866, e[1] + 45 * 0.5, { d: '2 3', c: K.gray, w: 1 }) + ln(x[0] + 45 * 0.866, x[1] - 45 * 0.5, x[0] - 45 * 0.866, x[1] + 45 * 0.5, { d: '2 3', c: K.gray, w: 1 });
    b += tx(180, 66, 'A', { b: 1, i: 1 }) + tx(312, 82, 'δ', { b: 1, c: K.red, z: 15 }) + tx(70, 118, 'i', { i: 1, b: 1 }) + tx(290, 118, 'e', { i: 1, b: 1 }) + tx(180, 196, `n = sin((A + δ${sb('m')})/2) / sin(A/2)`, { z: 12.5, b: 1 });
    add('9:prism', 360, 205, b, 'The ray bends towards the base at both faces; δ is the angle between the incident and emergent rays, with A + δ = i + e. At minimum deviation i = e and the ray inside runs parallel to the base. Violet deviates most because n is largest for it.');
  })();
  (() => {
    const y = 80, xo = 110, xe = 230; let b = ln(10, y, 330, y, { c: K.gray, w: 1 });
    b += ar(xo, 80, xo, 42, { s: 7, w: 1.6, c: K.blue }) + ar(xo, 80, xo, 118, { s: 7, w: 1.6, c: K.blue }) + ar(xe, 100, xe, 48, { s: 7, w: 1.6, c: K.blue }) + ar(xe, 100, xe, 168, { s: 7, w: 1.6, c: K.blue }) + tx(xo, 34, 'objective', { z: 11, c: K.blue }) + tx(xe, 40, 'eyepiece', { z: 11, c: K.blue });
    for (const [x, s] of [[90, 'F₀'], [130, 'F₀'], [190, 'Fₑ'], [270, 'Fₑ']]) b += ln(x, y - 3, x, y + 3) + tx(x, y - 7, s, { z: 10 });
    b += ar(84, y, 84, 72, { s: 5, w: 2 }) + tx(80, 66, 'AB', { z: 10, a: 'end' }) + ar(196.7, y, 196.7, 106.7, { w: 2, c: K.green, s: 6 }) + lab(186, 124, 'A′B′', { z: 11, c: K.green, a: 'end' });
    b += pl([[84, 72], [110, 72], [230, 120], [290, 84]], { c: K.orange, w: 1.6 }) + pl([[84, 72], [230, 116.9], [290, 80]], { c: K.red, w: 1.6 }) + ln(230, 120, 30, 240, { d: '4 4', c: K.gray, w: 1 }) + ln(230, 116.9, 30, 240, { d: '4 4', c: K.gray, w: 1 });
    b += ar(30, y, 30, 240, { w: 2, c: K.purple, d: '5 3' }) + tx(38, 232, 'A″B″ (virtual, at D = 25 cm)', { z: 11, c: K.purple, a: 'start' }) + pa('M298,72 q14,10 0,20', { w: 2 }) + tx(305, 66, 'eye', { z: 10 });
    add('9:instruments', 340, 255, b, 'Compound microscope. The objective (short focal length) forms a real, inverted, magnified image A′B′ just inside the focus of the eyepiece. The eyepiece works as a magnifying glass and gives a large virtual image. m = (v₀/u₀)(1 + D/fₑ) for the final image at D.');
  })();

  /* ================= Chapter 10 ================= */
  (() => {
    let b = ln(110, 10, 110, 80, { w: 3 }) + ln(110, 90, 110, 120, { w: 3 }) + ln(110, 130, 110, 200, { w: 3 }) + ln(330, 10, 330, 200, { w: 2.4 }) + dot(30, 105, 4, K.orange) + tx(30, 125, 'S', { b: 1 });
    b += tx(102, 89, `S${sb('1')}`, { a: 'end', z: 12 }) + tx(102, 136, `S${sb('2')}`, { a: 'end', z: 12 }) + ln(110, 85, 330, 55, { c: K.orange, w: 1.4 }) + ln(110, 125, 330, 55, { c: K.orange, w: 1.4 }) + dot(330, 55, 3.5, K.red) + tx(322, 48, 'P', { b: 1, a: 'end' }) + ln(110, 105, 330, 105, { d: '4 4', c: K.gray }) + tx(322, 120, 'O', { b: 1, a: 'end' });
    b += dbl(122, 85, 122, 125, { c: K.gray }) + tx(128, 109, 'd', { i: 1, a: 'start' }) + dbl(110, 210, 330, 210, { c: K.gray }) + tx(220, 206, 'D', { i: 1 }) + dbl(318, 58, 318, 102, { c: K.red }) + tx(312, 84, 'y', { i: 1, c: K.red, a: 'end' });
    b += plot(yy => 336 + 48 * Math.pow(Math.cos(Math.PI * (yy - 105) / 30), 2), 12, 198, v => v, v => v, { c: K.red, w: 1.6 }).replace(/points="([^"]+)"/, (m, s) => 'points="' + s.split(' ').map(p => { const [a, c] = p.split(','); return c + ',' + a; }).join(' ') + '"');
    b += tx(395, 109, 'bright', { z: 10.5, a: 'start' }) + tx(395, 124, 'dark', { z: 10.5, a: 'start', c: K.gray });
    add('10:ydse', 430, 220, b, 'Path difference at P is S₂P − S₁P = d sin θ ≈ yd/D. Bright fringe where it equals nλ, dark fringe where it equals (n + ½)λ. Fringe width β = λD/d, the same for all fringes. I = 4I₀cos²(φ/2).');
    F['10:interference'] = F['10:ydse'];
  })();
  (() => {
    const x0 = 200, y0 = 160, sx = 170 / (3.2 * Math.PI), sy = 125; let b = ar(25, y0, 380, y0, { s: 8, w: 1.2 }) + ar(x0, y0, x0, 20, { s: 8, w: 1.2 }) + tx(380, y0 + 17, 'sin θ', { a: 'end', i: 1 }) + tx(x0 + 7, 28, 'I', { a: 'start', i: 1 });
    b += plot(t => Math.abs(t) < 1e-6 ? 1 : Math.pow(Math.sin(t) / t, 2), -3.2 * Math.PI, 3.2 * Math.PI, t => x0 + t * sx, v => y0 - v * sy, { c: K.red }, 400);
    for (const k of [-2, -1, 1, 2]) b += ln(x0 + k * Math.PI * sx, y0 - 3, x0 + k * Math.PI * sx, y0 + 3) + tx(x0 + k * Math.PI * sx, y0 + 17, (k < 0 ? '−' : '') + (Math.abs(k) === 1 ? '' : Math.abs(k)) + 'λ/a', { z: 10.5 });
    b += dbl(x0 - Math.PI * sx, y0 + 30, x0 + Math.PI * sx, y0 + 30, { c: K.blue }) + tx(x0, y0 + 44, 'central maximum: width 2λD/a', { z: 11.5, c: K.blue });
    add('10:diffraction', 400, 210, b, 'Single slit: minima where a sin θ = nλ. The central maximum is twice as wide as the others and much brighter; the next maxima are only about 4.5% and 1.6% as bright. A narrower slit spreads the pattern wider.');
  })();

  /* ================= Chapter 11 ================= */
  (() => {
    let b = rc(4, 4, 164, 192, { c: K.light, rx: 8 }) + rc(172, 4, 164, 192, { c: K.light, rx: 8 }) + rc(340, 4, 176, 192, { c: K.light, rx: 8 });
    const curve = (xa, xv, sat, x1, col) => { const r = []; for (let x = xv; x <= x1; x += 2) r.push([x, 160 - sat * (1 - Math.exp(-(x - xv) / 14))]); return pl(r, { c: col, w: 2.2 }); };
    b += ar(10, 160, 162, 160, { s: 7, w: 1.2 }) + ar(70, 170, 70, 20, { s: 7, w: 1.2 }) + tx(160, 176, 'V', { a: 'end', i: 1 }) + tx(76, 28, 'I', { a: 'start', i: 1 });
    b += curve(70, 30, 110, 160, K.red) + curve(70, 30, 65, 160, K.blue) + tx(30, 176, '−V₀', { z: 11 }) + tx(158, 44, 'I₂', { a: 'end', c: K.red, z: 12 }) + tx(158, 90, 'I₁', { a: 'end', c: K.blue, z: 12 }) + tx(86, 192, 'Intensity I₂ > I₁', { z: 11.5 });
    b += ar(178, 160, 330, 160, { s: 7, w: 1.2 }) + ar(250, 170, 250, 20, { s: 7, w: 1.2 }) + tx(328, 176, 'V', { a: 'end', i: 1 }) + tx(256, 28, 'I', { a: 'start', i: 1 });
    b += curve(250, 188, 90, 328, K.red) + curve(250, 218, 90, 328, K.blue) + tx(188, 176, '−V₀₂', { z: 10 }) + tx(222, 176, '−V₀₁', { z: 10 }) + tx(254, 192, 'Frequency ν₂ > ν₁', { z: 11.5 });
    b += ar(350, 160, 505, 160, { s: 7, w: 1.2 }) + ar(360, 170, 360, 20, { s: 7, w: 1.2 }) + tx(503, 176, 'ν', { a: 'end', i: 1 }) + tx(366, 28, 'V₀', { a: 'start', i: 1 }) + ln(405, 160, 495, 45, { c: K.purple, w: 2.4 }) + ln(360, 217.5, 405, 160, { c: K.purple, d: '3 3', w: 1 });
    b += tx(405, 176, 'ν₀', { z: 11 }) + tx(425, 70, 'slope = h/e', { z: 11.5, c: K.purple, a: 'end' }) + tx(428, 192, 'Threshold frequency ν₀', { z: 11.5 });
    add('11:photoelectric', 520, 200, b, 'Brighter light gives more photoelectrons (larger saturation current) but the same stopping potential. Higher frequency gives faster electrons (larger V₀) and the same saturation current. Below ν₀ no electrons come out however bright the light. eV₀ = hν − φ₀.');
  })();

  /* ================= Chapter 12 ================= */
  (() => {
    const Y = E => 30 + 210 * (-E) / 13.6, lv = [1, 2, 3, 4, 5].map(n => -13.6 / (n * n));
    let b = ln(70, 30, 370, 30, { d: '4 3', c: K.gray }) + tx(376, 27, 'n = ∞', { a: 'start', z: 10.5 }) + tx(376, 40, 'n = 4, 5', { a: 'start', z: 10.5 }) + tx(64, 34, '0', { a: 'end', z: 11 });
    lv.forEach((E, i) => { b += ln(70, Y(E), 370, Y(E), { w: i === 0 ? 2.4 : 1.6 }) + (i < 3 ? tx(376, Y(E) + 4, 'n = ' + (i + 1), { a: 'start', z: 11 }) : '') + (i < 3 ? tx(64, Y(E) + 4, E.toFixed(2).replace('-', '−') + ' eV', { a: 'end', z: 11 }) : ''); });
    const grp = (from, to, x0, col) => from.map((n, k) => ar(x0 + k * 14, Y(lv[n - 1]), x0 + k * 14, Y(lv[to - 1]), { c: col, s: 7, w: 1.6 })).join('');
    b += grp([2, 3, 4, 5], 1, 100, K.purple) + tx(122, 258, 'Lyman (UV)', { z: 11.5, c: K.purple }) + grp([3, 4, 5], 2, 205, K.green) + tx(220, Y(lv[1]) + 16, 'Balmer (visible)', { z: 11.5, c: K.green }) + grp([4, 5], 3, 300, K.red) + tx(334, Y(lv[2]) + 14, 'Paschen (IR)', { z: 10.5, c: K.red });
    add('12:spectra', 440, 265, b, 'Hydrogen energy levels: E<sub>n</sub> = −13.6/n² eV. An electron falling from a higher to a lower level emits a photon with hν = E<sub>upper</sub> − E<sub>lower</sub>. Lines ending on n = 1 form the Lyman series, on n = 2 Balmer, on n = 3 Paschen. 13.6 eV ionises the atom from the ground state.');
    F['12:bohr-energy'] = F['12:spectra'];
  })();
  (() => {
    const N = [270, 105], Kc = 60, v0 = 2; let b = ci(N[0], N[1], 6, { f: K.red, c: 'none' }) + tx(N[0] + 10, N[1] - 10, 'nucleus', { a: 'start', z: 11, c: K.red });
    for (const bb of [2, 7, 16, 32, 60, -12, -40]) {
      let x = 10, y = N[1] - bb, vx = v0, vy = 0; const a = [[x, y]];
      for (let i = 0; i < 4000; i++) { const dx = x - N[0], dy = y - N[1], r = Math.hypot(dx, dy), k = Kc / (r * r * r); vx += k * dx * 0.25; vy += k * dy * 0.25; x += vx * 0.25; y += vy * 0.25; if (i % 6 === 0) a.push([x, y]); if (x < 0 || x > 420 || y < 0 || y > 210) break; }
      b += pl(a, { c: Math.abs(bb) < 10 ? K.orange : K.blue, w: 1.5 }) + mid(a, Math.abs(bb) < 10 ? K.orange : K.blue, 0.2, 7);
    }
    b += dbl(40, N[1] - 32, 40, N[1], { c: K.gray }) + tx(46, N[1] - 12, 'b', { i: 1, a: 'start' });
    add('12:rutherford', 420, 210, b, 'Most α particles pass straight through, so the atom is mostly empty space. A very few (about 1 in 8000) turn back, so the positive charge and almost all the mass sit in a tiny nucleus. Distance of closest approach r₀ = 2kZe²/K.E. for a head-on hit.');
  })();

  /* ================= Chapter 13 ================= */
  (() => {
    const d = [[1, 0], [2, 1.11], [3, 2.57], [4, 7.07], [6, 5.33], [7, 5.61], [9, 6.46], [12, 7.68], [16, 7.98], [20, 8.03], [28, 8.45], [40, 8.55], [56, 8.79], [80, 8.71], [100, 8.6], [120, 8.51], [150, 8.3], [180, 8.05], [208, 7.87], [238, 7.57]];
    const x0 = 50, y0 = 190, X = a => x0 + a * 1.35, Y = e => y0 - e * 17.5; let b = axes(x0, y0, 345, 175, 'A', 'BE/A (MeV)');
    b += pl(d.map(([a, e]) => [X(a), Y(e)]), { c: K.red, w: 2.4 });
    for (const e of [2, 4, 6, 8]) b += ln(x0 - 3, Y(e), x0 + 3, Y(e)) + tx(x0 - 6, Y(e) + 4, e, { a: 'end', z: 10.5 });
    for (const a of [50, 100, 150, 200]) b += ln(X(a), y0 - 3, X(a), y0 + 3) + tx(X(a), y0 + 14, a, { z: 10.5 });
    b += dot(X(56), Y(8.79), 4, K.red) + tx(X(56) + 4, Y(8.79) + 18, '⁵⁶Fe: most stable', { z: 11, a: 'start' }) + dot(X(4), Y(7.07), 3.5, K.red) + tx(X(4) + 8, Y(7.07) + 4, '⁴He', { z: 11, a: 'start' }) + dot(X(238), Y(7.57), 3.5, K.red) + tx(X(238) - 2, Y(7.57) + 18, '²³⁸U', { z: 11, a: 'end' });
    b += ar(X(8), Y(4.2), X(40), Y(4.2), { c: K.blue, s: 8 }) + tx(X(24), Y(4.2) + 16, 'fusion', { c: K.blue, z: 12 }) + ar(X(235), Y(5.5), X(140), Y(5.5), { c: K.green, s: 8 }) + tx(X(188), Y(5.5) + 16, 'fission', { c: K.green, z: 12 });
    add('13:binding', 400, 205, b, 'The curve is nearly flat (about 8 MeV per nucleon) from A = 30 to 170 because the nuclear force is short range and saturates. Light nuclei release energy by fusing and heavy nuclei by splitting, both moving towards the peak near iron.');
  })();

  /* ================= Chapter 14 ================= */
  (() => {
    const panel = (x, gap, lab, sub, overlap) => { let s = '';
      s += rc(x, overlap ? 60 : 25, 100, overlap ? 60 : 40, { f: K.sky, c: K.blue }) + rc(x, overlap ? 100 : 65 + gap, 100, 45, { f: '#b7d3ea', c: K.blue, o: overlap ? 0.8 : 1 });
      s += tx(x + 50, (overlap ? 60 : 25) + 18, 'conduction', { z: 10.5 }) + tx(x + 50, (overlap ? 100 : 65 + gap) + 30, 'valence', { z: 10.5 });
      if (!overlap) s += dbl(x + 112, 65, x + 112, 65 + gap, { c: K.red }) + tx(x + 116, 65 + gap / 2 + 4, `E${sb('g')}`, { a: 'start', i: 1, c: K.red, z: 12 });
      return s + tx(x + 50, 200, lab, { b: 1, z: 12.5 }) + tx(x + 50, 216, sub, { z: 11 }); };
    const b = panel(15, 0, 'Conductor', 'bands overlap', true) + panel(160, 22, 'Semiconductor', 'Eg < 3 eV (Si 1.1 eV)', false) + panel(305, 75, 'Insulator', 'Eg > 3 eV', false);
    add('14:bands', 440, 222, b, 'In a conductor the bands overlap, so electrons move freely. A semiconductor has a small gap that thermal energy can cross, so conductivity rises with temperature. An insulator\'s gap is too large to cross.');
  })();
  (() => {
    const grid = (x0, mid2, lab, extra) => { let s = ''; const pos = []; for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) pos.push([x0 + j * 50, 40 + i * 50]);
      for (const [x, y] of pos) { if (x < x0 + 100) s += ln(x + 13, y, x + 37, y, { c: K.gray, w: 2 }); if (y < 140) s += ln(x, y + 13, x, y + 37, { c: K.gray, w: 2 }); }
      pos.forEach(([x, y], k) => { const c = k === 4; s += ci(x, y, 13, { f: c ? (mid2 === 'P' ? '#f6d4da' : '#d6e6f5') : '#fff', c: c ? (mid2 === 'P' ? K.red : K.blue) : K.ink }) + tx(x, y + 4.5, c ? mid2 : 'Si', { z: 11, b: c ? 1 : 0 }); });
      return s + extra + tx(x0 + 50, 186, lab, { z: 12, b: 1 }); };
    const b = grid(40, 'P', 'n-type: donor (P, As, Sb)', dot(108, 74, 4.5, K.blue) + tx(114, 70, 'free electron', { a: 'start', z: 10.5, c: K.blue })) + grid(260, 'B', 'p-type: acceptor (B, Al, In)', ci(335, 90, 5, { c: K.red, w: 1.6, d: '2 2' }) + lab(335, 117, 'hole', { z: 10.5, c: K.red }));
    add('14:doping', 440, 195, b, 'A pentavalent atom uses four electrons in bonds and gives the fifth away: electrons are the majority carriers (n-type). A trivalent atom leaves one bond short of an electron, a hole: holes are the majority carriers (p-type). The crystal stays electrically neutral either way.');
  })();
  (() => {
    let b = rc(30, 30, 170, 100, { f: '#fbe3e6', c: K.red }) + rc(200, 30, 170, 100, { f: '#e1ecf8', c: K.blue }) + rc(165, 30, 70, 100, { f: '#f2f2f2', c: K.gray, d: '4 3' });
    for (let i = 0; i < 8; i++) b += ci(45 + (i % 4) * 30, 50 + Math.floor(i / 4) * 45 + (i % 2) * 12, 5, { c: K.red, w: 1.6 });
    for (let i = 0; i < 8; i++) b += dot(255 + (i % 4) * 30, 50 + Math.floor(i / 4) * 45 + (i % 2) * 12, 5, K.blue);
    for (const y of [50, 80, 110]) b += tx(182, y + 4, '⊖', { c: K.red, z: 15 }) + tx(218, y + 4, '⊕', { c: K.blue, z: 15 });
    b += ar(232, 145, 168, 145, { c: K.ink, w: 2 }) + tx(200, 162, 'E (barrier field)', { z: 11.5 }) + tx(80, 24, 'p', { b: 1, z: 15, c: K.red }) + tx(320, 24, 'n', { b: 1, z: 15, c: K.blue }) + tx(200, 24, 'depletion', { z: 11 });
    b += pl([[30, 205], [165, 205], [185, 200], [215, 180], [235, 175], [370, 175]], { c: K.purple, w: 2.2 }) + dbl(380, 175, 380, 205, { c: K.purple }) + tx(386, 194, 'V₀', { a: 'start', c: K.purple, i: 1 }) + tx(100, 195, 'potential', { z: 11, c: K.purple });
    add('14:junction', 420, 215, b, 'Electrons diffuse from n to p and holes from p to n, leaving fixed ions near the junction: a depletion region with no free carriers. The ions set up a field from n to p and a barrier potential (about 0.7 V for Si) that stops further diffusion. Forward bias lowers the barrier; reverse bias raises it.');
    const x0 = 230, y0 = 120; let c = ar(30, y0, 410, y0, { s: 8, w: 1.2 }) + ar(x0, 215, x0, 15, { s: 8, w: 1.2 }) + tx(408, y0 + 17, 'V', { a: 'end', i: 1 }) + tx(x0 + 7, 24, 'I (mA)', { a: 'start', i: 1, z: 12 }) + tx(x0 + 7, 210, 'I (μA)', { a: 'start', i: 1, z: 12 });
    c += plot(v => Math.min(100, 0.02 * (Math.exp(v / 0.075) - 1)), 0, 0.95, v => x0 + v * 180, i => y0 - i, { c: K.red }) + pl([[x0, y0], [70, y0 + 8], [60, y0 + 14], [57, 210]], { c: K.blue, w: 2.2 });
    c += ln(x0 + 0.65 * 180, y0 - 3, x0 + 0.65 * 180, y0 + 3) + tx(x0 + 0.65 * 180, y0 + 16, 'knee ≈ 0.7 V', { z: 11 }) + tx(40, y0 + 34, 'breakdown', { z: 11, c: K.blue, a: 'start' }) + tx(300, 40, 'forward bias', { z: 11.5, c: K.red }) + tx(130, y0 - 12, 'reverse bias', { z: 11.5, c: K.blue });
    add('14:junction', 420, 220, c, 'I–V characteristic of a silicon diode. In forward bias almost no current flows until the knee voltage, then it rises steeply (mA). In reverse bias only a tiny current flows (μA, note the different scale) until breakdown.');
  })();
  (() => {
    let b = '';
    let d = 'M60,40'; for (let i = 0; i < 8; i++) d += ' a8.75,8.75 0 0 1 0,17.5'; b += pa(d, { c: K.orange, w: 2 }) + ln(44, 38, 44, 182, { c: '#9aa7b3', w: 4 }) + ln(38, 38, 38, 182, { c: '#9aa7b3', w: 4 }) + tx(22, 114, '~', { z: 18 }) + tx(12, 200, 'AC in', { a: 'start', z: 11 });
    b += ln(60, 40, 95, 40) + diode(95, 40, 145, 40) + ln(145, 40, 190, 40) + ln(60, 180, 95, 180) + diode(95, 180, 145, 180) + ln(145, 180, 190, 180) + ln(190, 40, 190, 180) + dot(190, 110, 3.5);
    b += ln(60, 110, 85, 110) + res(85, 110, 165, 110) + ln(165, 110, 190, 110) + dot(60, 110, 3.5) + ar(150, 96, 100, 96, { c: K.red, s: 7 }) + tx(125, 134, `R${sb('L')}`, { i: 1 }) + tx(120, 30, `D${sb('1')}`, { z: 12 }) + tx(120, 200, `D${sb('2')}`, { z: 12 }) + ln(64, 113, 92, 150, { c: K.gray, w: 0.8 }) + tx(94, 158, 'centre tap', { z: 10, a: 'start' });
    const wave = (yb, f, lab, col) => plot(t => f(t), 0, 4 * Math.PI, t => 250 + t * 14.3, v => yb - v * 24, { c: col, w: 1.8 }) + ln(250, yb, 432, yb, { c: K.gray, w: 0.8 }) + tx(250, yb - 30, lab, { z: 11, a: 'start' });
    b += wave(45, Math.sin, 'input', K.ink) + wave(125, t => Math.max(0, Math.sin(t)), 'half-wave (one diode)', K.blue) + wave(200, t => Math.abs(Math.sin(t)), 'full-wave output', K.red);
    add('14:rectifier', 440, 215, b, 'Full-wave rectifier: in one half cycle D₁ conducts, in the next D₂, and in both the current through R<sub>L</sub> flows the same way. The output is pulsating DC at twice the input frequency; a capacitor filter smooths it.');
  })();

  /* ================= Diagrams added for the remaining High topics ================= */
  (() => { /* 2: energy in a capacitor: work v dq summed = area between the line and the Q axis */
    const x0 = 60, y0 = 180, X = v => x0 + v * 26, Y = q => y0 - q * 13;
    let b = pg([[X(0), Y(0)], [X(10), Y(10)], [X(0), Y(10)]], { f: K.sky }) + axes(x0, y0, 300, 160, 'v', 'q');
    b += pl([[X(0), Y(0)], [X(10.6), Y(10.6)]], { c: K.blue, w: 2.4 }) + ln(X(10), Y(10), X(10), y0, { c: K.gray, w: 1, d: '4 3' }) + ln(x0, Y(10), X(10), Y(10), { c: K.gray, w: 1, d: '4 3' });
    b += tx(X(10), y0 + 16, 'V', { i: 1 }) + tx(x0 - 6, Y(10) + 4, 'Q', { i: 1, a: 'end' }) + tx(X(7.4), Y(5.4), 'slope = C', { z: 12, c: K.blue, a: 'start' });
    b += rc(x0, Y(6.25), X(6) - x0, 6.5, { f: K.orange, c: 'none', o: 0.9 }) + tx(x0 + 6, Y(6.25) - 5, 'strip: v dq', { z: 11, i: 1, a: 'start', c: K.orange });
    b += tx(X(2.6), Y(8.6), 'area = ½QV', { z: 12.5, b: 1 });
    b += tx(200, 214, `U = ½QV = ½CV${sp('2')} = Q${sp('2')}/2C`, { z: 13, b: 1 }) + tx(200, 234, 'energy per unit volume in the field: ½ε₀E²', { z: 11.5 });
    add('2:cap-energy', 400, 246, b, 'Charging a capacitor: each small charge dq is pushed in against the voltage v already there, which costs v dq (one thin strip). Adding the strips gives the shaded triangle, ½QV. The energy sits in the electric field between the plates.');
  })();
  (() => { /* 6: Faraday's law, flux and emf against time */
    let b = rc(20, 64, 40, 30, { f: '#f6d4da', c: K.red }) + rc(60, 64, 40, 30, { f: '#d6e6f5', c: K.blue }) + tx(40, 84, 'N', { b: 1, c: K.red }) + tx(80, 84, 'S', { b: 1, c: K.blue }) + ar(70, 50, 120, 50, { w: 2 }) + tx(70, 42, 'magnet moves in', { z: 10.5 });
    for (let i = 0; i < 4; i++) b += pa(`M${130 + i * 12},60 q8,18 0,38`, { c: K.orange, w: 2 }) + pa(`M${130 + i * 12},98 q-6,-18 0,-38`, { c: K.orange, w: 1, d: '2 2' });
    b += pl([[130, 98], [130, 140], [150, 140]]) + meter(150, 140, 190, 140, 'G') + pl([[190, 140], [178, 140], [178, 60], [166, 60]]);
    b += tx(110, 172, 'faster motion or more turns', { z: 10.5 }) + tx(110, 186, '→ bigger deflection', { z: 10.5 });
    const x0 = 240, W = 190, T = t => x0 + t * W / 6, Phi = t => t < 2 ? t / 2 : t < 4 ? 1 : 1 - (t - 4) / 2;
    b += axes(x0, 80, W + 10, 64, 't', 'Φ') + pl([[T(0), 80 - Phi(0) * 50], [T(2), 30], [T(4), 30], [T(6), 80]], { c: K.blue, w: 2.2 });
    b += axes(x0, 160, W + 10, 50, 't', 'e', { ny: 36 }) + pl([[T(0), 182], [T(2), 182], [T(2), 160], [T(4), 160], [T(4), 138], [T(6), 138]], { c: K.red, w: 2.2 });
    b += tx(T(1), 200, 'Φ rising: e < 0', { z: 10 }) + tx(T(3), 152, 'steady: e = 0', { z: 10 }) + tx(T(5), 130, 'Φ falling: e > 0', { z: 10 });
    b += tx(110, 210, `e = −N dΦ/dt,  Φ = BA cos θ`, { z: 12.5, b: 1 });
    add('6:faraday', 450, 222, b, 'Faraday\'s law: an emf is induced only while the flux through the coil is changing. Its size is N times the rate of change of flux (the slope of the Φ–t graph), and the minus sign (Lenz\'s law) makes it oppose the change. Steady flux, however large, gives no emf.');
  })();
  (() => { /* 6: self and mutual inductance */
    const x0 = 40, W = 180, T = t => x0 + t * W / 6;
    let b = tx(x0 - 6, 22, 'Self-inductance', { a: 'start', b: 1, z: 12 });
    b += axes(x0, 90, W + 10, 60, 't', 'I') + pl([[T(0), 90], [T(2), 40], [T(4), 40], [T(6), 90]], { c: K.blue, w: 2.2 });
    b += axes(x0, 170, W + 10, 40, 't', 'e', { ny: 34 }) + pl([[T(0), 190], [T(2), 190], [T(2), 170], [T(4), 170], [T(4), 150], [T(6), 150]], { c: K.red, w: 2.2 });
    b += tx(x0 + 6, 206, 'opposes the rise', { z: 10, a: 'start' }) + tx(T(5), 142, 'opposes the fall', { z: 10 }) + tx(130, 232, `e = −L dI/dt,   U = ½LI${sp('2')}`, { z: 12.5, b: 1 });
    b += tx(270, 22, 'Mutual inductance', { a: 'start', b: 1, z: 12 }) + coilH(280, 340, 80, 4, K.blue) + coilH(370, 430, 80, 4, K.orange);
    b += pl([[280, 80], [280, 130], [300, 130]]) + cell(300, 130, 320, 130) + pl([[320, 130], [340, 130], [340, 80]]) + tx(310, 152, 'coil 1, current I₁', { z: 10.5, c: K.blue });
    b += pl([[370, 80], [370, 130], [380, 130]]) + meter(380, 130, 420, 130, 'G') + pl([[420, 130], [430, 130], [430, 80]]) + tx(400, 152, 'coil 2', { z: 10.5, c: K.orange });
    for (let i = 0; i < 3; i++) b += pa(`M290,${70 - i * 8} Q355,${44 - i * 14} 420,${70 - i * 8}`, { c: K.gray, w: 1, d: '3 3' });
    b += tx(355, 182, `e${sb('2')} = −M dI${sb('1')}/dt`, { z: 12.5, b: 1 }) + tx(355, 200, 'only while I₁ changes', { z: 10.5 });
    add('6:inductance', 460, 244, b, 'An inductor fights changes in its own current: the induced emf is −L dI/dt, so it opposes the current while it rises and pushes to keep it going while it falls, and is zero while the current is steady. In mutual inductance a changing current in coil 1 changes the flux through coil 2.');
  })();
  (() => { /* 7: AC power, instantaneous power and its average */
    const phi = Math.PI / 3, x0 = 40, W = 380, X = t => x0 + t * W / (4 * Math.PI), y0 = 110, A = 40;
    let b = ln(x0, y0, x0 + W + 10, y0, { c: K.gray, w: 1 }) + ar(x0, y0 + 80, x0, y0 - 90, { s: 7, w: 1.2 }) + tx(x0 + W + 8, y0 + 16, 'ωt', { i: 1, a: 'end' });
    b += plot(t => Math.sin(t), 0, 4 * Math.PI, X, v => y0 - v * A, { c: K.blue, w: 1.6 }) + plot(t => Math.sin(t - phi), 0, 4 * Math.PI, X, v => y0 - v * A * 0.7, { c: K.red, w: 1.6 });
    b += plot(t => Math.sin(t) * Math.sin(t - phi), 0, 4 * Math.PI, X, v => y0 - v * 60, { c: K.green, w: 2.6 });
    b += ln(x0, y0 - 0.25 * 60, x0 + W, y0 - 0.25 * 60, { c: K.green, w: 1.4, d: '6 4' }) + lab(x0 + W - 4, y0 - 0.25 * 60 - 6, 'average P', { a: 'end', z: 11, c: K.green });
    [['v', K.blue], ['i (lags by φ = 60°)', K.red], ['p = vi', K.green]].forEach(([t, c], i) => { b += ln(60 + i * 130, 208, 80 + i * 130, 208, { c, w: 2.4 }) + tx(84 + i * 130, 212, t, { a: 'start', z: 11 }); });
    b += tx(230, 236, `P = V${sb('rms')}I${sb('rms')} cos φ,   cos φ = R/Z`, { z: 13, b: 1 });
    add('7:ac-power', 460, 248, b, 'When the current lags the voltage by φ, the product p = vi is negative for part of each cycle: energy flows back to the source. The average power is V<sub>rms</sub>I<sub>rms</sub> cos φ. For a pure inductor or capacitor φ = 90°, the positive and negative parts cancel and no power is used.');
  })();
  (() => { /* 9: lens maker's formula and sign convention */
    const y = 110, xL = 210;
    let b = ln(20, y, 420, y, { c: K.gray, w: 1 }) + pa(`M${xL},35 Q${xL + 34},${y} ${xL},185 Q${xL - 34},${y} ${xL},35 Z`, { f: K.sky, c: K.blue, w: 1.6 });
    b += ar(30, 60, 120, 60, { c: K.orange, w: 1.8 }) + tx(75, 52, 'light', { z: 11, c: K.orange });
    const C1 = xL + 140, C2 = xL - 140; b += dot(C1, y, 3.5) + dot(C2, y, 3.5) + tx(C1, y + 18, 'C₁', { z: 12 }) + tx(C2, y + 18, 'C₂', { z: 12 });
    b += ar(xL - 17, y - 28, C1, y - 28, { c: K.red, s: 7, w: 1.4 }) + tx((xL + C1) / 2 + 8, y - 34, 'R₁ = +20 cm', { z: 11, c: K.red });
    b += ar(xL + 17, y + 32, C2, y + 32, { c: K.purple, s: 7, w: 1.4 }) + tx((xL + C2) / 2 - 8, y + 48, 'R₂ = −20 cm', { z: 11, c: K.purple });
    b += tx(220, 214, '1/f = (n − 1)(1/R₁ − 1/R₂) = (1.5 − 1)(1/20 + 1/20)  →  f = +20 cm', { z: 12, b: 1 });
    b += tx(220, 234, 'Measured along the light: +.  Against the light: −.', { z: 11 }) + tx(220, 252, 'In water, use n = n(lens) / n(water).', { z: 11 });
    add('9:lensmaker', 440, 264, b, 'Lens maker\'s formula with the sign convention. R₁ belongs to the surface the light meets first. For an equiconvex glass lens the first centre lies along the light (+) and the second against it (−), so the two terms add.');
  })();
  (() => { /* 10: Huygens construction for refraction, geometry computed */
    const yS = 120, n = 1.5, i = rad(45), L = 190, Ax = 110, Cx = Ax + L, v1t = L * Math.sin(i), r2 = v1t / n, r = Math.asin(r2 / L);
    const d = [Math.sin(i), Math.cos(i)], Bx = Cx - v1t * d[0], By = yS - v1t * d[1], Ex = Ax + r2 * Math.sin(r), Ey = yS + r2 * Math.cos(r);
    let b = rc(10, yS, 420, 110, { f: '#e6f1fb', c: 'none' }) + ln(10, yS, 430, yS, { c: K.ink, w: 1.4 }) + tx(424, yS - 8, 'medium 1 (v₁)', { a: 'end', z: 10.5 }) + tx(424, yS + 18, 'medium 2 (v₂ < v₁)', { a: 'end', z: 10.5 });
    b += ln(Ax, yS, Bx, By, { c: K.blue, w: 2.4 }) + tx((Ax + Bx) / 2 - 10, (yS + By) / 2, 'AB', { z: 11, c: K.blue, a: 'end' });
    b += ar(Ax - 60 * d[0], yS - 60 * d[1], Ax, yS, { c: K.orange, s: 7 }) + ar(Bx - 40 * d[0], By - 40 * d[1], Cx, yS, { c: K.orange, s: 7 }) + tx((Bx + Cx) / 2 + 10, (By + yS) / 2, 'v₁t', { z: 11, a: 'start', i: 1 });
    b += arc(Ax, yS, r2, rad(-5), rad(-175), { c: K.gray, w: 1.2, d: '4 3' }) + ar(Ax, yS, Ex, Ey, { c: K.orange, s: 7 }) + tx(Ax + 4, yS + r2 + 14, 'wavelet radius v₂t', { z: 10.5, a: 'start' });
    b += ln(Cx, yS, Ex, Ey, { c: K.red, w: 2.4 }) + tx(Ex - 8, Ey + 8, 'E', { z: 11, a: 'end' }) + tx(Cx + 6, yS + 16, 'C', { z: 11, a: 'start' }) + tx(Ax - 6, yS - 6, 'A', { z: 11, a: 'end' }) + tx(Bx - 6, By - 2, 'B', { z: 11, a: 'end' });
    b += ln(Ax, yS - 60, Ax, yS + 90, { c: K.gray, w: 1, d: '3 3' }) + tx(Ax + 10, yS - 40, 'i', { i: 1, z: 12, a: 'start' }) + tx(Ax + 8, yS + 52, 'r', { i: 1, z: 12, a: 'start' });
    b += tx(220, 250, 'sin i / sin r = BC / AE = v₁ / v₂ = n   (Snell\'s law)', { z: 12.5, b: 1 });
    add('10:huygens', 440, 260, b, 'Refraction by Huygens\' construction (drawn for i = 45°, n = 1.5). While the edge B of the incident wavefront travels BC = v₁t, a wavelet from A spreads only v₂t into the slower medium. The tangent from C to that wavelet is the refracted wavefront CE, and the geometry gives Snell\'s law.');
  })();
  (() => { /* 11: de Broglie wavelength graphs */
    const ax = (x0, y0, xl, yl) => axes(x0, y0, 160, 140, xl, yl);
    let b = ax(40, 170, 'p', 'λ') + plot(p => 1 / p, 0.18, 1.6, p => 40 + p * 95, l => 170 - l * 26, { c: K.blue }) + tx(120, 46, 'λ = h/p', { z: 12.5, b: 1, c: K.blue });
    b += ax(260, 170, '1/√V', 'λ') + pl([[260, 170], [400, 50]], { c: K.red, w: 2.2 }) + tx(330, 46, 'λ = 1.227/√V nm', { z: 12, b: 1, c: K.red });
    b += tx(220, 206, 'Electron through 100 V:  λ = 1.227/√100 = 0.123 nm (X-ray range)', { z: 11.5 }) + tx(220, 224, 'Same kinetic energy: heavier particle → larger p → shorter λ  (λ = h/√(2mK))', { z: 11.5 });
    add('11:debroglie', 440, 236, b, 'The de Broglie wavelength is inversely proportional to momentum, so the λ–p graph is a hyperbola. For an electron accelerated through V volts, λ = 1.227/√V nm, a straight line against 1/√V.');
  })();
  (() => { /* 12: Bohr's postulates, standing wave orbit and a jump */
    const cx = 110, cy = 130, c45 = Math.SQRT1_2;
    let b = ci(cx, cy, 9, { f: K.red, c: 'none' }) + tx(cx, cy + 4, '+', { c: '#fff', z: 12, b: 1 });
    [[30, 1], [58, 2], [92, 3]].forEach(([r, n]) => { b += ci(cx, cy, r, { c: K.gray, w: 1.2, d: '4 3' }) + tx(cx + r * c45 + 4, cy + r * c45 + 10, 'n = ' + n, { z: 10, a: 'start' }); });
    b += dot(cx + 92 * c45, cy - 92 * c45, 5, K.blue) + ar(cx + 92 * c45, cy - 92 * c45, cx + 58 * c45 + 3, cy - 58 * c45 + 3, { c: K.blue, s: 7, w: 1.8 });
    let wv = `M${P(cx + 92 * c45 + 10)},${P(cy - 92 * c45 - 4)}`; for (let k = 0; k < 3; k++) wv += ' q6,-8 12,0 t12,0'; b += pa(wv, { c: K.orange, w: 1.8 }) + ar(cx + 92 * c45 + 82, cy - 92 * c45 - 4, cx + 92 * c45 + 92, cy - 92 * c45 - 4, { c: K.orange, s: 7 });
    b += tx(cx + 92 * c45 + 50, cy - 92 * c45 - 20, 'photon: hf = E₃ − E₂', { z: 10.5, c: K.orange });
    const ox = 340, oy = 130, R = 58; let d = ''; for (let k = 0; k <= 240; k++) { const t = 2 * Math.PI * k / 240, rr = R + 8 * Math.sin(4 * t); d += (k ? ' L' : 'M') + P(ox + rr * Math.cos(t)) + ',' + P(oy + rr * Math.sin(t)); }
    b += ci(ox, oy, R, { c: K.gray, w: 1, d: '3 3' }) + pa(d, { c: K.blue, w: 2 }) + tx(ox, oy + 4, 'n = 4', { z: 11, b: 1 }) + tx(ox, oy + 84, '2πr = nλ, so mvr = nh/2π', { z: 11.5, b: 1 });
    b += tx(16, 246, '1. Stable orbits: no radiation.   2. Only L = nh/2π is allowed.', { a: 'start', z: 11 }) + tx(16, 264, '3. Light only on a jump: hf = E(initial) − E(final).', { a: 'start', z: 11 });
    add('12:bohr-postulates', 440, 276, b, 'Bohr\'s three postulates. Electrons circle in allowed orbits without radiating; an orbit is allowed only if its angular momentum is a whole multiple of h/2π, which is the same as fitting a whole number of de Broglie wavelengths round it; and a photon is emitted or absorbed only when the electron jumps between orbits. Orbits not to scale.');
  })();
  root.SZFIG = { K, P, svg, ln, ar, dbl, pl, pg, pa, ci, rc, tx, lab, sb, sp, charge, dot, mid, res, cell, cap, meter, diode, coilH, acSrc, axes, plot, arc, rad, trace, head };
})(typeof window !== 'undefined' ? window : this);
