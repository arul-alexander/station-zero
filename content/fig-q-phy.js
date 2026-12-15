/* Physics questions that are answered from a picture: pick the right graph, or read a diagram and answer.
   Board papers ask "draw the graph of ..." and "the diagram shows ..."; these train both. Drawing helpers come from fig-phy.js. */
(function (root) {
  const Q = root.SZQ = root.SZQ || [];
  const G = root.SZFIG; if (!G) return;
  const { K, svg, ln, ar, dbl, pl, pg, pa, ci, rc, tx, sb, sp, dot, mid, res, cell, meter, diode, rad, trace, head } = G;
  const fig = (w, h, body, label) => `<figure class="fig qfig">${svg(w, h, body, label)}</figure>`;
  const T = { 1: {}, 2: {} };
  const topic = { 'gauss-apps': "Gauss's law applications", coulomb: "Coulomb's law", 'field-lines': 'Field lines', potential: 'Electrostatic potential', capacitance: 'Capacitance', 'cap-energy': 'Energy stored', resistivity: 'Temperature dependence', 'emf-internal': 'Combination of cells', bridge: 'Meter bridge', 'b-wire': 'Biot-Savart and Ampere', 'charge-in-b': 'Lorentz force', 'force-wire': 'Force between currents', materials: 'Magnetic materials', generator: 'AC generator', lenz: 'Eddy currents', reactance: 'Reactance', resonance: 'Resonance', phasor: 'Phasors', lens: 'Thin lenses', mirror: 'Spherical mirrors', tir: 'Total internal reflection', ydse: 'Young double slit', photoelectric: 'Photoelectric effect', debroglie: 'Matter waves', spectra: 'Hydrogen spectrum', 'nuclear-size': 'Nuclear size', junction: 'p-n junction', rectifier: 'Rectifiers', doping: 'Extrinsic semiconductors', bands: 'Energy bands' };
  const L = 'abcd';

  /* ---------- "Which graph shows ...": four small graphs, answer by letter ---------- */
  const SH = {
    lineO: [x => 0.9 * x, 'a straight line through the origin (y ∝ x)'],
    lineI: [x => 0.28 + 0.62 * x, 'a straight line with a positive intercept'],
    lineD: [x => 0.9 - 0.8 * x, 'a straight line falling as x rises'],
    hyp: [x => 0.09 / x, 'a curve falling as 1/x'],
    invsq: [x => 0.03 / (x * x), 'a curve falling as 1/x², faster than 1/x'],
    invsqrt: [x => 0.28 / Math.sqrt(x), 'a curve falling as 1/√x, slower than 1/x'],
    const: [x => 0.55, 'a horizontal line (no dependence)'],
    sqrt: [x => 0.9 * Math.sqrt(x), 'a curve rising as √x'],
    cbrt: [x => 0.92 * Math.cbrt(x), 'a curve rising as x^(1/3)'],
    parab: [x => 0.92 * x * x, 'a parabola rising as x²'],
    decay: [x => 0.85 * Math.exp(-4 * x) + 0.06, 'a curve falling steeply then levelling off'],
    grow: [x => 0.02 * (Math.exp(4 * x) - 1), 'a curve that stays near zero, then rises steeply'],
    sat: [x => 0.85 * (1 - Math.exp(-5 * x)), 'a curve that rises and then levels off'],
    peak: [x => 0.88 / (1 + Math.pow(9 * (x - 0.45), 2)) + 0.04, 'a curve with a sharp peak'],
    shell: [x => x < 0.35 ? 0 : 0.9 * Math.pow(0.35 / x, 2), 'zero inside, then falling as 1/r² outside'],
    shellV: [x => x < 0.35 ? 0.8 : 0.8 * 0.35 / x, 'constant inside, then falling as 1/r outside'],
    thresh: [x => x < 0.3 ? null : 1.2 * (x - 0.3), 'a straight line that starts at a threshold value'],
    sine: [x => 0.5 + 0.4 * Math.sin(4 * Math.PI * x), 'a sine curve'],
    half: [x => 0.15 + 0.7 * Math.max(0, Math.sin(4 * Math.PI * x)), 'half-wave pulses with gaps'],
    full: [x => 0.15 + 0.7 * Math.abs(Math.sin(4 * Math.PI * x)), 'full-wave pulses with no gaps'],
    ripple: [x => 0.72 + 0.1 * Math.abs(Math.sin(4 * Math.PI * x)), 'nearly steady with a small ripple']
  };
  const panel = (x0, y0, sh, l, xl, yl, wave) => {
    const ox = x0 + 18, oy = y0 + (wave ? 104 : 104), w = 118, h = 88; const f = SH[sh][0];
    let s = rc(x0 + 2, y0 + 2, 146, 120, { c: K.light, rx: 6, f: '#fff' }) + tx(x0 + 140, y0 + 18, `(${l})`, { a: 'end', b: 1, z: 12.5 });
    s += ar(ox, oy, ox + w + 6, oy, { s: 6, w: 1.1 }) + ar(ox, oy, ox, oy - h - 6, { s: 6, w: 1.1 }) + tx(ox + w + 4, oy + 12, xl, { a: 'end', i: 1, z: 10.5 }) + tx(ox + 5, oy - h + 2, yl, { a: 'start', i: 1, z: 10.5 });
    let seg = [], out = '';
    for (let i = 0; i <= 120; i++) { const x = 0.02 + 0.98 * i / 120, y = f(x); if (y === null || y > 1.02 || y < -0.01) { if (seg.length > 1) out += pl(seg, { c: K.red, w: 2 }); seg = []; continue; } seg.push([ox + x * w, oy - y * h]); }
    if (seg.length > 1) out += pl(seg, { c: K.red, w: 2 });
    return s + out;
  };
  function graphQ(id, ch, leaf, diff, prompt, xl, yl, right, wrong, why, hint) {
    Q.push({ id, ch, topic: topic[leaf], leaf, skill: 'graph', diff, gen: r => {
      const order = r.shuffle([right].concat(r.shuffle(wrong).slice(0, 3)));
      let body = ''; order.forEach((sh, i) => { body += panel((i % 2) * 152, Math.floor(i / 2) * 126, sh, L[i], xl, yl); });
      const k = order.indexOf(right);
      return { fixed: true, text: `${prompt}${fig(304, 252, body, 'Four graphs labelled a to d')}`,
        opts: order.map((sh, i) => i === k ? { t: `Graph (${L[i]})`, ok: true } : { t: `Graph (${L[i]})`, mc: 'Picked ' + SH[sh][1] }),
        hints: [hint], sol: `Graph (${L[k]}): ${SH[right][1]}. ${why}` }; } });
  }
  graphQ('C01-g-coulomb', 1, 'coulomb', 2, 'Which graph shows how the force F between two point charges varies with their separation r?', 'r', 'F', 'invsq', ['lineD', 'lineI', 'const', 'sat'], 'F = kq₁q₂/r², so doubling r makes F one quarter.', 'Write the formula and see what power of r it has.');
  graphQ('C01-g-shell', 1, 'gauss-apps', 3, 'Which graph shows the electric field E against distance r from the centre of a uniformly charged thin spherical shell?', 'r', 'E', 'shell', ['invsq', 'shellV', 'const', 'lineO'], 'Inside the shell no charge is enclosed, so E = 0. Outside, E = kq/r², as if all the charge were at the centre.', 'Use Gauss\'s law for a sphere drawn inside the shell and one drawn outside it.');
  graphQ('C02-g-potential', 2, 'potential', 3, 'Which graph shows the potential V against distance r from the centre of a charged conducting sphere?', 'r', 'V', 'shellV', ['shell', 'hyp', 'lineD', 'const'], 'E = 0 inside, so V does not change there and stays at its surface value kq/R. Outside, V = kq/r.', 'If E is zero in a region, what happens to V across it?');
  graphQ('C02-g-qv', 2, 'capacitance', 1, 'Which graph shows the charge Q on a capacitor against the voltage V across it?', 'V', 'Q', 'lineO', ['parab', 'hyp', 'const', 'sat'], 'Q = CV with C fixed by the geometry, so Q ∝ V: a straight line through the origin with slope C.', 'Q = CV. Is C a constant?');
  graphQ('C02-g-energy', 2, 'cap-energy', 2, 'Which graph shows the energy U stored in a capacitor of fixed C against the voltage V across it?', 'V', 'U', 'parab', ['lineO', 'sat', 'hyp', 'const'], 'U = ½CV², so U grows as V².', 'Which formula for U uses C and V only?');
  graphQ('C03-g-ohmic', 3, 'resistivity', 1, 'Which graph shows current I against voltage V for a metal wire kept at constant temperature?', 'V', 'I', 'lineO', ['grow', 'sat', 'hyp', 'parab'], 'Ohm\'s law: I = V/R with R constant, so I ∝ V.', 'What stays constant for a metal at a fixed temperature?');
  graphQ('C03-g-metal', 3, 'resistivity', 2, 'Which graph shows the resistivity ρ of a metal such as copper against temperature T?', 'T', 'ρ', 'lineI', ['decay', 'lineO', 'const', 'hyp'], 'ρ = ρ₀[1 + α(T − T₀)] with α positive: it rises almost linearly and is not zero at the start.', 'Does heating make collisions more or less frequent?');
  graphQ('C03-g-semi', 3, 'resistivity', 2, 'Which graph shows the resistivity ρ of a semiconductor such as silicon against temperature T?', 'T', 'ρ', 'decay', ['lineI', 'grow', 'const', 'lineO'], 'Heating frees many more carriers, so n rises sharply and ρ falls.', 'What does heating do to the number of free charge carriers?');
  graphQ('C03-g-terminal', 3, 'emf-internal', 2, 'Which graph shows the terminal voltage V of a cell against the current I it supplies?', 'I', 'V', 'lineD', ['lineI', 'const', 'hyp', 'lineO'], 'V = E − Ir: a straight line with intercept E and slope −r.', 'Write V in terms of E, I and r.');
  graphQ('C04-g-wire', 4, 'b-wire', 2, 'Which graph shows the magnetic field B against distance r from a long straight wire carrying a steady current?', 'r', 'B', 'hyp', ['lineD', 'const', 'lineO', 'sat'], 'B = μ₀I/2πr, so B ∝ 1/r. It is not 1/r², which is for a point charge.', 'Recall the formula from Ampere\'s law.');
  graphQ('C06-g-generator', 6, 'generator', 1, 'Which graph shows the emf ε of an AC generator against time t?', 't', 'ε', 'sine', ['const', 'lineO', 'full', 'sat'], 'ε = NBAω sin ωt: a sine curve that changes sign every half turn.', 'The flux changes as cos ωt. What is its rate of change?');
  graphQ('C07-g-xl', 7, 'reactance', 1, 'Which graph shows the inductive reactance X<sub>L</sub> against the frequency f?', 'f', 'X', 'lineO', ['hyp', 'const', 'parab', 'lineD'], 'X<sub>L</sub> = 2πfL, so X<sub>L</sub> ∝ f.', 'Write X<sub>L</sub> in terms of f.');
  graphQ('C07-g-xc', 7, 'reactance', 2, 'Which graph shows the capacitive reactance X<sub>C</sub> against the frequency f?', 'f', 'X', 'hyp', ['lineO', 'lineD', 'const', 'parab'], 'X<sub>C</sub> = 1/(2πfC), so X<sub>C</sub> ∝ 1/f.', 'Write X<sub>C</sub> in terms of f.');
  graphQ('C07-g-resonance', 7, 'resonance', 2, 'Which graph shows the current amplitude I in a series LCR circuit against the angular frequency ω of the supply?', 'ω', 'I', 'peak', ['sat', 'lineD', 'hyp', 'lineO'], 'The current is largest at ω₀ = 1/√(LC), where X<sub>L</sub> = X<sub>C</sub> and Z = R.', 'At what frequency is the impedance least?');
  graphQ('C11-g-v0nu', 11, 'photoelectric', 2, 'Which graph shows the stopping potential V₀ against the frequency ν of the incident light?', 'ν', 'V₀', 'thresh', ['lineO', 'sat', 'hyp', 'const'], 'eV₀ = hν − φ₀: a straight line of slope h/e that starts at the threshold frequency ν₀.', 'Write Einstein\'s photoelectric equation.');
  graphQ('C11-g-iint', 11, 'photoelectric', 1, 'Which graph shows the photocurrent against the intensity of the incident light, for a fixed frequency above threshold?', 'intensity', 'I', 'lineO', ['sat', 'const', 'parab', 'thresh'], 'Each photon frees at most one electron, so the number of electrons per second, and the current, is proportional to the intensity.', 'What does intensity change: the energy of each photon or the number of photons?');
  graphQ('C11-g-v0int', 11, 'photoelectric', 2, 'Which graph shows the stopping potential V₀ against the intensity of the incident light, for a fixed frequency?', 'intensity', 'V₀', 'const', ['lineO', 'lineI', 'sat', 'hyp'], 'V₀ depends only on the frequency, through eV₀ = hν − φ₀, not on the intensity.', 'Does a brighter light give each electron more energy?');
  graphQ('C11-g-kmax', 11, 'photoelectric', 2, 'Which graph shows the maximum kinetic energy of photoelectrons against the frequency ν of the light?', 'ν', 'K', 'thresh', ['lineO', 'parab', 'sat', 'const'], 'K<sub>max</sub> = hν − φ₀: a straight line of slope h starting at ν₀. Below ν₀ no electrons come out.', 'Write K<sub>max</sub> in terms of ν.');
  graphQ('C11-g-lambdav', 11, 'debroglie', 3, 'Which graph shows the de Broglie wavelength λ of an electron against the accelerating voltage V?', 'V', 'λ', 'invsqrt', ['lineD', 'lineO', 'const', 'parab'], 'λ = h/√(2meV), so λ ∝ 1/√V.', 'Write the momentum in terms of V first.');
  graphQ('C11-g-lambdap', 11, 'debroglie', 2, 'Which graph shows the de Broglie wavelength λ of a particle against its momentum p?', 'p', 'λ', 'hyp', ['lineD', 'lineO', 'const', 'parab'], 'λ = h/p, so λ ∝ 1/p.', 'λ = h/p.');
  graphQ('C13-g-radius', 13, 'nuclear-size', 2, 'Which graph shows the nuclear radius R against the mass number A?', 'A', 'R', 'cbrt', ['lineO', 'parab', 'lineD', 'const'], 'R = R₀A<sup>1/3</sup>, so R grows slowly, as the cube root of A. Nuclear density is the same for all nuclei.', 'Nuclear volume is proportional to A.');
  graphQ('C14-g-diode', 14, 'junction', 2, 'Which graph shows the current I against the forward bias voltage V for a silicon diode?', 'V', 'I', 'grow', ['lineO', 'sat', 'hyp', 'lineD'], 'Almost no current flows until the barrier is overcome (about 0.7 V), then it rises steeply. The diode is not ohmic.', 'What must the applied voltage overcome first?');
  graphQ('C14-g-full', 14, 'rectifier', 1, 'Which graph shows the output of a full-wave rectifier without a filter?', 't', 'V', 'full', ['half', 'sine', 'ripple', 'const'], 'Both halves of each cycle give current in the same direction through the load, so there are no gaps.', 'How many diodes conduct in each cycle?');
  graphQ('C14-g-half', 14, 'rectifier', 1, 'Which graph shows the output of a half-wave rectifier?', 't', 'V', 'half', ['full', 'sine', 'ripple', 'const'], 'The single diode conducts only in one half of each cycle, so every other half is missing.', 'What happens in the half cycle when the diode is reverse biased?');
  graphQ('C14-g-filter', 14, 'rectifier', 2, 'A capacitor is connected across the load of a full-wave rectifier. Which graph shows the output now?', 't', 'V', 'ripple', ['full', 'half', 'sine', 'lineO'], 'The capacitor charges at each peak and discharges slowly through the load, so the output is nearly steady with a small ripple.', 'What does the capacitor do between the peaks?');

  /* ---------- Read the diagram, then answer ---------- */
  const push = (id, ch, leaf, skill, diff, gen) => Q.push({ id, ch, topic: topic[leaf], leaf, skill, diff, gen });
  const opts = (list, right, r, fixed) => { const o = list.map(([t, mc]) => t === right ? { t, ok: true } : { t, mc }); return fixed ? o : o; };

  /* Lens and mirror: where is the image? */
  const lensPos = [
    ['beyond 2F', 0.35 * 0 + 2.6, 'Between F and 2F on the other side: real, inverted, smaller'],
    ['at 2F', 2, 'At 2F on the other side: real, inverted, same size'],
    ['between F and 2F', 1.5, 'Beyond 2F on the other side: real, inverted, magnified'],
    ['at F', 1, 'At infinity: real, inverted, highly magnified'],
    ['between F and the lens', 0.55, 'On the same side as the object: virtual, erect, magnified']];
  push('C09-d-lens', 9, 'lens', 'diagram', 2, r => {
    const [name, u, right] = r.pick(lensPos), y = 95, xL = 200, f = 50, xo = xL - u * f;
    let b = ln(10, y, 390, y, { c: K.gray, w: 1 }) + pa(`M${xL},25 Q${xL + 16},${y} ${xL},165 Q${xL - 16},${y} ${xL},25 Z`, { f: K.sky, c: K.blue, w: 1.4 });
    for (const [x, s] of [[xL - f, 'F'], [xL + f, 'F'], [xL - 2 * f, '2F'], [xL + 2 * f, '2F']]) b += ln(x, y - 4, x, y + 4) + tx(x, y + 18, s, { z: 11 });
    b += ar(xo, y, xo, y - 38, { w: 2.6 }) + tx(xo, y - 44, 'object', { z: 11 });
    const all = lensPos.map(p => p[2]);
    return { text: `The object is ${name} of a convex lens, as shown. Where is the image formed, and what is it like?${fig(400, 175, b, 'Convex lens with an object on the axis')}`,
      opts: all.filter(t => t !== right).slice(0, 3).concat(right).map(t => t === right ? { t, ok: true } : { t, mc: 'Mixed up the image positions for a convex lens' }),
      hints: ['Draw two rays: one parallel to the axis that then passes through F, and one through the centre of the lens.'], sol: right + '. Use 1/v − 1/u = 1/f to check.' };
  });
  const mirPos = [
    ['beyond C', 2.6, 'Between C and F: real, inverted, smaller'],
    ['at C', 2, 'At C: real, inverted, same size'],
    ['between C and F', 1.5, 'Beyond C: real, inverted, magnified'],
    ['at F', 1, 'At infinity: real, inverted, highly magnified'],
    ['between F and the pole', 0.55, 'Behind the mirror: virtual, erect, magnified']];
  push('C09-d-mirror', 9, 'mirror', 'diagram', 2, r => {
    const [name, u, right] = r.pick(mirPos), y = 95, xm = 340, f = 55, xo = xm - u * f;
    let b = ln(10, y, 345, y, { c: K.gray, w: 1 }) + pa(`M${xm - 7},20 Q${xm + 8},${y} ${xm - 7},170`, { c: K.blue, w: 3 });
    for (const [x, s] of [[xm - f, 'F'], [xm - 2 * f, 'C'], [xm, 'P']]) b += ln(x, y - 4, x, y + 4) + tx(x - (s === 'P' ? 10 : 0), y + 18, s, { z: 11 });
    b += ar(xo, y, xo, y - 38, { w: 2.6 }) + tx(xo, y - 44, 'object', { z: 11 });
    const all = mirPos.map(p => p[2]);
    return { text: `The object is ${name} of a concave mirror, as shown. Where is the image formed, and what is it like?${fig(380, 175, b, 'Concave mirror with an object on the axis')}`,
      opts: all.filter(t => t !== right).slice(0, 3).concat(right).map(t => t === right ? { t, ok: true } : { t, mc: 'Mixed up the image positions for a concave mirror' }),
      hints: ['Draw a ray parallel to the axis that reflects through F, and a ray through C that comes straight back.'], sol: right + '. Use 1/v + 1/u = 1/f with f = R/2.' };
  });

  /* Total internal reflection */
  push('C09-d-tir', 9, 'tir', 'diagram', 3, r => {
    let n, i, c; do { n = r.pick([1.33, 1.5, 2.42]); i = r.pick([25, 35, 45, 55, 65]); c = Math.asin(1 / n) * 180 / Math.PI; } while (Math.abs(i - c) < 4);
    const y = 70, px = 200, L = 110, a = rad(i);
    let b = rc(10, y, 380, 110, { f: K.sky, c: 'none' }) + ln(10, y, 390, y, { w: 1.6 }) + ln(px, 15, px, 175, { d: '4 4', c: K.gray }) + tx(20, 30, 'air', { a: 'start' }) + tx(20, 168, `medium, n = ${n}`, { a: 'start' });
    b += pl([[px - L * Math.sin(a), y + L * Math.cos(a)], [px, y]], { c: K.orange, w: 2.2 }) + mid([[px - L * Math.sin(a), y + L * Math.cos(a)], [px, y]], K.orange) + pa(`M${px},${y + 40} A40,40 0 0 1 ${(px - 40 * Math.sin(a)).toFixed(1)},${(y + 40 * Math.cos(a)).toFixed(1)}`, { w: 1.2 }) + tx(px - 14, y + 58, `${i}°`, { z: 12, b: 1, a: 'end' });
    const tirOK = i > c, right = tirOK ? 'It is totally reflected back into the medium' : 'It passes into the air, bending away from the normal';
    return { text: `A ray inside a medium of refractive index ${n} meets the surface at ${i}°, as shown. What happens to it?${fig(400, 185, b, 'Ray inside a medium meeting the surface with air')}`,
      opts: [['It is totally reflected back into the medium', 'Applied TIR below the critical angle'], ['It passes into the air, bending away from the normal', 'Missed that the angle is above the critical angle'], ['It passes into the air, bending towards the normal', 'Light bends away from the normal going into a rarer medium'], ['It grazes along the surface', 'Grazing happens only at exactly the critical angle']].map(([t, mc]) => t === right ? { t, ok: true } : { t, mc: tirOK || t !== 'It is totally reflected back into the medium' ? mc : 'Applied TIR below the critical angle' }),
      hints: ['Find the critical angle first: sin c = 1/n.'], sol: `sin c = 1/${n}, so c = ${c.toFixed(1)}°. The angle of incidence ${i}° is ${tirOK ? 'greater' : 'less'} than c, so ${tirOK ? 'total internal reflection happens' : 'the ray refracts out'}.` };
  });

  /* Young's double slit: read the values off the diagram */
  push('C10-d-ydse', 10, 'ydse', 'diagram', 3, r => {
    const d = r.pick([0.2, 0.25, 0.4, 0.5]), D = r.pick([1, 1.2, 1.5, 2]), lam = r.pick([450, 500, 600, 640]), beta = lam * D / d * 1e-3;
    let b = ln(90, 10, 90, 80, { w: 3 }) + ln(90, 90, 90, 120, { w: 3 }) + ln(90, 130, 90, 200, { w: 3 }) + ln(330, 10, 330, 200, { w: 2.4 }) + dot(25, 105, 4, K.orange) + tx(25, 125, `λ = ${lam} nm`, { z: 11, a: 'start' });
    b += ln(90, 85, 330, 105, { c: K.orange, w: 1 }) + ln(90, 125, 330, 105, { c: K.orange, w: 1 }) + dbl(104, 85, 104, 125, { c: K.gray }) + tx(110, 109, `d = ${d} mm`, { a: 'start', z: 11.5 }) + dbl(90, 212, 330, 212, { c: K.gray }) + tx(210, 206, `D = ${D} m`, { z: 11.5 });
    for (let k = -3; k <= 3; k++) b += rc(334, 99 + k * 26, 16, 12, { f: '#f2c14e', c: 'none' });
    return { text: `In the set-up shown, find the fringe width β on the screen (mm).${fig(400, 222, b, 'Young double slit with slit separation, screen distance and wavelength')}`, ans: beta, unit: 'mm', units: ['mm', 'm', 'nm', 'rad'],
      fopts: ['β = λD / d', 'β = λd / D', 'β = dD / λ', 'β = λ / (dD)'], hints: ['Convert everything to metres, or keep λ in nm and d in mm and track the powers of ten.'], sol: `β = λD/d = (${lam} × 10⁻⁹ m × ${D} m)/(${d} × 10⁻³ m) = ${SZ.fmt(beta)} mm` };
  });

  /* Hydrogen transitions */
  const Y = E => 25 + 190 * (-E) / 13.6, En = n => -13.6 / (n * n);
  const levels = (hi, lo) => { let b = ''; for (let n = 1; n <= 5; n++) b += ln(80, Y(En(n)), 330, Y(En(n)), { w: n === 1 ? 2.2 : 1.4 }) + (n <= 3 ? tx(338, Y(En(n)) + 4, 'n = ' + n, { a: 'start', z: 11 }) : ''); b += tx(338, 30, 'n = 4, 5', { a: 'start', z: 10.5 }) + ln(80, 25, 330, 25, { d: '4 3', c: K.gray }); return b + ar(200, Y(En(hi)), 200, Y(En(lo)), { c: K.red, w: 2.4 }) + tx(210, (Y(En(hi)) + Y(En(lo))) / 2 + 4, 'X', { a: 'start', b: 1, c: K.red }); };
  const series = { 1: 'Lyman (ultraviolet)', 2: 'Balmer (visible)', 3: 'Paschen (infrared)', 4: 'Brackett (infrared)' };
  push('C12-d-series', 12, 'spectra', 'diagram', 2, r => {
    const lo = r.pick([1, 2, 3]), hi = r.int(lo + 1, 5), right = series[lo];
    return { text: `The arrow X shows an electron in a hydrogen atom jumping from n = ${hi} to n = ${lo}. To which series does the emitted line belong?${fig(400, 225, levels(hi, lo), 'Hydrogen energy levels with a transition marked X')}`,
      opts: Object.values(series).map(t => t === right ? { t, ok: true } : { t, mc: 'The series is named by the lower level' }),
      hints: ['The series is fixed by the level the electron lands on.'], sol: `It ends on n = ${lo}, so it is in the ${right} series.` };
  });
  push('C12-d-photon', 12, 'spectra', 'diagram', 3, r => {
    const lo = r.pick([1, 2, 2, 3]), hi = r.int(lo + 1, 5), E = 13.6 * (1 / (lo * lo) - 1 / (hi * hi));
    return { text: `The arrow X shows a jump from n = ${hi} to n = ${lo} in a hydrogen atom. Find the energy of the emitted photon (eV).${fig(400, 225, levels(hi, lo), 'Hydrogen energy levels with a transition marked X')}`, ans: E, unit: 'eV', units: ['eV', 'J', 'nm', 'V'],
      fopts: ['E = 13.6 (1/n₁² − 1/n₂²) eV', 'E = 13.6 (n₂² − n₁²) eV', 'E = 13.6 (1/n₁ − 1/n₂) eV', 'E = 13.6 / n₂² eV'], hints: ['E<sub>n</sub> = −13.6/n² eV. The photon carries the difference.'], sol: `E = 13.6 (1/${lo}² − 1/${hi}²) = ${SZ.fmt(E)} eV` };
  });

  /* Charge moving in a magnetic field: sign from the sense of rotation */
  push('C04-d-charge', 4, 'charge-in-b', 'diagram', 3, r => {
    const into = r.pick([true, false]), cw = r.pick([true, false]), pos = into ? !cw : cw;
    let b = ''; for (let x = 25; x <= 255; x += 33) for (let y = 22; y <= 190; y += 33) b += into ? tx(x, y + 5, '×', { c: '#9fb0bf', z: 14 }) : dot(x, y, 2.6, '#9fb0bf');
    b += ci(140, 105, 68, { c: K.blue, w: 2 }) + (cw ? head(130, 37, 150, 37, K.blue, 11) + head(150, 173, 130, 173, K.blue, 11) : head(150, 37, 130, 37, K.blue, 11) + head(130, 173, 150, 173, K.blue, 11)) + dot(140, 37, 6, K.ink);
    b += tx(275, 80, `B ${into ? 'into' : 'out of'} the page`, { a: 'start', z: 12 }) + tx(275, 100, `(${into ? '×' : '·'})`, { a: 'start', z: 12 }) + tx(275, 126, `path: ${cw ? 'clockwise' : 'anticlockwise'}`, { a: 'start', z: 12 });
    const right = pos ? 'Positive' : 'Negative';
    return { text: `A charged particle moves in the circle shown in a uniform magnetic field. What is the sign of its charge?${fig(400, 210, b, 'Circular path of a charge in a magnetic field')}`,
      opts: [['Positive', 'Applied F = qv × B with the wrong sign'], ['Negative', 'Applied F = qv × B with the wrong sign'], ['It has no charge', 'A neutral particle would not curve at all'], ['Cannot tell from the diagram', 'The direction of B and the sense of rotation are enough']].map(([t, mc]) => t === right ? { t, ok: true } : { t, mc }),
      hints: ['Pick a point on the circle, take v along the path there, and find the direction of v × B. The force must point to the centre.'], sol: `With B ${into ? 'into' : 'out of'} the page, v × B points to the centre for ${into ? 'anticlockwise' : 'clockwise'} motion. The path is ${cw ? 'clockwise' : 'anticlockwise'}, so the charge is ${right.toLowerCase()}.` };
  });
  push('C04-d-wires', 4, 'force-wire', 'diagram', 1, r => {
    const same = r.pick([true, false]); let b = ln(130, 15, 130, 165, { w: 3 }) + ln(230, 15, 230, 165, { w: 3 }) + ar(130, 115, 130, 55) + (same ? ar(230, 115, 230, 55) : ar(230, 55, 230, 115)) + tx(120, 90, 'I₁', { a: 'end', i: 1 }) + tx(240, 90, 'I₂', { a: 'start', i: 1 });
    const right = same ? 'They attract each other' : 'They repel each other';
    return { text: `Two long parallel wires carry currents as shown. What force acts between them?${fig(360, 180, b, 'Two parallel wires with current arrows')}`,
      opts: [['They attract each other', 'Treated currents like charges'], ['They repel each other', 'Treated currents like charges'], ['No force, because the wires carry no net charge', 'Moving charges feel magnetic forces even in a neutral wire'], ['They twist to become perpendicular', 'Parallel wires only attract or repel']].map(([t, mc]) => t === right ? { t, ok: true } : { t, mc }),
      hints: ['Find the field of one wire at the other, then use F = IL × B.'], sol: `${same ? 'Parallel' : 'Antiparallel'} currents ${same ? 'attract' : 'repel'}: F/l = μ₀I₁I₂/2πd.` };
  });

  /* Lenz's law */
  push('C06-d-lenz', 6, 'lenz', 'diagram', 3, r => {
    const pole = r.pick(['N', 'S']), toward = r.pick([true, false]); const faceN = (pole === 'N') === toward, right = faceN ? 'Anticlockwise' : 'Clockwise';
    let b = rc(30, 75, 55, 40, { f: pole === 'N' ? '#d6e6f5' : '#f6d4da', c: pole === 'N' ? K.blue : K.red }) + rc(85, 75, 55, 40, { f: pole === 'N' ? '#f6d4da' : '#d6e6f5', c: pole === 'N' ? K.red : K.blue }) + tx(57, 100, pole === 'N' ? 'S' : 'N', { b: 1 }) + tx(112, 100, pole, { b: 1 });
    b += (toward ? ar(60, 58, 120, 58, { w: 2.2 }) : ar(120, 58, 60, 58, { w: 2.2 })) + tx(90, 50, toward ? 'moving towards the coil' : 'moving away from the coil', { z: 11 });
    for (let x = 220; x <= 300; x += 16) b += pa(`M${x},55 a10,40 0 1 0 0,80 a10,40 0 1 0 0,-80`, { c: K.orange, w: 2 });
    b += tx(255, 160, 'coil, seen from the magnet', { z: 11 });
    return { text: `The ${pole} pole of a magnet is moved as shown. Seen from the magnet, which way does the induced current flow in the near face of the coil?${fig(400, 175, b, 'Bar magnet moving relative to a coil')}`,
      opts: [['Clockwise', 'Lenz: the induced current opposes the change, so the near face takes the pole that opposes the motion'], ['Anticlockwise', 'Lenz: the induced current opposes the change, so the near face takes the pole that opposes the motion'], ['No current flows, because the coil is not moving', 'Only the relative motion matters']].map(([t, mc]) => t === right ? { t, ok: true } : { t, mc }),
      hints: ['First decide which pole the near face must become to oppose the motion. Then: anticlockwise current seen from outside makes a N face.'], sol: `To oppose the ${toward ? 'approach' : 'removal'} of the ${pole} pole, the near face becomes ${faceN ? 'N' : 'S'}, which needs an ${faceN ? 'anticlockwise' : 'clockwise'} current as seen from the magnet.` };
  });

  /* Phasor diagram */
  push('C07-d-phasor', 7, 'phasor', 'diagram', 3, r => {
    const vl = r.pick([60, 90, 110, 50]), vc = r.pick([40, 60, 90, 110]), vr = 120, net = vl - vc;
    let b = ar(50, 120, 320, 120, { c: K.orange, w: 1.4 }) + tx(326, 124, 'I', { a: 'start', i: 1, c: K.orange }) + ar(50, 120, 50 + vr, 120, { c: K.blue, w: 3 }) + tx(50 + vr / 2, 138, 'V<tspan baseline-shift="sub" font-size="10">R</tspan>', { c: K.blue });
    b += ar(50, 120, 50, 120 - vl, { c: K.green, w: 3 }) + tx(42, 120 - vl + 8, 'V<tspan baseline-shift="sub" font-size="10">L</tspan>', { a: 'end', c: K.green }) + ar(50, 120, 50, 120 + vc, { c: K.purple, w: 3 }) + tx(42, 120 + vc, 'V<tspan baseline-shift="sub" font-size="10">C</tspan>', { a: 'end', c: K.purple });
    const right = net > 0 ? 'The current lags the voltage: the circuit is inductive' : net < 0 ? 'The current leads the voltage: the circuit is capacitive' : 'The current is in phase with the voltage: the circuit is at resonance';
    return { text: `The phasor diagram shows the voltages across R, L and C in a series LCR circuit (drawn to scale). What is the phase of the current relative to the supply voltage?${fig(360, 240, b, 'Phasor diagram with V R, V L and V C')}`,
      opts: [['The current lags the voltage: the circuit is inductive', 'Compare the lengths of V<sub>L</sub> and V<sub>C</sub>'], ['The current leads the voltage: the circuit is capacitive', 'Compare the lengths of V<sub>L</sub> and V<sub>C</sub>'], ['The current is in phase with the voltage: the circuit is at resonance', 'Resonance needs V<sub>L</sub> = V<sub>C</sub>'], ['The current lags the voltage by exactly 90°', 'A 90° lag needs a pure inductor with no R']].map(([t, mc]) => t === right ? { t, ok: true } : { t, mc }),
      hints: ['Add V<sub>L</sub> and V<sub>C</sub> first: they point in opposite directions.'], sol: `V<sub>L</sub> − V<sub>C</sub> is ${net > 0 ? 'positive' : net < 0 ? 'negative' : 'zero'}, so tan φ = (V<sub>L</sub> − V<sub>C</sub>)/V<sub>R</sub> is ${net > 0 ? 'positive' : net < 0 ? 'negative' : 'zero'}. ${right}.` };
  });

  /* Wheatstone bridge */
  push('C03-d-bridge', 3, 'bridge', 'diagram', 2, r => {
    const P = r.pick([2, 4, 5, 10]), Qv = r.pick([4, 8, 10, 20]), R = r.pick([3, 6, 12, 15]), S = Qv * R / P;
    let b = res(60, 105, 180, 30) + res(180, 30, 300, 105) + res(60, 105, 180, 180) + res(180, 180, 300, 105) + meter(180, 30, 180, 180, 'G') + ln(60, 105, 60, 205) + ln(300, 105, 300, 205) + ln(60, 205, 165, 205) + cell(165, 205, 195, 205) + ln(195, 205, 300, 205);
    b += tx(105, 55, `P = ${P} Ω`, { a: 'end', z: 12 }) + tx(255, 55, `Q = ${Qv} Ω`, { a: 'start', z: 12 }) + tx(105, 168, `R = ${R} Ω`, { a: 'end', z: 12 }) + tx(255, 168, 'S = ?', { a: 'start', z: 12, b: 1 }) + tx(322, 110, 'G reads zero', { a: 'start', z: 11.5 });
    return { text: `The galvanometer in this bridge shows no deflection. Find S (Ω).${fig(420, 215, b, 'Wheatstone bridge with P, Q, R and unknown S')}`, ans: S, unit: 'Ω', units: ['Ω', 'A', 'V', 'W'],
      fopts: ['S = QR / P', 'S = PR / Q', 'S = PQ / R', 'S = P + Q − R'], hints: ['Balanced bridge: P/Q = R/S.'], sol: `P/Q = R/S, so S = QR/P = ${Qv} × ${R} / ${P} = ${SZ.fmt(S)} Ω` };
  });

  /* Field lines: which charges? */
  const qsets = [['+q and −q', [1, -1]], ['+q and +q', [1, 1]], ['−q and −q', [-1, -1]], ['+2q and −q', [2, -1]]];
  push('C01-d-lines', 1, 'field-lines', 'diagram', 2, r => {
    const [right, [a, c]] = r.pick(qsets), qs = [{ x: 150, y: 105, q: a }, { x: 250, y: 105, q: c }], box = [10, 10, 390, 200]; let b = '';
    const n = 14;
    for (const q of qs) for (let k = 0; k < n * Math.abs(q.q); k++) {
      const th = 2 * Math.PI * (k + 0.5) / (n * Math.abs(q.q)), dir = q.q > 0 ? 1 : -1, t = trace(qs, q.x + 12 * Math.cos(th), q.y + 12 * Math.sin(th), dir, box, q);
      if (q.q < 0 && t.end === 'q') continue; const ptsA = q.q < 0 ? t.a.slice().reverse() : t.a; b += pl(ptsA, { c: K.gray, w: 1.2 }) + mid(ptsA, K.gray, 0.45, 7);
    }
    b += qs.map((q, i) => ci(q.x, q.y, 11, { f: '#fff', c: K.ink }) + tx(q.x, q.y + 5, '?', { b: 1 })).join('');
    return { text: `The field lines around two point charges are shown. Which pair of charges is it?${fig(400, 210, b, 'Field lines around two unknown charges')}`,
      opts: qsets.map(([t]) => t === right ? { t, ok: true } : { t, mc: 'Misread the field line pattern' }),
      hints: ['Lines leave positive charges and end on negative ones. The number of lines is proportional to the size of the charge.'], sol: `${right}. ${a > 0 && c < 0 ? (a === 1 ? 'Lines run from one charge to the other.' : 'Lines leave the left charge, and twice as many leave as arrive, so some go off to infinity.') : 'Lines push apart between the charges, leaving a neutral point midway; arrows point ' + (a > 0 ? 'outwards' : 'inwards') + '.'}` };
  });

  /* Semiconductors */
  const dop = [['P', 5], ['As', 5], ['Sb', 5], ['B', 3], ['Al', 3], ['In', 3]];
  push('C14-d-doping', 14, 'doping', 'diagram', 1, r => {
    const [el, v] = r.pick(dop); let b = ''; const pos = []; for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) pos.push([90 + j * 60, 35 + i * 55]);
    for (const [x, y] of pos) { if (x < 210) b += ln(x + 15, y, x + 45, y, { c: K.gray, w: 2 }); if (y < 145) b += ln(x, y + 15, x, y + 40, { c: K.gray, w: 2 }); }
    pos.forEach(([x, y], k) => { b += ci(x, y, 15, { f: k === 4 ? '#fff3c4' : '#fff', c: k === 4 ? K.orange : K.ink }) + tx(x, y + 4.5, k === 4 ? el : 'Si', { z: 11.5, b: k === 4 ? 1 : 0 }); });
    const right = v === 5 ? 'n-type: electrons are the majority carriers' : 'p-type: holes are the majority carriers';
    return { text: `A silicon crystal has one atom replaced by ${el}, as shown. What kind of semiconductor is it?${fig(330, 185, b, 'Silicon lattice with one dopant atom')}`,
      opts: [['n-type: electrons are the majority carriers', 'Mixed up donors and acceptors'], ['p-type: holes are the majority carriers', 'Mixed up donors and acceptors'], ['n-type: holes are the majority carriers', 'In n-type, electrons are the majority'], ['p-type: electrons are the majority carriers', 'In p-type, holes are the majority']].map(([t, mc]) => t === right ? { t, ok: true } : { t, mc }),
      hints: [`How many valence electrons does ${el} have? Group 15 elements give an extra electron; group 13 elements leave a hole.`], sol: `${el} is ${v === 5 ? 'pentavalent (a donor), so the crystal is n-type' : 'trivalent (an acceptor), so the crystal is p-type'}.` };
  });
  const gaps = [[0, 'Conductor'], [0.7, 'Semiconductor'], [1.1, 'Semiconductor'], [5.5, 'Insulator'], [6, 'Insulator']];
  push('C14-d-bands', 14, 'bands', 'diagram', 1, r => {
    const [g, right] = r.pick(gaps); let b;
    if (g === 0) b = rc(110, 50, 120, 60, { f: K.sky, c: K.blue }) + rc(110, 92, 120, 60, { f: '#b7d3ea', c: K.blue, o: 0.8 }) + tx(170, 74, 'conduction band', { z: 11 }) + tx(170, 134, 'valence band', { z: 11 }) + tx(250, 100, 'bands overlap', { a: 'start', z: 12 });
    else { const gp = g < 2 ? 30 : 80; b = rc(110, 20, 120, 40, { f: K.sky, c: K.blue }) + rc(110, 60 + gp, 120, 45, { f: '#b7d3ea', c: K.blue }) + tx(170, 44, 'conduction band', { z: 11 }) + tx(170, 60 + gp + 27, 'valence band', { z: 11 }) + dbl(250, 60, 250, 60 + gp, { c: K.red }) + tx(258, 64 + gp / 2, `E${sb('g')} = ${g} eV`, { a: 'start', z: 12, c: K.red }); }
    return { text: `The energy band diagram of a material is shown. What is the material?${fig(360, 190, b, 'Energy band diagram')}`,
      opts: [['Conductor', 'A conductor has overlapping bands'], ['Semiconductor', 'A semiconductor has a small gap, below about 3 eV'], ['Insulator', 'An insulator has a large gap, above about 3 eV']].map(([t, mc]) => t === right ? { t, ok: true } : { t, mc }),
      hints: ['Compare the gap with about 3 eV, which thermal energy cannot bridge.'], sol: `${g === 0 ? 'The bands overlap, so electrons move freely' : 'The gap is ' + g + ' eV, ' + (g < 3 ? 'small enough for some electrons to cross at room temperature' : 'too large to cross')}: ${right.toLowerCase()}.` };
  });
  push('C14-d-bias', 14, 'junction', 'diagram', 2, r => {
    const plusTop = r.pick([true, false]), right2 = r.pick([true, false]), fwd = plusTop === right2;
    let b = ln(50, 40, 140, 40) + (right2 ? diode(140, 40, 220, 40) : diode(220, 40, 140, 40)) + ln(220, 40, 310, 40) + ln(310, 40, 310, 85) + ci(310, 105, 18, { f: '#fffbe6' }) + pa('M298,105 q6,-10 12,0 t12,0', { w: 1.2 }) + ln(310, 123, 310, 170) + ln(50, 170, 310, 170) + ln(50, 40, 50, 90);
    b += (plusTop ? cell(50, 90, 50, 120) : cell(50, 120, 50, 90)) + ln(50, 120, 50, 170) + tx(66, plusTop ? 96 : 124, '+', { b: 1, z: 15, c: K.red }) + tx(66, plusTop ? 124 : 96, '−', { b: 1, z: 15, c: K.blue }) + tx(338, 110, 'bulb', { a: 'start', z: 11 }) + tx(180, 24, 'diode', { z: 11 });
    const right = fwd ? 'Yes: the diode is forward biased' : 'No: the diode is reverse biased';
    return { text: `In the circuit shown, does the bulb glow?${fig(380, 185, b, 'Cell, diode and bulb in series')}`,
      opts: [['Yes: the diode is forward biased', 'Check which terminal the arrow of the diode points away from'], ['No: the diode is reverse biased', 'Check which terminal the arrow of the diode points away from'], ['Yes: a diode conducts in both directions', 'A diode conducts in one direction only'], ['No: a diode never lets current through', 'A forward biased diode conducts']].map(([t, mc]) => t === right ? { t, ok: true } : { t, mc }),
      hints: ['The arrow of the diode symbol shows the direction of conventional current when forward biased. Follow the current out of the + terminal.'], sol: `Current leaves the + terminal and reaches the diode at its ${fwd ? 'p side (arrow tail)' : 'n side (bar)'}, so the diode is ${fwd ? 'forward biased and the bulb glows' : 'reverse biased and almost no current flows'}.` };
  });

  /* Hysteresis: which loop for which job */
  push('C05-d-loops', 5, 'materials', 'diagram', 2, r => {
    const wideFirst = r.pick([true, false]), job = r.pick(['permanent', 'core']);
    const loop = (cx, hc, col) => { const sx = 60, sy = 55, cy = 95, f = (h, s) => Math.tanh((h + s * hc) / 0.25); let s = ar(cx - 70, cy, cx + 72, cy, { s: 6, w: 1 }) + ar(cx, cy + 62, cx, cy - 66, { s: 6, w: 1 }) + tx(cx + 70, cy + 14, 'H', { a: 'end', i: 1, z: 11 }) + tx(cx + 5, cy - 58, 'B', { a: 'start', i: 1, z: 11 });
      const up = [], dn = []; for (let i = 0; i <= 80; i++) { const h = -1 + 2 * i / 80; dn.push([cx + h * sx, cy - f(h, -1) * sy]); up.push([cx - h * sx, cy - f(-h, 1) * sy]); } return s + pl(dn, { c: col, w: 2 }) + pl(up, { c: col, w: 2 }); };
    const A = wideFirst ? 0.38 : 0.06, B = wideFirst ? 0.06 : 0.38;
    const b = loop(90, A, K.red) + tx(20, 25, '(a)', { a: 'start', b: 1 }) + loop(270, B, K.red) + tx(200, 25, '(b)', { a: 'start', b: 1 });
    const wideIs = wideFirst ? '(a)' : '(b)', narrowIs = wideFirst ? '(b)' : '(a)', right = job === 'permanent' ? wideIs : narrowIs;
    return { fixed: true, text: `Hysteresis loops of two materials are shown. Which material is better for ${job === 'permanent' ? 'a permanent magnet' : 'the core of a transformer'}?${fig(360, 175, b, 'Two hysteresis loops labelled a and b')}`,
      opts: [['(a)', 'Mixed up which loop suits which job'], ['(b)', 'Mixed up which loop suits which job'], ['Either, the loop shape does not matter', 'Retentivity, coercivity and loop area decide the use']].map(([t, mc]) => t === right ? { t, ok: true } : { t, mc }),
      hints: ['A permanent magnet must keep its magnetism and resist demagnetising. A core is magnetised and demagnetised every cycle, and each cycle loses energy equal to the loop area.'], sol: `${right}: ${job === 'permanent' ? 'the wide loop has high retentivity and high coercivity (steel).' : 'the narrow loop has low coercivity and a small area, so little energy is lost per cycle (soft iron).'}` };
  });
})(typeof window !== 'undefined' ? window : this);
