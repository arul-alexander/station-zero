/* Chapters 9 to 14. Cartesian sign convention (NCERT): distances measured from the pole or optical centre,
   positive along the incident light. hc = 1240 eV nm. */
(function (root) {
  const Q = root.SZQ = root.SZQ || [];
  const deg = x => x * 180 / Math.PI, rad = x => x * Math.PI / 180;

  /* ---------- Chapter 9: Ray Optics ---------- */
  Q.push(
  { id: 'C09-mirror', ch: 9, topic: 'Spherical mirrors', leaf: 'mirror', skill: 'numerical', diff: 3,
    gen: r => { const f = r.pick([10, 15, 20]), u = r.pick([30, 40, 60]); const v = 1 / (1 / -f - 1 / -u);
      return { text: `An object is ${u} cm in front of a concave mirror of focal length ${f} cm. Find the image distance v, with sign (cm).`, ans: v, unit: 'cm', units: ['cm', 'D', 'm⁻¹', 'none'],
        fopts: ['1/v + 1/u = 1/f', '1/v − 1/u = 1/f', 'v = u + f', '1/v + 1/u = f'], hints: ['Sign convention: u = −' + u + ' cm and f = −' + f + ' cm for a concave mirror.', 'A negative v means a real image in front of the mirror.'],
        sol: `1/v = 1/f − 1/u = 1/(−${f}) − 1/(−${u}); v = ${SZ.fmt(v)} cm (real, in front of the mirror)` }; } },

  { id: 'C09-lens', ch: 9, topic: 'Thin lenses', leaf: 'lens', skill: 'numerical', diff: 3,
    gen: r => { const f = r.pick([10, 15, 20]), u = r.pick([30, 40, 60]); const v = 1 / (1 / f + 1 / -u);
      return { text: `An object is ${u} cm from a convex lens of focal length ${f} cm. Find the image distance v, with sign (cm).`, ans: v, unit: 'cm', units: ['cm', 'D', 'm⁻¹', 'none'],
        fopts: ['1/v − 1/u = 1/f', '1/v + 1/u = 1/f', 'v = f − u', '1/v − 1/u = f'], hints: ['u = −' + u + ' cm, f = +' + f + ' cm for a convex lens.'],
        sol: `1/v = 1/f + 1/u = 1/${f} + 1/(−${u}); v = +${SZ.fmt(v)} cm (real, on the other side)` }; } },

  { id: 'C09-power', ch: 9, topic: 'Power of a lens', leaf: 'lens-power', skill: 'units', diff: 2,
    gen: r => { const f = r.pick([25, 50, -20, -40, 20]); const P = 100 / f;
      return { text: `A ${f > 0 ? 'convex' : 'concave'} lens has focal length ${f} cm. Find its power, with sign.`, ans: P, unit: 'D', units: ['D', 'cm', 'm', 'W'],
        fopts: ['P = 1 / f (f in metres)', 'P = 1 / f (f in cm)', 'P = f (in metres)', 'P = 100 f'], hints: ['Convert f to metres first. Concave lenses have negative power.'], sol: `P = 1/(${f / 100} m) = ${SZ.fmt(P)} D` }; } },

  { id: 'C09-combo', ch: 9, topic: 'Power of a lens', leaf: 'lens-power', skill: 'numerical', diff: 2,
    gen: r => { const f1 = r.pick([20, 25, 50]), f2 = r.pick([-50, -100, 100]); const P = 100 / f1 + 100 / f2;
      return { text: `Two thin lenses of focal lengths +${f1} cm and ${f2} cm are in contact. Find the power of the combination.`, ans: P, unit: 'D', units: ['D', 'cm', 'm', 'W'],
        fopts: ['P = P<sub>1</sub> + P<sub>2</sub>', 'P = P<sub>1</sub>P<sub>2</sub>', '1/P = 1/P<sub>1</sub> + 1/P<sub>2</sub>', 'P = P<sub>1</sub> − P<sub>2</sub>'], hints: ['Powers of lenses in contact add, with their signs.'], sol: `P = ${SZ.fmt(100 / f1)} + (${SZ.fmt(100 / f2)}) = ${SZ.fmt(P)} D` }; } },

  { id: 'C09-critical', ch: 9, topic: 'Total internal reflection', leaf: 'tir', skill: 'numerical', diff: 2,
    gen: r => { const n = r.pick([1.33, 1.5, 2.42, 1.414]); const C = deg(Math.asin(1 / n));
      return { text: `Find the critical angle for light going from a medium of refractive index ${n} into air (degrees).`, ans: C, unit: '°', units: ['°', 'rad', 'D', 'none'],
        fopts: ['sin C = 1 / n', 'sin C = n', 'tan C = 1 / n', 'cos C = 1 / n'], hints: ['At the critical angle the refracted ray grazes the surface (r = 90°).'], sol: `C = sin<sup>-1</sup>(1/${n}) = ${SZ.fmt(C)}°` }; } },

  { id: 'C09-tir-concept', ch: 9, topic: 'Total internal reflection', leaf: 'tir', skill: 'concept', diff: 2,
    gen: r => ({ text: 'Total internal reflection can happen only when light travels:',
      opts: [{ t: 'From a denser to a rarer medium at more than the critical angle', ok: true }, { t: 'From a rarer to a denser medium at more than the critical angle', mc: 'Reversed direction for TIR' }, { t: 'From a denser to a rarer medium at less than the critical angle', mc: 'Wrong angle condition for TIR' }, { t: 'At any angle, if the surface is polished', mc: 'Confuses TIR with mirror reflection' }],
      hints: ['Going into a rarer medium bends the ray away from the normal.'], sol: 'Both conditions are needed: denser to rarer, and angle of incidence greater than C.' }) },

  { id: 'C09-lensmaker', ch: 9, topic: "Lens maker's formula", leaf: 'lensmaker', skill: 'numerical', diff: 4,
    gen: r => { const n = 1.5, R1 = r.pick([10, 20, 30]), R2 = r.pick([15, 20, 30]); const f = 1 / ((n - 1) * (1 / R1 + 1 / R2));
      return { text: `A biconvex lens (n = 1.5) has radii of curvature ${R1} cm and ${R2} cm. Find its focal length (cm).`, ans: f, unit: 'cm', units: ['cm', 'D', 'm⁻¹', 'none'],
        fopts: ['1/f = (n − 1)(1/R<sub>1</sub> − 1/R<sub>2</sub>)', '1/f = (n − 1)(1/R<sub>1</sub> − 1/R<sub>2</sub>), with R<sub>2</sub> = +' + R2, '1/f = n (1/R<sub>1</sub> − 1/R<sub>2</sub>)', 'f = (n − 1)(R<sub>1</sub> − R<sub>2</sub>)'],
        hints: ['Sign convention: R<sub>1</sub> = +' + R1 + ' cm, R<sub>2</sub> = −' + R2 + ' cm.'], sol: `1/f = 0.5 × (1/${R1} − 1/(−${R2})); f = ${SZ.fmt(f)} cm` }; } },

  { id: 'C09-water', ch: 9, topic: "Lens maker's formula", leaf: 'lensmaker', skill: 'application', diff: 4, novel: true,
    gen: r => ({ text: 'A glass convex lens (n = 1.5) is dipped in water (n = 1.33). Its focal length:',
      opts: [{ t: 'Increases', ok: true }, { t: 'Decreases', mc: 'Thinks denser surroundings strengthen a lens' }, { t: 'Stays the same', mc: 'Focal length taken as a fixed property of the lens' }, { t: 'Becomes negative', mc: 'Lens only reverses if surroundings are denser than glass' }],
      hints: ['Replace (n − 1) by (n<sub>glass</sub>/n<sub>water</sub> − 1).'], sol: '(1.5/1.33 − 1) ≈ 0.13 is smaller than 0.5, so 1/f falls and f rises (about 4 times).' }) },

  { id: 'C09-prism', ch: 9, topic: 'Prism', leaf: 'prism', skill: 'numerical', diff: 3,
    gen: r => { const A = 60, D = r.pick([30, 40, 46]); const n = Math.sin(rad((A + D) / 2)) / Math.sin(rad(A / 2));
      return { text: `A prism of angle 60° gives a minimum deviation of ${D}°. Find its refractive index.`, ans: n, unit: 'none', units: ['none', '°', 'D', 'm'],
        fopts: ['n = sin((A + D<sub>m</sub>)/2) / sin(A/2)', 'n = sin(A/2) / sin((A + D<sub>m</sub>)/2)', 'n = (A + D<sub>m</sub>) / A', 'n = sin(A + D<sub>m</sub>) / sin A'], hints: ['At minimum deviation, r = A/2.'], sol: `n = sin(${(A + D) / 2}°) / sin 30° = ${SZ.fmt(n)}` }; } },

  { id: 'C09-telescope', ch: 9, topic: 'Optical instruments', leaf: 'instruments', skill: 'numerical', diff: 2,
    gen: r => { const fo = r.pick([100, 150, 200]), fe = r.pick([2, 5, 10]); const m = fo / fe;
      return { text: `A telescope has objective focal length ${fo} cm and eyepiece focal length ${fe} cm. Find its magnifying power in normal adjustment.`, ans: m, unit: 'none', units: ['none', 'cm', 'D', '°'],
        fopts: ['m = f<sub>o</sub> / f<sub>e</sub>', 'm = f<sub>e</sub> / f<sub>o</sub>', 'm = f<sub>o</sub> f<sub>e</sub>', 'm = f<sub>o</sub> + f<sub>e</sub>'], hints: ['f<sub>o</sub> + f<sub>e</sub> is the tube length, not the magnification.'], sol: `m = ${fo}/${fe} = ${SZ.fmt(m)}` }; } },

  { id: 'C09-apparent', ch: 9, topic: 'Refraction', leaf: 'refraction', skill: 'numerical', diff: 1,
    gen: r => { const d = r.pick([12, 20, 30, 60]), n = r.pick([1.33, 1.5]); const a = d / n;
      return { text: `A coin lies ${d} cm deep in a liquid of refractive index ${n}. Viewed from above, how deep does it appear (cm)?`, ans: a, unit: 'cm', units: ['cm', 'D', 'none', '°'],
        fopts: ['apparent depth = real depth / n', 'apparent depth = real depth × n', 'apparent depth = n / real depth', 'apparent depth = real depth − n'], hints: ['Objects in water look shallower.'], sol: `${d}/${n} = ${SZ.fmt(a)} cm` }; } },

  { id: 'C09-concave-close', ch: 9, topic: 'Spherical mirrors', leaf: 'mirror', skill: 'concept', diff: 2,
    gen: r => ({ text: 'An object is placed between the focus and the pole of a concave mirror. The image is:',
      opts: [{ t: 'Virtual, erect and magnified, behind the mirror', ok: true }, { t: 'Real, inverted and magnified', mc: 'Uses the beyond-F case' }, { t: 'Virtual, erect and diminished', mc: 'Confuses with convex mirror' }, { t: 'At infinity', mc: 'Uses the object-at-F case' }],
      hints: ['This is how a shaving mirror works.'], sol: 'Inside F, rays diverge after reflection; extended backwards they meet behind the mirror: virtual, erect, magnified.' }) }
  );

  /* ---------- Chapter 10: Wave Optics ---------- */
  Q.push(
  { id: 'C10-fringe', ch: 10, topic: 'Young double slit', leaf: 'ydse', skill: 'numerical', diff: 2,
    gen: r => { const l = r.pick([500, 600, 650, 700]), D = r.pick([1, 1.5, 2]), d = r.pick([0.5, 1, 2]); const b = l * 1e-9 * D / (d * 1e-3) * 1e3;
      return { text: `In a YDSE, λ = ${l} nm, slit separation ${d} mm and screen distance ${D} m. Find the fringe width in mm.`, ans: b, unit: 'mm', units: ['mm', 'nm', 'rad', 'Hz'],
        fopts: ['β = λD / d', 'β = λd / D', 'β = dD / λ', 'β = λ / (dD)'], hints: ['Bigger D or λ spreads fringes; bigger d squeezes them.'], sol: `β = ${l}×10<sup>-9</sup> × ${D} / ${d}×10<sup>-3</sup> = ${SZ.fmt(b)} mm` }; } },

  { id: 'C10-water', ch: 10, topic: 'Young double slit', leaf: 'ydse', skill: 'application', diff: 3, novel: true,
    gen: r => ({ text: 'A double-slit experiment is moved from air into water. The fringe width:',
      opts: [{ t: 'Decreases', ok: true }, { t: 'Increases', mc: 'Thinks wavelength grows in a denser medium' }, { t: 'Stays the same', mc: 'Ignores change of wavelength in a medium' }, { t: 'The fringes disappear', mc: 'Thinks water destroys coherence' }],
      hints: ['In a medium λ becomes λ/n.'], sol: 'λ → λ/n, so β = λD/d falls by a factor of n (1.33).' }) },

  { id: 'C10-dark', ch: 10, topic: 'Interference', leaf: 'interference', skill: 'concept', diff: 2,
    gen: r => ({ text: 'Two coherent waves of equal amplitude meet with a path difference of λ/2. The point is:',
      opts: [{ t: 'Dark, destructive interference', ok: true }, { t: 'Bright, constructive interference', mc: 'Swapped conditions for bright and dark' }, { t: 'Half as bright as maximum', mc: 'Averages intensities' }, { t: 'Twice as bright as one wave', mc: 'Adds intensities instead of amplitudes' }],
      hints: ['λ/2 path difference = π phase difference.'], sol: 'Phase difference π makes the waves cancel. Dark when path difference = (2n − 1)λ/2.' }) },

  { id: 'C10-coherent', ch: 10, topic: 'Interference', leaf: 'interference', skill: 'concept', diff: 2,
    gen: r => ({ text: 'Two sources are coherent when they have:',
      opts: [{ t: 'A constant phase difference', ok: true }, { t: 'The same amplitude', mc: 'Confuses coherence with equal intensity' }, { t: 'The same colour only', mc: 'Same frequency is needed but not enough' }, { t: 'A random phase difference', mc: 'Describes incoherent sources' }],
      hints: ['Two separate bulbs are not coherent. Why?'], sol: 'Coherent sources keep a constant phase difference, so the interference pattern stays fixed.' }) },

  { id: 'C10-single', ch: 10, topic: 'Diffraction', leaf: 'diffraction', skill: 'numerical', diff: 3,
    gen: r => { const l = r.pick([500, 600, 700]), a = r.pick([0.1, 0.2, 0.5]), D = r.pick([1, 2]); const w = 2 * l * 1e-9 * D / (a * 1e-3) * 1e3;
      return { text: `Light of ${l} nm falls on a single slit ${a} mm wide. The screen is ${D} m away. Find the width of the central maximum in mm.`, ans: w, unit: 'mm', units: ['mm', 'nm', 'rad', 'Hz'],
        fopts: ['w = 2λD / a', 'w = λD / a', 'w = λa / D', 'w = 2aD / λ'], hints: ['First minima at sin θ = ±λ/a.'], sol: `w = 2 × ${l}×10<sup>-9</sup> × ${D} / ${a}×10<sup>-3</sup> = ${SZ.fmt(w)} mm` }; } },

  { id: 'C10-malus', ch: 10, topic: 'Polarisation', leaf: 'polarisation', skill: 'numerical', diff: 2,
    gen: r => { const I0 = r.pick([16, 20, 40, 100]), th = r.pick([30, 45, 60]); const I = I0 * Math.pow(Math.cos(rad(th)), 2);
      return { text: `Polarised light of intensity ${I0} W/m² falls on an analyser at ${th}° to the polarisation direction. Find the transmitted intensity.`, ans: I, unit: 'W/m²', units: ['W/m²', 'W', 'J', 'lux'],
        fopts: ['I = I<sub>0</sub> cos<sup>2</sup>θ', 'I = I<sub>0</sub> cos θ', 'I = I<sub>0</sub> sin<sup>2</sup>θ', 'I = I<sub>0</sub> / 2'], hints: ["Malus's law. I<sub>0</sub>/2 applies only to unpolarised light."], sol: `I = ${I0} × cos<sup>2</sup>${th}° = ${SZ.fmt(I)} W/m²` }; } },

  { id: 'C10-brewster', ch: 10, topic: 'Polarisation', leaf: 'polarisation', skill: 'numerical', diff: 3,
    gen: r => { const n = r.pick([1.5, 1.33, 1.73]); const B = deg(Math.atan(n));
      return { text: `Find the Brewster angle for light reflecting off a surface of refractive index ${n} (degrees).`, ans: B, unit: '°', units: ['°', 'rad', 'none', 'D'],
        fopts: ['tan i<sub>B</sub> = n', 'sin i<sub>B</sub> = 1/n', 'cos i<sub>B</sub> = n', 'tan i<sub>B</sub> = 1/n'], hints: ['At Brewster angle the reflected and refracted rays are at 90°.'], sol: `i<sub>B</sub> = tan<sup>-1</sup>(${n}) = ${SZ.fmt(B)}°` }; } },

  { id: 'C10-huygens', ch: 10, topic: "Huygens' principle", leaf: 'huygens', skill: 'concept', diff: 2,
    gen: r => ({ text: "According to Huygens' principle:",
      opts: [{ t: 'Every point on a wavefront acts as a source of secondary wavelets', ok: true }, { t: 'Light is made of particles called photons', mc: 'Mixes wave and particle models' }, { t: 'Wavefronts are always parallel to rays', mc: 'Rays are perpendicular to wavefronts' }, { t: 'Only the centre of a wavefront emits wavelets', mc: 'Misstated principle' }],
      hints: ['The new wavefront is the forward envelope of these wavelets.'], sol: 'Each point is a secondary source; the forward envelope of the wavelets gives the new wavefront.' }) }
  );

  /* ---------- Chapter 11: Dual Nature ---------- */
  Q.push(
  { id: 'C11-photon', ch: 11, topic: 'Photon energy', leaf: 'photon', skill: 'numerical', diff: 1,
    gen: r => { const l = r.pick([310, 400, 500, 620]); const E = 1240 / l;
      return { text: `Find the energy of a photon of wavelength ${l} nm, in eV.`, ans: E, unit: 'eV', units: ['eV', 'J/s', 'nm', 'V'],
        fopts: ['E = hc / λ', 'E = hλ / c', 'E = λ / (hc)', 'E = h c λ'], hints: ['hc = 1240 eV nm is a handy shortcut.'], sol: `E = 1240/${l} = ${SZ.fmt(E)} eV` }; } },

  { id: 'C11-kemax', ch: 11, topic: 'Photoelectric effect', leaf: 'photoelectric', skill: 'numerical', diff: 3,
    gen: r => { const l = r.pick([200, 250, 310]), phi = r.pick([2.0, 2.3, 3.0]); const K = 1240 / l - phi;
      return { text: `Light of ${l} nm falls on a metal of work function ${phi} eV. Find the stopping potential in volts.`, ans: K, unit: 'V', units: ['V', 'eV', 'J', 'nm'],
        fopts: ['eV<sub>0</sub> = hc/λ − φ', 'eV<sub>0</sub> = hc/λ + φ', 'eV<sub>0</sub> = φ − hc/λ', 'V<sub>0</sub> = hc/(λφ)'], hints: ['Photon energy in eV = 1240/λ(nm).', 'Stopping potential in V equals K<sub>max</sub> in eV.'], sol: `K<sub>max</sub> = ${SZ.fmt(1240 / l)} − ${phi} = ${SZ.fmt(K)} eV, so V<sub>0</sub> = ${SZ.fmt(K)} V` }; } },

  { id: 'C11-threshold', ch: 11, topic: 'Photoelectric effect', leaf: 'photoelectric', skill: 'numerical', diff: 2,
    gen: r => { const phi = r.pick([2.0, 2.48, 3.1, 4.13]); const l0 = 1240 / phi;
      return { text: `A metal has work function ${phi} eV. Find its threshold wavelength in nm.`, ans: l0, unit: 'nm', units: ['nm', 'eV', 'Hz', 'V'],
        fopts: ['λ<sub>0</sub> = hc / φ', 'λ<sub>0</sub> = φ / (hc)', 'λ<sub>0</sub> = h φ / c', 'λ<sub>0</sub> = c / φ'], hints: ['Longer wavelengths than λ<sub>0</sub> cannot eject electrons.'], sol: `λ<sub>0</sub> = 1240/${phi} = ${SZ.fmt(l0)} nm` }; } },

  { id: 'C11-intensity', ch: 11, topic: 'Photoelectric effect', leaf: 'photoelectric', skill: 'concept', diff: 2,
    gen: r => ({ text: 'The intensity of light on a photocell is doubled, frequency unchanged (above threshold). What happens?',
      opts: [{ t: 'Photocurrent doubles; maximum KE of electrons is unchanged', ok: true }, { t: 'Maximum KE doubles; photocurrent is unchanged', mc: 'Thinks intensity sets electron energy (wave model)' }, { t: 'Both double', mc: 'Thinks intensity sets electron energy (wave model)' }, { t: 'Stopping potential doubles', mc: 'Thinks intensity sets electron energy (wave model)' }],
      hints: ['More intensity = more photons, not more energetic photons.'], sol: 'More photons per second eject more electrons (current up), but each photon still has hf, so K<sub>max</sub> and V<sub>0</sub> stay the same.' }) },

  { id: 'C11-graph', ch: 11, topic: 'Photoelectric effect', leaf: 'photoelectric', skill: 'graph', diff: 3,
    gen: r => ({ text: 'A graph of stopping potential V<sub>0</sub> (y-axis) against frequency ν (x-axis) is a straight line. Its slope equals:',
      opts: [{ t: 'h / e, the same for every metal', ok: true }, { t: 'h, the same for every metal', mc: 'Forgets to divide by e in V0 graph' }, { t: 'φ / e, different for each metal', mc: 'Confuses slope with intercept' }, { t: 'e / h', mc: 'Inverted slope' }],
      hints: ['V<sub>0</sub> = (h/e)ν − φ/e. Compare with y = mx + c.'], sol: 'Slope h/e is universal; the intercept (−φ/e) and threshold ν<sub>0</sub> depend on the metal.' }) },

  { id: 'C11-debroglie', ch: 11, topic: 'Matter waves', leaf: 'debroglie', skill: 'numerical', diff: 3,
    gen: r => { const V = r.pick([100, 144, 400, 900]); const l = 1.227 / Math.sqrt(V);
      return { text: `Find the de Broglie wavelength of an electron accelerated from rest through ${V} V, in nm.`, ans: l, unit: 'nm', units: ['nm', 'eV', 'm/s', 'V'],
        fopts: ['λ = h / √(2meV)', 'λ = h √(2meV)', 'λ = hc / (eV)', 'λ = h / (meV)'], hints: ['For electrons this simplifies to λ = 1.227/√V nm.'], sol: `λ = 1.227/√${V} = ${SZ.fmt(l)} nm` }; } },

  { id: 'C11-mass', ch: 11, topic: 'Matter waves', leaf: 'debroglie', skill: 'application', diff: 4, novel: true,
    gen: r => ({ text: 'An electron and a proton have the same kinetic energy. Which has the longer de Broglie wavelength?',
      opts: [{ t: 'The electron', ok: true }, { t: 'The proton', mc: 'Thinks larger mass means larger wavelength' }, { t: 'Both are equal', mc: 'Thinks same KE means same wavelength' }, { t: 'Cannot be compared without speeds', mc: 'Misses that λ = h/√(2mK)' }],
      hints: ['λ = h/√(2mK).'], sol: 'Same K, so λ ∝ 1/√m. The electron is about 1836 times lighter, so its λ is about 43 times longer.' }) }
  );

  /* ---------- Chapter 12: Atoms ---------- */
  Q.push(
  { id: 'C12-level', ch: 12, topic: 'Bohr model', leaf: 'bohr-energy', skill: 'numerical', diff: 1,
    gen: r => { const n = r.pick([2, 3, 4, 5]); const E = -13.6 / (n * n);
      return { text: `Find the energy of a hydrogen atom in the n = ${n} state, with sign (eV).`, ans: E, unit: 'eV', units: ['eV', 'J/s', 'nm', 'V'],
        fopts: ['E<sub>n</sub> = −13.6 / n<sup>2</sup> eV', 'E<sub>n</sub> = −13.6 n<sup>2</sup> eV', 'E<sub>n</sub> = 13.6 / n eV', 'E<sub>n</sub> = −13.6 / n eV'], hints: ['Bound states have negative energy.'], sol: `E = −13.6/${n * n} = ${SZ.fmt(E)} eV` }; } },

  { id: 'C12-transition', ch: 12, topic: 'Hydrogen spectrum', leaf: 'spectra', skill: 'numerical', diff: 3,
    gen: r => { const p = r.pick([[3, 2], [4, 2], [2, 1], [3, 1], [5, 2]]); const dE = 13.6 * (1 / (p[1] * p[1]) - 1 / (p[0] * p[0])); const l = 1240 / dE;
      return { text: `An electron in hydrogen drops from n = ${p[0]} to n = ${p[1]}. Find the wavelength of the emitted photon in nm.`, ans: l, unit: 'nm', units: ['nm', 'eV', 'Hz', 'V'],
        fopts: ['ΔE = 13.6(1/n<sub>1</sub><sup>2</sup> − 1/n<sub>2</sub><sup>2</sup>) eV, then λ = hc/ΔE', 'ΔE = 13.6(1/n<sub>1</sub> − 1/n<sub>2</sub>) eV, then λ = hc/ΔE', 'λ = 13.6 (n<sub>2</sub><sup>2</sup> − n<sub>1</sub><sup>2</sup>) nm', 'ΔE = 13.6(n<sub>2</sub><sup>2</sup> − n<sub>1</sub><sup>2</sup>) eV, then λ = hc/ΔE'],
        hints: ['Find ΔE in eV first, then λ = 1240/ΔE nm.'], sol: `ΔE = 13.6(1/${p[1] * p[1]} − 1/${p[0] * p[0]}) = ${SZ.fmt(dE)} eV; λ = 1240/${SZ.fmt(dE)} = ${SZ.fmt(l)} nm` }; } },

  { id: 'C12-radius', ch: 12, topic: 'Bohr model', leaf: 'bohr-radius', skill: 'numerical', diff: 2,
    gen: r => { const n = r.pick([2, 3, 4]); const R = 0.529 * n * n;
      return { text: `Find the radius of the n = ${n} Bohr orbit of hydrogen, in Å.`, ans: R, unit: 'Å', units: ['Å', 'nm', 'eV', 'm/s'],
        fopts: ['r<sub>n</sub> = 0.529 n<sup>2</sup> Å', 'r<sub>n</sub> = 0.529 n Å', 'r<sub>n</sub> = 0.529 / n<sup>2</sup> Å', 'r<sub>n</sub> = 0.529 / n Å'], hints: ['Radius grows as n<sup>2</sup>.'], sol: `r = 0.529 × ${n * n} = ${SZ.fmt(R)} Å` }; } },

  { id: 'C12-ionise', ch: 12, topic: 'Bohr model', leaf: 'bohr-energy', skill: 'application', diff: 3, novel: true,
    gen: r => { const n = r.pick([2, 3]); const E = 13.6 / (n * n);
      return { text: `How much energy is needed to ionise a hydrogen atom already in the n = ${n} state (eV)?`, ans: E, unit: 'eV', units: ['eV', 'J/s', 'nm', 'V'],
        fopts: ['E = 0 − E<sub>n</sub> = 13.6 / n<sup>2</sup>', 'E = 13.6 eV, always', 'E = 13.6 n<sup>2</sup>', 'E = 13.6 (1 − 1/n<sup>2</sup>)'], hints: ['Ionised means taken to n = ∞, where E = 0.'], sol: `Energy needed = 0 − (−13.6/${n * n}) = ${SZ.fmt(E)} eV` }; } },

  { id: 'C12-rutherford', ch: 12, topic: 'Rutherford model', leaf: 'rutherford', skill: 'concept', diff: 2,
    gen: r => ({ text: 'In the alpha-scattering experiment, most alpha particles passed straight through the gold foil. This showed that:',
      opts: [{ t: 'Most of the atom is empty space', ok: true }, { t: 'Positive charge is spread evenly through the atom', mc: 'Thomson model taken as the conclusion' }, { t: 'Electrons are very heavy', mc: 'Electrons do not deflect alpha particles much' }, { t: 'Gold nuclei are negatively charged', mc: 'Wrong sign of nucleus' }],
      hints: ['A few large-angle deflections told the other half of the story.'], sol: 'Most passed undeflected: atom mostly empty. A few bounced back: charge and mass concentrated in a tiny nucleus.' }) },

  { id: 'C12-series', ch: 12, topic: 'Hydrogen spectrum', leaf: 'spectra', skill: 'recall', diff: 2,
    gen: r => ({ text: 'Which spectral series of hydrogen lies in the visible region?',
      opts: [{ t: 'Balmer (transitions to n = 2)', ok: true }, { t: 'Lyman (transitions to n = 1)', mc: 'Lyman is ultraviolet' }, { t: 'Paschen (transitions to n = 3)', mc: 'Paschen is infrared' }, { t: 'Brackett (transitions to n = 4)', mc: 'Brackett is infrared' }],
      hints: ['Lyman is the most energetic series.'], sol: 'Lyman: UV. Balmer: visible. Paschen, Brackett, Pfund: infrared.' }) },

  { id: 'C12-postulate', ch: 12, topic: 'Bohr model', leaf: 'bohr-postulates', skill: 'recall', diff: 2,
    gen: r => ({ text: "Bohr's quantisation condition says the electron's angular momentum is:",
      opts: [{ t: 'nh / 2π', ok: true }, { t: 'nh', mc: 'Missing 2π in quantisation' }, { t: 'h / 2πn', mc: 'Inverted n dependence' }, { t: 'n<sup>2</sup>h / 2π', mc: 'Uses n² instead of n' }],
      hints: ['L = mvr is a whole-number multiple of ħ.'], sol: 'mvr = nh/2π, n = 1, 2, 3, ...' }) }
  );

  /* ---------- Chapter 13: Nuclei ---------- */
  Q.push(
  { id: 'C13-radius', ch: 13, topic: 'Nuclear size', leaf: 'nuclear-size', skill: 'numerical', diff: 2,
    gen: r => { const A = r.pick([27, 64, 125, 216]); const R = 1.2 * Math.cbrt(A);
      return { text: `Find the radius of a nucleus of mass number ${A}, in fm (R<sub>0</sub> = 1.2 fm).`, ans: R, unit: 'fm', units: ['fm', 'Å', 'nm', 'MeV'],
        fopts: ['R = R<sub>0</sub> A<sup>1/3</sup>', 'R = R<sub>0</sub> A', 'R = R<sub>0</sub> A<sup>2/3</sup>', 'R = R<sub>0</sub> / A<sup>1/3</sup>'], hints: ['Volume ∝ A, so radius ∝ A<sup>1/3</sup>.'], sol: `R = 1.2 × ${A}<sup>1/3</sup> = ${SZ.fmt(R)} fm` }; } },

  { id: 'C13-density', ch: 13, topic: 'Nuclear size', leaf: 'nuclear-size', skill: 'concept', diff: 3,
    gen: r => ({ text: 'How does nuclear density depend on mass number A?',
      opts: [{ t: 'It is roughly the same for all nuclei', ok: true }, { t: 'It increases with A', mc: 'Thinks heavier nuclei are denser' }, { t: 'It decreases with A', mc: 'Thinks larger nuclei are less dense' }, { t: 'It is proportional to A<sup>1/3</sup>', mc: 'Confuses radius dependence with density' }],
      hints: ['Mass ∝ A and volume ∝ R<sup>3</sup> ∝ A.'], sol: 'ρ = mass/volume ∝ A/A = constant, about 2.3 × 10<sup>17</sup> kg/m<sup>3</sup>.' }) },

  { id: 'C13-be', ch: 13, topic: 'Mass defect and binding energy', leaf: 'binding', skill: 'numerical', diff: 3,
    gen: r => { const dm = r.pick([0.0304, 0.0424, 0.1373, 0.0989]); const BE = dm * 931.5;
      return { text: `A nucleus has a mass defect of ${dm} u. Find its binding energy in MeV.`, ans: BE, unit: 'MeV', units: ['MeV', 'u', 'J/s', 'fm'],
        fopts: ['BE = Δm × 931.5 MeV/u', 'BE = Δm / 931.5', 'BE = Δm × c', 'BE = Δm × 1.6 × 10<sup>-19</sup>'], hints: ['1 u is equivalent to 931.5 MeV.'], sol: `BE = ${dm} × 931.5 = ${SZ.fmt(BE)} MeV` }; } },

  { id: 'C13-bea', ch: 13, topic: 'Mass defect and binding energy', leaf: 'binding', skill: 'numerical', diff: 3,
    gen: r => { const s = r.pick([[4, 0.0304], [12, 0.0989], [16, 0.1370]]); const be = s[1] * 931.5 / s[0];
      return { text: `A nucleus with A = ${s[0]} has a mass defect of ${s[1]} u. Find the binding energy per nucleon (MeV).`, ans: be, unit: 'MeV', units: ['MeV', 'u', 'fm', 'J/s'],
        fopts: ['BE/A = Δm × 931.5 / A', 'BE/A = Δm × 931.5 × A', 'BE/A = Δm / A', 'BE/A = 931.5 / (Δm A)'], hints: ['Find total BE first, then divide by A.'], sol: `BE/A = ${s[1]} × 931.5 / ${s[0]} = ${SZ.fmt(be)} MeV` }; } },

  { id: 'C13-curve', ch: 13, topic: 'Mass defect and binding energy', leaf: 'binding', skill: 'graph', diff: 3,
    gen: r => ({ text: 'On the binding energy per nucleon curve, the peak (most stable nuclei) is near:',
      opts: [{ t: 'A ≈ 56 (iron)', ok: true }, { t: 'A ≈ 4 (helium)', mc: 'Misreads local peak at helium as maximum' }, { t: 'A ≈ 238 (uranium)', mc: 'Thinks heaviest nuclei are most stable' }, { t: 'A ≈ 1 (hydrogen)', mc: 'Hydrogen has no binding energy' }],
      hints: ['Fission and fusion both move nuclei towards the peak.'], sol: 'BE/A peaks at about 8.8 MeV near A = 56. Heavy nuclei release energy by fission, light ones by fusion.' }) },

  { id: 'C13-force', ch: 13, topic: 'Nuclear force', leaf: 'nuclear-force', skill: 'concept', diff: 2,
    gen: r => ({ text: 'Which is a property of the nuclear force?',
      opts: [{ t: 'Very short range and roughly the same for n-n, p-p and n-p', ok: true }, { t: 'Long range, like gravity', mc: 'Nuclear force taken as long range' }, { t: 'Acts only between protons', mc: 'Thinks nuclear force needs charge' }, { t: 'Weaker than the Coulomb force between protons', mc: 'Then nuclei could not exist' }],
      hints: ['It must beat Coulomb repulsion inside the nucleus but vanish a few fm away.'], sol: 'Strong, short-range (few fm), charge-independent, and repulsive at very short distances.' }) },

  { id: 'C13-fission', ch: 13, topic: 'Fission and fusion', leaf: 'fission-fusion', skill: 'application', diff: 3, novel: true,
    gen: r => ({ text: 'Why does the fission of a uranium nucleus release energy?',
      opts: [{ t: 'The products have higher binding energy per nucleon', ok: true }, { t: 'The products have more nucleons than uranium', mc: 'Thinks nucleons are created' }, { t: 'Neutrons carry energy into the nucleus', mc: 'Trigger neutron taken as the energy source' }, { t: 'The products have lower binding energy per nucleon', mc: 'Sign error on binding energy change' }],
      hints: ['Higher BE/A means more tightly bound, so lower total mass.'], sol: 'BE/A rises from about 7.6 MeV to about 8.5 MeV; the mass lost appears as energy (about 200 MeV per fission).' }) },

  { id: 'C13-ratio', ch: 13, topic: 'Nuclear size', leaf: 'nuclear-size', skill: 'manipulation', diff: 2,
    gen: r => { const p = r.pick([[27, 125], [8, 64], [1, 27], [64, 216]]); const ratio = Math.cbrt(p[1] / p[0]);
      return { text: `Find the ratio of the radii of nuclei with A = ${p[1]} and A = ${p[0]}.`, ans: ratio, unit: 'none', units: ['none', 'fm', 'MeV', 'u'],
        fopts: ['R<sub>1</sub>/R<sub>2</sub> = (A<sub>1</sub>/A<sub>2</sub>)<sup>1/3</sup>', 'R<sub>1</sub>/R<sub>2</sub> = A<sub>1</sub>/A<sub>2</sub>', 'R<sub>1</sub>/R<sub>2</sub> = (A<sub>1</sub>/A<sub>2</sub>)<sup>2/3</sup>', 'R<sub>1</sub>/R<sub>2</sub> = (A<sub>1</sub>/A<sub>2</sub>)<sup>3</sup>'], hints: ['R<sub>0</sub> cancels.'], sol: `(${p[1]}/${p[0]})<sup>1/3</sup> = ${SZ.fmt(ratio)}` }; } }
  );

  /* ---------- Chapter 14: Semiconductor Electronics ---------- */
  Q.push(
  { id: 'C14-intrinsic', ch: 14, topic: 'Intrinsic semiconductors', leaf: 'carriers', skill: 'concept', diff: 1,
    gen: r => ({ text: 'In a pure (intrinsic) semiconductor, the number of free electrons n<sub>e</sub> and holes n<sub>h</sub> satisfy:',
      opts: [{ t: 'n<sub>e</sub> = n<sub>h</sub>', ok: true }, { t: 'n<sub>e</sub> > n<sub>h</sub>', mc: 'Describes n-type, not intrinsic' }, { t: 'n<sub>e</sub> < n<sub>h</sub>', mc: 'Describes p-type, not intrinsic' }, { t: 'n<sub>h</sub> = 0', mc: 'Forgets holes in pure semiconductors' }],
      hints: ['Every electron freed leaves one hole behind.'], sol: 'Thermal generation makes electron-hole pairs, so n<sub>e</sub> = n<sub>h</sub> = n<sub>i</sub>.' }) },

  { id: 'C14-ntype', ch: 14, topic: 'Extrinsic semiconductors', leaf: 'doping', skill: 'recall', diff: 2,
    gen: r => ({ text: 'To make n-type silicon, you dope it with:',
      opts: [{ t: 'A pentavalent element such as arsenic or phosphorus', ok: true }, { t: 'A trivalent element such as boron or aluminium', mc: 'Swapped n-type and p-type dopants' }, { t: 'Another tetravalent element such as germanium', mc: 'Tetravalent adds no extra carriers' }, { t: 'Any metal', mc: 'Metals are not used as dopants here' }],
      hints: ['The fifth valence electron becomes free.'], sol: 'Pentavalent donors give one extra electron each: n-type.' }) },

  { id: 'C14-ptype', ch: 14, topic: 'Extrinsic semiconductors', leaf: 'doping', skill: 'concept', diff: 2,
    gen: r => ({ text: 'The majority charge carriers in p-type silicon are:',
      opts: [{ t: 'Holes', ok: true }, { t: 'Electrons', mc: 'Swapped majority carriers of n and p types' }, { t: 'Positive ions', mc: 'Immobile acceptor ions mistaken for carriers' }, { t: 'Protons', mc: 'Protons do not carry current in solids' }],
      hints: ['Trivalent atoms leave one bond incomplete.'], sol: 'Each acceptor creates a hole; holes are the majority carriers. The material is still electrically neutral overall.' }) },

  { id: 'C14-massaction', ch: 14, topic: 'Extrinsic semiconductors', leaf: 'carriers', skill: 'numerical', diff: 3,
    gen: r => { const ni = 1.5e16, Nd = r.pick([1e21, 5e21, 1e22]); const nh = ni * ni / Nd;
      return { text: `Silicon (n<sub>i</sub> = 1.5 × 10<sup>16</sup> m<sup>-3</sup>) is doped with ${SZ.fmt(Nd)} donor atoms per m<sup>3</sup>. Find the hole density.`, ans: nh, unit: 'm⁻³', units: ['m⁻³', 'm³', 'C', 'eV'],
        fopts: ['n<sub>e</sub> n<sub>h</sub> = n<sub>i</sub><sup>2</sup>', 'n<sub>h</sub> = n<sub>i</sub> − n<sub>e</sub>', 'n<sub>h</sub> = n<sub>e</sub>', 'n<sub>e</sub> + n<sub>h</sub> = n<sub>i</sub>'], hints: ['With heavy doping, n<sub>e</sub> ≈ N<sub>D</sub>.'], sol: `n<sub>h</sub> = n<sub>i</sub><sup>2</sup>/N<sub>D</sub> = (1.5×10<sup>16</sup>)<sup>2</sup>/${SZ.fmt(Nd)} = ${SZ.fmt(nh)} m<sup>-3</sup>` }; } },

  { id: 'C14-bias', ch: 14, topic: 'p-n junction', leaf: 'junction', skill: 'concept', diff: 2,
    gen: r => ({ text: 'When a p-n junction is forward biased, the depletion layer:',
      opts: [{ t: 'Becomes narrower and the barrier potential falls', ok: true }, { t: 'Becomes wider and the barrier rises', mc: 'Swapped forward and reverse bias' }, { t: 'Does not change', mc: 'Ignores effect of bias on depletion region' }, { t: 'Disappears at any voltage', mc: 'Overstates forward bias effect' }],
      hints: ['In forward bias, p is connected to the positive terminal.'], sol: 'The applied voltage opposes the built-in potential, so the depletion region narrows and current flows easily.' }) },

  { id: 'C14-reverse', ch: 14, topic: 'p-n junction', leaf: 'junction', skill: 'graph', diff: 3,
    gen: r => ({ text: 'On a diode I-V graph, the small reverse current (before breakdown) is due to:',
      opts: [{ t: 'Minority carriers, and it barely changes with voltage', ok: true }, { t: 'Majority carriers, and it rises steeply with voltage', mc: 'Describes forward bias current' }, { t: 'Leakage through the metal contacts', mc: 'Wrong origin of reverse current' }, { t: 'Holes only', mc: 'Both minority carriers contribute' }],
      hints: ['In reverse bias, which carriers can cross the barrier easily?'], sol: 'Minority carriers drift across the junction; their number is set by temperature, so the current is small and nearly flat.' }) },

  { id: 'C14-fwr', ch: 14, topic: 'Rectifiers', leaf: 'rectifier', skill: 'numerical', diff: 2,
    gen: r => { const f = r.pick([50, 60]), full = r.pick([true, false]); const out = full ? 2 * f : f;
      return { text: `A ${f} Hz AC supply feeds a ${full ? 'full-wave' : 'half-wave'} rectifier. What is the frequency of the output ripple?`, ans: out, unit: 'Hz', units: ['Hz', 's', 'V', 'A'],
        fopts: [full ? 'f<sub>out</sub> = 2f<sub>in</sub>' : 'f<sub>out</sub> = f<sub>in</sub>', full ? 'f<sub>out</sub> = f<sub>in</sub>' : 'f<sub>out</sub> = 2f<sub>in</sub>', 'f<sub>out</sub> = f<sub>in</sub>/2', 'f<sub>out</sub> = 0, output is pure DC'],
        hints: [full ? 'Both halves of each cycle produce an output pulse.' : 'Only one half of each cycle produces an output pulse.'], sol: `${full ? 'Two pulses per cycle: ' : 'One pulse per cycle: '}${out} Hz` }; } },

  { id: 'C14-bandgap', ch: 14, topic: 'Energy bands', leaf: 'bands', skill: 'concept', diff: 2,
    gen: r => ({ text: 'Which material has the largest band gap?',
      opts: [{ t: 'An insulator such as diamond (above 3 eV)', ok: true }, { t: 'Silicon (about 1.1 eV)', mc: 'Thinks semiconductors have the largest gap' }, { t: 'Copper', mc: 'Metals have overlapping bands' }, { t: 'Germanium (about 0.7 eV)', mc: 'Thinks semiconductors have the largest gap' }],
      hints: ['Conductors: overlapping bands. Semiconductors: small gap. Insulators: large gap.'], sol: 'Insulators have E<sub>g</sub> > 3 eV; Si ≈ 1.1 eV, Ge ≈ 0.7 eV; metals have no gap.' }) }
  );
})(typeof window !== 'undefined' ? window : this);
