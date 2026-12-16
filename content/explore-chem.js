/* Interactive Chemistry explorers: change a slider and the graph or diagram is recomputed from the equations.
   Uses make() from explore-phy.js (SZXMAKE) and the drawing helpers in fig-phy.js / fig-chem.js. Values follow NCERT. */
(function (root) {
  const G = root.SZFIG, H = root.SZFIGC, make = root.SZXMAKE; if (!G || !H || !make) return;
  const { K, svg, ln, ar, dbl, pl, pa, ci, rc, tx, sb, axes, plot } = G;
  const { C, orow } = H;
  const n2 = (v, d = 2) => (+v.toFixed(d)).toString().replace('-', '−');

  /* ---------- 201 Raoult's law and deviations ---------- */
  make(201, { title: 'Vapour pressure of a mixture', desc: 'Change the pure vapour pressures and how strongly A and B attract each other.',
    controls: [{ id: 'pa', label: 'p°A', min: 20, max: 100, step: 5, value: 80, fmt: v => v + ' kPa' }, { id: 'pb', label: 'p°B', min: 10, max: 90, step: 5, value: 35, fmt: v => v + ' kPa' },
      { id: 'w', label: 'A-B attraction', options: [['0', 'same as A-A, B-B (ideal)'], ['1', 'weaker (positive deviation)'], ['-1', 'stronger (negative deviation)']], value: '0' }, { id: 'x', label: 'Mole fraction of A', min: 0, max: 1, step: 0.05, value: 0.4, fmt: v => v.toFixed(2) }],
    draw: ({ pa: A, pb: B, w, x }) => {
      const s = +w, k = 1.1 * s, x0 = 50, y0 = 200, W = 320, X = t => x0 + t * W;
      const gA = t => A * t * Math.exp(k * (1 - t) * (1 - t)), gB = t => B * (1 - t) * Math.exp(k * t * t);
      let pm = 0; for (let i = 0; i <= 50; i++) pm = Math.max(pm, gA(i / 50) + gB(i / 50), gA(i / 50), gB(i / 50)); const top = Math.max(100, Math.ceil(pm / 25) * 25), Y = p => y0 - p * 160 / top;
      let b = axes(x0, y0, W + 16, 180, 'x(A)', 'p / kPa') + ln(X(1), y0, X(1), y0 - 170, { c: K.light, w: 1 });
      for (let p = 0; p <= top; p += 25) b += tx(x0 - 5, Y(p) + 4, String(p), { a: 'end', z: 10 });
      b += pl([[X(0), Y(B)], [X(1), Y(A)]], { c: K.gray, w: 1.1, d: '5 4' }) + plot(gA, 0, 1, X, Y, { c: K.blue, w: 1.8 }) + plot(gB, 0, 1, X, Y, { c: K.red, w: 1.8 }) + plot(t => gA(t) + gB(t), 0, 1, X, Y, { c: C.teal, w: 2.6 });
      const pt = gA(x) + gB(x); b += ln(X(x), y0, X(x), Y(pt), { c: K.ink, w: 1, d: '3 3' }) + ci(X(x), Y(pt), 4.5, { f: C.teal, c: 'none' }) + ci(X(x), Y(gA(x)), 3.5, { f: K.blue, c: 'none' }) + ci(X(x), Y(gB(x)), 3.5, { f: K.red, c: 'none' });
      [['total', C.teal], ['pA', K.blue], ['pB', K.red], ['ideal line', K.gray]].forEach(([t, c], i) => { b += ln(60 + i * 85, 232, 78 + i * 85, 232, { c, w: 2.4, d: i === 3 ? '5 4' : undefined }) + tx(82 + i * 85, 236, t, { a: 'start', z: 11, c }); });
      let ext = '';
      if (s) { let best = 0, bp = gA(0) + gB(0); for (let i = 1; i <= 100; i++) { const t = i / 100, p = gA(t) + gB(t); if (s > 0 ? p > bp : p < bp) { bp = p; best = t; } } if (best > 0.01 && best < 0.99) ext = ` The total curve has a ${s > 0 ? 'maximum' : 'minimum'} near x<sub>A</sub> = ${best.toFixed(2)}: an azeotrope (${s > 0 ? 'minimum' : 'maximum'}-boiling) forms there.`; }
      const info = `At x<sub>A</sub> = ${x.toFixed(2)}: p<sub>A</sub> = <b>${n2(gA(x), 1)}</b>, p<sub>B</sub> = <b>${n2(gB(x), 1)}</b>, total = <b>${n2(pt, 1)} kPa</b>` + (s ? ` (ideal: ${n2(B + (A - B) * x, 1)} kPa). ${s > 0 ? 'Weaker attractions let more molecules escape: higher than Raoult\'s law, ΔH<sub>mix</sub> > 0.' : 'Stronger attractions hold molecules back: lower than Raoult\'s law, ΔH<sub>mix</sub> < 0.'}${ext}` : '. Ideal solution: every line is straight (Raoult\'s law), ΔH<sub>mix</sub> = 0 and ΔV<sub>mix</sub> = 0.');
      return { svg: svg(390, 244, b, 'Vapour pressure against composition'), info };
    } });

  /* ---------- 201 colligative properties ---------- */
  make(201, { title: 'Boiling and freezing point of a solution', desc: 'Pick a solute and its molality in water; see ΔTb, ΔTf and the osmotic pressure.',
    controls: [{ id: 's', label: 'Solute', options: [['1', 'glucose or urea (i = 1)'], ['2', 'NaCl or KCl (i = 2)'], ['3', 'CaCl₂ or K₂SO₄ (i = 3)'], ['0.5', 'acetic acid dimerising in benzene (i = 0.5)']], value: '2' }, { id: 'm', label: 'Molality', min: 0.1, max: 2, step: 0.1, value: 0.5, fmt: v => v.toFixed(1) + ' mol/kg' }],
    draw: ({ s, m }) => {
      const i = +s, Kb = 0.52, Kf = 1.86, dTb = i * Kb * m, dTf = i * Kf * m, pi = i * m * 0.0821 * 298;
      const Y = T => 120 - T * 0.95; let b = '';
      const therm = (x, lab, col, tb, tf) => rc(x - 8, 14, 16, 196, { f: '#fff', c: K.gray, rx: 8, w: 1 }) + ci(x, 214, 12, { f: col, c: 'none' }) + rc(x - 4, Y(tb), 8, 214 - Y(tb), { f: col, c: 'none' }) + tx(x, 240, lab, { z: 11, b: 1 }) +
        ln(x - 16, Y(tb), x + 16, Y(tb), { c: K.red, w: 2 }) + ln(x - 16, Y(tf), x + 16, Y(tf), { c: K.blue, w: 2 });
      b += therm(110, 'water', '#9cc7ea', 100, 0) + therm(270, 'solution', '#e7a0a8', 100 + dTb, -dTf);
      b += tx(130, Y(100) + 4, '100.00 °C', { a: 'start', z: 10.5, c: K.red }) + tx(130, Y(0) + 4, '0.00 °C', { a: 'start', z: 10.5, c: K.blue });
      b += tx(290, Y(100 + dTb) + 4, (100 + dTb).toFixed(2) + ' °C', { a: 'start', z: 10.5, c: K.red, b: 1 }) + tx(290, Y(-dTf) + 4, (-dTf).toFixed(2).replace('-', '−') + ' °C', { a: 'start', z: 10.5, c: K.blue, b: 1 });
      b += tx(92, Y(100) + 4, 'boiling point', { a: 'end', z: 10, c: K.red }) + tx(92, Y(0) + 4, 'freezing point', { a: 'end', z: 10, c: K.blue });
      return { svg: svg(380, 250, b, 'Thermometers for water and a solution'),
        info: `ΔT<sub>b</sub> = iK<sub>b</sub>m = ${i} × 0.52 × ${m.toFixed(1)} = <b>${dTb.toFixed(2)} K</b>; ΔT<sub>f</sub> = iK<sub>f</sub>m = ${i} × 1.86 × ${m.toFixed(1)} = <b>${dTf.toFixed(2)} K</b>. Osmotic pressure at 298 K (taking C ≈ m for a dilute solution): π = iCRT ≈ <b>${pi.toFixed(1)} atm</b>. Same molality, more particles (larger i), bigger effect.` };
    } });

  /* ---------- 202 galvanic cell builder ---------- */
  const EM = { Mg: [-2.36, 2, '#cfd4d9'], Zn: [-0.76, 2, '#9aa6b2'], Fe: [-0.44, 2, '#7c868f'], Ni: [-0.25, 2, '#b8b0a0'], Pb: [-0.13, 2, '#6f7780'], Cu: [0.34, 2, '#c97a40'], Ag: [0.80, 1, '#d6d9de'] };
  const ionN = { Mg: 'Mg²⁺', Zn: 'Zn²⁺', Fe: 'Fe²⁺', Ni: 'Ni²⁺', Pb: 'Pb²⁺', Cu: 'Cu²⁺', Ag: 'Ag⁺' };
  const mOpts = Object.keys(EM).map(k => [k, `${k} | ${ionN[k]} (E° ${EM[k][0] > 0 ? '+' : ''}${EM[k][0].toFixed(2).replace('-', '−')} V)`]);
  make(202, { title: 'Build a galvanic cell', desc: 'Choose two half cells and their ion concentrations; the Nernst equation gives the emf.',
    controls: [{ id: 'l', label: 'Left electrode', options: mOpts, value: 'Zn' }, { id: 'r', label: 'Right electrode', options: mOpts, value: 'Cu' }, { id: 'cl', label: 'Left ion conc.', min: -3, max: 0, step: 0.5, value: 0, fmt: v => (10 ** v).toPrecision(2).replace(/\.?0+$/, '') + ' M' }, { id: 'cr', label: 'Right ion conc.', min: -3, max: 0, step: 0.5, value: 0, fmt: v => (10 ** v).toPrecision(2).replace(/\.?0+$/, '') + ' M' }],
    draw: ({ l, r, cl, cr }) => {
      if (l === r) return { svg: svg(420, 60, tx(210, 34, 'Pick two different metals.', { z: 13 }), 'Cell'), info: 'Both half cells are the same metal at the start: choose two different electrodes. (A concentration cell is possible, but E° = 0.)' };
      const [El, nl, colL] = EM[l], [Er, nr, colR] = EM[r];
      const El2 = El + 0.0591 / nl * cl, Er2 = Er + 0.0591 / nr * cr; /* electrode (reduction) potentials from Nernst: E = E° − (0.0591/n) log(1/[M^n+]) */
      const leftAnode = El2 < Er2, E = Math.abs(Er2 - El2), E0 = Math.abs(Er - El);
      const beaker = (x, m, col, c) => pa(`M${x},90 L${x},200 L${x + 110},200 L${x + 110},90`, { w: 2 }) + rc(x + 2, 115, 106, 83, { f: '#dfe8f0', c: 'none', o: 0.4 + 0.6 * (c + 3) / 3 }) + rc(x + 45, 70, 20, 110, { f: col, c: K.ink, w: 1.2 }) + tx(x + 55, 216, `${m} in ${ionN[m]}`, { z: 11 });
      let b = beaker(30, l, colL, cl) + beaker(280, r, colR, cr) + pa('M110,135 L110,100 Q225,60 340,100 L340,135', { w: 9, c: '#e9d7a8' }) + tx(225, 96, 'salt bridge', { z: 10 });
      b += ln(85, 70, 85, 30) + ln(85, 30, 205, 30) + ci(225, 30, 20, { f: '#fff' }) + tx(225, 35, E.toFixed(2) + ' V', { b: 1, z: 11 }) + ln(245, 30, 335, 30) + ln(335, 30, 335, 70);
      b += leftAnode ? ar(120, 18, 190, 18, { c: K.blue, s: 7 }) + tx(155, 12, 'e⁻', { c: K.blue, z: 11 }) : ar(330, 18, 260, 18, { c: K.blue, s: 7 }) + tx(295, 12, 'e⁻', { c: K.blue, z: 11 });
      b += tx(85, 240, leftAnode ? 'anode (−), oxidation' : 'cathode (+), reduction', { z: 11, c: leftAnode ? K.red : K.blue, b: 1 }) + tx(335, 240, leftAnode ? 'cathode (+), reduction' : 'anode (−), oxidation', { z: 11, c: leftAnode ? K.blue : K.red, b: 1 });
      const an = leftAnode ? l : r, ca = leftAnode ? r : l, n = Math.max(EM[an][1], EM[ca][1]) === 2 && Math.min(EM[an][1], EM[ca][1]) === 1 ? 2 : EM[an][1];
      return { svg: svg(450, 252, b, 'Galvanic cell with voltmeter'),
        info: `Anode: <b>${an}</b> (lower electrode potential), cathode: <b>${ca}</b>. E°<sub>cell</sub> = E°<sub>cathode</sub> − E°<sub>anode</sub> = <b>${E0.toFixed(2)} V</b>. With these concentrations, E<sub>cell</sub> = <b>${E.toFixed(2)} V</b> at 298 K${Math.abs(E - E0) > 0.005 ? ` (Nernst: lowering the anode ion concentration or raising the cathode ion concentration increases E)` : ''}. ΔG = −nFE = <b>${(-n * 96500 * E / 1000).toFixed(0).replace('-', '−')} kJ mol⁻¹</b> (n = ${n}): spontaneous.` };
    } });

  /* ---------- 203 order of reaction ---------- */
  make(203, { title: 'Concentration against time', desc: 'Change the order, rate constant and starting concentration; watch the half-life.',
    controls: [{ id: 'o', label: 'Order', options: [['0', 'zero order'], ['1', 'first order'], ['2', 'second order']], value: '1' }, { id: 'k', label: 'Rate constant k', min: 0.01, max: 0.2, step: 0.01, value: 0.05, fmt: v => v.toFixed(2) }, { id: 'c', label: '[R]₀', min: 0.2, max: 1, step: 0.1, value: 1, fmt: v => v.toFixed(1) + ' M' }],
    draw: ({ o, k, c }) => {
      const ord = +o, f = t => ord === 0 ? Math.max(0, c - k * t) : ord === 1 ? c * Math.exp(-k * t) : c / (1 + k * c * t), th = ord === 0 ? c / (2 * k) : ord === 1 ? 0.693 / k : 1 / (k * c);
      const tmax = 100, x0 = 50, y0 = 190, W = 320, X = t => x0 + t / tmax * W, Y = v => y0 - v * 160;
      let b = axes(x0, y0, W + 16, 178, 't / s', '[R] / M');
      [0, 0.25, 0.5, 0.75, 1].forEach(v => { b += tx(x0 - 5, Y(v) + 4, String(v), { a: 'end', z: 10 }); });
      [25, 50, 75].forEach(t => { b += tx(X(t), y0 + 15, String(t), { z: 10 }); });
      b += plot(f, 0, tmax, X, Y, { c: C.teal });
      if (th < tmax) b += ln(X(th), y0, X(th), Y(c / 2), { c: K.red, w: 1.2, d: '4 3' }) + ln(x0, Y(c / 2), X(th), Y(c / 2), { c: K.red, w: 1.2, d: '4 3' }) + tx(X(th) + 4, Y(c / 2) - 6, 't½', { a: 'start', c: K.red, z: 11, b: 1 });
      const unit = ord === 0 ? 'mol L⁻¹ s⁻¹' : ord === 1 ? 's⁻¹' : 'L mol⁻¹ s⁻¹', law = ord === 0 ? '[R] = [R]₀ − kt' : ord === 1 ? 'ln[R] = ln[R]₀ − kt' : '1/[R] = 1/[R]₀ + kt', hl = ord === 0 ? 't½ = [R]₀/2k' : ord === 1 ? 't½ = 0.693/k' : 't½ = 1/(k[R]₀)';
      return { svg: svg(390, 215, b, 'Concentration against time'),
        info: `${law}; ${hl} = <b>${th.toFixed(1)} s</b>${th >= tmax ? ' (beyond this graph)' : ''}. Unit of k: ${unit}. ${ord === 1 ? 'Change [R]₀: the half-life does not change.' : ord === 0 ? 'A larger [R]₀ gives a longer half-life; the reaction stops dead when [R] reaches zero.' : 'A larger [R]₀ gives a shorter half-life. (Second order is for comparison; boards ask zero and first order.)'}` };
    } });

  /* ---------- 203 temperature and activation energy ---------- */
  make(203, { title: 'Temperature and activation energy', desc: 'See how temperature changes the share of molecules with energy above Ea.',
    controls: [{ id: 'T', label: 'Temperature', min: 250, max: 450, step: 10, value: 300, fmt: v => v + ' K' }, { id: 'Ea', label: 'Activation energy', min: 20, max: 100, step: 5, value: 50, fmt: v => v + ' kJ/mol' }],
    draw: ({ T, Ea }) => {
      const R = 8.314e-3, x0 = 40, y0 = 190, W = 330, Emax = 30, X = e => x0 + e / Emax * W; /* energies in kJ/mol, molecular-scale curve shown for kinetic energy up to 30 kJ/mol */
      const dist = (e, t) => Math.sqrt(e) * Math.exp(-e / (R * t)) / Math.pow(R * t, 1.5), peak = dist(R * 250 / 2, 250), Y = v => y0 - v / peak * 150;
      const ea = Ea / 5; /* draw Ea on the same axis, scaled so the threshold stays inside the plot */
      let b = axes(x0, y0, W + 16, 175, 'kinetic energy', 'fraction of molecules');
      const pts = []; for (let i = 0; i <= 120; i++) { const e = ea + (Emax - ea) * i / 120; pts.push([X(e), Y(dist(e, T))]); }
      b += pa(`M${X(ea)},${y0} L${pts.map(p => p.join(',')).join(' L')} L${X(Emax)},${y0} Z`, { f: '#fde0d0', c: 'none' });
      b += plot(e => dist(e, 300), 0.05, Emax, X, Y, { c: K.gray, w: 1.4, d: '5 4' }) + plot(e => dist(e, T), 0.05, Emax, X, Y, { c: C.teal });
      b += ln(X(ea), y0, X(ea), y0 - 160, { c: K.red, w: 1.4, d: '4 3' }) + tx(X(ea) + 4, y0 - 150, 'Ea', { a: 'start', c: K.red, b: 1 }) + tx(x0 + W, 30, 'dashed: 300 K', { a: 'end', z: 10.5, c: K.gray });
      const fr = Math.exp(-Ea / (R * T)), r10 = Math.exp(Ea / R * (1 / T - 1 / (T + 10)));
      return { svg: svg(390, 210, b, 'Maxwell-Boltzmann distribution with activation energy'),
        info: `Fraction of collisions with energy ≥ E<sub>a</sub>: e<sup>−Ea/RT</sup> = <b>${fr.toExponential(2).replace('e', ' × 10^').replace(/\^\+?(-?\d+)/, (m, x) => '<sup>' + x.replace('-', '−') + '</sup>')}</b>. Raising T by 10 K multiplies k by <b>${r10.toFixed(2)}</b>${r10 > 1.8 && r10 < 2.3 ? ', about double, as the rule of thumb says' : ''}. A higher E<sub>a</sub> makes the reaction more sensitive to temperature. (The shaded area is drawn with E<sub>a</sub> scaled to fit the axis.)` };
    } });

  /* ---------- 205 crystal field filling ---------- */
  make(205, { title: 'Fill the crystal field levels', desc: 'Choose the number of d electrons and the ligand field strength.',
    controls: [{ id: 'd', label: 'd electrons', min: 1, max: 10, step: 1, value: 6, fmt: v => 'd' + v }, { id: 'f', label: 'Ligand field', options: [['0', 'weak field: Δo < P (e.g. F⁻, H₂O)'], ['1', 'strong field: Δo > P (e.g. CN⁻, CO, en)']], value: '0' }],
    draw: ({ d, f }) => {
      const strong = +f === 1, t2 = [0, 0, 0], eg = [0, 0]; let n = d;
      if (strong) { for (let i = 0; i < Math.min(n, 6); i++) t2[i % 3]++; n -= Math.min(n, 6); for (let i = 0; i < n; i++) eg[i % 2]++; }
      else { for (let i = 0; i < Math.min(n, 5); i++) (i < 3 ? t2 : eg)[i < 3 ? i : i - 3]++; n -= Math.min(n, 5); for (let i = 0; i < n; i++) (i < 3 ? t2 : eg)[i < 3 ? i : i - 3]++; }
      const nt = t2.reduce((a, v) => a + v, 0), ne = eg.reduce((a, v) => a + v, 0), unp = t2.concat(eg).filter(v => v === 1).length, mu = Math.sqrt(unp * (unp + 2)), cfse = (-0.4 * nt + 0.6 * ne);
      const gap = strong ? 100 : 46, yT = 150, yE = yT - gap;
      let b = ln(70, yE, 70, yT, { c: K.gray, w: 1 }) + dbl(70, yE, 70, yT) + tx(62, (yE + yT) / 2 + 4, 'Δo', { a: 'end', b: 1 });
      b += orow(150, yE - 10, eg, 34) + orow(133, yT - 10, t2, 34) + tx(230, yE + 5, `e${sb('g')}`, { a: 'start', c: K.red, b: 1 }) + tx(247, yT + 5, `t${sb('2g')}`, { a: 'start', c: K.blue, b: 1 });
      b += tx(170, 196, `t${sb('2g')}${'⁰¹²³⁴⁵⁶'[nt]} e${sb('g')}${'⁰¹²³⁴'[ne]}`, { z: 14, b: 1 });
      const choice = d >= 4 && d <= 7;
      return { svg: svg(330, 210, b, 'Octahedral splitting with electrons'),
        info: `Configuration t<sub>2g</sub>${nt ? '<sup>' + nt + '</sup>' : '<sup>0</sup>'} e<sub>g</sub><sup>${ne}</sup>: <b>${unp} unpaired</b>, spin-only μ = <b>${mu.toFixed(2)} BM</b>, CFSE = <b>${n2(cfse, 1)} Δo</b>${(strong && d >= 4) ? ' (+ pairing energy)' : ''}. ${choice ? (strong ? 'Low spin: Δo is larger than the pairing energy, so electrons pair in t<sub>2g</sub> first.' : 'High spin: Δo is small, so electrons spread out before pairing.') : 'For d¹-d³ and d⁸-d¹⁰ there is only one way to fill the levels, so the ligand strength does not change the count.'}` };
    } });

  /* ---------- 210 amino acid charge and pH ---------- */
  make(210, { title: 'Glycine at different pH', desc: 'Slide the pH and see which form of glycine dominates.',
    controls: [{ id: 'pH', label: 'pH', min: 0, max: 14, step: 0.2, value: 6, fmt: v => v.toFixed(1) }],
    draw: ({ pH }) => {
      const k1 = 2.34, k2 = 9.60, h = 10 ** -pH, K1 = 10 ** -k1, K2 = 10 ** -k2, D = h * h + h * K1 + K1 * K2, fc = h * h / D, fz = h * K1 / D, fa = K1 * K2 / D;
      const forms = [['cation', 'H₃N⁺–CH₂–COOH', fc, K.blue], ['zwitterion', 'H₃N⁺–CH₂–COO⁻', fz, C.teal], ['anion', 'H₂N–CH₂–COO⁻', fa, K.red]];
      let b = '';
      forms.forEach(([n, s, v, col], i) => { const y = 30 + i * 52; b += tx(20, y + 16, n, { a: 'start', b: 1, z: 12 }) + tx(20, y + 32, s, { a: 'start', z: 11, c: K.gray }) + rc(170, y + 4, 220, 26, { f: K.light, c: 'none', rx: 4 }) + rc(170, y + 4, Math.max(0.5, 220 * v), 26, { f: col, c: 'none', rx: 4 }) + tx(398, y + 22, (100 * v).toFixed(v > 0.995 || v < 0.005 ? 1 : 0) + '%', { a: 'start', z: 11.5, b: 1 }); });
      const pI = (k1 + k2) / 2;
      return { svg: svg(450, 190, b, 'Share of each form of glycine'),
        info: `At pH ${pH.toFixed(1)} the main form is the <b>${forms.slice().sort((a, b2) => b2[2] - a[2])[0][0]}</b>. Glycine's isoelectric point is about pH <b>${pI.toFixed(2)}</b>, where the zwitterion dominates and the net charge is zero, so it does not move in an electric field. (pK values 2.34 and 9.60 are standard data, not from NCERT.)` };
    } });
})(typeof window !== 'undefined' ? window : this);
