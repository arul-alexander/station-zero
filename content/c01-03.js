/* Chapters 1 to 3. Constants follow NCERT: k = 9 × 10^9, e = 1.6 × 10^-19, ε0 = 8.85 × 10^-12. */
(function (root) {
  const Q = root.SZQ = root.SZQ || [];
  const k = 9e9, e = 1.6e-19, eps0 = 8.85e-12;
  const sq = x => x * x;

  /* ---------- Chapter 1: Electric Charges and Fields ---------- */
  Q.push(
  { id: 'C01-coulomb-F', ch: 1, topic: "Coulomb's law", leaf: 'coulomb', skill: 'numerical', diff: 2,
    gen: r => { const q1 = r.int(1, 9), q2 = r.int(1, 9), d = r.pick([5, 10, 20, 30, 50]);
      const F = k * q1 * 1e-6 * q2 * 1e-6 / sq(d / 100);
      return { text: `Two point charges of ${q1} μC and ${q2} μC are ${d} cm apart in air. Find the force between them.`,
        ans: F, unit: 'N', units: ['N', 'N/C', 'J', 'C'],
        fopts: ['F = k q<sub>1</sub>q<sub>2</sub> / r<sup>2</sup>', 'F = k q<sub>1</sub>q<sub>2</sub> / r', 'F = k q<sub>1</sub>q<sub>2</sub> r<sup>2</sup>', 'F = q<sub>1</sub>q<sub>2</sub> / (k r<sup>2</sup>)'],
        hints: ['Convert μC to C (× 10<sup>-6</sup>) and cm to m first.', 'Use F = k q<sub>1</sub>q<sub>2</sub> / r<sup>2</sup> with k = 9 × 10<sup>9</sup> N m<sup>2</sup> C<sup>-2</sup>.'],
        sol: `F = 9×10<sup>9</sup> × ${q1}×10<sup>-6</sup> × ${q2}×10<sup>-6</sup> / (${d / 100})<sup>2</sup> = ${SZ.fmt(F)} N` }; } },

  { id: 'C01-coulomb-r', ch: 1, topic: "Coulomb's law", leaf: 'coulomb', skill: 'manipulation', diff: 3,
    gen: r => { const q1 = r.int(1, 9), q2 = r.int(1, 9), F = r.step(0.5, 20, 0.5);
      const d = Math.sqrt(k * q1 * 1e-6 * q2 * 1e-6 / F);
      return { text: `Two charges of ${q1} μC and ${q2} μC repel each other with a force of ${F} N. How far apart are they?`,
        ans: d, unit: 'm', units: ['m', 'm²', 'N', 'C'],
        fopts: ['r = √(k q<sub>1</sub>q<sub>2</sub> / F)', 'r = k q<sub>1</sub>q<sub>2</sub> / F', 'r = √(F / k q<sub>1</sub>q<sub>2</sub>)', 'r = F / (k q<sub>1</sub>q<sub>2</sub>)'],
        hints: ['Start from F = k q<sub>1</sub>q<sub>2</sub> / r<sup>2</sup> and make r the subject.', 'r<sup>2</sup> = k q<sub>1</sub>q<sub>2</sub> / F, so take the square root at the end.'],
        sol: `r = √(9×10<sup>9</sup> × ${q1}×10<sup>-6</sup> × ${q2}×10<sup>-6</sup> / ${F}) = ${SZ.fmt(d)} m` }; } },

  { id: 'C01-inverse-square', ch: 1, topic: "Coulomb's law", leaf: 'inverse-square', skill: 'concept', diff: 2,
    gen: r => { const n = r.pick([2, 3, 4]); const w = { 2: 'doubled', 3: 'tripled', 4: 'made four times' }[n];
      return { text: `The distance between two point charges is ${w}. The charges stay the same. What happens to the force?`,
        opts: [{ t: `It becomes 1/${n * n} of its value`, ok: true }, { t: `It becomes 1/${n} of its value`, mc: 'Treats Coulomb force as inverse, not inverse-square' }, { t: `It becomes ${n} times larger`, mc: 'Direct instead of inverse relation' }, { t: 'It does not change', mc: 'Ignores distance dependence' }],
        hints: ['F ∝ 1/r<sup>2</sup>.'], sol: `F ∝ 1/r<sup>2</sup>, so r × ${n} gives F ÷ ${n * n}.` }; } },

  { id: 'C01-scaling', ch: 1, topic: "Coulomb's law", leaf: 'inverse-square', skill: 'application', diff: 3, novel: true,
    gen: r => { const a = r.pick([2, 3]), b = r.pick([2, 3]); const f = a * a / (b * b);
      const txt = f === 1 ? 'It stays the same' : (f > 1 ? `It becomes ${f} times` : `It becomes ${a * a}/${b * b} of its value`);
      return { text: `Each of two charges is multiplied by ${a}, and the distance between them is multiplied by ${b}. What happens to the force?`,
        opts: [{ t: txt, ok: true }, { t: a / b === 1 ? `It becomes ${a} times` : `It becomes ${+(a * a / b).toFixed(2)} times`, mc: 'Treats Coulomb force as inverse, not inverse-square' }, { t: `It becomes ${a * a * b * b} times`, mc: 'Multiplies by distance instead of dividing' }, { t: `It becomes ${a / b === 1 ? '1/' + (a * a) : +(a / b).toFixed(2)} times`, mc: 'Scales only one charge' }],
        hints: ['F ∝ q<sub>1</sub>q<sub>2</sub>/r<sup>2</sup>. Multiply the top by ' + a + '×' + a + ' and the bottom by ' + b + '<sup>2</sup>.'],
        sol: `F ∝ q<sub>1</sub>q<sub>2</sub>/r<sup>2</sup>: factor = ${a}×${a} / ${b}<sup>2</sup> = ${+(f).toFixed(3)}.` }; } },

  { id: 'C01-quantisation', ch: 1, topic: 'Charge and its properties', leaf: 'quantisation', skill: 'numerical', diff: 1,
    gen: r => { const n = r.int(2, 9), p = r.pick([12, 13, 14]); const q = n * Math.pow(10, p) * e;
      return { text: `A body gains ${n} × 10<sup>${p}</sup> electrons. What is the magnitude of its charge?`,
        ans: q, unit: 'C', units: ['C', 'N', 'V', 'e'],
        fopts: ['q = n e', 'q = e / n', 'q = n / e', 'q = n e<sup>2</sup>'],
        hints: ['Each electron carries 1.6 × 10<sup>-19</sup> C.'], sol: `q = ne = ${n}×10<sup>${p}</sup> × 1.6×10<sup>-19</sup> = ${SZ.fmt(q)} C` }; } },

  { id: 'C01-quant-concept', ch: 1, topic: 'Charge and its properties', leaf: 'quantisation', skill: 'concept', diff: 2,
    gen: r => ({ text: 'Which of these could be the charge on an isolated body?',
      opts: [{ t: '3.2 × 10<sup>-19</sup> C', ok: true }, { t: '2.4 × 10<sup>-19</sup> C', mc: 'Ignores quantisation (not a whole multiple of e)' }, { t: '0.8 × 10<sup>-19</sup> C', mc: 'Allows charge smaller than e' }, { t: '1.0 × 10<sup>-19</sup> C', mc: 'Ignores quantisation (not a whole multiple of e)' }],
      hints: ['Charge comes only in whole multiples of e = 1.6 × 10<sup>-19</sup> C.'], sol: '3.2 × 10<sup>-19</sup> = 2e. The others are not whole multiples of e.' }) },

  { id: 'C01-field-point', ch: 1, topic: 'Electric field', leaf: 'field-point', skill: 'numerical', diff: 2,
    gen: r => { const q = r.int(2, 9), d = r.pick([10, 20, 30, 50]); const E = k * q * 1e-9 / sq(d / 100);
      return { text: `Find the electric field ${d} cm from a point charge of ${q} nC.`,
        ans: E, unit: 'N/C', units: ['N/C', 'N', 'V', 'C/m²'],
        fopts: ['E = k q / r<sup>2</sup>', 'E = k q / r', 'E = k q r<sup>2</sup>', 'E = q / (k r)'],
        hints: ['nC means × 10<sup>-9</sup> C.'], sol: `E = 9×10<sup>9</sup> × ${q}×10<sup>-9</sup> / (${d / 100})<sup>2</sup> = ${SZ.fmt(E)} N/C` }; } },

  { id: 'C01-field-neg', ch: 1, topic: 'Electric field', leaf: 'field-direction', skill: 'concept', diff: 2,
    gen: r => ({ text: 'An electron is placed in a uniform electric field that points east. Which way does the force on it act?',
      opts: [{ t: 'West', ok: true }, { t: 'East', mc: 'Force on a negative charge taken along E' }, { t: 'No force, the field is uniform', mc: 'Confuses uniform field with zero force' }, { t: 'North, perpendicular to E', mc: 'Mixes up electric and magnetic force rules' }],
      hints: ['F = qE. What does a negative q do to the direction?'], sol: 'F = qE with q negative, so F is opposite to E: west.' }) },

  { id: 'C01-fieldlines', ch: 1, topic: 'Field lines', leaf: 'field-lines', skill: 'concept', diff: 2,
    gen: r => ({ text: 'Which statement about electrostatic field lines is correct?',
      opts: [{ t: 'Two field lines never cross', ok: true }, { t: 'They are the paths a free positive charge must follow', mc: 'Field lines taken as trajectories' }, { t: 'They form closed loops', mc: 'Confuses electrostatic with magnetic field lines' }, { t: 'They start on negative charges and end on positive charges', mc: 'Reversed direction of field lines' }],
      hints: ['If two lines crossed, what would the field direction be at that point?'], sol: 'At a crossing point the field would have two directions, which is impossible. Lines start on + and end on −, and do not form closed loops.' }) },

  { id: 'C01-dipole-axial', ch: 1, topic: 'Electric dipole', leaf: 'dipole-field', skill: 'numerical', diff: 3,
    gen: r => { const q = r.int(1, 5), a2 = r.pick([2, 4, 5]), d = r.pick([10, 15, 20]); const p = q * 1e-9 * a2 * 1e-3; const E = 2 * k * p / Math.pow(d / 100, 3);
      return { text: `A dipole has charges ±${q} nC separated by ${a2} mm. Find the field at ${d} cm from its centre on the axis (r ≫ a).`,
        ans: E, unit: 'N/C', units: ['N/C', 'N', 'C m', 'V'],
        fopts: ['E = 2kp / r<sup>3</sup>', 'E = kp / r<sup>3</sup>', 'E = 2kp / r<sup>2</sup>', 'E = kp / r<sup>2</sup>'],
        hints: ['p = q × 2a.', 'On the axis, far away: E = 2kp/r<sup>3</sup>.'], sol: `p = ${q}×10<sup>-9</sup> × ${a2}×10<sup>-3</sup> = ${SZ.fmt(p)} C m; E = 2 × 9×10<sup>9</sup> × p / (${d / 100})<sup>3</sup> = ${SZ.fmt(E)} N/C` }; } },

  { id: 'C01-dipole-ratio', ch: 1, topic: 'Electric dipole', leaf: 'dipole-field', skill: 'concept', diff: 3,
    gen: r => ({ text: 'At the same large distance r from a short dipole, what is the ratio of the axial field to the equatorial field?',
      opts: [{ t: '2 : 1', ok: true }, { t: '1 : 1', mc: 'Assumes dipole field is the same in every direction' }, { t: '1 : 2', mc: 'Swapped axial and equatorial results' }, { t: '4 : 1', mc: 'Factor slip in dipole field' }],
      hints: ['Axial: 2kp/r<sup>3</sup>. Equatorial: kp/r<sup>3</sup>.'], sol: 'E<sub>axial</sub> / E<sub>equatorial</sub> = (2kp/r<sup>3</sup>) / (kp/r<sup>3</sup>) = 2.' }) },

  { id: 'C01-dipole-falloff', ch: 1, topic: 'Electric dipole', leaf: 'dipole-field', skill: 'concept', diff: 3, novel: true,
    gen: r => ({ text: 'You move twice as far from a short dipole along its axis. The field becomes:',
      opts: [{ t: '1/8 of its value', ok: true }, { t: '1/4 of its value', mc: 'Dipole field taken as 1/r² like a point charge' }, { t: '1/2 of its value', mc: 'Treats field as inverse, not inverse-cube' }, { t: 'Unchanged', mc: 'Ignores distance dependence' }],
      hints: ['A dipole field falls as 1/r<sup>3</sup>, not 1/r<sup>2</sup>.'], sol: 'E ∝ 1/r<sup>3</sup>, so doubling r divides E by 8.' }) },

  { id: 'C01-equatorial-dir', ch: 1, topic: 'Electric dipole', leaf: 'dipole-field', skill: 'concept', diff: 2,
    gen: r => ({ text: 'On the equatorial line of a dipole, the electric field points:',
      opts: [{ t: 'Opposite to the dipole moment p', ok: true }, { t: 'Along p', mc: 'Equatorial field taken along p' }, { t: 'Perpendicular to p, away from the dipole', mc: 'Field direction on equatorial line misread' }, { t: 'It is zero there', mc: 'Thinks fields of + and − cancel completely' }],
      hints: ['p points from − to +. Add the two fields at a point on the perpendicular bisector.'], sol: 'The components along the bisector cancel; the parallel components add and point from + to −, i.e. opposite to p.' }) },

  { id: 'C01-torque', ch: 1, topic: 'Electric dipole', leaf: 'dipole-torque', skill: 'numerical', diff: 3,
    gen: r => { const p = r.int(2, 8), E = r.int(1, 9), th = r.pick([30, 60, 90]); const t = p * 1e-9 * E * 1e4 * Math.sin(th * Math.PI / 180);
      return { text: `A dipole of moment ${p} × 10<sup>-9</sup> C m makes ${th}° with a uniform field of ${E} × 10<sup>4</sup> N/C. Find the torque on it.`,
        ans: t, unit: 'N m', units: ['N m', 'N', 'J/C', 'N/C'],
        fopts: ['τ = pE sin θ', 'τ = pE cos θ', 'τ = pE', 'τ = p / (E sin θ)'],
        hints: ['τ = p × E, magnitude pE sin θ.'], sol: `τ = ${p}×10<sup>-9</sup> × ${E}×10<sup>4</sup> × sin ${th}° = ${SZ.fmt(t)} N m` }; } },

  { id: 'C01-dipole-uniform', ch: 1, topic: 'Electric dipole', leaf: 'dipole-torque', skill: 'concept', diff: 2,
    gen: r => ({ text: 'A dipole sits at an angle in a uniform electric field. Which is true?',
      opts: [{ t: 'Net force is zero, but there is a torque', ok: true }, { t: 'Net force and torque are both non-zero', mc: 'Thinks a uniform field gives a net force on a dipole' }, { t: 'Net force is non-zero, torque is zero', mc: 'Swapped force and torque' }, { t: 'Both are zero at every angle', mc: 'Ignores torque on a dipole' }],
      hints: ['The two charges feel equal and opposite forces, but along different lines.'], sol: 'qE and −qE cancel (zero net force) but act at different points, forming a couple of torque pE sin θ.' }) },

  { id: 'C01-gauss-flux', ch: 1, topic: "Gauss's law", leaf: 'gauss', skill: 'numerical', diff: 2,
    gen: r => { const q = r.int(1, 9); const phi = q * 1e-6 / eps0;
      return { text: `A closed surface encloses a net charge of ${q} μC. What is the total electric flux through it?`,
        ans: phi, unit: 'N m²/C', units: ['N m²/C', 'N/C', 'C', 'V'],
        fopts: ['Φ = q / ε<sub>0</sub>', 'Φ = q ε<sub>0</sub>', 'Φ = k q / r<sup>2</sup>', 'Φ = q / (4π ε<sub>0</sub>)'],
        hints: ['Gauss: Φ = q<sub>enclosed</sub> / ε<sub>0</sub>, with ε<sub>0</sub> = 8.85 × 10<sup>-12</sup>.'], sol: `Φ = ${q}×10<sup>-6</sup> / 8.85×10<sup>-12</sup> = ${SZ.fmt(phi)} N m²/C` }; } },

  { id: 'C01-gauss-outside', ch: 1, topic: "Gauss's law", leaf: 'gauss', skill: 'concept', diff: 3,
    gen: r => ({ text: 'A charge q sits inside a closed surface and a charge Q sits just outside it. The total flux through the surface is:',
      opts: [{ t: 'q / ε<sub>0</sub>', ok: true }, { t: '(q + Q) / ε<sub>0</sub>', mc: 'Counts charges outside the surface in Gauss law' }, { t: 'Q / ε<sub>0</sub>', mc: 'Uses the wrong charge' }, { t: 'Zero', mc: 'Thinks outside charge cancels inside charge' }],
      hints: ['Field lines from Q enter and leave the surface.'], sol: 'Only enclosed charge counts. Lines from Q enter and exit, adding zero net flux.' }) },

  { id: 'C01-shell-inside', ch: 1, topic: "Gauss's law applications", leaf: 'gauss-apps', skill: 'concept', diff: 2,
    gen: r => ({ text: 'What is the electric field at a point inside a uniformly charged thin spherical shell?',
      opts: [{ t: 'Zero', ok: true }, { t: 'kQ/r<sup>2</sup>, as for a point charge', mc: 'Uses point-charge formula inside a shell' }, { t: 'kQ/R<sup>2</sup>, same as on the surface', mc: 'Field inside equal to surface field' }, { t: 'It increases towards the centre', mc: 'Field inside shell non-zero' }],
      hints: ['Draw a Gaussian sphere inside the shell. How much charge does it enclose?'], sol: 'A Gaussian sphere inside encloses no charge, so E × 4πr<sup>2</sup> = 0 and E = 0.' }) },

  { id: 'C01-line-charge', ch: 1, topic: "Gauss's law applications", leaf: 'gauss-apps', skill: 'numerical', diff: 3,
    gen: r => { const l = r.int(1, 9), d = r.pick([2, 5, 10, 20]); const E = 2 * k * l * 1e-6 / (d / 100);
      return { text: `An infinitely long straight wire carries ${l} μC/m. Find the field ${d} cm from it.`,
        ans: E, unit: 'N/C', units: ['N/C', 'N', 'C/m', 'V'],
        fopts: ['E = λ / (2π ε<sub>0</sub> r)', 'E = λ / (4π ε<sub>0</sub> r<sup>2</sup>)', 'E = λ / (2 ε<sub>0</sub>)', 'E = λ r / (2π ε<sub>0</sub>)'],
        hints: ['Use a cylindrical Gaussian surface: E × 2πrl = λl/ε<sub>0</sub>.', 'λ/(2πε<sub>0</sub>r) = 2kλ/r.'], sol: `E = 2kλ/r = 2 × 9×10<sup>9</sup> × ${l}×10<sup>-6</sup> / ${d / 100} = ${SZ.fmt(E)} N/C` }; } },

  { id: 'C01-sheet', ch: 1, topic: "Gauss's law applications", leaf: 'gauss-apps', skill: 'numerical', diff: 3,
    gen: r => { const s = r.int(1, 9); const E = s * 1e-6 / (2 * eps0);
      return { text: `An infinite plane sheet has surface charge density ${s} μC/m². Find the field near it.`,
        ans: E, unit: 'N/C', units: ['N/C', 'C/m²', 'N', 'V/m²'],
        fopts: ['E = σ / (2ε<sub>0</sub>)', 'E = σ / ε<sub>0</sub>', 'E = σ / (4π ε<sub>0</sub> r<sup>2</sup>)', 'E = 2σ / ε<sub>0</sub>'],
        hints: ['A pillbox Gaussian surface has two flat faces: 2EA = σA/ε<sub>0</sub>.'], sol: `E = σ/(2ε<sub>0</sub>) = ${s}×10<sup>-6</sup> / (2 × 8.85×10<sup>-12</sup>) = ${SZ.fmt(E)} N/C, independent of distance.` }; } },

  { id: 'C01-deriv-line', ch: 1, topic: "Gauss's law applications", leaf: 'gauss-apps', skill: 'derivation', diff: 3, type: 'order',
    gen: r => ({ text: 'Put the steps of the derivation of the field due to an infinitely long charged wire in order.',
      steps: ['Choose a cylindrical Gaussian surface of radius r and length l, coaxial with the wire', 'By symmetry E is radial and equal in magnitude everywhere on the curved surface', 'Flux through the flat end faces is zero because E is parallel to them', 'Flux through the curved surface = E × 2πrl', 'Charge enclosed = λl, so by Gauss E × 2πrl = λl / ε<sub>0</sub>', 'Therefore E = λ / (2π ε<sub>0</sub> r)'],
      sol: 'Symmetry, then flux on each face, then Gauss, then solve for E.' }) }
  );

  /* ---------- Chapter 2: Electrostatic Potential and Capacitance ---------- */
  Q.push(
  { id: 'C02-potential', ch: 2, topic: 'Electrostatic potential', leaf: 'potential', skill: 'numerical', diff: 2,
    gen: r => { const q = r.int(1, 9), d = r.pick([10, 20, 30, 50]); const V = k * q * 1e-9 / (d / 100);
      return { text: `Find the potential ${d} cm from a point charge of +${q} nC.`, ans: V, unit: 'V', units: ['V', 'N/C', 'J', 'C'],
        fopts: ['V = kq / r', 'V = kq / r<sup>2</sup>', 'V = kqr', 'V = q / (kr)'],
        hints: ['Potential falls as 1/r, not 1/r<sup>2</sup>.'], sol: `V = 9×10<sup>9</sup> × ${q}×10<sup>-9</sup> / ${d / 100} = ${SZ.fmt(V)} V` }; } },

  { id: 'C02-pe-pair', ch: 2, topic: 'Potential energy', leaf: 'potential-energy', skill: 'numerical', diff: 3,
    gen: r => { const q1 = r.int(1, 6), q2 = -r.int(1, 6), d = r.pick([10, 20, 30]); const U = k * q1 * 1e-6 * q2 * 1e-6 / (d / 100);
      return { text: `Find the potential energy of a system of +${q1} μC and ${q2} μC charges ${d} cm apart. Include the sign.`, ans: U, unit: 'J', units: ['J', 'V', 'N', 'eV/C'],
        fopts: ['U = k q<sub>1</sub>q<sub>2</sub> / r', 'U = k q<sub>1</sub>q<sub>2</sub> / r<sup>2</sup>', 'U = k |q<sub>1</sub>q<sub>2</sub>| / r<sup>2</sup>', 'U = q<sub>1</sub>q<sub>2</sub> r / k'],
        hints: ['Keep the signs of the charges: opposite charges give negative U.'], sol: `U = 9×10<sup>9</sup> × (${q1}×10<sup>-6</sup>)(${q2}×10<sup>-6</sup>) / ${d / 100} = ${SZ.fmt(U)} J` }; } },

  { id: 'C02-work', ch: 2, topic: 'Electrostatic potential', leaf: 'potential', skill: 'numerical', diff: 1,
    gen: r => { const q = r.int(2, 9), V = r.pick([12, 50, 100, 220]); const W = q * 1e-6 * V;
      return { text: `How much work is done in moving ${q} μC across a potential difference of ${V} V?`, ans: W, unit: 'J', units: ['J', 'V', 'C', 'W'],
        fopts: ['W = qV', 'W = q / V', 'W = V / q', 'W = qV<sup>2</sup>'], hints: ['V is work per unit charge.'], sol: `W = qV = ${q}×10<sup>-6</sup> × ${V} = ${SZ.fmt(W)} J` }; } },

  { id: 'C02-equipotential', ch: 2, topic: 'Equipotential surfaces', leaf: 'equipotential', skill: 'concept', diff: 2,
    gen: r => ({ text: 'How are electric field lines related to equipotential surfaces?',
      opts: [{ t: 'They are always perpendicular', ok: true }, { t: 'They are always parallel', mc: 'Field taken along equipotential' }, { t: 'They meet at 45°', mc: 'Guess with no physical basis' }, { t: 'There is no fixed relation', mc: 'Misses E = −dV/dr' }],
      hints: ['No work is done moving a charge along an equipotential.'], sol: 'Work along an equipotential is zero, so the force (and E) has no component along it: E is perpendicular.' }) },

  { id: 'C02-conductor', ch: 2, topic: 'Conductors', leaf: 'conductors', skill: 'concept', diff: 2,
    gen: r => ({ text: 'Inside a charged conductor in electrostatic equilibrium:',
      opts: [{ t: 'E is zero and the potential is constant', ok: true }, { t: 'E is zero and the potential is zero', mc: 'Zero field confused with zero potential' }, { t: 'E is maximum at the centre', mc: 'Field inside conductor non-zero' }, { t: 'Potential is maximum at the centre', mc: 'Potential varies inside conductor' }],
      hints: ['E = −dV/dr. If E = 0, what does V do?'], sol: 'Free charges move until E = 0 inside; then V does not change, so V is constant (equal to the surface value), not necessarily zero.' }) },

  { id: 'C02-ppc', ch: 2, topic: 'Capacitance', leaf: 'capacitance', skill: 'numerical', diff: 2,
    gen: r => { const A = r.pick([50, 100, 200]), d = r.pick([1, 2, 5]); const C = eps0 * A * 1e-4 / (d * 1e-3);
      return { text: `A parallel plate capacitor has plates of area ${A} cm² separated by ${d} mm of air. Find its capacitance.`, ans: C, unit: 'F', units: ['F', 'C', 'V', 'F/m'],
        fopts: ['C = ε<sub>0</sub>A / d', 'C = ε<sub>0</sub>d / A', 'C = A / (ε<sub>0</sub>d)', 'C = ε<sub>0</sub>A d'],
        hints: ['Convert cm² to m² (× 10<sup>-4</sup>) and mm to m.'], sol: `C = 8.85×10<sup>-12</sup> × ${A}×10<sup>-4</sup> / ${d}×10<sup>-3</sup> = ${SZ.fmt(C)} F` }; } },

  { id: 'C02-dielectric', ch: 2, topic: 'Dielectrics', leaf: 'dielectric', skill: 'numerical', diff: 3,
    gen: r => { const C0 = r.int(2, 9), K = r.pick([2, 3, 4, 5]); const C = C0 * K;
      return { text: `A ${C0} pF air capacitor is completely filled with a dielectric of constant K = ${K}. New capacitance in pF?`, ans: C, unit: 'pF', units: ['pF', 'V', 'C', 'J'],
        fopts: ['C = K C<sub>0</sub>', 'C = C<sub>0</sub> / K', 'C = C<sub>0</sub> + K', 'C = K<sup>2</sup> C<sub>0</sub>'],
        hints: ['A dielectric reduces the field between the plates, so C rises by K.'], sol: `C = KC<sub>0</sub> = ${K} × ${C0} = ${C} pF` }; } },

  { id: 'C02-dielectric-isolated', ch: 2, topic: 'Dielectrics', leaf: 'dielectric', skill: 'application', diff: 4, novel: true,
    gen: r => ({ text: 'A capacitor is charged and then disconnected from the battery. A dielectric slab is now pushed in. What happens?',
      opts: [{ t: 'Q stays the same, V decreases, energy decreases', ok: true }, { t: 'V stays the same, Q increases', mc: 'Applies battery-connected case to an isolated capacitor' }, { t: 'Q decreases, V stays the same', mc: 'Charge thought to leak with dielectric' }, { t: 'Q, V and energy all increase', mc: 'Thinks dielectric adds energy' }],
      hints: ['With no battery, where could charge go?', 'Q fixed, C up by K, so V = Q/C and U = Q<sup>2</sup>/2C.'], sol: 'Isolated: Q constant. C → KC, so V → V/K and U = Q<sup>2</sup>/2C → U/K.' }) },

  { id: 'C02-energy', ch: 2, topic: 'Energy stored', leaf: 'cap-energy', skill: 'numerical', diff: 2,
    gen: r => { const C = r.int(2, 20), V = r.pick([10, 20, 50, 100]); const U = 0.5 * C * 1e-6 * V * V;
      return { text: `A ${C} μF capacitor is charged to ${V} V. How much energy does it store?`, ans: U, unit: 'J', units: ['J', 'C', 'W', 'V'],
        fopts: ['U = ½ C V<sup>2</sup>', 'U = C V<sup>2</sup>', 'U = ½ C V', 'U = ½ C<sup>2</sup> V'],
        hints: ['Equivalent forms: ½CV<sup>2</sup> = Q<sup>2</sup>/2C = ½QV.'], sol: `U = ½ × ${C}×10<sup>-6</sup> × ${V}<sup>2</sup> = ${SZ.fmt(U)} J` }; } },

  { id: 'C02-series', ch: 2, topic: 'Combination of capacitors', leaf: 'cap-combination', skill: 'numerical', diff: 2,
    gen: r => { const a = r.pick([2, 3, 4, 6]), b = r.pick([3, 6, 12]); const C = a * b / (a + b);
      return { text: `Capacitors of ${a} μF and ${b} μF are connected in series. Equivalent capacitance in μF?`, ans: C, unit: 'μF', units: ['μF', 'V', 'Ω', 'C'],
        fopts: ['1/C = 1/C<sub>1</sub> + 1/C<sub>2</sub>', 'C = C<sub>1</sub> + C<sub>2</sub>', 'C = C<sub>1</sub>C<sub>2</sub>', '1/C = C<sub>1</sub> + C<sub>2</sub>'],
        hints: ['Capacitors in series combine like resistors in parallel.'], sol: `C = C<sub>1</sub>C<sub>2</sub>/(C<sub>1</sub>+C<sub>2</sub>) = ${a}×${b}/${a + b} = ${SZ.fmt(C)} μF` }; } },

  { id: 'C02-parallel', ch: 2, topic: 'Combination of capacitors', leaf: 'cap-combination', skill: 'numerical', diff: 1,
    gen: r => { const a = r.int(1, 9), b = r.int(1, 9), c = r.int(1, 9);
      return { text: `Three capacitors of ${a}, ${b} and ${c} μF are connected in parallel. Equivalent capacitance in μF?`, ans: a + b + c, unit: 'μF', units: ['μF', 'V', 'Ω', 'C'],
        fopts: ['C = C<sub>1</sub> + C<sub>2</sub> + C<sub>3</sub>', '1/C = 1/C<sub>1</sub> + 1/C<sub>2</sub> + 1/C<sub>3</sub>', 'C = C<sub>1</sub>C<sub>2</sub>C<sub>3</sub>', 'C = (C<sub>1</sub>+C<sub>2</sub>+C<sub>3</sub>)/3'],
        hints: ['In parallel, plate areas effectively add.'], sol: `C = ${a} + ${b} + ${c} = ${a + b + c} μF` }; } },

  { id: 'C02-separation', ch: 2, topic: 'Capacitance', leaf: 'capacitance', skill: 'application', diff: 3,
    gen: r => ({ text: 'A parallel plate capacitor stays connected to a battery while its plate separation is doubled. What happens to the charge on it?',
      opts: [{ t: 'It halves', ok: true }, { t: 'It doubles', mc: 'Thinks C increases with separation' }, { t: 'It stays the same', mc: 'Applies isolated-capacitor case to battery-connected one' }, { t: 'It becomes one quarter', mc: 'Inverse-square applied to capacitance' }],
      hints: ['Battery connected means V is fixed. C = ε<sub>0</sub>A/d.'], sol: 'V fixed; C halves when d doubles; Q = CV halves.' }) },

  { id: 'C02-deriv-energy', ch: 2, topic: 'Energy stored', leaf: 'cap-energy', skill: 'derivation', diff: 3, type: 'order',
    gen: r => ({ text: 'Order the steps that derive the energy stored in a capacitor.',
      steps: ['At an instant the capacitor holds charge q and potential difference V = q/C', 'Work to move a further small charge dq is dW = V dq = (q/C) dq', 'Total work = ∫ from 0 to Q of (q/C) dq', 'This integral equals Q<sup>2</sup> / 2C', 'This work is stored as energy: U = Q<sup>2</sup>/2C = ½CV<sup>2</sup>'],
      sol: 'Build the charge up bit by bit, integrate the work, then substitute Q = CV.' }) }
  );

  /* ---------- Chapter 3: Current Electricity ---------- */
  Q.push(
  { id: 'C03-drift', ch: 3, topic: 'Drift velocity', leaf: 'drift', skill: 'numerical', diff: 3,
    gen: r => { const I = r.pick([1, 2, 3, 5]), A = r.pick([1, 2, 2.5]); const n = 8.5e28; const v = I / (n * e * A * 1e-6);
      return { text: `A copper wire of cross-section ${A} mm² carries ${I} A. Free electron density is 8.5 × 10<sup>28</sup> m<sup>-3</sup>. Find the drift speed.`, ans: v, unit: 'm/s', units: ['m/s', 'A', 'm', 's'],
        fopts: ['v<sub>d</sub> = I / (neA)', 'v<sub>d</sub> = neA / I', 'v<sub>d</sub> = I n e A', 'v<sub>d</sub> = I / (nA)'],
        hints: ['I = neAv<sub>d</sub>. 1 mm² = 10<sup>-6</sup> m².'], sol: `v<sub>d</sub> = ${I} / (8.5×10<sup>28</sup> × 1.6×10<sup>-19</sup> × ${A}×10<sup>-6</sup>) = ${SZ.fmt(v)} m/s` }; } },

  { id: 'C03-resistivity', ch: 3, topic: "Ohm's law and resistivity", leaf: 'resistivity', skill: 'numerical', diff: 2,
    gen: r => { const rho = r.pick([1.7e-8, 4.9e-7, 1.1e-6]), L = r.pick([1, 2, 5, 10]), A = r.pick([0.5, 1, 2]); const R = rho * L / (A * 1e-6);
      return { text: `A wire of resistivity ${SZ.fmt(rho)} Ω m is ${L} m long with cross-section ${A} mm². Find its resistance.`, ans: R, unit: 'Ω', units: ['Ω', 'Ω m', 'S', 'V'],
        fopts: ['R = ρL / A', 'R = ρA / L', 'R = L / (ρA)', 'R = ρLA'],
        hints: ['Longer wire: more resistance. Thicker wire: less.'], sol: `R = ${SZ.fmt(rho)} × ${L} / ${A}×10<sup>-6</sup> = ${SZ.fmt(R)} Ω` }; } },

  { id: 'C03-stretch', ch: 3, topic: "Ohm's law and resistivity", leaf: 'resistivity', skill: 'application', diff: 4, novel: true,
    gen: r => { const n = r.pick([2, 3]); return { text: `A wire is stretched uniformly to ${n} times its length. Its volume stays the same. The new resistance is:`,
      opts: [{ t: `${n * n} times the original`, ok: true }, { t: `${n} times the original`, mc: 'Forgets that area shrinks when stretched' }, { t: 'Unchanged', mc: 'Thinks resistivity change only matters' }, { t: `1/${n} of the original`, mc: 'Inverts length dependence' }],
      hints: ['Length × n means area ÷ n.'], sol: `R = ρL/A: L → ${n}L and A → A/${n}, so R → ${n * n}R.` }; } },

  { id: 'C03-temperature', ch: 3, topic: 'Temperature dependence', leaf: 'resistivity', skill: 'concept', diff: 2,
    gen: r => ({ text: 'Why does the resistivity of a metal increase with temperature?',
      opts: [{ t: 'Relaxation time of electrons decreases', ok: true }, { t: 'Number of free electrons decreases', mc: 'Confuses metal with semiconductor behaviour' }, { t: 'Electrons gain mass', mc: 'Invented mechanism' }, { t: 'The wire gets longer', mc: 'Thermal expansion taken as main cause' }],
      hints: ['ρ = m / (ne<sup>2</sup>τ). What changes with temperature in a metal?'], sol: 'In metals n barely changes; more vibration means more collisions, so τ falls and ρ rises.' }) },

  { id: 'C03-internal', ch: 3, topic: 'Cells, emf, internal resistance', leaf: 'emf-internal', skill: 'numerical', diff: 3,
    gen: r => { const E = r.pick([1.5, 2, 6, 12]), ri = r.pick([0.5, 1, 2]), R = r.pick([4, 5, 10]); const I = E / (R + ri); const V = E - I * ri;
      return { text: `A cell of emf ${E} V and internal resistance ${ri} Ω drives current through a ${R} Ω resistor. Find the terminal voltage.`, ans: V, unit: 'V', units: ['V', 'A', 'Ω', 'W'],
        fopts: ['V = E − Ir, with I = E/(R + r)', 'V = E + Ir, with I = E/R', 'V = E, with I = E/(R + r)', 'V = Ir, with I = E/R'],
        hints: ['First find I = E/(R + r).', 'Some voltage is lost inside the cell: V = E − Ir.'], sol: `I = ${E}/(${R}+${ri}) = ${SZ.fmt(I)} A; V = ${E} − ${SZ.fmt(I)}×${ri} = ${SZ.fmt(V)} V` }; } },

  { id: 'C03-network', ch: 3, topic: 'Combination of resistors', leaf: 'resistor-combination', skill: 'numerical', diff: 3,
    gen: r => { const a = r.pick([3, 6, 12]), b = r.pick([6, 12]), c = r.pick([2, 4, 5]), V = r.pick([6, 12, 24]); const Rp = a * b / (a + b), R = Rp + c, I = V / R;
      return { text: `${a} Ω and ${b} Ω are in parallel, and this pair is in series with ${c} Ω. A ${V} V battery (no internal resistance) is connected. Find the current from the battery.`, ans: I, unit: 'A', units: ['A', 'V', 'Ω', 'W'],
        fopts: ['I = V / (R<sub>1</sub>R<sub>2</sub>/(R<sub>1</sub>+R<sub>2</sub>) + R<sub>3</sub>)', 'I = V / (R<sub>1</sub> + R<sub>2</sub> + R<sub>3</sub>)', 'I = V (R<sub>1</sub>+R<sub>2</sub>) / R<sub>3</sub>', 'I = V / (1/R<sub>1</sub> + 1/R<sub>2</sub> + R<sub>3</sub>)'],
        hints: ['Combine the parallel pair first.'], sol: `R<sub>p</sub> = ${a}×${b}/${a + b} = ${SZ.fmt(Rp)} Ω; R = ${SZ.fmt(R)} Ω; I = ${V}/${SZ.fmt(R)} = ${SZ.fmt(I)} A` }; } },

  { id: 'C03-power', ch: 3, topic: 'Electrical power', leaf: 'power', skill: 'numerical', diff: 1,
    gen: r => { const V = r.pick([12, 220, 230]), R = r.pick([10, 50, 100, 500]); const P = V * V / R;
      return { text: `A ${R} Ω resistor is connected across ${V} V. What power does it dissipate?`, ans: P, unit: 'W', units: ['W', 'J', 'A', 'V'],
        fopts: ['P = V<sup>2</sup> / R', 'P = V / R', 'P = VR', 'P = V<sup>2</sup>R'], hints: ['P = VI and I = V/R.'], sol: `P = ${V}<sup>2</sup>/${R} = ${SZ.fmt(P)} W` }; } },

  { id: 'C03-wheatstone', ch: 3, topic: 'Wheatstone bridge', leaf: 'bridge', skill: 'numerical', diff: 2,
    gen: r => { const P = r.pick([10, 20, 50]), Qr = r.pick([20, 40, 100]), R = r.pick([5, 15, 30]); const S = R * Qr / P;
      return { text: `A Wheatstone bridge is balanced with P = ${P} Ω, Q = ${Qr} Ω and R = ${R} Ω. Find S.`, ans: S, unit: 'Ω', units: ['Ω', 'V', 'A', 'W'],
        fopts: ['P/Q = R/S', 'P/R = S/Q', 'PQ = RS', 'P + Q = R + S'], hints: ['At balance no current flows through the galvanometer, so P/Q = R/S.'], sol: `S = RQ/P = ${R}×${Qr}/${P} = ${SZ.fmt(S)} Ω` }; } },

  { id: 'C03-meterbridge', ch: 3, topic: 'Meter bridge', leaf: 'bridge', skill: 'numerical', diff: 3,
    gen: r => { const R = r.pick([2, 4, 5, 10]), l = r.pick([40, 60, 25, 75]); const S = R * (100 - l) / l;
      return { text: `In a meter bridge the balance point is at ${l} cm from the end where the known resistor R = ${R} Ω is connected. Find the unknown S.`, ans: S, unit: 'Ω', units: ['Ω', 'cm', 'V', 'A'],
        fopts: ['R/S = l / (100 − l)', 'R/S = (100 − l) / l', 'S = R l / 100', 'R S = l (100 − l)'], hints: ['The wire acts as the two ratio arms: lengths l and 100 − l.'], sol: `S = R(100 − l)/l = ${R}×${100 - l}/${l} = ${SZ.fmt(S)} Ω` }; } },

  { id: 'C03-kirchhoff', ch: 3, topic: "Kirchhoff's rules", leaf: 'kirchhoff', skill: 'concept', diff: 2,
    gen: r => ({ text: "Kirchhoff's junction rule is based on conservation of:",
      opts: [{ t: 'Charge', ok: true }, { t: 'Energy', mc: 'Swapped junction and loop rules' }, { t: 'Momentum', mc: 'Wrong conservation law' }, { t: 'Current density', mc: 'Not a conserved quantity' }],
      hints: ['Charge cannot pile up at a junction.'], sol: 'Junction rule: charge conservation. Loop rule: energy conservation.' }) },

  { id: 'C03-cells-parallel', ch: 3, topic: 'Combination of cells', leaf: 'emf-internal', skill: 'concept', diff: 3,
    gen: r => { const n = r.pick([2, 3, 4]); return { text: `${n} identical cells, each of emf E and internal resistance r, are connected in parallel. The combination has:`,
      opts: [{ t: `emf E and internal resistance r/${n}`, ok: true }, { t: `emf ${n}E and internal resistance ${n}r`, mc: 'Uses series rule for parallel cells' }, { t: `emf ${n}E and internal resistance r/${n}`, mc: 'Adds emfs in parallel' }, { t: `emf E/${n} and internal resistance r`, mc: 'Divides emf in parallel' }],
      hints: ['In parallel, voltages are equal; resistances combine in parallel.'], sol: `Equal emfs in parallel give emf E; ${n} equal r in parallel give r/${n}.` }; } },

  { id: 'C03-series-cells', ch: 3, topic: 'Combination of cells', leaf: 'emf-internal', skill: 'numerical', diff: 3,
    gen: r => { const n = r.pick([2, 3, 4]), E = r.pick([1.5, 2]), ri = r.pick([0.5, 1]), R = r.pick([4, 6, 10]); const I = n * E / (R + n * ri);
      return { text: `${n} cells, each of emf ${E} V and internal resistance ${ri} Ω, are in series with an external ${R} Ω resistor. Find the current.`, ans: I, unit: 'A', units: ['A', 'V', 'Ω', 'W'],
        fopts: ['I = nE / (R + nr)', 'I = E / (R + r)', 'I = nE / (R + r/n)', 'I = nE / R'], hints: ['In series both emfs and internal resistances add.'], sol: `I = ${n}×${E} / (${R} + ${n}×${ri}) = ${SZ.fmt(I)} A` }; } }
  );
})(typeof window !== 'undefined' ? window : this);
