/* Interactive Maths explorers: change a slider and the picture is recomputed from the equations.
   Uses make() from explore-phy.js (SZXMAKE) and the drawing helpers in fig-phy.js. Chapters 306, 308, 312, 313. */
(function (root) {
  const G = root.SZFIG, make = root.SZXMAKE; if (!G || !make) return;
  const { K, svg, ln, ar, pl, pg, ci, rc, tx, plot } = G;
  const ACC = '#c2410c', PALE = '#fff1e8', RED = '#fde8ea';
  const num = (v, d = 2) => { const s = (+v.toFixed(d)).toString(); return s.replace('-', '−'); };
  const frac = v => { for (let q = 1; q <= 40; q++) { const p = Math.round(v * q); if (Math.abs(p / q - v) < 1e-9) return q === 1 ? String(p) : `${p}/${q}`; } return num(v, 3); };

  /* ---------- 306 sign of f′: increasing, decreasing, turning points ---------- */
  make(306, { title: 'Where is f rising or falling?', desc: 'f(x) = x³ + px² + qx. Change p and q and watch the sign of f′ split the line.',
    controls: [{ id: 'p', label: 'p', min: -4, max: 4, step: 0.5, value: -1.5 }, { id: 'q', label: 'q', min: -6, max: 4, step: 0.5, value: -6 }],
    draw: ({ p, q }) => {
      const f = x => x ** 3 + p * x * x + q * x, d = x => 3 * x * x + 2 * p * x + q;
      const lo = -3.2, hi = 3.2; let ymin = -2, ymax = 2; for (let i = 0; i <= 160; i++) { const y = f(-2.4 + 4.8 * i / 160); ymin = Math.min(ymin, y); ymax = Math.max(ymax, y); }
      ymin = Math.max(ymin, -30); ymax = Math.min(ymax, 30); const pad = (ymax - ymin) * 0.1; ymin -= pad; ymax += pad;
      const X = x => 40 + (x - lo) / (hi - lo) * 360, Y = y => 20 + (ymax - y) / (ymax - ymin) * 190;
      const D = 4 * p * p - 12 * q, roots = D > 1e-9 ? [(-2 * p - Math.sqrt(D)) / 6, (-2 * p + Math.sqrt(D)) / 6] : [];
      let b = '';
      if (roots.length) b += rc(X(Math.max(lo, roots[0])), 20, X(Math.min(hi, roots[1])) - X(Math.max(lo, roots[0])), 190, { f: RED, c: 'none' });
      b += ar(X(lo), Y(0), X(hi), Y(0), { s: 7, w: 1.2 }) + ar(X(0), 212, X(0), 16, { s: 7, w: 1.2 }) + tx(X(hi) - 4, Y(0) + 16, 'x', { i: 1, a: 'end' });
      const segs = [lo, ...roots.filter(r => r > lo && r < hi), hi];
      for (let i = 0; i < segs.length - 1; i++) { const m = (segs[i] + segs[i + 1]) / 2; b += plot(f, segs[i], segs[i + 1], X, Y, { c: d(m) >= 0 ? K.green : K.red, w: 2.6 }, 60); }
      const pts = []; roots.forEach((r, i) => { if (r > lo && r < hi) { b += ci(X(r), Y(f(r)), 4.5, { f: ACC, c: 'none' }); pts.push(`local ${i === 0 ? 'maximum' : 'minimum'} f(${num(r)}) = <b>${num(f(r))}</b>`); } });
      const iv = roots.length ? `f′ &gt; 0 (rising, green) on (−∞, ${num(roots[0])}) and (${num(roots[1])}, ∞); f′ &lt; 0 (falling, red) on (${num(roots[0])}, ${num(roots[1])}).` : D > -1e-9 ? 'f′ ≥ 0 everywhere and is zero at only one point, so f is increasing on ℝ with no turning point.' : 'f′ &gt; 0 everywhere (its discriminant is negative), so f is increasing on ℝ with no turning point.';
      b = `<defs><clipPath id="cubc"><rect x="30" y="14" width="380" height="200"/></clipPath></defs><g clip-path="url(#cubc)">${b}</g>`;
      return { svg: svg(420, 228, b, 'Graph of the cubic coloured by the sign of its derivative'),
        info: `f′(x) = 3x² ${p < 0 ? '−' : '+'} ${num(Math.abs(2 * p))}x ${q < 0 ? '−' : '+'} ${num(Math.abs(q))}. ${iv} ${pts.join('; ')}${pts.length ? '.' : ''}` };
    } });

  /* ---------- 308 area under a curve and the strip sum ---------- */
  const CURVES = {
    sq: { name: 'y = x²', f: x => x * x, F: x => x ** 3 / 3, max: 3, ex: (a, b) => `[x³/3] from ${num(a, 1)} to ${num(b, 1)}` },
    rt: { name: 'y = 2√x (upper half of y² = 4x)', f: x => 2 * Math.sqrt(x), F: x => 4 / 3 * x ** 1.5, max: 4, ex: (a, b) => `[(4/3)x^(3/2)] from ${num(a, 1)} to ${num(b, 1)}` },
    sn: { name: 'y = sin x', f: Math.sin, F: x => -Math.cos(x), max: Math.PI, ex: (a, b) => `[−cos x] from ${num(a, 1)} to ${num(b, 2)}` },
    el: { name: 'y = (3/4)√(16 − x²) (ellipse x²/16 + y²/9 = 1)', f: x => 0.75 * Math.sqrt(Math.max(0, 16 - x * x)), F: x => 0.75 * (x / 2 * Math.sqrt(Math.max(0, 16 - x * x)) + 8 * Math.asin(Math.min(1, x / 4))), max: 4, ex: (a, b) => `(3/4)[(x/2)√(16 − x²) + 8 sin⁻¹(x/4)] from ${num(a, 1)} to ${num(b, 1)}` }
  };
  make(308, { title: 'Area under a curve, strip by strip', desc: 'Pick a curve and the limits. The strips add up y·Δx; more strips get closer to the integral.',
    controls: [{ id: 'c', label: 'Curve', options: Object.entries(CURVES).map(([k, v]) => [k, v.name]), value: 'rt' }, { id: 'a', label: 'From x = a', min: 0, max: 4, step: 0.1, value: 0, fmt: v => v.toFixed(1) },
      { id: 'b', label: 'To x = b', min: 0, max: 4, step: 0.1, value: 1, fmt: v => v.toFixed(1) }, { id: 'n', label: 'Strips', min: 1, max: 40, step: 1, value: 6 }],
    draw: ({ c, a, b, n }) => {
      const C = CURVES[c]; let lo = Math.min(Math.min(a, b), C.max), up = Math.min(Math.max(a, b), C.max); const clipped = Math.max(a, b) > C.max + 1e-9;
      let top = 0; for (let i = 0; i <= 100; i++) top = Math.max(top, C.f(C.max * i / 100)); top *= 1.12;
      const X = x => 40 + x / (C.max * 1.08) * 360, Y = y => 205 - y / top * 180;
      let s = '';
      const pts = []; for (let i = 0; i <= 60; i++) { const x = lo + (up - lo) * i / 60; pts.push([X(x), Y(C.f(x))]); }
      if (up > lo) s += pg([[X(lo), Y(0)], ...pts, [X(up), Y(0)]], { f: PALE, c: 'none' });
      const w = (up - lo) / n; let sum = 0;
      if (up > lo) for (let i = 0; i < n; i++) { const xm = lo + (i + 0.5) * w, h = C.f(xm); sum += h * w; s += rc(X(lo + i * w), Y(h), X(lo + (i + 1) * w) - X(lo + i * w), Y(0) - Y(h), { f: ACC, c: '#fff', o: 0.35, w: 0.8 }); }
      s += ar(X(0) - 6, Y(0), 412, Y(0), { s: 7, w: 1.2 }) + ar(X(0), Y(0) + 6, X(0), 14, { s: 7, w: 1.2 }) + plot(C.f, 0, C.max, X, Y, { c: ACC, w: 2.4 }, 200);
      s += ln(X(lo), Y(0), X(lo), Y(C.f(lo)), { c: K.blue, w: 1.4, d: '4 3' }) + ln(X(up), Y(0), X(up), Y(C.f(up)), { c: K.blue, w: 1.4, d: '4 3' }) + tx(X(lo), Y(0) + 16, 'a', { i: 1, c: K.blue }) + tx(X(up), Y(0) + 16, 'b', { i: 1, c: K.blue });
      const exact = C.F(up) - C.F(lo);
      return { svg: svg(420, 228, s, 'Area under the curve with rectangles'),
        info: `${clipped ? `This curve stops at x = ${num(C.max)}, so b is taken as ${num(up)}. ` : ''}Exact area = ∫ y dx = ${C.ex(lo, up)} = <b>${num(exact, 4)}</b>. ${n} strip${n > 1 ? 's' : ''} of width ${num(w, 3)} give <b>${num(sum, 4)}</b> (error ${num(Math.abs(sum - exact), 4)}). The integral is the limit of the strip sum as the strips get thinner.` };
    } });

  /* ---------- 312 corner points and the objective line ---------- */
  const SETS = {
    w: { name: 'Workshop: x + y ≤ 8, 3x + y ≤ 12', cons: [[1, 1, 8, -1], [3, 1, 12, -1]], W: 9.5 },
    s: { name: 'Shop: 2x + y ≤ 10, x + 2y ≤ 8', cons: [[2, 1, 10, -1], [1, 2, 8, -1]], W: 9.5 },
    d: { name: 'Diet (unbounded): x + y ≥ 4, x + 3y ≥ 6', cons: [[1, 1, 4, 1], [1, 3, 6, 1]], W: 9.5 }
  };
  function region(cons, W) { /* clip the window [0, W]² by each half-plane a x + b y (≤ or ≥) c */
    let P = [[0, 0], [W, 0], [W, W], [0, W]];
    for (const [a, b, c, s] of cons) {
      const inside = ([x, y]) => (s < 0 ? a * x + b * y <= c + 1e-9 : a * x + b * y >= c - 1e-9), out = [];
      for (let i = 0; i < P.length; i++) { const A = P[i], B = P[(i + 1) % P.length], ia = inside(A), ib = inside(B);
        if (ia) out.push(A);
        if (ia !== ib) { const fa = a * A[0] + b * A[1] - c, fb = a * B[0] + b * B[1] - c, t = fa / (fa - fb); out.push([A[0] + t * (B[0] - A[0]), A[1] + t * (B[1] - A[1])]); } }
      P = out; if (!P.length) break;
    }
    return P.map(([x, y]) => [Math.round(x * 1e6) / 1e6, Math.round(y * 1e6) / 1e6]).filter((p, i, arr) => !arr.some((q, j) => j < i && q[0] === p[0] && q[1] === p[1]));
  }
  make(312, { title: 'Corner points and the objective line', desc: 'Choose the constraints and the objective Z = px + qy. The dashed line is Z = optimum; slide p and q to tilt it.',
    controls: [{ id: 'set', label: 'Constraints', options: Object.entries(SETS).map(([k, v]) => [k, v.name]), value: 'w' }, { id: 'goal', label: 'Goal', options: [['max', 'Maximise Z'], ['min', 'Minimise Z']], value: 'max' },
      { id: 'p', label: 'p', min: 0, max: 50, step: 5, value: 30 }, { id: 'q', label: 'q', min: 0, max: 50, step: 5, value: 20 }],
    draw: ({ set, goal, p, q }) => {
      const S = SETS[set], W = S.W, poly = region(S.cons, W), X = x => 40 + x / W * 230, Y = y => 220 - y / W * 200;
      const real = poly.filter(([x, y]) => x < W - 1e-6 && y < W - 1e-6), Z = ([x, y]) => p * x + q * y;
      let b = pg(poly.map(([x, y]) => [X(x), Y(y)]), { f: PALE, c: 'none' });
      let lab = ar(X(0), Y(0), X(W) + 8, Y(0), { s: 7, w: 1.2 }) + ar(X(0), Y(0), X(0), Y(W) - 8, { s: 7, w: 1.2 }) + tx(X(W) + 6, Y(0) + 15, 'x', { i: 1 }) + tx(X(0) + 10, Y(W) - 2, 'y', { i: 1 });
      for (let g = 2; g < W; g += 2) { b += ln(X(g), Y(0), X(g), Y(W), { c: K.light, w: 0.7 }) + ln(X(0), Y(g), X(W), Y(g), { c: K.light, w: 0.7 }); lab += tx(X(g), Y(0) + 14, String(g), { z: 10, c: K.gray }) + tx(X(0) - 5, Y(g) + 4, String(g), { z: 10, c: K.gray, a: 'end' }); }
      const cols = [K.blue, K.green];
      S.cons.forEach(([a, bb, c], i) => { const e = []; if (bb) { e.push([0, c / bb], [W, (c - a * W) / bb]); } else e.push([c / a, 0], [c / a, W]); b += ln(X(e[0][0]), Y(e[0][1]), X(e[1][0]), Y(e[1][1]), { c: cols[i], w: 1.4 }); });
      if (!poly.length) return { svg: svg(470, 240, b + lab, 'Empty region'), info: 'No point satisfies all the constraints: the problem is infeasible.' };
      const vals = real.map(v => [v, Z(v)]), best = goal === 'max' ? Math.max(...vals.map(v => v[1])) : Math.min(...vals.map(v => v[1]));
      const allBest = goal === 'max' ? Math.max(...poly.map(Z)) : Math.min(...poly.map(Z));
      const unbounded = Math.abs(allBest - best) > 1e-6, rayTie = !unbounded && (p || q) && poly.some(v => (v[0] >= W - 1e-6 || v[1] >= W - 1e-6) && Math.abs(Z(v) - best) < 1e-6);
      const winners = vals.filter(v => Math.abs(v[1] - best) < 1e-6).map(v => v[0]);
      if (!unbounded && (p || q)) { /* objective line through the optimum */
        const e = q ? [[0, best / q], [W, (best - p * W) / q]] : [[best / p, 0], [best / p, W]];
        b += ln(X(e[0][0]), Y(e[0][1]), X(e[1][0]), Y(e[1][1]), { c: ACC, w: 1.8, d: '6 4' });
      }
      b = `<defs><clipPath id="lpc"><rect x="${X(0)}" y="${Y(W)}" width="${X(W) - X(0)}" height="${Y(0) - Y(W)}"/></clipPath></defs><g clip-path="url(#lpc)">${b}</g>${lab}`;
      real.forEach(v => { const win = !unbounded && winners.includes(v); b += ci(X(v[0]), Y(v[1]), win ? 6 : 4, { f: win ? ACC : K.ink, c: 'none' }); });
      let rows = `<text x="300" y="34" font-size="12" font-weight="700" fill="${K.ink}">corner → Z = ${p}x + ${q}y</text>`;
      vals.sort((A, B) => A[0][0] - B[0][0] || A[0][1] - B[0][1]).forEach(([v, z], i) => { const win = !unbounded && winners.includes(v); rows += tx(300, 58 + i * 22, `(${frac(v[0])}, ${frac(v[1])}) → ${num(z, 2)}`, { a: 'start', z: 12, c: win ? ACC : K.ink, b: win ? 1 : 0 }); });
      b += rows;
      let info;
      if (unbounded) info = `The region is unbounded and Z keeps ${goal === 'max' ? 'growing' : 'falling'} along it, so there is <b>no ${goal === 'max' ? 'maximum' : 'minimum'}</b>. (Check: the open half plane Z ${goal === 'max' ? '&gt;' : '&lt;'} ${num(best)} meets the region.)`;
      else if (p === 0 && q === 0) info = 'With p = q = 0, Z is 0 everywhere: every feasible point is optimal.';
      else if (rayTie) info = `${goal === 'max' ? 'Maximum' : 'Minimum'} Z = <b>${num(best)}</b> at (${frac(winners[0][0])}, ${frac(winners[0][1])}) and at <b>every point of the edge that runs on from it</b>: the objective line lies along an unbounded edge.`;
      else if (winners.length > 1) info = `${goal === 'max' ? 'Maximum' : 'Minimum'} Z = <b>${num(best)}</b> at two corners, (${winners.map(v => frac(v[0]) + ', ' + frac(v[1])).join(') and (')}): the objective line lies along an edge, so <b>every point of that edge</b> is optimal.`;
      else info = `${goal === 'max' ? 'Maximum' : 'Minimum'} Z = <b>${num(best)}</b> at (${frac(winners[0][0])}, ${frac(winners[0][1])}). The dashed line Z = ${num(best)} touches the region only at that corner.` + (set === 'd' && goal === 'min' ? ' The region is unbounded, but the half plane Z &lt; ' + num(best) + ' misses it, so the minimum exists.' : '');
      return { svg: svg(470, 240, b, 'Feasible region with corner points'), info };
    } });

  /* ---------- 313 Bayes' theorem as areas ---------- */
  make(313, { title: 'Bayes\' theorem: which machine made the defective bulb?', desc: 'Change how much each machine makes and how often it fails. The bar shows where the defective bulbs come from.',
    controls: [{ id: 'pa', label: 'Share made by A', min: 0.05, max: 0.95, step: 0.05, value: 0.6, fmt: v => Math.round(v * 100) + '%' },
      { id: 'da', label: 'Defective rate of A', min: 0, max: 0.2, step: 0.01, value: 0.02, fmt: v => Math.round(v * 100) + '%' }, { id: 'db', label: 'Defective rate of B', min: 0, max: 0.2, step: 0.01, value: 0.05, fmt: v => Math.round(v * 100) + '%' }],
    draw: ({ pa, da, db }) => {
      const pb = 1 - pa, ja = pa * da, jb = pb * db, pd = ja + jb;
      let b = ci(30, 95, 4, { f: K.ink, c: 'none' }) + ln(30, 95, 120, 45, { c: K.blue, w: 1.8 }) + ln(30, 95, 120, 145, { c: K.blue, w: 1.8 });
      b += tx(70, 60, num(pa), { z: 12, c: K.blue }) + tx(70, 138, num(pb), { z: 12, c: K.blue }) + tx(132, 49, 'A', { b: 1, a: 'start' }) + tx(132, 149, 'B', { b: 1, a: 'start' });
      const leaf = (y, p, lab) => ln(150, y, 230, y - 18, { c: K.red, w: 1.6 }) + ln(150, y, 230, y + 18, { c: K.gray, w: 1.4 }) + tx(236, y - 14, `D: ${lab}`, { a: 'start', z: 11, c: K.red }) + tx(236, y + 22, 'not D', { a: 'start', z: 11, c: K.gray }) + tx(190, y - 20, num(p), { z: 10.5 });
      b += leaf(45, da, `${num(pa)} × ${num(da)} = ${num(ja, 4)}`) + leaf(145, db, `${num(pb)} × ${num(db)} = ${num(jb, 4)}`);
      const x0 = 30, Wd = 400;
      b += tx(x0, 200, 'All defective bulbs, split by machine:', { a: 'start', z: 12, b: 1 });
      if (pd > 0) { const wa = Wd * ja / pd; b += rc(x0, 208, wa, 26, { f: K.blue, c: 'none', o: 0.75 }) + rc(x0 + wa, 208, Wd - wa, 26, { f: ACC, c: 'none', o: 0.75 });
        if (wa > 60) b += tx(x0 + wa / 2, 226, `A ${Math.round(100 * ja / pd)}%`, { c: '#fff', b: 1, z: 12 }); if (Wd - wa > 60) b += tx(x0 + wa + (Wd - wa) / 2, 226, `B ${Math.round(100 * jb / pd)}%`, { c: '#fff', b: 1, z: 12 }); }
      else b += tx(x0, 226, 'No bulb is defective, so P(A | D) is not defined.', { a: 'start', z: 12, c: K.gray });
      const info = pd > 0 ? `P(D) = ${num(pa)} × ${num(da)} + ${num(pb)} × ${num(db)} = <b>${num(pd, 4)}</b> (total probability). P(A | D) = ${num(ja, 4)} / ${num(pd, 4)} = <b>${num(ja / pd, 3)}</b>; P(B | D) = <b>${num(jb / pd, 3)}</b>. ${ja / pd < pa ? 'A makes ' + Math.round(pa * 100) + '% of the bulbs but only ' + Math.round(100 * ja / pd) + '% of the defective ones, because it fails less often.' : ja / pd > pa ? 'A is over-represented among the defective bulbs because it fails more often.' : 'Both machines fail equally often, so the defective bulbs split in the same ratio as production.'}` : 'With both defective rates at 0, the event D cannot happen.';
      return { svg: svg(450, 244, b, 'Probability tree and the split of defective bulbs'), info };
    } });
})(typeof window !== 'undefined' ? window : globalThis);
