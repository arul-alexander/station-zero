/* Maths diagrams for the review notes. Drawn in code as SVG (sharp on any screen, offline), using the shared helpers from fig-phy.js.
   SZF['ch:leaf'] = [{ svg, cap }], chapters 301-313. Every curve is plotted from its equation; the worked numbers match the notes and cases. */
(function (root) {
  const G = root.SZFIG; if (!G) return;
  const F = root.SZF = root.SZF || {};
  const { K, P, svg, ln, ar, pl, pg, pa, ci, rc, tx, lab, sb, sp, axes, plot, arc, rad } = G;
  const add = (key, w, h, body, cap) => { (F[key] = F[key] || []).push({ svg: svg(w, h, body, cap), cap }); };
  const C = { ...K, acc: '#c2410c', pale: '#fff1e8', paleb: '#eaf2fb', paleg: '#e7f6ec' };
  const dot = (x, y, r = 3.2, c = K.ink) => ci(x, y, r, { f: c, c: 'none' });
  const open = (x, y, r = 3.6, c = K.ink) => ci(x, y, r, { f: '#fff', c, w: 1.6 });
  /* a graph frame: maps maths coordinates (x in [xa, xb], y in [ya, yb]) onto a box at (bx, by) of size w x h */
  function frame(bx, by, w, h, xa, xb, ya, yb) {
    const X = x => bx + (x - xa) / (xb - xa) * w, Y = y => by + h - (y - ya) / (yb - ya) * h;
    const ax = () => ar(X(xa), Y(0), X(xb), Y(0), { s: 7, w: 1.2 }) + ar(X(0), Y(ya), X(0), Y(yb), { s: 7, w: 1.2 });
    return { X, Y, ax };
  }
  const tickX = (f, v, s, o = {}) => ln(f.X(v), f.Y(0) - 3, f.X(v), f.Y(0) + 3, { w: 1 }) + tx(f.X(v), f.Y(0) + 15, s, { z: 11, c: o.c || K.gray });
  const tickY = (f, v, s, o = {}) => ln(f.X(0) - 3, f.Y(v), f.X(0) + 3, f.Y(v), { w: 1 }) + tx(f.X(0) - 6, f.Y(v) + 4, s, { z: 11, a: 'end', c: o.c || K.gray });

  /* ===== 301 Relations and functions: arrow diagrams for the four kinds of function ===== */
  (function () {
    let b = '';
    const panel = (x0, title, map, nA, nB) => {
      let s = tx(x0 + 60, 20, title, { b: 1, z: 12 });
      s += pa(`M${x0 + 14},40 h32 a10,10 0 0 1 10,10 v${nA * 26} a10,10 0 0 1 -10,10 h-32 a10,10 0 0 1 -10,-10 v-${nA * 26} a10,10 0 0 1 10,-10z`, { c: C.blue, w: 1.3 });
      s += pa(`M${x0 + 84},40 h32 a10,10 0 0 1 10,10 v${nB * 26} a10,10 0 0 1 -10,10 h-32 a10,10 0 0 1 -10,-10 v-${nB * 26} a10,10 0 0 1 10,-10z`, { c: C.acc, w: 1.3 });
      const ya = i => 62 + i * 26, yb = i => 62 + i * 26;
      for (let i = 0; i < nA; i++) s += dot(x0 + 30, ya(i), 3.4, C.blue);
      for (let j = 0; j < nB; j++) s += dot(x0 + 100, yb(j), 3.4, C.acc);
      map.forEach((j, i) => { s += ar(x0 + 34, ya(i), x0 + 95, yb(j), { s: 6, w: 1.2, c: K.ink }); });
      s += tx(x0 + 30, 52 + Math.max(nA, nB) * 26 + 34, 'A', { i: 1, c: C.blue }) + tx(x0 + 100, 52 + Math.max(nA, nB) * 26 + 34, 'B', { i: 1, c: C.acc });
      return s;
    };
    b += panel(10, 'one-one, not onto', [0, 1, 2], 3, 4);
    b += panel(160, 'onto, not one-one', [0, 0, 1, 2], 4, 3);
    b += panel(310, 'one-one and onto', [1, 2, 0], 3, 3);
    b += panel(460, 'neither', [0, 0, 2], 3, 3);
    add('301:function-types', 600, 210, b, 'One-one: no two arrows meet at the same point of B. Onto: every point of B gets an arrow. Bijective needs both, so A and B have the same number of elements.');
  })();

  /* ===== 302 Inverse trig: graphs with the principal value branch ===== */
  (function () {
    let b = '';
    const f1 = frame(20, 30, 170, 170, -1.4, 1.4, -1.9, 1.9);
    b += f1.ax() + plot(Math.asin, -1, 1, f1.X, f1.Y, { c: C.acc }) + dot(f1.X(-1), f1.Y(-Math.PI / 2)) + dot(f1.X(1), f1.Y(Math.PI / 2));
    b += tickX(f1, -1, '−1') + tickX(f1, 1, '1') + tickY(f1, Math.PI / 2, 'π/2') + tickY(f1, -Math.PI / 2, '−π/2') + tx(105, 20, 'y = sin⁻¹x', { b: 1 });
    const f2 = frame(225, 30, 170, 170, -1.4, 1.4, -0.4, 3.5);
    b += f2.ax() + plot(Math.acos, -1, 1, f2.X, f2.Y, { c: C.acc }) + dot(f2.X(-1), f2.Y(Math.PI)) + dot(f2.X(1), f2.Y(0));
    b += tickX(f2, -1, '−1') + tickX(f2, 1, '1') + tickY(f2, Math.PI, 'π') + tickY(f2, Math.PI / 2, 'π/2') + tx(310, 20, 'y = cos⁻¹x', { b: 1 });
    const f3 = frame(430, 30, 190, 170, -6, 6, -1.9, 1.9);
    b += f3.ax() + plot(Math.atan, -6, 6, f3.X, f3.Y, { c: C.acc }) + ln(f3.X(-6), f3.Y(Math.PI / 2), f3.X(6), f3.Y(Math.PI / 2), { d: '4 4', c: K.gray, w: 1 }) + ln(f3.X(-6), f3.Y(-Math.PI / 2), f3.X(6), f3.Y(-Math.PI / 2), { d: '4 4', c: K.gray, w: 1 });
    b += tickY(f3, Math.PI / 2, 'π/2') + tickY(f3, -Math.PI / 2, '−π/2') + tx(525, 20, 'y = tan⁻¹x', { b: 1 });
    b += tx(105, 228, 'domain [−1, 1], range [−π/2, π/2]', { z: 11 }) + tx(310, 228, 'domain [−1, 1], range [0, π]', { z: 11 }) + tx(525, 228, 'domain ℝ, range (−π/2, π/2)', { z: 11 });
    add('302:principal-value', 640, 240, b, 'Principal value branches. sin⁻¹ and tan⁻¹ give angles around zero; cos⁻¹ gives angles from 0 to π, which is why cos⁻¹(−x) = π − cos⁻¹x. tan⁻¹ never reaches ±π/2 (dashed lines).');
  })();

  /* ===== 304 Determinants: area of a triangle ===== */
  (function () {
    const f = frame(40, 20, 300, 220, -0.6, 6.5, -0.6, 5.2); let b = f.ax();
    for (let i = 1; i <= 6; i++) b += ln(f.X(i), f.Y(-0.1), f.X(i), f.Y(5), { c: K.light, w: 0.8 });
    for (let j = 1; j <= 5; j++) b += ln(f.X(-0.1), f.Y(j), f.X(6.3), f.Y(j), { c: K.light, w: 0.8 });
    const T = [[1, 1], [5, 2], [2, 4]];
    b += pg(T.map(([x, y]) => [f.X(x), f.Y(y)]), { f: C.pale, c: C.acc, w: 1.8 });
    b += T.map(([x, y]) => dot(f.X(x), f.Y(y), 3.6, C.acc) + lab(f.X(x) + (x === 5 ? 26 : -20), f.Y(y) - 6, `(${x}, ${y})`, { z: 12 })).join('');
    b += tx(360, 70, 'Area = ½ |det|', { a: 'start', b: 1 }) + tx(360, 98, '| 1  1  1 |', { a: 'start' }) + tx(360, 118, '| 5  2  1 |', { a: 'start' }) + tx(360, 138, '| 2  4  1 |', { a: 'start' });
    b += tx(360, 168, '= ½ |1(2 − 4) − 1(5 − 2) + 1(20 − 4)|', { a: 'start', z: 12 }) + tx(360, 190, '= ½ × 11 = 5.5 square units', { a: 'start', z: 12, c: C.acc, b: 1 });
    b += tx(360, 222, 'det = 0 means the points are collinear', { a: 'start', z: 11, c: K.gray });
    add('304:area', 620, 250, b, 'Area of a triangle from the determinant of its vertices, with a column of 1s. Take the absolute value: the sign only shows the order of the vertices.');
  })();

  /* ===== 305 Continuity: a jump, a removable gap and a corner ===== */
  (function () {
    let b = '';
    const f1 = frame(20, 30, 170, 150, -0.3, 4, -0.3, 4);
    b += f1.ax() + plot(x => x, 0, 2, f1.X, f1.Y, { c: C.blue }) + plot(x => x + 1.3, 2, 2.65, f1.X, f1.Y, { c: C.blue }) + dot(f1.X(2), f1.Y(2), 3.6, C.blue) + open(f1.X(2), f1.Y(3.3), 3.6, C.blue) + tickX(f1, 2, 'a');
    b += tx(105, 20, 'jump: LHL ≠ RHL', { b: 1, z: 12 }) + tx(105, 206, 'not continuous at a', { z: 11, c: C.red });
    const f2 = frame(225, 30, 170, 150, -0.3, 4, -0.3, 4);
    b += f2.ax() + plot(x => 0.25 * x * x + 0.6, 0, 3.6, f2.X, f2.Y, { c: C.blue }) + open(f2.X(2), f2.Y(1.6), 3.6, C.blue) + dot(f2.X(2), f2.Y(3), 3.6, C.blue) + tickX(f2, 2, 'a');
    b += tx(310, 20, 'limit exists but ≠ f(a)', { b: 1, z: 12 }) + tx(310, 206, 'not continuous at a', { z: 11, c: C.red });
    const f3 = frame(430, 30, 170, 150, -2.2, 2.2, -0.3, 2.4);
    b += f3.ax() + plot(Math.abs, -2, 2, f3.X, f3.Y, { c: C.green }) + dot(f3.X(0), f3.Y(0), 3.6, C.green);
    b += tx(515, 20, 'y = |x|: a corner', { b: 1, z: 12 }) + tx(515, 206, 'continuous, not differentiable at 0', { z: 11, c: C.green });
    add('305:continuity', 640, 220, b, 'f is continuous at a when LHL = RHL = f(a). A jump or a hole breaks continuity. A corner keeps continuity but the left slope (−1) and right slope (+1) differ, so there is no derivative there.');
  })();

  /* ===== 306 Application of derivatives ===== */
  (function () {
    // increasing and decreasing: f(t) = t³ − 6t² + 9t + 15 on [0, 5]
    const f = x => x ** 3 - 6 * x * x + 9 * x + 15;
    const g = frame(50, 20, 330, 210, -0.4, 5.4, 8, 38); let b = '';
    b += ar(g.X(-0.4), g.Y(10), g.X(5.4), g.Y(10), { s: 7, w: 1.2 }) + ar(g.X(0), g.Y(8), g.X(0), g.Y(38), { s: 7, w: 1.2 });
    b += rc(g.X(1), g.Y(38), g.X(3) - g.X(1), g.Y(8) - g.Y(38), { f: '#fde8ea', c: 'none' });
    b += plot(f, 0, 1, g.X, g.Y, { c: C.green, w: 2.6 }) + plot(f, 1, 3, g.X, g.Y, { c: C.red, w: 2.6 }) + plot(f, 3, 5, g.X, g.Y, { c: C.green, w: 2.6 });
    b += dot(g.X(1), g.Y(19), 4, C.acc) + dot(g.X(3), g.Y(15), 4, C.acc) + lab(g.X(1), g.Y(19) - 10, 'local max (1, 19)', { z: 11 }) + lab(g.X(3) + 8, g.Y(15) + 22, 'local min (3, 15)', { z: 11 });
    [1, 2, 3, 4, 5].forEach(v => { b += ln(g.X(v), g.Y(10) - 3, g.X(v), g.Y(10) + 3, { w: 1 }) + tx(g.X(v), g.Y(10) + 15, String(v), { z: 11, c: K.gray }); });
    b += tx(g.X(0.5), g.Y(37), 'f′ > 0', { z: 12, c: C.green, b: 1 }) + tx(g.X(2), g.Y(37), 'f′ < 0', { z: 12, c: C.red, b: 1 }) + tx(g.X(4.3), g.Y(37), 'f′ > 0', { z: 12, c: C.green, b: 1 });
    b += tx(400, 60, 'f(t) = t³ − 6t² + 9t + 15', { a: 'start', b: 1 }) + tx(400, 86, 'f′(t) = 3(t − 1)(t − 3)', { a: 'start' });
    b += tx(400, 118, 'sign of f′:', { a: 'start', z: 12 }) + tx(400, 140, '  +   on (0, 1): rising', { a: 'start', z: 12, c: C.green }) + tx(400, 160, '  −   on (1, 3): falling', { a: 'start', z: 12, c: C.red }) + tx(400, 180, '  +   on (3, 5): rising', { a: 'start', z: 12, c: C.green });
    add('306:increasing', 640, 250, b, 'The sign of f′ decides rising or falling. Find where f′ = 0, split the line at those points, and test the sign in each part.');
    // maxima and minima: the open box V(x) = x(18 − 2x)²
    const V = x => x * (18 - 2 * x) ** 2, h = frame(60, 20, 330, 200, -0.5, 9.6, -40, 500);
    let c = h.ax() + plot(V, 0, 9, h.X, h.Y, { c: C.acc, w: 2.4 }) + ln(h.X(3), h.Y(0), h.X(3), h.Y(432), { d: '4 4', c: K.gray, w: 1 }) + dot(h.X(3), h.Y(432), 4, C.acc);
    c += lab(h.X(3) + 50, h.Y(432) + 4, 'V(3) = 432', { z: 12 }) + tickX(h, 3, '3') + tickX(h, 9, '9') + tx(h.X(9.4), h.Y(0) - 8, 'x', { i: 1 }) + tx(h.X(0) + 12, h.Y(500) + 8, 'V', { i: 1 });
    c += pa(`M${h.X(1.6)},${h.Y(380)} l26,-12`, { c: C.green, w: 1.6 }) + pa(`M${h.X(4.3)},${h.Y(370)} l26,12`, { c: C.red, w: 1.6 });
    c += tx(410, 60, 'V(x) = x(18 − 2x)², 0 < x < 9', { a: 'start', b: 1, z: 12 }) + tx(410, 88, 'V′(x) = (18 − 2x)(18 − 6x)', { a: 'start', z: 12 }) + tx(410, 112, 'V′ = 0 at x = 3 (x = 9 is excluded)', { a: 'start', z: 12 });
    c += tx(410, 136, 'V′ changes + to −  ⇒  maximum', { a: 'start', z: 12 }) + tx(410, 160, 'or V″(3) = −72 < 0  ⇒  maximum', { a: 'start', z: 12 }) + tx(410, 196, 'Second derivative test:', { a: 'start', z: 11, c: K.gray }) + tx(410, 214, 'f″ < 0 max,  f″ > 0 min,  f″ = 0 no verdict', { a: 'start', z: 11, c: K.gray });
    add('306:maxima-minima', 660, 240, c, 'The open box from an 18 cm sheet. The volume rises while V′ > 0, peaks where V′ = 0, then falls. Both tests agree: x = 3 cm gives the largest volume, 432 cm³.');
    // absolute extrema on a closed interval
    const q = x => x ** 3 - 3 * x, k = frame(60, 20, 300, 200, -2.5, 2.8, -3.4, 9.4);
    let d = k.ax() + plot(q, -2, 2.5, k.X, k.Y, { c: C.blue, w: 2.4 }) + ln(k.X(-2), k.Y(-3.4), k.X(-2), k.Y(9.4), { c: K.light, w: 1 }) + ln(k.X(2.5), k.Y(-3.4), k.X(2.5), k.Y(9.4), { c: K.light, w: 1 });
    d += dot(k.X(-1), k.Y(2), 3.6) + dot(k.X(1), k.Y(-2), 3.6) + dot(k.X(-2), k.Y(-2), 3.6) + dot(k.X(2.5), k.Y(q(2.5)), 4, C.acc);
    d += lab(k.X(-1), k.Y(2) - 9, 'f(−1) = 2', { z: 11 }) + lab(k.X(1) + 4, k.Y(-2) + 20, 'f(1) = −2', { z: 11 }) + lab(k.X(-2) + 6, k.Y(-2) + 20, 'f(−2) = −2', { z: 11 }) + lab(k.X(2.5) - 52, k.Y(q(2.5)) + 4, 'f(2.5) = 8.125', { z: 11, c: C.acc });
    d += tx(390, 60, 'f(x) = x³ − 3x on [−2, 2.5]', { a: 'start', b: 1, z: 12 }) + tx(390, 88, '1. Critical points: f′ = 0 at x = ±1', { a: 'start', z: 12 }) + tx(390, 110, '2. Add the end points −2 and 2.5', { a: 'start', z: 12 }) + tx(390, 132, '3. Compare f at all four points', { a: 'start', z: 12 });
    d += tx(390, 164, 'absolute max 8.125 at x = 2.5', { a: 'start', z: 12, c: C.acc, b: 1 }) + tx(390, 186, 'absolute min −2 at x = −2 and x = 1', { a: 'start', z: 12, b: 1 });
    add('306:absolute-extrema', 640, 240, d, 'On a closed interval the absolute maximum or minimum can sit at an end point, not only where f′ = 0. Always list the end points too.');
  })();

  /* ===== 307 Integrals: area meaning and odd/even symmetry ===== */
  (function () {
    const v = t => 3 * t * t + 2 * t, f = frame(50, 20, 260, 200, -0.3, 2.5, -1, 22); let b = f.ax();
    const pts = []; for (let i = 0; i <= 60; i++) { const t = 2 * i / 60; pts.push([f.X(t), f.Y(v(t))]); }
    b += pg([[f.X(0), f.Y(0)], ...pts, [f.X(2), f.Y(0)]], { f: C.pale, c: 'none' }) + plot(v, 0, 2.2, f.X, f.Y, { c: C.acc, w: 2.4 }) + tickX(f, 2, '2') + tickY(f, 16, '16');
    b += tx(f.X(1.2), f.Y(4), 'area = 12', { b: 1, c: C.acc }) + tx(f.X(0.15), f.Y(19), 'v = 3t² + 2t', { a: 'start', z: 12, c: C.acc });
    b += tx(340, 56, '∫₀² (3t² + 2t) dt = [t³ + t²]₀²', { a: 'start', z: 12 }) + tx(340, 80, '= (8 + 4) − 0 = 12', { a: 'start', z: 12, c: C.acc, b: 1 });
    b += tx(340, 112, 'Area under a speed–time graph', { a: 'start', z: 12 }) + tx(340, 132, 'is the distance covered.', { a: 'start', z: 12 });
    b += tx(340, 164, 'F(b) − F(a): the constant C', { a: 'start', z: 11, c: K.gray }) + tx(340, 182, 'cancels, so leave it out.', { a: 'start', z: 11, c: K.gray });
    add('307:definite', 620, 240, b, 'A definite integral is a number: the signed area between the curve and the x-axis from a to b, found as F(b) − F(a).');
    let c = '';
    const g1 = frame(30, 30, 250, 160, -2.2, 2.2, -2.8, 2.8);
    const odd = x => x ** 3 / 3, p1 = [], p2 = [];
    for (let i = 0; i <= 40; i++) { const x = -2 + 2 * i / 40; p1.push([g1.X(x), g1.Y(odd(x))]); } for (let i = 0; i <= 40; i++) { const x = 2 * i / 40; p2.push([g1.X(x), g1.Y(odd(x))]); }
    c += pg([[g1.X(-2), g1.Y(0)], ...p1], { f: '#fde8ea', c: 'none' }) + pg([...p2, [g1.X(2), g1.Y(0)]], { f: C.paleg, c: 'none' }) + g1.ax() + plot(odd, -2.1, 2.1, g1.X, g1.Y, { c: C.blue, w: 2.2 });
    c += tx(155, 20, 'odd: f(−x) = −f(x)', { b: 1, z: 12 }) + tx(g1.X(-1.2), g1.Y(-0.5), '−', { c: C.red, z: 18, b: 1 }) + tx(g1.X(1.2), g1.Y(0.5) + 6, '+', { c: C.green, z: 18, b: 1 }) + tx(155, 214, '∫₋ₐᵃ f dx = 0', { b: 1, c: C.acc });
    const g2 = frame(340, 30, 250, 160, -2.2, 2.2, -0.4, 4.6), even = x => x * x, p3 = [];
    for (let i = 0; i <= 80; i++) { const x = -2 + 4 * i / 80; p3.push([g2.X(x), g2.Y(even(x))]); }
    c += pg([[g2.X(-2), g2.Y(0)], ...p3, [g2.X(2), g2.Y(0)]], { f: C.paleg, c: 'none' }) + g2.ax() + plot(even, -2.1, 2.1, g2.X, g2.Y, { c: C.blue, w: 2.2 });
    c += tx(465, 20, 'even: f(−x) = f(x)', { b: 1, z: 12 }) + tx(465, 214, '∫₋ₐᵃ f dx = 2∫₀ᵃ f dx', { b: 1, c: C.acc });
    add('307:properties', 620, 230, c, 'Check odd or even before integrating over [−a, a]. Odd functions cancel to 0; even functions give twice the area on [0, a]. Another key property: ∫₀ᵃ f(x) dx = ∫₀ᵃ f(a − x) dx.');
  })();

  /* ===== 308 Area under curves: parabola and ellipse ===== */
  (function () {
    let b = '';
    const f = frame(30, 30, 250, 200, -0.4, 2.2, -3.2, 3.2), pu = [], pd = [];
    for (let i = 0; i <= 50; i++) { const x = i / 50; pu.push([f.X(x), f.Y(2 * Math.sqrt(x))]); pd.unshift([f.X(x), f.Y(-2 * Math.sqrt(x))]); }
    b += pg([...pu, ...pd], { f: C.pale, c: 'none' }) + f.ax() + plot(x => 2 * Math.sqrt(x), 0, 2, f.X, f.Y, { c: C.acc, w: 2.2 }) + plot(x => -2 * Math.sqrt(x), 0, 2, f.X, f.Y, { c: C.acc, w: 2.2 });
    b += ln(f.X(1), f.Y(-3), f.X(1), f.Y(3), { c: C.blue, w: 1.6 }) + tx(f.X(1) + 6, f.Y(2.9), 'x = 1', { a: 'start', z: 11, c: C.blue }) + tx(f.X(1.9), f.Y(2 * Math.sqrt(1.9)) - 8, 'y² = 4x', { z: 11 });
    b += rc(f.X(0.55), f.Y(2 * Math.sqrt(0.55)), f.X(0.6) - f.X(0.55), f.Y(0) - f.Y(2 * Math.sqrt(0.55)), { f: C.acc, c: 'none', o: 0.5 });
    b += tx(155, 20, 'area = 2∫₀¹ 2√x dx = 8/3', { b: 1, z: 12 });
    const e = frame(330, 30, 280, 200, -5, 5, -3.6, 3.6), pq = [];
    for (let i = 0; i <= 50; i++) { const x = 4 * i / 50; pq.push([e.X(x), e.Y(0.75 * Math.sqrt(16 - x * x))]); }
    b += pg([[e.X(0), e.Y(0)], ...pq], { f: C.pale, c: 'none' }) + e.ax() + plot(x => 0.75 * Math.sqrt(Math.max(0, 16 - x * x)), -4, 4, e.X, e.Y, { c: C.acc, w: 2.2 }, 200) + plot(x => -0.75 * Math.sqrt(Math.max(0, 16 - x * x)), -4, 4, e.X, e.Y, { c: C.acc, w: 2.2 }, 200);
    b += tx(e.X(4) + 8, e.Y(0) + 16, '4', { z: 11, c: K.gray }) + tx(e.X(0) - 8, e.Y(3) - 6, '3', { z: 11, c: K.gray }) + tx(470, 20, 'x²/16 + y²/9 = 1', { b: 1, z: 12 }) + tx(e.X(1.6), e.Y(1), '3π', { b: 1, c: C.acc });
    b += tx(470, 250, 'whole ellipse = 4 × 3π = 12π = πab', { z: 12 });
    add('308:area-curve', 640, 262, b, 'Shade the region first, then use symmetry. A thin strip of height y and width dx has area y dx; adding the strips from a to b gives ∫ y dx. For y² = 4x the region is symmetric about the x-axis, so double the upper half.');
  })();

  /* ===== 309 Differential equations: a family of solution curves ===== */
  (function () {
    const f = frame(50, 20, 300, 200, -0.3, 3.2, -0.3, 8.5); let b = f.ax();
    [0.5, 1, 1.5, 2, 3].forEach((Cc, i) => { b += plot(t => Cc * Math.exp(0.6 * t), 0, 3.1, f.X, f.Y, { c: i === 2 ? C.acc : '#a7b4c2', w: i === 2 ? 2.6 : 1.4 }); });
    b += dot(f.X(0), f.Y(1.5), 4, C.acc) + lab(f.X(0) + 52, f.Y(1.5) + 4, 'P(0) = 1.5', { z: 11, c: C.acc });
    b += tx(f.X(3.1), f.Y(0) + 18, 't', { i: 1 }) + tx(f.X(0) - 14, f.Y(8.3), 'P', { i: 1 });
    b += tx(380, 56, 'dP/dt = kP', { a: 'start', b: 1 }) + tx(380, 82, 'dP/P = k dt', { a: 'start', z: 12 }) + tx(380, 104, 'log|P| = kt + c', { a: 'start', z: 12 }) + tx(380, 126, 'P = C e^(kt)', { a: 'start', z: 12, b: 1 });
    b += tx(380, 160, 'General solution: one curve', { a: 'start', z: 12 }) + tx(380, 178, 'for each value of C.', { a: 'start', z: 12 }) + tx(380, 204, 'A condition such as P(0) picks', { a: 'start', z: 12, c: C.acc }) + tx(380, 222, 'one curve: the particular solution.', { a: 'start', z: 12, c: C.acc });
    add('309:separable', 640, 240, b, 'Separate the variables, integrate both sides, then use the given condition to find the constant. The general solution is a whole family of curves; the initial condition picks one.');
  })();

  /* ===== 310 Vectors: components, projection, cross product ===== */
  (function () {
    const O = [150, 170], ux = [-0.62, 0.42], uy = [1, 0], uz = [0, -1], s = 26;
    const at = (x, y, z) => [O[0] + s * (x * ux[0] + y * uy[0] + z * uz[0]), O[1] + s * (x * ux[1] + y * uy[1] + z * uz[1])];
    let b = '';
    const axis = (p, l) => { const [x, y] = at(...p); return ar(O[0], O[1], x, y, { s: 7, w: 1.2, c: K.gray }) + tx(x + (l === 'x' ? -8 : 10), y + (l === 'z' ? -4 : 12), l, { i: 1, c: K.gray }); };
    b += axis([4.5, 0, 0], 'x') + axis([0, 4.5, 0], 'y') + axis([0, 0, 4.5], 'z');
    const P0 = at(2, 3, 0), P1 = at(2, 3, 4), A0 = at(2, 0, 0);
    b += pl([O, A0, P0], { d: '4 3', c: K.gray, w: 1 }) + ln(P0[0], P0[1], P1[0], P1[1], { d: '4 3', c: K.gray, w: 1 });
    b += ar(O[0], O[1], P1[0], P1[1], { c: C.acc, w: 2.4 }) + dot(P1[0], P1[1], 3.4, C.acc) + lab(P1[0] + 50, P1[1] - 4, 'P(2, 3, 4)', { z: 12 });
    b += tx(340, 60, 'r = 2i + 3j + 4k', { a: 'start', b: 1 }) + tx(340, 86, '|r| = √(4 + 9 + 16) = √29', { a: 'start', z: 12 });
    b += tx(340, 118, 'unit vector: r / |r|', { a: 'start', z: 12 }) + tx(340, 140, '= (2i + 3j + 4k) / √29', { a: 'start', z: 12, c: C.acc });
    b += tx(340, 172, 'direction ratios 2, 3, 4', { a: 'start', z: 12 }) + tx(340, 194, 'direction cosines 2/√29, 3/√29, 4/√29', { a: 'start', z: 12 });
    add('310:basics', 640, 230, b, 'A position vector is the sum of its steps along the axes: 2 along x, 3 along y, 4 along z. Its length is the square root of the sum of the squares; dividing by the length gives the unit vector.');
    let c = '';
    const o = [40, 190];
    const A = [o[0] + 260, o[1] - 120], B = [o[0] + 300, o[1]];
    c += ar(o[0], o[1], A[0], A[1], { c: C.acc, w: 2.4 }) + ar(o[0], o[1], B[0], B[1], { c: C.blue, w: 2.4 });
    c += ln(A[0], A[1], A[0], o[1], { d: '4 3', c: K.gray, w: 1.2 }) + rc(A[0] - 9, o[1] - 9, 9, 9, { c: K.gray, w: 1 }) + ln(o[0], o[1] + 12, A[0], o[1] + 12, { c: C.green, w: 2.4 });
    c += tx(o[0] + 120, o[1] - 75, 'a', { b: 1, c: C.acc, z: 15 }) + tx(B[0] - 10, o[1] - 10, 'b', { b: 1, c: C.blue, z: 15 }) + tx((o[0] + A[0]) / 2, o[1] + 30, 'projection of a on b = (a · b)/|b|', { z: 12, c: C.green });
    c += arc(o[0], o[1], 40, 0, Math.atan2(120, 260), { c: K.ink }) + tx(o[0] + 52, o[1] - 8, 'θ', { i: 1 });
    c += tx(380, 50, 'a · b = |a||b| cos θ', { a: 'start', b: 1 }) + tx(380, 76, '= a₁b₁ + a₂b₂ + a₃b₃', { a: 'start', z: 12 }) + tx(380, 108, 'a · b = 0  ⇔  a ⟂ b', { a: 'start', z: 12 }) + tx(380, 132, 'cos θ = (a · b)/(|a||b|)', { a: 'start', z: 12 });
    c += tx(380, 166, 'Drone case: a = 2i + 3j + 6k, b = i − 2j + 2k', { a: 'start', z: 11, c: K.gray }) + tx(380, 184, 'a · b = 8, |b| = 3, projection 8/3', { a: 'start', z: 11, c: K.gray });
    add('310:dot', 660, 230, c, 'The dot product measures how much one vector points along another. Its sign tells you whether the angle is acute (positive), right (zero) or obtuse (negative).');
    let d = '';
    const p0 = [60, 190], pa1 = [260, 190], pb1 = [140, 100];
    d += pg([p0, pa1, [pa1[0] + pb1[0] - p0[0], pa1[1] + pb1[1] - p0[1]], pb1], { f: C.pale, c: C.acc, w: 1 }) + pg([p0, pa1, pb1], { f: C.acc, o: 0.18 });
    d += ar(p0[0], p0[1], pa1[0], pa1[1], { c: C.blue, w: 2.4 }) + ar(p0[0], p0[1], pb1[0], pb1[1], { c: C.blue, w: 2.4 }) + ar(p0[0], p0[1], p0[0], 30, { c: C.green, w: 2.4 });
    d += tx(160, 210, 'a', { b: 1, c: C.blue, z: 15 }) + tx(88, 140, 'b', { b: 1, c: C.blue, z: 15 }) + tx(p0[0] + 10, 40, 'a × b', { a: 'start', b: 1, c: C.green });
    d += tx(380, 50, '|a × b| = |a||b| sin θ', { a: 'start', b: 1 }) + tx(380, 76, '= area of the parallelogram', { a: 'start', z: 12 }) + tx(380, 98, 'triangle on a and b: ½|a × b|', { a: 'start', z: 12 });
    d += tx(380, 130, 'a × b is perpendicular to both', { a: 'start', z: 12 }) + tx(380, 152, 'b × a = −(a × b)', { a: 'start', z: 12 }) + tx(380, 174, 'a × b = 0  ⇔  a ∥ b', { a: 'start', z: 12 });
    add('310:cross', 660, 220, d, 'The cross product gives a vector at right angles to both a and b (right hand rule). Its length is the parallelogram area, which is why triangle areas use ½|a × b|.');
  })();

  /* ===== 311 Three dimensional geometry ===== */
  (function () {
    let b = '';
    const l1 = [[40, 60], [330, 110]], l2 = [[60, 210], [320, 150]];
    b += ln(...l1[0], ...l1[1], { c: C.blue, w: 2.2 }) + ln(...l2[0], ...l2[1], { c: C.acc, w: 2.2, d: '0' });
    const P = [200, 87.6], Q = [200, 210 - 60 * 140 / 260];
    b += ln(P[0], P[1], Q[0], Q[1], { c: C.green, w: 2.2, d: '5 4' }) + dot(...P, 3.4, C.green) + dot(...Q, 3.4, C.green);
    b += tx(340, 112, 'L₁: r = a₁ + λb₁', { a: 'start', z: 12, c: C.blue }) + tx(330, 152, 'L₂: r = a₂ + μb₂', { a: 'start', z: 12, c: C.acc }) + lab(240, 134, 'shortest distance', { z: 11, c: C.green });
    b += tx(20, 26, 'd = |(a₂ − a₁) · (b₁ × b₂)| / |b₁ × b₂|', { a: 'start', b: 1, z: 13 });
    b += tx(20, 246, 'Parallel lines (b₁ ∥ b₂): d = |b × (a₂ − a₁)| / |b|.  d = 0 means the lines meet.', { a: 'start', z: 11, c: K.gray });
    add('311:shortest-distance', 520, 256, b, 'Skew lines are neither parallel nor meeting. The shortest distance runs along the common perpendicular, whose direction is b₁ × b₂; project a₂ − a₁ onto it.');
    let c = '';
    const O = [120, 170], s = 28, at = (x, y, z) => [O[0] + s * (-0.62 * x + y), O[1] + s * (0.42 * x - z)];
    const ax = (p, l) => { const [x, y] = at(...p); return ar(O[0], O[1], x, y, { s: 7, w: 1.2, c: K.gray }) + tx(x + (l === 'x' ? -8 : 10), y + (l === 'z' ? -4 : 12), l, { i: 1, c: K.gray }); };
    c += ax([4, 0, 0], 'x') + ax([0, 4.5, 0], 'y') + ax([0, 0, 4.5], 'z');
    const T = at(1.5, 2.5, 3); c += ar(O[0], O[1], T[0], T[1], { c: C.acc, w: 2.4 });
    c += tx(O[0] + 40, O[1] - 46, 'γ', { i: 1, c: C.green, z: 14 }) + tx(O[0] + 44, O[1] - 10, 'β', { i: 1, c: C.green, z: 14 }) + tx(O[0] - 24, O[1] + 4, 'α', { i: 1, c: C.green, z: 14 });
    c += tx(280, 46, 'l = cos α, m = cos β, n = cos γ', { a: 'start', b: 1, z: 12 }) + tx(280, 72, 'l² + m² + n² = 1', { a: 'start', z: 12 }) + tx(280, 98, 'direction ratios a, b, c ∝ l, m, n', { a: 'start', z: 12 });
    c += tx(280, 124, 'l = a/√(a² + b² + c²), and so on', { a: 'start', z: 12 }) + tx(280, 158, 'angle between lines:', { a: 'start', z: 12 }) + tx(280, 178, 'cos θ = |b₁ · b₂| / (|b₁||b₂|)', { a: 'start', z: 12, c: C.acc });
    add('311:direction', 560, 220, c, 'Direction cosines are the cosines of the angles a line makes with the three axes. Their squares add to 1; direction ratios are any numbers in the same proportion.');
  })();

  /* ===== 312 Linear programming: feasible region of the workshop case ===== */
  (function () {
    const f = frame(50, 20, 300, 230, -0.6, 9.4, -0.8, 13); let b = '';
    b += pg([[f.X(0), f.Y(0)], [f.X(4), f.Y(0)], [f.X(2), f.Y(6)], [f.X(0), f.Y(8)]], { f: C.pale, c: C.acc, w: 1.4 }) + f.ax();
    b += ln(f.X(0), f.Y(8), f.X(8.6), f.Y(-0.6), { c: C.blue, w: 1.6 }) + ln(f.X(0), f.Y(12), f.X(4.2), f.Y(-0.6), { c: C.green, w: 1.6 });
    b += lab(f.X(7.2), f.Y(1.8), 'x + y = 8', { z: 11, c: C.blue }) + lab(f.X(1.2), f.Y(10.6), '3x + y = 12', { z: 11, c: C.green }) + tx(f.X(1.2), f.Y(3), 'feasible', { z: 12, c: C.acc, b: 1 });
    [[0, 0, '(0, 0): 0'], [4, 0, '(4, 0): 120'], [2, 6, '(2, 6): 180'], [0, 8, '(0, 8): 160']].forEach(([x, y, s], i) => { b += dot(f.X(x), f.Y(y), 4, C.acc) + lab(f.X(x) + (i === 2 ? 50 : i === 3 ? 44 : i === 1 ? 4 : 30), f.Y(y) + (i < 2 ? -8 : 4), s, { z: 11 }); });
    b += tx(380, 54, 'Max Z = 30x + 20y', { a: 'start', b: 1 }) + tx(380, 80, 'x + y ≤ 8,  3x + y ≤ 12,  x, y ≥ 0', { a: 'start', z: 12 });
    b += tx(380, 112, '1. Shade each inequality', { a: 'start', z: 12 }) + tx(380, 134, '2. List the corner points', { a: 'start', z: 12 }) + tx(380, 156, '3. Evaluate Z at every corner', { a: 'start', z: 12 }) + tx(380, 178, 'Max Z = 180 at (2, 6)', { a: 'start', z: 12, c: C.acc, b: 1 });
    b += tx(380, 212, 'Unbounded region: check the open half', { a: 'start', z: 11, c: K.gray }) + tx(380, 230, 'plane Z > M (or Z < m) has no common point.', { a: 'start', z: 11, c: K.gray });
    add('312:corner-point', 660, 270, b, 'The optimum of a linear objective lies at a corner of the feasible region. If two corners tie, every point on the edge between them is optimal.');
  })();

  /* ===== 313 Probability: Venn, tree for Bayes, distribution ===== */
  (function () {
    let b = '';
    b += rc(20, 30, 300, 170, { c: K.gray, rx: 6 }) + ci(130, 115, 62, { f: C.blue, c: C.blue, w: 1.4 }).replace('fill="' + C.blue + '"', `fill="${C.blue}" fill-opacity="0.15"`) + ci(210, 115, 62, { f: C.acc, c: C.acc, w: 1.4 }).replace('fill="' + C.acc + '"', `fill="${C.acc}" fill-opacity="0.15"`);
    b += tx(95, 120, 'E', { b: 1, c: C.blue, z: 15 }) + tx(245, 120, 'F', { b: 1, c: C.acc, z: 15 }) + tx(170, 120, 'E ∩ F', { z: 12, b: 1 }) + tx(36, 50, 'S', { i: 1, c: K.gray });
    b += tx(350, 60, 'P(E | F) = P(E ∩ F) / P(F)', { a: 'start', b: 1, z: 13 }) + tx(350, 86, 'F becomes the new sample space:', { a: 'start', z: 12 }) + tx(350, 106, 'only the part of E inside F counts.', { a: 'start', z: 12 });
    b += tx(350, 140, 'Multiplication rule:', { a: 'start', z: 12 }) + tx(350, 160, 'P(E ∩ F) = P(F) P(E | F)', { a: 'start', z: 12, c: C.acc }) + tx(350, 186, 'Independent: P(E | F) = P(E)', { a: 'start', z: 12 });
    add('313:conditional', 640, 220, b, 'Conditional probability shrinks the sample space to F. Independent events are the special case where knowing F does not change the chance of E.');
    let c = '';
    const r = [40, 130], a = [200, 70], bb = [200, 190];
    c += ln(...r, ...a, { c: C.blue, w: 1.8 }) + ln(...r, ...bb, { c: C.blue, w: 1.8 }) + dot(...r, 4);
    c += lab(110, 88, '0.6', { z: 12, c: C.blue }) + lab(110, 178, '0.4', { z: 12, c: C.blue }) + tx(a[0] + 14, a[1] + 5, 'A', { b: 1, a: 'start' }) + tx(bb[0] + 14, bb[1] + 5, 'B', { b: 1, a: 'start' });
    const leaf = (p, dy, s, col) => ln(p[0] + 30, p[1], p[0] + 150, p[1] + dy, { c: col, w: 1.6 }) + tx(p[0] + 156, p[1] + dy + 4, s, { a: 'start', z: 12, c: col });
    c += leaf(a, -30, 'D: 0.6 × 0.02 = 0.012', C.red) + leaf(a, 30, 'not D', K.gray) + leaf(bb, -30, 'D: 0.4 × 0.05 = 0.020', C.red) + leaf(bb, 30, 'not D', K.gray);
    c += lab(a[0] + 82, a[1] - 22, '0.02', { z: 11 }) + lab(bb[0] + 82, bb[1] - 22, '0.05', { z: 11 });
    c += tx(20, 260, 'P(D) = 0.012 + 0.020 = 0.032', { a: 'start', b: 1, z: 13, c: C.acc }) + tx(320, 260, 'P(A | D) = 0.012 / 0.032 = 3/8', { a: 'start', b: 1, z: 13, c: C.acc });
    add('313:bayes', 600, 280, c, 'Bayes with a tree: multiply along each branch, add the branches that end in D for P(D), then divide the branch you want by P(D).');
    const g = frame(50, 14, 260, 170, 0, 5, 0, 0.5); let d = '';
    d += ar(g.X(0), g.Y(0), g.X(5), g.Y(0), { s: 7, w: 1.2 }) + ar(g.X(0), g.Y(0), g.X(0), g.Y(0.5), { s: 7, w: 1.2 });
    [1, 2, 3, 4].forEach(x => { const p = x / 10; d += rc(g.X(x) - 14, g.Y(p), 28, g.Y(0) - g.Y(p), { f: C.acc, c: 'none', o: 0.75 }) + tx(g.X(x), g.Y(0) + 16, String(x), { z: 12 }) + tx(g.X(x), g.Y(p) - 6, `${x}/10`, { z: 11 }); });
    d += pg([[g.X(3), g.Y(0) + 22], [g.X(3) - 6, g.Y(0) + 32], [g.X(3) + 6, g.Y(0) + 32]], { f: C.blue }) + tx(g.X(3) + 12, g.Y(0) + 32, 'mean (balance point)', { a: 'start', z: 11, c: C.blue });
    d += tx(340, 54, 'P(X = x) = kx, x = 1, 2, 3, 4', { a: 'start', b: 1, z: 12 }) + tx(340, 80, 'Σ P = 1  ⇒  10k = 1, k = 1/10', { a: 'start', z: 12 });
    d += tx(340, 112, 'E(X) = Σ x P(x)', { a: 'start', z: 12 }) + tx(340, 132, '= (1 + 4 + 9 + 16)/10 = 3', { a: 'start', z: 12, c: C.acc, b: 1 });
    add('313:random-variable', 600, 220, d, 'A probability distribution lists each value of X with its probability; the probabilities must add to 1. The mean E(X) is the balance point of the bars.');
  })();
})(typeof window !== 'undefined' ? window : globalThis);
