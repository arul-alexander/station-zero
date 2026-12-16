/* Chemistry questions answered from a picture: pick the right graph, or read a diagram and answer.
   Board papers ask "draw the graph of ...", "the diagram shows ...", energy profiles and splitting diagrams.
   Needs fig-phy.js (SZFIG), fig-chem.js (SZFIGC) and the chem-*.js files (topic names in SZR). */
(function (root) {
  const Q = root.SZQ = root.SZQ || [], R = root.SZR || {};
  const G = root.SZFIG, H = root.SZFIGC; if (!G || !H) return;
  const { K, svg, ln, ar, dbl, pl, pa, ci, rc, tx, sb, rad, head, axes, plot } = G;
  const { C, ring, box, orow, obox, wedge, hash } = H;
  const fig = (w, h, body, label) => `<figure class="fig qfig">${svg(w, h, body, label)}</figure>`;
  const topic = (ch, leaf) => (R[ch + ':' + leaf] || {}).title || leaf;
  const id = (ch, s) => 'CH' + String(ch % 100).padStart(2, '0') + '-' + s;
  const L = 'abcd';
  const push = (ch, leaf, s, skill, diff, gen) => Q.push({ id: id(ch, s), ch, topic: topic(ch, leaf), leaf, skill, diff, gen });
  const sgn = v => (v < 0 ? '−' : '') + Math.abs(v), sgn2 = v => (v < 0 ? '−' : v > 0 ? '+' : '') + Math.abs(v).toFixed(2);

  /* ---------- "Which graph shows ...": four small graphs, answer by letter ---------- */
  const SH = {
    lineO: [x => 0.9 * x, 'a straight line through the origin'],
    lineI: [x => 0.3 + 0.6 * x, 'a rising straight line with a positive intercept'],
    lineD: [x => 0.9 - 0.75 * x, 'a falling straight line with a positive intercept'],
    lineDO: [x => 0.9 - 0.9 * x, 'a straight line falling to zero'],
    hyp: [x => 0.09 / x, 'a curve falling as 1/x'],
    const: [x => 0.55, 'a horizontal line (no dependence)'],
    parab: [x => 0.92 * x * x, 'a parabola rising as x²'],
    decay: [x => 0.88 * Math.exp(-3.2 * x) + 0.02, 'a curve falling steeply, then levelling off'],
    weak: [x => 0.92 / (1 + 30 * x), 'a curve that shoots up steeply as x approaches zero'],
    grow: [x => 0.02 * (Math.exp(4 * x) - 1), 'a curve that stays near zero, then rises steeply'],
    sat: [x => 0.85 * (1 - Math.exp(-5 * x)), 'a curve that rises and then levels off'],
    hump: [x => 0.3 + 0.45 * x + 0.9 * x * (1 - x), 'a curve that bulges above the straight line (has a maximum)'],
    dip: [x => 0.3 + 0.45 * x - 0.9 * x * (1 - x), 'a curve that sags below the straight line (has a minimum)'],
    lnline: [x => 0.06 + 0.5 * Math.log(1 + 6 * x), 'a curve rising ever more slowly (logarithmic)']
  };
  const panel = (x0, y0, sh, l, xl, yl) => {
    const ox = x0 + 18, oy = y0 + 104, w = 118, h = 88, f = SH[sh][0];
    let s = rc(x0 + 2, y0 + 2, 146, 120, { c: K.light, rx: 6, f: '#fff' }) + tx(x0 + 140, y0 + 18, `(${l})`, { a: 'end', b: 1, z: 12.5 });
    s += ar(ox, oy, ox + w + 6, oy, { s: 6, w: 1.1 }) + ar(ox, oy, ox, oy - h - 6, { s: 6, w: 1.1 }) + tx(ox + w + 4, oy + 12, xl, { a: 'end', i: 1, z: 10.5 }) + tx(ox + 5, oy - h + 2, yl, { a: 'start', i: 1, z: 10.5 });
    let seg = [], out = '';
    for (let i = 0; i <= 120; i++) { const x = 0.02 + 0.98 * i / 120, y = f(x); if (y === null || y > 1.02 || y < -0.01) { if (seg.length > 1) out += pl(seg, { c: C.teal, w: 2 }); seg = []; continue; } seg.push([ox + x * w, oy - y * h]); }
    if (seg.length > 1) out += pl(seg, { c: C.teal, w: 2 });
    return s + out;
  };
  function graphQ(ch, leaf, s, diff, prompt, xl, yl, right, wrong, why, hint) {
    push(ch, leaf, 'g-' + s, 'graph', diff, r => {
      const order = r.shuffle([right].concat(r.shuffle(wrong).slice(0, 3)));
      let body = ''; order.forEach((sh, i) => { body += panel((i % 2) * 152, Math.floor(i / 2) * 126, sh, L[i], xl, yl); });
      const k = order.indexOf(right);
      return { fixed: true, text: `${prompt}${fig(304, 252, body, 'Four graphs labelled a to d')}`,
        opts: order.map((sh, i) => i === k ? { t: `Graph (${L[i]})`, ok: true } : { t: `Graph (${L[i]})`, mc: 'Picked ' + SH[sh][1] }),
        hints: [hint], sol: `Graph (${L[k]}): ${SH[right][1]}. ${why}` };
    });
  }
  graphQ(201, 'raoult', 'ideal', 2, 'Two volatile liquids A and B form an ideal solution (p°<sub>A</sub> > p°<sub>B</sub>). Which graph shows the total vapour pressure against the mole fraction of A?', 'x(A)', 'p', 'lineI', ['hump', 'dip', 'lineO', 'decay'], 'p = p°<sub>B</sub> + (p°<sub>A</sub> − p°<sub>B</sub>)x<sub>A</sub>: a straight line from p°<sub>B</sub> at x<sub>A</sub> = 0 to p°<sub>A</sub> at x<sub>A</sub> = 1.', 'Write p<sub>total</sub> = p°<sub>A</sub>x<sub>A</sub> + p°<sub>B</sub>(1 − x<sub>A</sub>).');
  graphQ(201, 'deviation', 'positive', 2, 'Ethanol and water show positive deviation from Raoult\'s law. Which graph shows the total vapour pressure against composition?', 'x(A)', 'p', 'hump', ['lineI', 'dip', 'const', 'lineD'], 'Weaker A-B attractions let molecules escape more easily, so the vapour pressure is above the ideal line; a maximum gives a minimum-boiling azeotrope.', 'Are the A-B attractions stronger or weaker than A-A and B-B?');
  graphQ(201, 'deviation', 'negative', 2, 'Chloroform and acetone show negative deviation from Raoult\'s law. Which graph shows the total vapour pressure against composition?', 'x(A)', 'p', 'dip', ['lineI', 'hump', 'const', 'lineD'], 'Hydrogen bonding between chloroform and acetone holds the molecules back, so the vapour pressure is below the ideal line.', 'Stronger A-B attraction: more or fewer molecules escape?');
  graphQ(201, 'henry', 'henry', 1, 'Which graph shows the partial pressure p of a gas against its mole fraction x in solution, at constant temperature?', 'x', 'p', 'lineO', ['sat', 'hyp', 'const', 'decay'], 'Henry\'s law: p = K<sub>H</sub>x, a straight line through the origin with slope K<sub>H</sub>.', 'Write Henry\'s law.');
  graphQ(201, 'osmotic', 'pic', 1, 'Which graph shows the osmotic pressure π of a dilute solution against its molar concentration C, at constant temperature?', 'C', 'π', 'lineO', ['hyp', 'sat', 'const', 'decay'], 'π = CRT, so at fixed T, π ∝ C.', 'Write the formula for osmotic pressure.');
  graphQ(202, 'conductance', 'strong', 2, 'Which graph shows the molar conductivity Λ<sub>m</sub> of KCl solution against √c?', '√c', 'Λm', 'lineD', ['weak', 'lineO', 'const', 'grow'], 'For a strong electrolyte Λ<sub>m</sub> = Λ°<sub>m</sub> − A√c: a gently falling straight line whose intercept is Λ°<sub>m</sub>.', 'Debye-Hückel-Onsager: what is the form of the equation for strong electrolytes?');
  graphQ(202, 'conductance', 'weak', 2, 'Which graph shows the molar conductivity Λ<sub>m</sub> of acetic acid solution against √c?', '√c', 'Λm', 'weak', ['lineD', 'lineO', 'const', 'sat'], 'A weak electrolyte ionises much more on dilution, so Λ<sub>m</sub> rises steeply as c approaches zero and cannot be extrapolated.', 'What happens to the degree of ionisation of a weak acid on dilution?');
  graphQ(202, 'nernst', 'logq', 2, 'Which graph shows the emf E of the Daniell cell against log Q at 298 K?', 'log Q', 'E', 'lineD', ['lineI', 'const', 'decay', 'lineO'], 'E = E° − (0.059/2) log Q: a falling straight line with slope −0.0295 V that crosses log Q = 0 at E°.', 'Write the Nernst equation in terms of log Q.');
  graphQ(203, 'zero-pseudo', 'zero', 2, 'Which graph shows the concentration [R] of the reactant against time for a zero order reaction?', 't', '[R]', 'lineDO', ['decay', 'hyp', 'const', 'lineO'], '[R] = [R]₀ − kt: a straight line with slope −k that reaches zero at t = [R]₀/k.', 'Integrate rate = k for a zero order reaction.');
  graphQ(203, 'first-order', 'conc', 2, 'Which graph shows the concentration [R] against time t for a first order reaction?', 't', '[R]', 'decay', ['lineDO', 'hyp', 'const', 'sat'], '[R] = [R]₀e<sup>−kt</sup>: an exponential decay that halves in each half-life.', 'Does the reaction lose a fixed amount or a fixed fraction per second?');
  graphQ(203, 'first-order', 'ln', 2, 'Which graph shows ln[R] against time t for a first order reaction?', 't', 'ln[R]', 'lineD', ['decay', 'lineO', 'const', 'hyp'], 'ln[R] = ln[R]₀ − kt: a straight line with slope −k and intercept ln[R]₀.', 'Take the log of the integrated rate law.');
  graphQ(203, 'half-life', 'first', 2, 'Which graph shows the half-life t½ of a first order reaction against the initial concentration [R]₀?', '[R]₀', 't½', 'const', ['lineO', 'hyp', 'lineD', 'parab'], 't½ = 0.693/k does not contain [R]₀, so the graph is a horizontal line.', 'Write the formula for t½ of a first order reaction.');
  graphQ(203, 'half-life', 'zero-half', 3, 'Which graph shows the half-life t½ of a zero order reaction against the initial concentration [R]₀?', '[R]₀', 't½', 'lineO', ['const', 'hyp', 'lineD', 'parab'], 't½ = [R]₀/2k, so t½ ∝ [R]₀.', 'Write t½ for a zero order reaction.');
  graphQ(203, 'order', 'rate1', 2, 'Which graph shows the rate of a first order reaction against the concentration of the reactant?', '[R]', 'rate', 'lineO', ['const', 'parab', 'hyp', 'sat'], 'Rate = k[R], so rate ∝ [R]. (For zero order the line would be horizontal.)', 'Write the rate law for a first order reaction.');
  graphQ(203, 'arrhenius', 'logk', 2, 'Which graph shows log k against 1/T for a reaction that obeys the Arrhenius equation?', '1/T', 'log k', 'lineD', ['lineI', 'decay', 'const', 'grow'], 'log k = log A − E<sub>a</sub>/(2.303RT): a straight line with slope −E<sub>a</sub>/2.303R.', 'Take log of k = A e<sup>−Ea/RT</sup>.');
  graphQ(203, 'arrhenius', 'kt', 2, 'Which graph shows the rate constant k against temperature T?', 'T', 'k', 'grow', ['lineO', 'sat', 'lineD', 'const'], 'k = A e<sup>−Ea/RT</sup> rises exponentially with T: slowly at first, then steeply.', 'Does k rise linearly or exponentially with T?');
  graphQ(204, 'contraction', 'radius', 2, 'Which graph shows the ionic radius of Ln<sup>3+</sup> ions against atomic number, from La to Lu?', 'Z', 'r', 'lineD', ['lineI', 'const', 'hump', 'grow'], 'Lanthanoid contraction: the radius falls steadily (from about 103 pm to 86 pm) because 4f electrons shield the nuclear charge poorly.', 'What do poorly shielding 4f electrons do to the effective nuclear charge?');

  /* ---------- Read the diagram, then answer ---------- */
  const mcq = (list, right, mc) => list.map(t => t === right ? { t, ok: true } : { t, mc });

  /* Galvanic cell: which electrode is the anode, and the emf */
  const EC = [['Zn', -0.76, '#9aa6b2'], ['Fe', -0.44, '#7c868f'], ['Ni', -0.25, '#b8b0a0'], ['Cu', 0.34, '#c97a40'], ['Ag', 0.80, '#d6d9de'], ['Mg', -2.36, '#cfd4d9'], ['Pb', -0.13, '#6f7780']];
  const ion = { Zn: 'Zn²⁺', Fe: 'Fe²⁺', Ni: 'Ni²⁺', Cu: 'Cu²⁺', Ag: 'Ag⁺', Mg: 'Mg²⁺', Pb: 'Pb²⁺' };
  push(202, 'cell-rep', 'd-cell', 'diagram', 2, r => {
    const [a, c] = r.shuffle(EC).slice(0, 2), left = r.pick([a, c]), right = left === a ? c : a;
    const beaker = (x, m) => pa(`M${x},70 L${x},170 L${x + 100},170 L${x + 100},70`, { w: 2 }) + rc(x + 2, 95, 96, 73, { f: '#dfe8f0', c: 'none' }) + rc(x + 40, 50, 20, 100, { f: m[2], c: K.ink, w: 1.2 }) + tx(x + 50, 186, `${m[0]} in ${ion[m[0]]}(aq)`, { z: 11 }) + tx(x + 50, 202, `E° = ${sgn2(m[1])} V`, { z: 10.5, c: K.gray });
    let b = beaker(20, left) + beaker(240, right) + pa('M100,115 L100,82 Q170,46 260,82 L260,115', { w: 8, c: '#e9d7a8' }) + tx(180, 96, 'salt bridge', { z: 10 }) + ln(70, 50, 70, 24) + ln(70, 24, 160, 24) + ci(180, 24, 16, { f: '#fff' }) + tx(180, 29, 'V', { b: 1 }) + ln(196, 24, 290, 24) + ln(290, 24, 290, 50);
    const anode = left[1] < right[1] ? left : right, cath = anode === left ? right : left, E = +(cath[1] - anode[1]).toFixed(2);
    const kind = r.pick(['anode', 'emf']);
    if (kind === 'anode') return { text: `The cell is set up as shown. Which statement is correct?${fig(360, 210, b, 'Two half cells joined by a salt bridge and a voltmeter')}`,
      opts: mcq([`${anode[0]} is the anode; electrons flow from ${anode[0]} to ${cath[0]} in the wire`, `${cath[0]} is the anode; electrons flow from ${cath[0]} to ${anode[0]} in the wire`, `${anode[0]} is the cathode; electrons flow from ${cath[0]} to ${anode[0]} in the wire`, `Electrons flow through the salt bridge from ${anode[0]} to ${cath[0]}`], `${anode[0]} is the anode; electrons flow from ${anode[0]} to ${cath[0]} in the wire`, 'Mixed up anode and cathode, or where electrons travel'),
      hints: ['The electrode with the lower (more negative) E° is oxidised.'], sol: `${anode[0]} has the lower E° (${sgn2(anode[1])} V), so it is oxidised: it is the anode (negative). Electrons travel in the external wire from ${anode[0]} to ${cath[0]}; ions, not electrons, move in the salt bridge.` };
    const wrongs = [+(cath[1] + anode[1]).toFixed(2), +(anode[1] - cath[1]).toFixed(2), +(Math.abs(cath[1]) + Math.abs(anode[1]) + 0.1).toFixed(2)].filter(v => v !== E);
    const list = [E, ...new Set(wrongs)].slice(0, 4); while (list.length < 4) list.push(+(E + 0.2 * list.length).toFixed(2));
    return { text: `What is the standard emf of the cell shown?${fig(360, 210, b, 'Two half cells joined by a salt bridge and a voltmeter')}`,
      opts: mcq(list.map(v => sgn2(v) + ' V'), sgn2(E) + ' V', 'Did not use E°cathode − E°anode'),
      hints: ['E°cell = E°cathode − E°anode, with the cathode being the one with the higher E°.'], sol: `Cathode ${cath[0]}, anode ${anode[0]}: E°cell = ${sgn2(cath[1])} − (${sgn2(anode[1])}) = ${E.toFixed(2)} V. Do not multiply E° by the number of electrons.` };
  });

  /* Energy profile: read Ea and ΔH */
  push(203, 'collision', 'd-profile', 'diagram', 2, r => {
    const eR = r.pick([40, 60, 80]), eP = r.pick([10, 20, 100, 110]), eT = Math.max(eR, eP) + r.pick([50, 70, 90]);
    const Y = e => 190 - e * 0.85, x0 = 60;
    let b = axes(x0, 200, 300, 185, 'reaction coordinate', 'E / kJ mol⁻¹');
    b += plot(s => s < 0.5 ? eR + (eT - eR) * Math.exp(-Math.pow((s - 0.5) / 0.16, 2)) : eP + (eT - eP) * Math.exp(-Math.pow((s - 0.5) / 0.16, 2)), 0, 1, s => x0 + 10 + s * 270, Y, { c: C.teal });
    [[eR, 'R'], [eP, 'P'], [eT, 'TS']].forEach(([e, n]) => { b += ln(x0, Y(e), x0 + 300, Y(e), { c: K.gray, w: 0.8, d: '3 4' }) + tx(x0 - 6, Y(e) + 4, String(e), { a: 'end', z: 10.5 }); });
    b += tx(x0 + 24, Y(eR) - 6, 'reactants', { z: 10.5, a: 'start' }) + tx(x0 + 290, Y(eP) - 6, 'products', { z: 10.5, a: 'end' });
    const Ea = eT - eR, dH = eP - eR, Eb = eT - eP, ask = r.pick(['Ea', 'dH', 'Eb']);
    const right = ask === 'Ea' ? Ea : ask === 'dH' ? dH : Eb, cand = [Ea, dH, Eb, eT, -dH].filter((v, i, a) => a.indexOf(v) === i && v !== right).slice(0, 3);
    const lab2 = { Ea: 'the activation energy of the forward reaction', dH: 'ΔH of the reaction', Eb: 'the activation energy of the backward reaction' }[ask];
    return { text: `Read the energy profile. What is ${lab2}?${fig(380, 220, b, 'Energy profile of a reaction with labelled energies')}`,
      opts: mcq([right, ...cand].map(v => sgn(v) + ' kJ mol⁻¹'), sgn(right) + ' kJ mol⁻¹', 'Read the wrong pair of levels'),
      hints: ['Ea (forward) = E(TS) − E(reactants); ΔH = E(products) − E(reactants).'], sol: `E<sub>a</sub>(forward) = ${eT} − ${eR} = ${Ea}; ΔH = ${eP} − ${eR} = ${sgn(dH)} (${dH < 0 ? 'exothermic' : 'endothermic'}); E<sub>a</sub>(backward) = ${eT} − ${eP} = ${Eb} kJ mol⁻¹. Answer: ${sgn(right)} kJ mol⁻¹.` };
  });

  /* Half-life read from a decay curve */
  push(203, 'half-life', 'd-read', 'diagram', 2, r => {
    const th = r.pick([10, 15, 20, 25, 30]), x0 = 60, y0 = 180, W = 300, tmax = th * 4, X = t => x0 + t / tmax * W, Y = c => y0 - c * 1.5;
    let b = axes(x0, y0, W + 15, 165, 't / min', '[R] / mM');
    for (let t = 0; t <= tmax; t += th / 2) b += ln(X(t), y0, X(t), y0 - 150, { c: K.light, w: 0.8 }) + (t % th === 0 && t < tmax ? tx(X(t), y0 + 15, String(t), { z: 10 }) : '');
    [100, 75, 50, 25].forEach(c => { b += ln(x0, Y(c), x0 + W, Y(c), { c: K.light, w: 0.8 }) + tx(x0 - 5, Y(c) + 4, String(c), { a: 'end', z: 10 }); });
    b += plot(t => 100 * Math.pow(0.5, t / th), 0, tmax, X, Y, { c: C.teal });
    const k = +(0.693 / th).toFixed(4), ask = r.pick(['t', 'k']);
    if (ask === 't') return { text: `The graph shows [R] against time for a first order reaction. What is the half-life?${fig(380, 205, b, 'Concentration falling with time')}`, opts: mcq([th, 2 * th, th / 2, 3 * th].map(v => v + ' min'), th + ' min', 'Read the time to reach a different fraction'), hints: ['Find when [R] falls from 100 to 50 mM.'], sol: `[R] falls from 100 to 50 mM in ${th} min, and from 50 to 25 mM in another ${th} min: t½ = ${th} min (constant, as expected for first order).` };
    return { text: `The graph shows [R] against time for a first order reaction. What is the rate constant k?${fig(380, 205, b, 'Concentration falling with time')}`, opts: mcq([k, +(1 / th).toFixed(4), +(th / 0.693).toFixed(2), +(0.693 * th).toFixed(2)].map(v => v + ' min⁻¹'), k + ' min⁻¹', 'Used the wrong relation between k and t½'), hints: ['Read t½ first, then use k = 0.693/t½.'], sol: `t½ = ${th} min from the graph, so k = 0.693/${th} = ${k} min⁻¹.` };
  });

  /* Crystal field: count unpaired electrons */
  push(205, 'cft', 'd-unpaired', 'diagram', 3, r => {
    const c = r.pick([['[Fe(CN)₆]⁴⁻', 6, 1, 'Fe²⁺'], ['[Fe(H₂O)₆]²⁺', 6, 0, 'Fe²⁺'], ['[CoF₆]³⁻', 6, 0, 'Co³⁺'], ['[Co(NH₃)₆]³⁺', 6, 1, 'Co³⁺'], ['[Mn(CN)₆]³⁻', 4, 1, 'Mn³⁺'], ['[MnF₆]³⁻', 4, 0, 'Mn³⁺'], ['[Fe(CN)₆]³⁻', 5, 1, 'Fe³⁺'], ['[Cr(H₂O)₆]³⁺', 3, 0, 'Cr³⁺']]);
    const [name, d, strong, m] = c;
    let t2 = [0, 0, 0], eg = [0, 0], n = d;
    if (strong) { for (let i = 0; i < Math.min(n, 6); i++) t2[i % 3]++; n -= Math.min(n, 6); for (let i = 0; i < n; i++) eg[i % 2]++; }
    else { const o = [0, 1, 2, 3, 4]; for (let i = 0; i < Math.min(n, 5); i++) (o[i] < 3 ? t2 : eg)[o[i] < 3 ? o[i] : o[i] - 3]++; n -= Math.min(n, 5); for (let i = 0; i < n; i++) t2[i % 3]++; }
    const unp = t2.concat(eg).filter(v => v === 1).length, mu = Math.sqrt(unp * (unp + 2));
    const gap = strong ? 90 : 40, yE = 130 - gap;
    let b = tx(190, 20, name + ` (${m}, d${'⁰¹²³⁴⁵⁶⁷⁸⁹'[d]})`, { b: 1, z: 13 }) + tx(190, 38, strong ? 'strong field ligand: Δo > P' : 'weak field ligand: Δo < P', { z: 11, c: strong ? K.red : K.blue });
    for (let i = 0; i < 2; i++) b += ln(150 + i * 50, yE, 186 + i * 50, yE, { c: K.red, w: 2.4 });
    for (let i = 0; i < 3; i++) b += ln(125 + i * 50, 130, 161 + i * 50, 130, { c: K.blue, w: 2.4 });
    b += dbl(100, yE, 100, 130) + tx(94, (yE + 130) / 2 + 4, 'Δo', { a: 'end', b: 1 }) + tx(300, yE + 4, `e${sb('g')}`, { a: 'start', c: K.red, b: 1 }) + tx(300, 134, `t${sb('2g')}`, { a: 'start', c: K.blue, b: 1 });
    b += tx(190, 160, 'Fill the levels with the metal\'s d electrons.', { z: 10.5, c: K.gray });
    return { text: `Using the splitting diagram, how many unpaired electrons does ${name} have?${fig(380, 170, b, 'Octahedral crystal field splitting diagram')}`,
      opts: mcq([0, 1, 2, 3, 4, 5].filter(v => v !== unp).slice(0, 3).concat(unp).map(String), String(unp), 'Filled the levels without comparing Δo with the pairing energy'),
      hints: [strong ? 'Large Δo: pair up in t2g before using eg.' : 'Small Δo: put one electron in each of the five orbitals before pairing.'],
      sol: `${m} is d${'⁰¹²³⁴⁵⁶⁷⁸⁹'[d]}. ${strong ? 'Low spin' : 'High spin'}: t<sub>2g</sub>${'⁰¹²³⁴⁵⁶'[t2.reduce((a, v) => a + v, 0)]} e<sub>g</sub>${'⁰¹²³⁴'[eg.reduce((a, v) => a + v, 0)]}, so ${unp} unpaired electron${unp === 1 ? '' : 's'}; spin-only μ = ${mu.toFixed(2)} BM.` };
  });

  /* Isomer drawings: cis/trans, fac/mer */
  push(205, 'isomerism', 'd-isomer', 'diagram', 2, r => {
    const kind = r.pick(['cis', 'trans', 'fac', 'mer']);
    let b;
    if (kind === 'cis' || kind === 'trans') {
      const L4 = kind === 'cis' ? ['Cl', 'Cl', 'NH₃', 'NH₃'] : ['Cl', 'NH₃', 'Cl', 'NH₃'], cx = 150, cy = 90, P2 = [[cx - 50, cy + 4], [cx, cy - 42], [cx + 50, cy + 4], [cx, cy + 54]];
      b = ln(cx - 36, cy, cx + 36, cy) + ln(cx, cy - 36, cx, cy + 36) + ci(cx, cy, 14, { f: '#9aa6b2', c: 'none' }) + tx(cx, cy + 4.5, 'Pt', { b: 1, c: '#fff', z: 12 }) + L4.map((l, i) => tx(P2[i][0], P2[i][1], l, { b: 1, z: 12, c: l === 'Cl' ? '#2a9d5c' : K.blue })).join('');
      return { text: `The diagram shows one isomer of [Pt(NH₃)₂Cl₂] (square planar). Which isomer is it?${fig(300, 160, b, 'Square planar platinum complex')}`, opts: mcq(['cis', 'trans', 'fac', 'mer'], kind, 'Mixed up the names of geometrical isomers'), hints: ['Are the two Cl ligands next to each other (90°) or opposite (180°)?'], sol: kind === 'cis' ? 'The two Cl are at 90° to each other: cis. cis-[Pt(NH₃)₂Cl₂] (cisplatin) is an anticancer drug.' : 'The two Cl are opposite each other (180°): trans.' };
    }
    const Ls = kind === 'fac' ? [1, 1, 1, 0, 0, 0] : [1, 1, 0, 1, 0, 0], cx = 150, cy = 92, P2 = [[cx, cy - 52], [cx - 46, cy + 8], [cx + 22, cy + 26], [cx + 46, cy - 8], [cx - 22, cy - 26], [cx, cy + 52]];
    b = pa(`M${P2[1]} L${P2[2]} L${P2[3]} L${P2[4]} Z`, { c: K.gray, w: 1 }) + P2.map(([x, y]) => ln(cx, cy, x, y, { w: 1.4 })).join('') + ci(cx, cy, 12, { f: '#c77d4a', c: 'none' }) + tx(cx, cy + 4, 'Co', { z: 10.5, b: 1, c: '#fff' }) + P2.map(([x, y], i) => ci(x, y, 8, { f: Ls[i] ? K.blue : '#2a9d5c', c: 'none' })).join('');
    b += ci(240, 60, 7, { f: K.blue, c: 'none' }) + tx(252, 64, 'NH₃', { a: 'start', z: 11 }) + ci(240, 84, 7, { f: '#2a9d5c', c: 'none' }) + tx(252, 88, 'NO₂⁻', { a: 'start', z: 11 });
    return { text: `The diagram shows one isomer of [Co(NH₃)₃(NO₂)₃] (octahedral). Which isomer is it?${fig(300, 160, b, 'Octahedral cobalt complex')}`, opts: mcq(['fac', 'mer', 'cis', 'trans'], kind, 'Mixed up fac and mer'), hints: ['Do the three NH₃ ligands lie on one face of the octahedron, or around a meridian (two of them opposite each other)?'], sol: kind === 'fac' ? 'The three NH₃ ligands occupy one triangular face, all at 90° to each other: fac.' : 'Two NH₃ ligands are opposite each other, so the three lie around a meridian: mer.' };
  });

  /* Valence bond boxes: name the hybridisation */
  push(205, 'vbt', 'd-vbt', 'diagram', 3, r => {
    const c = r.pick([['[Co(NH₃)₆]³⁺', [2, 2, 2, 'L', 'L'], ['L'], ['L', 'L', 'L'], null, 'd²sp³, octahedral, diamagnetic'], ['[CoF₆]³⁻', [2, 1, 1, 1, 1], ['L'], ['L', 'L', 'L'], ['L', 'L', 0, 0, 0], 'sp³d², octahedral, paramagnetic'], ['[Ni(CN)₄]²⁻', [2, 2, 2, 2, 'L'], ['L'], ['L', 'L', 0], null, 'dsp², square planar, diamagnetic'], ['[NiCl₄]²⁻', [2, 2, 2, 1, 1], ['L'], ['L', 'L', 'L'], null, 'sp³, tetrahedral, paramagnetic'], ['[Ni(CO)₄]', [2, 2, 2, 2, 2], ['L'], ['L', 'L', 'L'], null, 'sp³, tetrahedral, diamagnetic']]);
    const [n, d, s4, p, d4, right] = c;
    let b = tx(60, 24, n, { b: 1, z: 13, a: 'start' }) + tx(100, 52, '3d', { z: 10.5, c: K.gray }) + tx(172, 52, '4s', { z: 10.5, c: K.gray }) + tx(220, 52, '4p', { z: 10.5, c: K.gray }) + tx(300, 52, '4d', { z: 10.5, c: K.gray });
    b += orow(60, 58, d) + orow(164, 58, s4) + orow(196, 58, p) + (d4 ? orow(260, 58, d4) : '') + obox(60, 100, 'L') + tx(82, 114, 'pair from a ligand', { a: 'start', z: 10.5 });
    const all = ['d²sp³, octahedral, diamagnetic', 'sp³d², octahedral, paramagnetic', 'dsp², square planar, diamagnetic', 'sp³, tetrahedral, paramagnetic', 'sp³, tetrahedral, diamagnetic'];
    return { text: `The orbital diagram shows the bonding in ${n}. What are the hybridisation, shape and magnetic behaviour?${fig(360, 130, b, 'Orbital box diagram of a complex')}`,
      opts: mcq(r.shuffle(all.filter(t => t !== right)).slice(0, 3).concat(right), right, 'Did not count which orbitals hold ligand pairs'),
      hints: ['List the orbitals filled by ligand pairs (red), then check for unpaired electrons.'], sol: `Ligand pairs fill ${right.split(',')[0]} orbitals, giving ${right}.` };
  });

  /* Spin-only moment from orbital boxes */
  push(204, 'magnetic', 'd-mu', 'diagram', 2, r => {
    const c = r.pick([['Ti³⁺', 1], ['V³⁺', 2], ['Cr³⁺', 3], ['Mn²⁺', 5], ['Fe²⁺', 6], ['Fe³⁺', 5], ['Co²⁺', 7], ['Ni²⁺', 8], ['Cu²⁺', 9], ['Zn²⁺', 10]]), [n, d] = c;
    const e = [0, 0, 0, 0, 0]; for (let i = 0; i < d; i++) e[i % 5]++;
    const unp = e.filter(v => v === 1).length, mu = Math.sqrt(unp * (unp + 2));
    const b = tx(30, 28, `${n}: [Ar] 3d${'⁰¹²³⁴⁵⁶⁷⁸⁹'[d] || '¹⁰'}`, { a: 'start', b: 1, z: 13 }) + orow(40, 44, e, 26) + tx(105, 84, '3d', { z: 10.5, c: K.gray });
    const vals = [0, 1.73, 2.83, 3.87, 4.90, 5.92], right = mu.toFixed(2) + ' BM';
    return { text: `The diagram shows the 3d electrons of ${n} (high spin). What is its spin-only magnetic moment?${fig(240, 96, b, '3d orbital boxes')}`,
      opts: mcq(r.shuffle(vals.filter(v => v.toFixed(2) !== mu.toFixed(2))).slice(0, 3).map(v => v.toFixed(2) + ' BM').concat(right), right, 'Counted all d electrons instead of the unpaired ones'),
      hints: ['Count the boxes with a single arrow, then use μ = √(n(n + 2)).'], sol: `${unp} unpaired electron${unp === 1 ? '' : 's'}: μ = √(${unp} × ${unp + 2}) = ${mu.toFixed(2)} BM.` };
  });

  /* SN1 or SN2 from the energy profile */
  push(206, 'sn', 'd-profile', 'diagram', 2, r => {
    const two = r.pick([true, false]), x0 = 40, y0 = 170;
    let b = axes(x0, y0, 300, 155, 'reaction coordinate', 'energy');
    const f = two ? s => 0.35 - 0.1 * s + 0.55 * Math.exp(-Math.pow((s - 0.3) / 0.1, 2)) + 0.25 * Math.exp(-Math.pow((s - 0.5) / 0.12, 2)) + 0.4 * Math.exp(-Math.pow((s - 0.72) / 0.08, 2)) - 0.05 : s => 0.35 - 0.1 * s + 0.55 * Math.exp(-Math.pow((s - 0.5) / 0.15, 2));
    b += plot(f, 0, 1, s => x0 + 10 + s * 280, v => y0 - v * 150, { c: C.teal }) + tx(x0 + 20, y0 - 0.35 * 150 - 8, 'RX + Nu⁻', { z: 10.5, a: 'start' }) + tx(x0 + 280, y0 - 0.25 * 150 - 8, 'RNu + X⁻', { z: 10.5, a: 'end' });
    const right = two ? 'SN1: two steps through a carbocation intermediate' : 'SN2: one step through a single transition state';
    return { text: `The energy profile is for the hydrolysis of an alkyl halide. Which mechanism does it show?${fig(360, 190, b, 'Energy profile of a substitution reaction')}`,
      opts: mcq(['SN1: two steps through a carbocation intermediate', 'SN2: one step through a single transition state', 'SN1: one step, with inversion of configuration', 'SN2: two steps through a carbanion intermediate'], right, 'Did not count the humps (transition states) and the dip (intermediate)'),
      hints: ['Each hump is a transition state; a dip between two humps is an intermediate.'], sol: two ? 'Two humps with a dip between them: a two-step reaction through a carbocation. The first, higher hump is the slow ionisation step. Typical of 3° halides.' : 'A single hump: bond making and bond breaking happen together. Typical of CH₃X and 1° halides, with inversion of configuration.' };
  });

  /* Lucas test result */
  push(207, 'lucas', 'd-lucas', 'diagram', 1, r => {
    const k = r.pick([['immediately', '3°', '#b9bec4', '2-methylpropan-2-ol'], ['after about 5 minutes', '2°', '#d6dade', 'propan-2-ol'], ['not at room temperature', '1°', '#eef6fb', 'propan-1-ol']]);
    const b = pa('M60,20 L60,120 Q78,140 96,120 L96,20', { w: 1.6 }) + pa('M61,60 L61,120 Q78,138 95,120 L95,60 Z', { f: k[2], c: 'none' }) + tx(150, 70, 'Lucas reagent added:', { a: 'start', z: 11 }) + tx(150, 88, `turbid ${k[0]}`, { a: 'start', z: 11.5, b: 1 });
    return { text: `An alcohol C₃H₈O or C₄H₁₀O is shaken with Lucas reagent. The result is shown. Which alcohol could it be?${fig(340, 150, b, 'Test tube in a Lucas test')}`,
      opts: mcq(['2-methylpropan-2-ol', 'propan-2-ol', 'propan-1-ol', 'ethanol'], k[3], 'Mixed up the speed of the Lucas test with the class of the alcohol'),
      hints: ['Faster turbidity means a more stable carbocation.'], sol: `Turbidity ${k[0]} means a ${k[1]} alcohol: ${k[3]}. Order of reactivity 3° > 2° > 1°.` };
  });

  /* Osmosis direction */
  push(201, 'osmotic', 'd-flow', 'diagram', 2, r => {
    const a = r.pick([0.1, 0.2, 0.5]), bb = r.pick([0.1, 0.2, 0.5].filter(v => v !== a));
    let b = pa('M30,30 L30,150 L330,150 L330,30', { w: 2 }) + ln(180, 50, 180, 150, { c: C.amber, w: 3, d: '3 3' }) + rc(32, 70, 146, 78, { f: '#e4f0fa', c: 'none' }) + rc(182, 70, 146, 78, { f: '#e4f0fa', c: 'none' });
    b += tx(105, 112, `${a} M glucose`, { b: 1, z: 12 }) + tx(255, 112, `${bb} M glucose`, { b: 1, z: 12 }) + tx(180, 172, 'semipermeable membrane', { z: 10.5, c: C.amber }) + tx(105, 60, 'side A', { z: 11 }) + tx(255, 60, 'side B', { z: 11 });
    const right = a < bb ? 'Water moves from side A to side B' : 'Water moves from side B to side A';
    return { text: `Two glucose solutions are separated by a semipermeable membrane as shown. What happens?${fig(360, 182, b, 'Two solutions separated by a membrane')}`,
      opts: mcq(['Water moves from side A to side B', 'Water moves from side B to side A', 'Glucose moves from the stronger to the weaker side', 'Nothing moves, because both are glucose'], right, 'Thought the solute moves, or reversed the direction of osmosis'),
      hints: ['Solvent flows towards the more concentrated solution (higher osmotic pressure).'], sol: `Only water can cross the membrane. It flows from the more dilute solution into the more concentrated one, so ${right.charAt(0).toLowerCase() + right.slice(1)}. Side ${a > bb ? 'A' : 'B'} is hypertonic.` };
  });

  /* DNA complementary strand */
  push(210, 'nucleic', 'd-pair', 'diagram', 2, r => {
    const comp = { A: 'T', T: 'A', G: 'C', C: 'G' }, seq = Array.from({ length: 6 }, () => r.pick(['A', 'T', 'G', 'C'])).join('');
    const c = seq.split('').map(x => comp[x]).join(''), col = { A: '#d1495b', T: '#2a9d5c', G: '#1f6fb2', C: '#e0a31f' };
    let b = tx(20, 34, '5′', { z: 11, c: K.gray }) + seq.split('').map((x, i) => rc(40 + i * 40, 18, 34, 24, { f: col[x], c: 'none', rx: 4 }) + tx(57 + i * 40, 35, x, { b: 1, c: '#fff' }) + ln(57 + i * 40, 44, 57 + i * 40, 66, { c: K.gray, d: '3 3', w: 1.2 }) + rc(40 + i * 40, 68, 34, 24, { f: '#fff', c: K.gray, rx: 4 }) + tx(57 + i * 40, 85, '?', { c: K.gray })).join('') + tx(298, 34, '3′', { z: 11, c: K.gray });
    const rna = c.replace(/T/g, 'U'), list = [c];
    for (const t of [rna, c.split('').reverse().join(''), seq, c.replace(/[GC]/g, x => x === 'G' ? 'A' : 'T'), seq.replace(/T/g, 'U'), 'ATGCAT', 'GCTAGC']) if (list.length < 4 && !list.includes(t)) list.push(t);
    return { text: `One strand of a DNA segment is shown. Which sequence (read left to right) is the complementary strand?${fig(320, 100, b, 'DNA strand with unknown partner')}`,
      opts: list.slice(0, 4).map(t => t === c ? { t, ok: true } : { t, mc: t === rna ? 'Used uracil, which is found only in RNA' : 'Did not pair A with T and G with C' }),
      hints: ['A pairs with T (two H-bonds), G pairs with C (three H-bonds).'], sol: `Pair each base: ${seq} → ${c}. The partner strand runs the opposite way (3′ to 5′, left to right). In RNA, U would replace T.` };
  });

  /* Haworth anomer */
  push(210, 'glucose', 'd-anomer', 'diagram', 2, r => {
    const alpha = r.pick([true, false]), x = 60, y = 50;
    const P2 = { C5: [x + 25, y], O: [x + 85, y], C1: [x + 115, y + 30], C2: [x + 85, y + 60], C3: [x + 25, y + 60], C4: [x - 5, y + 30] };
    let b = pl([P2.C5, P2.O, P2.C1], { w: 1.6 }) + pl([P2.C1, P2.C2, P2.C3, P2.C4], { w: 4 }) + pl([P2.C4, P2.C5], { w: 1.6 }) + tx(P2.O[0], P2.O[1] - 5, 'O', { b: 1, c: K.red, z: 12 });
    const v = (p, up, Lu = 22) => ln(p[0], p[1], p[0], p[1] - Lu) + ln(p[0], p[1], p[0], p[1] + 22) + tx(p[0], p[1] - Lu - 4, up ? 'OH' : 'H', { z: 10.5, c: up ? K.red : K.ink }) + tx(p[0], p[1] + 34, up ? 'H' : 'OH', { z: 10.5, c: up ? K.ink : K.red });
    b += ln(P2.C5[0], P2.C5[1], P2.C5[0], P2.C5[1] - 22) + tx(P2.C5[0], P2.C5[1] - 26, 'CH₂OH', { z: 10.5 }) + v(P2.C1, !alpha) + v(P2.C2, false, 14) + v(P2.C3, true, 14) + v(P2.C4, false) + tx(P2.C1[0] + 14, P2.C1[1] + 4, 'C1', { z: 10, c: K.gray, a: 'start' });
    const right = alpha ? 'α-D-glucopyranose' : 'β-D-glucopyranose';
    return { text: `Which form of glucose is drawn here?${fig(260, 165, b, 'Haworth ring of glucose')}`,
      opts: mcq(['α-D-glucopyranose', 'β-D-glucopyranose', 'α-D-fructofuranose', 'open-chain D-glucose'], right, 'Looked at the wrong carbon or reversed α and β'),
      hints: ['Compare the –OH on C1 (next to the ring O) with the CH₂OH group on C5.'], sol: alpha ? 'The C1–OH points down, opposite to CH₂OH: α-anomer.' : 'The C1–OH points up, on the same side as CH₂OH: β-anomer.' };
  });
})(typeof window !== 'undefined' ? window : this);
