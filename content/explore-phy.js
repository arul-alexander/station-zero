/* Interactive Physics explorers: sliders change the set-up and the diagram is redrawn from the physics.
   SZX[ch] = [{ title, desc, controls, draw(vals) -> { svg, info }, mount(el) }]. Drawing helpers come from fig-phy.js. */
(function (root) {
  const G = root.SZFIG; if (!G) return;
  const { K, svg, ln, ar, dbl, pl, pa, ci, rc, tx, sb, sp, dot, mid, rad, trace, head, charge } = G;
  const X = root.SZX = root.SZX || {};
  const f2 = (v, d = 2) => (Math.abs(v) >= 1000 || (Math.abs(v) < 0.01 && v !== 0)) ? v.toExponential(d).replace('e', ' × 10^').replace(/\^\+?(-?\d+)/, (m, e) => '<sup>' + e.replace('-', '−') + '</sup>') : (+v.toFixed(d)).toString();
  function make(ch, spec) {
    spec.mount = el => {
      const vals = {};
      el.innerHTML = `<div class="xctl">${spec.controls.map(c => c.options
        ? `<label><span>${c.label}</span><select data-k="${c.id}">${c.options.map(([v, t]) => `<option value="${v}"${v == c.value ? ' selected' : ''}>${t}</option>`).join('')}</select></label>`
        : `<label><span>${c.label}: <b data-o="${c.id}"></b></span><input type="range" data-k="${c.id}" min="${c.min}" max="${c.max}" step="${c.step}" value="${c.value}" aria-label="${c.label}"></label>`).join('')}</div>
        <figure class="fig xfig"></figure><div class="xinfo"></div>`;
      const draw = () => {
        el.querySelectorAll('[data-k]').forEach(i => { vals[i.dataset.k] = i.tagName === 'SELECT' ? i.value : +i.value; });
        spec.controls.forEach(c => { const o = el.querySelector(`[data-o="${c.id}"]`); if (o) o.innerHTML = c.fmt ? c.fmt(vals[c.id]) : vals[c.id]; });
        const r = spec.draw(vals); el.querySelector('.xfig').innerHTML = r.svg; el.querySelector('.xinfo').innerHTML = r.info;
      };
      el.addEventListener('input', draw); el.addEventListener('change', draw); draw();
    };
    (X[ch] = X[ch] || []).push(spec);
  }
  root.SZXMAKE = make;

  /* ---------- Lens ---------- */
  make(9, { title: 'Lens ray tracer', desc: 'Move the object and see where the image forms.',
    controls: [{ id: 'kind', label: 'Lens', options: [['1', 'Convex'], ['-1', 'Concave']], value: '1' }, { id: 'u', label: 'Object distance', min: 0.3, max: 4, step: 0.05, value: 2.6, fmt: v => v.toFixed(2) + ' f' }],
    draw: ({ kind, u }) => {
      const s = +kind, y = 110, xL = 230, f = 55, F = s * f, h = 36, U = -u * f, xo = xL + U;
      let b = ln(5, y, 455, y, { c: K.gray, w: 1 }) + (s > 0 ? pa(`M${xL},30 Q${xL + 16},${y} ${xL},190 Q${xL - 16},${y} ${xL},30 Z`, { f: K.sky, c: K.blue, w: 1.4 }) : pa(`M${xL - 9},30 L${xL + 9},30 Q${xL + 1},${y} ${xL + 9},190 L${xL - 9},190 Q${xL - 1},${y} ${xL - 9},30 Z`, { f: K.sky, c: K.blue, w: 1.4 }));
      for (const [x, t] of [[xL - f, 'F'], [xL + f, 'F'], [xL - 2 * f, '2F'], [xL + 2 * f, '2F']]) b += ln(x, y - 4, x, y + 4) + tx(x, y + 18, t, { z: 11 });
      b += ar(xo, y, xo, y - h, { w: 2.6 });
      const inf = Math.abs(1 / F + 1 / U) < 1e-6, v = inf ? Infinity : 1 / (1 / F + 1 / U), m = v / U, xi = xL + v, hi = h * m;
      const clip = (x0, y0, dx, dy, xe) => [[x0, y0], [xe, y0 + dy / dx * (xe - x0)]];
      /* ray 1: parallel, then through (or away from) F' */
      const d1 = [f, 36 * s]; b += pl([[xo, y - h], [xL, y - h]], { c: K.orange }) + pl(clip(xL, y - h, d1[0], d1[1], 455), { c: K.orange }) + mid([[xL, y - h], clip(xL, y - h, d1[0], d1[1], 455)[1]], K.orange, 0.3);
      /* ray 2: through the centre */
      b += pl(clip(xo, y - h, xL - xo, h, 455), { c: K.green }) + mid(clip(xo, y - h, xL - xo, h, 455), K.green, 0.35);
      let info;
      if (inf) info = 'The object is at F: the refracted rays are parallel, so the image is at infinity.';
      else {
        const real = v > 0, show = xi > 5 && xi < 455 && Math.abs(hi) < 105;
        if (!real) { b += ln(xL, y - h, xi, y - hi, { d: '4 4', c: K.orange, w: 1.2 }) + ln(xL, y, xi, y - hi, { d: '4 4', c: K.green, w: 1.2 }); }
        if (show) b += ar(xi, y, xi, y - hi, { w: 2.6, c: K.red, d: real ? undefined : '5 3' });
        info = `v = ${f2(v / f)} f, m = ${f2(m)}. The image is <b>${real ? 'real' : 'virtual'}</b>, <b>${m < 0 ? 'inverted' : 'erect'}</b> and <b>${Math.abs(m) > 1.02 ? 'magnified' : Math.abs(m) < 0.98 ? 'diminished' : 'the same size'}</b>, ${real ? 'on the other side of the lens' : 'on the same side as the object'}.${show ? '' : ' (It is outside this view.)'}`;
      }
      return { svg: svg(460, 220, b, 'Lens ray diagram'), info: info + ' 1/v − 1/u = 1/f.' };
    } });

  /* ---------- Total internal reflection ---------- */
  make(9, { title: 'Critical angle and TIR', desc: 'Change the angle and the medium.',
    controls: [{ id: 'n', label: 'Refractive index n', min: 1.1, max: 2.5, step: 0.01, value: 1.5 }, { id: 'i', label: 'Angle of incidence', min: 0, max: 89, step: 1, value: 35, fmt: v => v + '°' }],
    draw: ({ n, i }) => {
      const y = 95, px = 230, a = rad(i), c = Math.asin(1 / n), tir = a > c, L = 120;
      let b = rc(0, y, 460, 105, { f: K.sky, c: 'none' }) + ln(0, y, 460, y, { w: 1.6 }) + ln(px, 10, px, 195, { d: '4 4', c: K.gray }) + tx(10, 22, 'air, n = 1', { a: 'start', z: 12 }) + tx(10, 190, `medium, n = ${n.toFixed(2)}`, { a: 'start', z: 12 });
      const s0 = [px - L * Math.sin(a), y + L * Math.cos(a)]; b += pl([s0, [px, y]], { c: K.orange, w: 2.4 }) + mid([s0, [px, y]], K.orange);
      const refl = [px + L * Math.sin(a), y + L * Math.cos(a)]; b += pl([[px, y], refl], { c: K.orange, w: tir ? 2.4 : 1, d: tir ? undefined : '3 3' }) + (tir ? mid([[px, y], refl], K.orange) : '');
      if (!tir) { const r = Math.asin(Math.min(1, n * Math.sin(a))), e = [px + L * Math.sin(r), y - L * Math.cos(r)]; b += pl([[px, y], e], { c: K.orange, w: 2.4 }) + mid([[px, y], e], K.orange); }
      const cx = [px - 70 * Math.sin(c), y + 70 * Math.cos(c)]; b += ln(px, y, cx[0], cx[1], { c: K.red, d: '2 3', w: 1 }) + tx(cx[0] - 4, cx[1] + 12, 'c', { c: K.red, i: 1, z: 12 });
      const r = tir ? null : Math.asin(Math.min(1, n * Math.sin(a))) * 180 / Math.PI;
      return { svg: svg(460, 200, b, 'Ray at a boundary'), info: `Critical angle c = sin⁻¹(1/n) = <b>${(c * 180 / Math.PI).toFixed(1)}°</b>. ${tir ? `i = ${i}° is more than c: <b>total internal reflection</b>, no light leaves.` : `i = ${i}° is less than c: the ray refracts out at r = ${r.toFixed(1)}°, bending away from the normal (a weak reflection, dashed, also happens).`}` };
    } });

  /* ---------- YDSE ---------- */
  const wl = l => { let r = 0, g = 0, b = 0; if (l < 440) { r = (440 - l) / 60; b = 1; } else if (l < 490) { g = (l - 440) / 50; b = 1; } else if (l < 510) { g = 1; b = (510 - l) / 20; } else if (l < 580) { r = (l - 510) / 70; g = 1; } else if (l < 645) { r = 1; g = (645 - l) / 65; } else r = 1; const k = l < 420 ? 0.3 + 0.7 * (l - 380) / 40 : l > 700 ? 0.3 + 0.7 * (750 - l) / 50 : 1; const c = x => Math.round(255 * Math.pow(Math.max(0, x * k), 0.8)); return `rgb(${c(r)},${c(g)},${c(b)})`; };
  make(10, { title: "Young's double slit", desc: 'Change λ, d and D and watch the fringes.',
    controls: [{ id: 'lam', label: 'Wavelength λ', min: 400, max: 700, step: 5, value: 550, fmt: v => v + ' nm' }, { id: 'd', label: 'Slit separation d', min: 0.1, max: 1, step: 0.05, value: 0.3, fmt: v => v.toFixed(2) + ' mm' }, { id: 'D', label: 'Screen distance D', min: 0.5, max: 2.5, step: 0.1, value: 1.5, fmt: v => v.toFixed(1) + ' m' }],
    draw: ({ lam, d, D }) => {
      const beta = lam * 1e-9 * D / (d * 1e-3) * 1e3, span = 12, x0 = 30, w = 400, col = wl(lam); let b = rc(x0, 20, w, 60, { f: '#000', c: 'none' });
      for (let i = 0; i < 200; i++) { const x = -span + 2 * span * i / 200, I = Math.pow(Math.cos(Math.PI * x / beta), 2); b += `<rect x="${(x0 + w * i / 200).toFixed(1)}" y="20" width="${(w / 200 + 0.3).toFixed(2)}" height="60" fill="${col}" fill-opacity="${I.toFixed(2)}"/>`; }
      const pts = []; for (let i = 0; i <= 300; i++) { const x = -span + 2 * span * i / 300; pts.push([x0 + w * i / 300, 160 - 55 * Math.pow(Math.cos(Math.PI * x / beta), 2)]); }
      b += pl(pts, { c: K.ink, w: 1.6 }) + ln(x0, 160, x0 + w, 160, { c: K.gray, w: 1 });
      for (let k = -12; k <= 12; k += 4) b += ln(x0 + w * (k + span) / (2 * span), 160, x0 + w * (k + span) / (2 * span), 165) + tx(x0 + w * (k + span) / (2 * span), 178, k, { z: 10.5 });
      b += tx(x0 + w, 192, 'position on screen (mm)', { a: 'end', z: 11 }) + (beta < 2 * span ? dbl(x0 + w / 2, 90, x0 + w / 2 + w * beta / (2 * span), 90, { c: K.red }) + tx(x0 + w / 2 + w * beta / (4 * span), 104, 'β', { c: K.red, b: 1 }) : '');
      return { svg: svg(460, 200, b, 'Interference fringes'), info: `Fringe width β = λD/d = <b>${beta.toFixed(2)} mm</b>. Longer λ or larger D spreads the fringes; wider d squeezes them.` };
    } });

  /* ---------- LCR resonance ---------- */
  make(7, { title: 'LCR resonance', desc: 'Tune the frequency to find resonance.',
    controls: [{ id: 'R', label: 'R', min: 5, max: 100, step: 1, value: 20, fmt: v => v + ' Ω' }, { id: 'L', label: 'L', min: 50, max: 500, step: 10, value: 200, fmt: v => v + ' mH' }, { id: 'C', label: 'C', min: 5, max: 100, step: 1, value: 20, fmt: v => v + ' μF' }, { id: 'f', label: 'Supply frequency f', min: 10, max: 300, step: 1, value: 60, fmt: v => v + ' Hz' }],
    draw: ({ R, L, C, f }) => {
      const V = 10, l = L / 1000, c = C * 1e-6, Z = fr => Math.sqrt(R * R + Math.pow(2 * Math.PI * fr * l - 1 / (2 * Math.PI * fr * c), 2)), f0 = 1 / (2 * Math.PI * Math.sqrt(l * c));
      const x0 = 50, y0 = 175, X = fr => x0 + (fr - 10) / 290 * 380, Imax = V / R * 1.15, Y = I => y0 - I / Imax * 150;
      let b = G.axes(x0, y0, 395, 160, 'f (Hz)', 'I (A)'); const pts = []; for (let fr = 10; fr <= 300; fr += 1) pts.push([X(fr), Y(V / Z(fr))]); b += pl(pts, { c: K.blue, w: 2.2 });
      for (const t of [50, 100, 150, 200, 250]) b += ln(X(t), y0, X(t), y0 + 4) + tx(X(t), y0 + 15, t, { z: 10 });
      if (f0 >= 10 && f0 <= 300) b += ln(X(f0), y0, X(f0), Y(V / R), { c: K.gray, d: '3 3' }) + tx(X(f0), Y(V / R) - 6, `f${sb('0')}`, { z: 11, i: 1 });
      const I = V / Z(f), XL = 2 * Math.PI * f * l, XC = 1 / (2 * Math.PI * f * c), phi = Math.atan2(XL - XC, R) * 180 / Math.PI;
      b += dot(X(f), Y(I), 5, K.red);
      return { svg: svg(460, 200, b, 'Current against frequency'), info: `V = 10 V. X<sub>L</sub> = ${XL.toFixed(1)} Ω, X<sub>C</sub> = ${XC.toFixed(1)} Ω, Z = ${Z(f).toFixed(1)} Ω, I = <b>${I.toFixed(3)} A</b>, φ = ${phi.toFixed(0)}° (${Math.abs(phi) < 2 ? 'at resonance' : phi > 0 ? 'current lags: inductive' : 'current leads: capacitive'}). Resonance at f<sub>0</sub> = 1/(2π√(LC)) = <b>${f0.toFixed(1)} Hz</b>, peak current V/R = ${(V / R).toFixed(2)} A, Q = (1/R)√(L/C) = ${(Math.sqrt(l / c) / R).toFixed(1)}. Lower R gives a taller, sharper peak.` };
    } });

  /* ---------- Photoelectric effect ---------- */
  const metals = [['2.14', 'Caesium (φ = 2.14 eV)'], ['2.30', 'Potassium (φ = 2.30 eV)'], ['2.75', 'Sodium (φ = 2.75 eV)'], ['3.20', 'Calcium (φ = 3.20 eV)'], ['5.65', 'Platinum (φ = 5.65 eV)']];
  make(11, { title: 'Photoelectric effect', desc: 'Change the colour, brightness and metal.',
    controls: [{ id: 'phi', label: 'Metal', options: metals, value: '2.30' }, { id: 'lam', label: 'Wavelength λ', min: 180, max: 700, step: 5, value: 450, fmt: v => v + ' nm' }, { id: 'I', label: 'Intensity', min: 10, max: 100, step: 5, value: 60, fmt: v => v + ' %' }],
    draw: ({ phi, lam, I }) => {
      phi = +phi; const E = 1240 / lam, K0 = E - phi, emits = K0 > 0, col = lam < 400 ? '#7b4fb8' : wl(lam);
      let b = rc(30, 40, 14, 120, { f: '#9aa7b3', c: 'none' }) + tx(37, 178, 'metal', { z: 11 });
      const nPh = Math.round(I / 20) + 1; for (let k = 0; k < nPh; k++) { const yy = 55 + k * 22; b += pa(`M130,${yy - 30} q-8,6 -16,0 t-16,0 t-16,0 t-16,0 t-14,0`, { c: col, w: 2 }) + head(64, yy - 30, 48, yy - 18, col, 8); }
      if (emits) for (let k = 0; k < nPh; k++) { const yy = 60 + k * 22, len = 20 + Math.min(90, K0 * 30); b += dot(52, yy, 4, K.blue) + ar(56, yy, 56 + len, yy, { c: K.blue, s: 7, w: 1.6 }); }
      const x0 = 300, y0 = 150, sx = 25, sy = 1.1; b += ar(170, y0, 450, y0, { s: 7, w: 1.1 }) + ar(x0, y0 + 10, x0, 25, { s: 7, w: 1.1 }) + tx(448, y0 + 15, 'V', { a: 'end', i: 1, z: 11 }) + tx(x0 + 6, 32, 'I', { a: 'start', i: 1, z: 11 });
      if (emits) { const V0 = K0, pts = []; for (let V = -V0; V <= 5.5; V += 0.05) pts.push([x0 + V * sx, y0 - I * sy * (1 - Math.exp(-(V + V0) / 0.5))]); b += pl(pts.filter(p => p[0] >= 170), { c: K.red, w: 2.2 }) + (x0 - V0 * sx >= 170 ? tx(x0 - V0 * sx, y0 + 15, '−V₀', { z: 10.5 }) : ''); }
      else b += tx(375, 100, 'no photoelectrons', { z: 12, c: K.red });
      return { svg: svg(460, 190, b, 'Photoelectric effect'), info: `Photon energy hν = 1240/λ = <b>${E.toFixed(2)} eV</b>. ${emits ? `Above the work function, so electrons come out with K<sub>max</sub> = hν − φ = <b>${K0.toFixed(2)} eV</b>, stopping potential V₀ = ${K0.toFixed(2)} V. Brighter light gives more electrons (more current) but the same V₀.` : `Below the work function (${phi} eV): <b>no electrons</b>, however bright the light. Threshold wavelength = 1240/φ = ${(1240 / phi).toFixed(0)} nm.`}` };
    } });

  /* ---------- Field lines ---------- */
  make(1, { title: 'Field lines of two charges', desc: 'Set the charges and their spacing.',
    controls: [{ id: 'q1', label: 'Left charge', min: -3, max: 3, step: 1, value: 1, fmt: v => (v > 0 ? '+' : v < 0 ? '−' : '') + Math.abs(v) + 'q' }, { id: 'q2', label: 'Right charge', min: -3, max: 3, step: 1, value: -1, fmt: v => (v > 0 ? '+' : v < 0 ? '−' : '') + Math.abs(v) + 'q' }, { id: 'sep', label: 'Spacing', min: 50, max: 200, step: 10, value: 110, fmt: v => v + ' px' }],
    draw: ({ q1, q2, sep }) => {
      const qs = [{ x: 230 - sep / 2, y: 110, q: q1 }, { x: 230 + sep / 2, y: 110, q: q2 }].filter(q => q.q !== 0), box = [4, 4, 456, 216]; let b = '';
      for (const q of qs) { const n = 8 * Math.abs(q.q); for (let k = 0; k < n; k++) { const th = 2 * Math.PI * (k + 0.5) / n, t = trace(qs, q.x + 12 * Math.cos(th), q.y + 12 * Math.sin(th), q.q > 0 ? 1 : -1, box, q); if (q.q < 0 && t.end === 'q') continue; const a = q.q < 0 ? t.a.slice().reverse() : t.a; b += pl(a, { c: K.gray, w: 1.2 }) + mid(a, K.gray, 0.45, 7); } }
      b += qs.map(q => ci(q.x, q.y, 11 + 2 * Math.abs(q.q), { f: q.q > 0 ? K.red : K.blue, c: 'none' }) + tx(q.x, q.y + 5, (q.q > 0 ? '+' : '−') + (Math.abs(q.q) > 1 ? Math.abs(q.q) : ''), { c: '#fff', b: 1, z: 13 })).join('');
      let info = 'The number of lines is proportional to the charge. Lines start on + and end on −, or go off to infinity.';
      if (qs.length === 2 && q1 * q2 > 0) { const a = Math.sqrt(Math.abs(q1)), c = Math.sqrt(Math.abs(q2)), xn = qs[0].x + sep * a / (a + c); b += dot(xn, 110, 4, K.orange); info += ` Like charges: the neutral point (orange) is ${(sep * a / (a + c)).toFixed(0)} px from the left charge, closer to the smaller charge.`; }
      return { svg: svg(460, 220, b, 'Field lines of two charges'), info };
    } });

  /* ---------- Charge in a magnetic field ---------- */
  const parts = { p: [1.67e-27, 1, 'proton'], e: [9.11e-31, -1, 'electron'], a: [6.64e-27, 2, 'alpha particle'] };
  make(4, { title: 'Charge in a magnetic field', desc: 'See how r and T depend on v, B and the particle.',
    controls: [{ id: 'pt', label: 'Particle', options: [['p', 'Proton'], ['e', 'Electron'], ['a', 'Alpha particle']], value: 'p' }, { id: 'bd', label: 'B direction', options: [['in', 'Into the page'], ['out', 'Out of the page']], value: 'in' }, { id: 'v', label: 'Speed v', min: 1, max: 10, step: 0.5, value: 4, fmt: v => (v >= 10 ? '1.0 × 10⁶' : v + ' × 10⁵') + ' m/s' }, { id: 'B', label: 'Field B', min: 0.05, max: 1, step: 0.05, value: 0.3, fmt: v => v.toFixed(2) + ' T' }],
    draw: ({ pt, bd, v, B }) => {
      const [m, z, name] = parts[pt], q = Math.abs(z) * 1.6e-19, r = m * v * 1e5 / (q * B), T = 2 * Math.PI * m / (q * B);
      const ccw = (bd === 'in') === (z > 0); /* into the page: positive charges go anticlockwise */
      let scale = 1e-9; while (r / scale > 90) scale *= 10; while (r / scale < 9) scale /= 10; /* px per unit so that r is 9 to 90 units of 1 px */
      const rp = Math.max(8, Math.min(95, r / scale)); let b = '';
      for (let x = 20; x <= 300; x += 30) for (let y = 15; y <= 205; y += 30) b += bd === 'in' ? tx(x, y + 5, '×', { c: '#9fb0bf', z: 13 }) : dot(x, y, 2.4, '#9fb0bf');
      b += ci(160, 110, rp, { c: K.blue, w: 2 }) + (ccw ? head(166, 110 + rp, 154, 110 + rp, K.blue, 10) : head(154, 110 + rp, 166, 110 + rp, K.blue, 10));
      b += ci(160, 110 + rp, 6, { f: z > 0 ? K.red : K.blue, c: 'none' }) + ln(160 + 0, 210, 160 + 50, 210, { w: 2 }) + tx(185, 205, (scale * 50 >= 1e-2 ? (scale * 50 * 100).toPrecision(2) + ' cm' : scale * 50 >= 1e-5 ? (scale * 50 * 1e3).toPrecision(2) + ' mm' : (scale * 50 * 1e6).toPrecision(2) + ' μm'), { z: 10.5 });
      return { svg: svg(460, 220, b, 'Circular path in a magnetic field'), info: `The ${name} goes round <b>${ccw ? 'anticlockwise' : 'clockwise'}</b>. r = mv/qB = <b>${r >= 1 ? r.toPrecision(3) + ' m' : r >= 0.01 ? (r * 100).toPrecision(3) + ' cm' : r >= 1e-3 ? (r * 1e3).toPrecision(3) + ' mm' : (r * 1e6).toPrecision(3) + ' μm'}</b>; T = 2πm/qB = <b>${f2(T, 3)} s</b>, which does not change with v. Doubling v doubles r; doubling B halves it.` };
    } });

  /* ---------- Hydrogen spectrum ---------- */
  const series = { 1: 'Lyman', 2: 'Balmer', 3: 'Paschen', 4: 'Brackett', 5: 'Pfund' };
  make(12, { title: 'Hydrogen transitions', desc: 'Pick two levels and see the emitted line.',
    controls: [{ id: 'hi', label: 'From level n', min: 2, max: 6, step: 1, value: 3 }, { id: 'lo', label: 'To level n', min: 1, max: 5, step: 1, value: 2 }],
    draw: ({ hi, lo }) => {
      const Y = E => 20 + 175 * (-E) / 13.6, En = n => -13.6 / (n * n); let b = ln(70, 20, 330, 20, { d: '4 3', c: K.gray });
      for (let n = 1; n <= 6; n++) b += ln(70, Y(En(n)), 330, Y(En(n)), { w: n === 1 ? 2.2 : 1.3 }) + (n <= 3 ? tx(64, Y(En(n)) + 4, En(n).toFixed(2).replace('-', '−'), { a: 'end', z: 10.5 }) + tx(336, Y(En(n)) + 4, 'n=' + n, { a: 'start', z: 10.5 }) : '');
      if (hi <= lo) return { svg: svg(460, 210, b, 'Energy levels'), info: 'Pick a starting level above the final level: emission happens when the electron falls to a lower level.' };
      const dE = En(hi) - En(lo), lam = 1240 / dE, vis = lam >= 400 && lam <= 700, col = vis ? wl(lam) : lam < 400 ? K.purple : K.red;
      b += ar(200, Y(En(hi)), 200, Y(En(lo)), { c: col === wl(lam) ? K.ink : col, w: 2.6 }) + pa(`M215,${(Y(En(hi)) + Y(En(lo))) / 2} q8,-8 16,0 t16,0 t16,0 t16,0`, { c: col, w: 2.4 }) + head(260, (Y(En(hi)) + Y(En(lo))) / 2, 276, (Y(En(hi)) + Y(En(lo))) / 2, col, 9);
      b += rc(370, 40, 60, 140, { f: vis ? col : '#2d3550', c: K.light }) + tx(400, 196, vis ? 'visible' : lam < 400 ? 'ultraviolet' : 'infrared', { z: 11 });
      return { svg: svg(460, 210, b, 'Energy levels with an emitted photon'), info: `ΔE = 13.6 (1/${lo}² − 1/${hi}²) = <b>${dE.toFixed(2)} eV</b>, λ = 1240/ΔE = <b>${lam.toFixed(0)} nm</b>: ${series[lo]} series, ${vis ? 'visible light' : lam < 400 ? 'ultraviolet' : 'infrared'}.` };
    } });
})(typeof window !== 'undefined' ? window : this);
