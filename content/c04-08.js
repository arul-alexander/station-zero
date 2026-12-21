/* Chapters 4 to 8. μ0 = 4π × 10^-7, e = 1.6 × 10^-19, m_p = 1.67 × 10^-27, c = 3 × 10^8. */
(function (root) {
  const Q = root.SZQ = root.SZQ || [];
  const PI = Math.PI, mu0 = 4 * PI * 1e-7, e = 1.6e-19, mp = 1.67e-27, me = 9.1e-31, c = 3e8, eps0 = 8.85e-12;

  /* ---------- Chapter 4: Moving Charges and Magnetism ---------- */
  Q.push(
  { id: 'C04-wire', ch: 4, topic: 'Biot-Savart and Ampere', leaf: 'b-wire', skill: 'numerical', diff: 2,
    gen: r => { const I = r.pick([2, 5, 10, 20]), d = r.pick([2, 5, 10]); const B = mu0 * I / (2 * PI * d / 100);
      return { text: `Find the magnetic field ${d} cm from a long straight wire carrying ${I} A.`, ans: B, unit: 'T', units: ['T', 'N', 'Wb', 'A/m'],
        fopts: ['B = μ<sub>0</sub>I / (2πr)', 'B = μ<sub>0</sub>I / (2r)', 'B = μ<sub>0</sub>I / (4πr<sup>2</sup>)', 'B = μ<sub>0</sub>nI'],
        hints: ['μ<sub>0</sub>/2π = 2 × 10<sup>-7</sup> T m/A.'], sol: `B = 2×10<sup>-7</sup> × ${I} / ${d / 100} = ${SZ.fmt(B)} T` }; } },

  { id: 'C04-loop', ch: 4, topic: 'Biot-Savart and Ampere', leaf: 'b-loop', skill: 'numerical', diff: 2,
    gen: r => { const N = r.pick([1, 10, 50, 100]), I = r.pick([1, 2, 5]), R = r.pick([5, 10, 20]); const B = mu0 * N * I / (2 * R / 100);
      return { text: `A circular coil of ${N} turn${N > 1 ? 's' : ''} and radius ${R} cm carries ${I} A. Find the field at its centre.`, ans: B, unit: 'T', units: ['T', 'Wb', 'A', 'N'],
        fopts: ['B = μ<sub>0</sub>NI / (2R)', 'B = μ<sub>0</sub>NI / (2πR)', 'B = μ<sub>0</sub>NI / R<sup>2</sup>', 'B = μ<sub>0</sub>NI R / 2'],
        hints: ['At the centre of a loop there is no π in the denominator.'], sol: `B = 4π×10<sup>-7</sup> × ${N} × ${I} / (2 × ${R / 100}) = ${SZ.fmt(B)} T` }; } },

  { id: 'C04-solenoid', ch: 4, topic: 'Biot-Savart and Ampere', leaf: 'b-solenoid', skill: 'numerical', diff: 2,
    gen: r => { const n = r.pick([500, 1000, 2000]), I = r.pick([1, 2, 5]); const B = mu0 * n * I;
      return { text: `A long solenoid has ${n} turns per metre and carries ${I} A. Find the field inside it.`, ans: B, unit: 'T', units: ['T', 'Wb', 'A/m', 'N'],
        fopts: ['B = μ<sub>0</sub>nI', 'B = μ<sub>0</sub>I / (2πn)', 'B = μ<sub>0</sub>nI / 2', 'B = μ<sub>0</sub>I / n'],
        hints: ['n is turns per unit length.'], sol: `B = 4π×10<sup>-7</sup> × ${n} × ${I} = ${SZ.fmt(B)} T` }; } },

  { id: 'C04-radius', ch: 4, topic: 'Motion in a magnetic field', leaf: 'charge-in-b', skill: 'numerical', diff: 3,
    gen: r => { const v = r.pick([1, 2, 4]) * 1e6, B = r.pick([0.1, 0.2, 0.5]); const R = mp * v / (e * B);
      return { text: `A proton moves at ${SZ.fmt(v)} m/s perpendicular to a ${B} T field. Find the radius of its path.`, ans: R, unit: 'm', units: ['m', 'T', 's', 'N'],
        fopts: ['r = mv / (qB)', 'r = qB / (mv)', 'r = mvB / q', 'r = mv<sup>2</sup> / (qB)'],
        hints: ['qvB provides the centripetal force mv<sup>2</sup>/r.'], sol: `r = 1.67×10<sup>-27</sup> × ${SZ.fmt(v)} / (1.6×10<sup>-19</sup> × ${B}) = ${SZ.fmt(R)} m` }; } },

  { id: 'C04-cyclotron', ch: 4, topic: 'Cyclotron', leaf: 'charge-in-b', skill: 'numerical', diff: 3,
    gen: r => { const B = r.pick([0.5, 1, 1.5]); const f = e * B / (2 * PI * mp);
      return { text: `Find the cyclotron frequency for protons in a ${B} T magnetic field.`, ans: f, unit: 'Hz', units: ['Hz', 's', 'T', 'm/s'],
        fopts: ['f = qB / (2πm)', 'f = 2πm / (qB)', 'f = qBm / 2π', 'f = mv / (qB)'],
        hints: ['Time period T = 2πm/(qB) does not depend on speed.'], sol: `f = 1.6×10<sup>-19</sup> × ${B} / (2π × 1.67×10<sup>-27</sup>) = ${SZ.fmt(f)} Hz` }; } },

  { id: 'C04-work', ch: 4, topic: 'Lorentz force', leaf: 'charge-in-b', skill: 'concept', diff: 2,
    gen: r => ({ text: 'A charged particle moves through a uniform magnetic field. What does the magnetic force do to its kinetic energy?',
      opts: [{ t: 'Nothing: the force is always perpendicular to velocity', ok: true }, { t: 'Increases it steadily', mc: 'Thinks magnetic force does work' }, { t: 'Decreases it steadily', mc: 'Thinks magnetic force does work' }, { t: 'Depends on the sign of the charge', mc: 'Sign affects direction, not work done' }],
      hints: ['F = q(v × B). Work = F·v dt.'], sol: 'F ⟂ v, so F·v = 0. No work is done; speed and KE stay constant.' }) },

  { id: 'C04-force-wire', ch: 4, topic: 'Force on a conductor', leaf: 'force-wire', skill: 'numerical', diff: 2,
    gen: r => { const B = r.pick([0.2, 0.5, 1]), I = r.pick([2, 5, 10]), L = r.pick([10, 20, 50]), th = r.pick([30, 90]); const F = B * I * L / 100 * Math.sin(th * PI / 180);
      return { text: `A ${L} cm wire carrying ${I} A makes ${th}° with a uniform ${B} T field. Find the force on it.`, ans: F, unit: 'N', units: ['N', 'T', 'N m', 'Wb'],
        fopts: ['F = BIL sin θ', 'F = BIL cos θ', 'F = BIL / sin θ', 'F = BI / L'], hints: ['Only the component of the wire perpendicular to B feels a force.'], sol: `F = ${B} × ${I} × ${L / 100} × sin ${th}° = ${SZ.fmt(F)} N` }; } },

  { id: 'C04-parallel-wires', ch: 4, topic: 'Force between currents', leaf: 'force-wire', skill: 'numerical', diff: 3,
    gen: r => { const I1 = r.pick([2, 5, 10]), I2 = r.pick([2, 5, 10]), d = r.pick([2, 5, 10]); const f = mu0 * I1 * I2 / (2 * PI * d / 100);
      return { text: `Two long parallel wires ${d} cm apart carry ${I1} A and ${I2} A. Find the force per metre between them.`, ans: f, unit: 'N/m', units: ['N/m', 'N', 'T', 'A'],
        fopts: ['f = μ<sub>0</sub>I<sub>1</sub>I<sub>2</sub> / (2πd)', 'f = μ<sub>0</sub>I<sub>1</sub>I<sub>2</sub> / (4πd<sup>2</sup>)', 'f = μ<sub>0</sub>I<sub>1</sub>I<sub>2</sub> d / 2π', 'f = μ<sub>0</sub>(I<sub>1</sub>+I<sub>2</sub>) / (2πd)'],
        hints: ['Field of wire 1 at wire 2 is μ<sub>0</sub>I<sub>1</sub>/(2πd); force per length = B I<sub>2</sub>.'], sol: `f = 2×10<sup>-7</sup> × ${I1} × ${I2} / ${d / 100} = ${SZ.fmt(f)} N/m` }; } },

  { id: 'C04-attract', ch: 4, topic: 'Force between currents', leaf: 'force-wire', skill: 'concept', diff: 2,
    gen: r => ({ text: 'Two parallel wires carry currents in the same direction. They:',
      opts: [{ t: 'Attract each other', ok: true }, { t: 'Repel each other', mc: 'Applies like-charges-repel rule to currents' }, { t: 'Exert no force', mc: 'Ignores magnetic interaction of currents' }, { t: 'Twist to become perpendicular', mc: 'Confuses with torque on a loop' }],
      hints: ['Find the field of one wire at the other, then use F = IL × B.'], sol: 'Like currents attract, unlike currents repel: the opposite of the rule for charges.' }) },

  { id: 'C04-torque-loop', ch: 4, topic: 'Torque on a current loop', leaf: 'loop-torque', skill: 'numerical', diff: 3,
    gen: r => { const N = r.pick([10, 50, 100]), I = r.pick([0.5, 1, 2]), A = r.pick([10, 20, 50]), B = r.pick([0.1, 0.2]), th = r.pick([30, 90]); const t = N * I * A * 1e-4 * B * Math.sin(th * PI / 180);
      return { text: `A coil of ${N} turns and area ${A} cm² carries ${I} A in a ${B} T field. Its normal makes ${th}° with B. Find the torque.`, ans: t, unit: 'N m', units: ['N m', 'N', 'T', 'J/T'],
        fopts: ['τ = NIAB sin θ', 'τ = NIAB cos θ', 'τ = NIA / B', 'τ = IAB / N'], hints: ['m = NIA, τ = mB sin θ.'], sol: `τ = ${N} × ${I} × ${A}×10<sup>-4</sup> × ${B} × sin ${th}° = ${SZ.fmt(t)} N m` }; } },

  { id: 'C04-ammeter', ch: 4, topic: 'Galvanometer conversions', leaf: 'galvanometer', skill: 'concept', diff: 2,
    gen: r => ({ text: 'To convert a galvanometer into an ammeter, you connect:',
      opts: [{ t: 'A low resistance in parallel', ok: true }, { t: 'A high resistance in series', mc: 'Swapped ammeter and voltmeter conversion' }, { t: 'A low resistance in series', mc: 'Shunt placed in series' }, { t: 'A high resistance in parallel', mc: 'Wrong value and position of shunt' }],
      hints: ['An ammeter must have very low total resistance so it does not change the current.'], sol: 'A small shunt in parallel carries most of the current and makes total resistance low.' }) }
  );

  /* ---------- Chapter 5: Magnetism and Matter ---------- */
  Q.push(
  { id: 'C05-torque-magnet', ch: 5, topic: 'Bar magnet in a field', leaf: 'magnet-torque', skill: 'numerical', diff: 2,
    gen: r => { const m = r.pick([0.5, 1, 2, 5]), B = r.pick([0.1, 0.2, 0.5]), th = r.pick([30, 60, 90]); const t = m * B * Math.sin(th * PI / 180);
      return { text: `A bar magnet of moment ${m} J/T makes ${th}° with a uniform ${B} T field. Find the torque on it.`, ans: t, unit: 'N m', units: ['N m', 'J/T', 'T', 'N'],
        fopts: ['τ = mB sin θ', 'τ = mB cos θ', 'τ = m / (B sin θ)', 'τ = −mB cos θ'], hints: ['Same form as the electric dipole: τ = m × B.'], sol: `τ = ${m} × ${B} × sin ${th}° = ${SZ.fmt(t)} N m` }; } },

  { id: 'C05-pe', ch: 5, topic: 'Bar magnet in a field', leaf: 'magnet-torque', skill: 'numerical', diff: 3,
    gen: r => { const m = r.pick([1, 2, 5]), B = r.pick([0.1, 0.2, 0.4]), th = r.pick([0, 60, 120, 180]); const U = -m * B * Math.cos(th * PI / 180);
      return { text: `A magnet of moment ${m} J/T is at ${th}° to a ${B} T field. Find its potential energy, with sign.`, ans: U, unit: 'J', units: ['J', 'N m/T', 'T', 'W'],
        fopts: ['U = −mB cos θ', 'U = mB cos θ', 'U = −mB sin θ', 'U = mB sin θ'], hints: ['Energy is lowest (−mB) when m is along B.'], sol: `U = −${m} × ${B} × cos ${th}° = ${SZ.fmt(U)} J` }; } },

  { id: 'C05-axial', ch: 5, topic: 'Bar magnet field', leaf: 'magnet-field', skill: 'numerical', diff: 3,
    gen: r => { const m = r.pick([1, 2, 5]), d = r.pick([10, 20]); const B = 1e-7 * 2 * m / Math.pow(d / 100, 3);
      return { text: `Find the field on the axis of a short bar magnet of moment ${m} J/T at ${d} cm from its centre.`, ans: B, unit: 'T', units: ['T', 'J/T', 'Wb', 'A/m'],
        fopts: ['B = (μ<sub>0</sub>/4π) 2m / r<sup>3</sup>', 'B = (μ<sub>0</sub>/4π) m / r<sup>3</sup>', 'B = (μ<sub>0</sub>/4π) 2m / r<sup>2</sup>', 'B = μ<sub>0</sub>m / (2r)'],
        hints: ['μ<sub>0</sub>/4π = 10<sup>-7</sup>. Axial field has the factor 2.'], sol: `B = 10<sup>-7</sup> × 2 × ${m} / (${d / 100})<sup>3</sup> = ${SZ.fmt(B)} T` }; } },

  { id: 'C05-lines', ch: 5, topic: 'Bar magnet field', leaf: 'magnet-field', skill: 'concept', diff: 2,
    gen: r => ({ text: 'Which is true for magnetic field lines of a bar magnet?',
      opts: [{ t: 'They form continuous closed loops', ok: true }, { t: 'They start at N and end at S, like electric field lines', mc: 'Treats magnetic lines like electrostatic lines' }, { t: 'Inside the magnet they run from N to S', mc: 'Wrong direction inside the magnet' }, { t: 'They can cross each other', mc: 'Allows field lines to cross' }],
      hints: ['There are no isolated magnetic poles.'], sol: 'No monopoles, so lines are closed loops: outside N to S, inside S to N.' }) },

  { id: 'C05-dia', ch: 5, topic: 'Magnetic materials', leaf: 'materials', skill: 'concept', diff: 2,
    gen: r => ({ text: 'A diamagnetic material has a magnetic susceptibility that is:',
      opts: [{ t: 'Small and negative', ok: true }, { t: 'Small and positive', mc: 'Swapped dia and para' }, { t: 'Large and positive', mc: 'Confuses with ferromagnetic' }, { t: 'Exactly zero', mc: 'Thinks diamagnets do not respond' }],
      hints: ['Diamagnets are weakly repelled by a magnet.'], sol: 'Diamagnetic: χ small, negative. Paramagnetic: small, positive. Ferromagnetic: large, positive.' }) },

  { id: 'C05-curie', ch: 5, topic: 'Magnetic materials', leaf: 'materials', skill: 'concept', diff: 3,
    gen: r => ({ text: 'A ferromagnetic material is heated above its Curie temperature. It becomes:',
      opts: [{ t: 'Paramagnetic', ok: true }, { t: 'Diamagnetic', mc: 'Wrong phase above Curie point' }, { t: 'A stronger ferromagnet', mc: 'Thinks heat aligns domains' }, { t: 'A superconductor', mc: 'Confuses with low-temperature effects' }],
      hints: ['Heat destroys domain alignment.'], sol: 'Thermal agitation breaks domains above T<sub>c</sub>; the material behaves as a paramagnet.' }) },

  { id: 'C05-superconductor', ch: 5, topic: 'Magnetic materials', leaf: 'materials', skill: 'application', diff: 3, novel: true,
    gen: r => ({ text: 'A superconductor expels magnetic field completely from inside it. Its susceptibility is:',
      opts: [{ t: '−1', ok: true }, { t: '0', mc: 'Zero field mistaken for zero susceptibility' }, { t: '+1', mc: 'Sign error on susceptibility' }, { t: 'Very large and positive', mc: 'Confuses with ferromagnetic' }],
      hints: ['B = μ<sub>0</sub>(1 + χ)H. If B = 0 inside, what is χ?'], sol: 'B = 0 needs 1 + χ = 0, so χ = −1: a perfect diamagnet (Meissner effect).' }) }
  );

  /* ---------- Chapter 6: Electromagnetic Induction ---------- */
  Q.push(
  { id: 'C06-faraday', ch: 6, topic: "Faraday's law", leaf: 'faraday', skill: 'numerical', diff: 2,
    gen: r => { const N = r.pick([50, 100, 200]), A = r.pick([10, 20, 50]), B1 = r.pick([0.1, 0.2]), B2 = r.pick([0.5, 0.8]), t = r.pick([0.1, 0.2, 0.5]); const emf = N * A * 1e-4 * (B2 - B1) / t;
      return { text: `A coil of ${N} turns and area ${A} cm² is normal to a field that rises from ${B1} T to ${B2} T in ${t} s. Find the average induced emf.`, ans: emf, unit: 'V', units: ['V', 'Wb', 'T', 'A'],
        fopts: ['e = N ΔΦ / Δt', 'e = ΔΦ / (N Δt)', 'e = N Φ Δt', 'e = N B / Δt'], hints: ['Φ = BA for a coil normal to B.'], sol: `e = ${N} × ${A}×10<sup>-4</sup> × (${B2} − ${B1}) / ${t} = ${SZ.fmt(emf)} V` }; } },

  { id: 'C06-motional', ch: 6, topic: 'Motional emf', leaf: 'motional', skill: 'numerical', diff: 2,
    gen: r => { const B = r.pick([0.2, 0.5, 1]), l = r.pick([10, 20, 50]), v = r.pick([2, 5, 10]); const emf = B * l / 100 * v;
      return { text: `A rod of length ${l} cm moves at ${v} m/s perpendicular to a ${B} T field. Find the emf across it.`, ans: emf, unit: 'V', units: ['V', 'A', 'T', 'Wb'],
        fopts: ['e = Blv', 'e = Bl / v', 'e = Bv / l', 'e = B l<sup>2</sup> v'], hints: ['Area swept per second is lv.'], sol: `e = ${B} × ${l / 100} × ${v} = ${SZ.fmt(emf)} V` }; } },

  { id: 'C06-rotating', ch: 6, topic: 'AC generator', leaf: 'generator', skill: 'numerical', diff: 3,
    gen: r => { const N = r.pick([50, 100]), A = r.pick([100, 200, 500]), B = r.pick([0.1, 0.2]), f = r.pick([50, 25]); const e0 = N * B * A * 1e-4 * 2 * PI * f;
      return { text: `A coil of ${N} turns and area ${A} cm² rotates at ${f} rev/s in a ${B} T field. Find the peak emf.`, ans: e0, unit: 'V', units: ['V', 'Hz', 'Wb', 'A'],
        fopts: ['e<sub>0</sub> = NBAω', 'e<sub>0</sub> = NBA / ω', 'e<sub>0</sub> = NBAf', 'e<sub>0</sub> = BAω / N'], hints: ['ω = 2πf.'], sol: `e<sub>0</sub> = ${N} × ${B} × ${A}×10<sup>-4</sup> × 2π × ${f} = ${SZ.fmt(e0)} V` }; } },

  { id: 'C06-self', ch: 6, topic: 'Inductance', leaf: 'inductance', skill: 'numerical', diff: 2,
    gen: r => { const L = r.pick([0.1, 0.2, 0.5]), dI = r.pick([2, 4, 5]), dt = r.pick([0.01, 0.05, 0.1]); const emf = L * dI / dt;
      return { text: `The current in a ${L} H coil changes by ${dI} A in ${dt} s. Find the magnitude of the self-induced emf.`, ans: emf, unit: 'V', units: ['V', 'H', 'A', 'Wb'],
        fopts: ['e = L ΔI / Δt', 'e = ΔI / (L Δt)', 'e = L ΔI Δt', 'e = ½ L I<sup>2</sup>'], hints: ['Self-induced emf opposes the change in current.'], sol: `e = ${L} × ${dI} / ${dt} = ${SZ.fmt(emf)} V` }; } },

  { id: 'C06-energy', ch: 6, topic: 'Inductance', leaf: 'inductance', skill: 'numerical', diff: 2,
    gen: r => { const L = r.pick([0.2, 0.5, 2]), I = r.pick([1, 2, 4]); const U = 0.5 * L * I * I;
      return { text: `How much energy is stored in a ${L} H inductor carrying ${I} A?`, ans: U, unit: 'J', units: ['J', 'W', 'H', 'V'],
        fopts: ['U = ½ L I<sup>2</sup>', 'U = L I<sup>2</sup>', 'U = ½ L I', 'U = ½ L<sup>2</sup> I'], hints: ['Same form as ½CV<sup>2</sup>.'], sol: `U = ½ × ${L} × ${I}<sup>2</sup> = ${SZ.fmt(U)} J` }; } },

  { id: 'C06-lenz', ch: 6, topic: "Lenz's law", leaf: 'lenz', skill: 'concept', diff: 2,
    gen: r => ({ text: "Lenz's law is a consequence of conservation of:",
      opts: [{ t: 'Energy', ok: true }, { t: 'Charge', mc: 'Confuses with Kirchhoff junction rule' }, { t: 'Momentum', mc: 'Wrong conservation law' }, { t: 'Magnetic flux', mc: 'Flux is not conserved here' }],
      hints: ['If the induced current aided the change, what would happen to energy?'], sol: 'An induced current that helped the change would create energy from nothing. Opposition means work must be done.' }) },

  { id: 'C06-tube', ch: 6, topic: 'Eddy currents', leaf: 'lenz', skill: 'application', diff: 3, novel: true,
    gen: r => ({ text: 'A strong magnet is dropped through a vertical copper pipe. Compared with free fall, it:',
      opts: [{ t: 'Falls more slowly, because induced eddy currents oppose its motion', ok: true }, { t: 'Falls at the same rate, because copper is not magnetic', mc: 'Ignores induction in non-magnetic conductors' }, { t: 'Falls faster, because the pipe attracts it', mc: 'Thinks copper is attracted to magnets' }, { t: 'Stops and floats inside the pipe', mc: 'Overstates the braking effect' }],
      hints: ['The changing flux in the pipe walls induces currents. Which way do they push?'], sol: "Eddy currents in the copper oppose the change (Lenz's law), giving a braking force that slows the fall." }) },

  { id: 'C06-mutual', ch: 6, topic: 'Inductance', leaf: 'inductance', skill: 'numerical', diff: 3,
    gen: r => { const M = r.pick([0.5, 1, 1.5]), dI = r.pick([2, 3, 5]), dt = r.pick([0.1, 0.2, 0.5]); const emf = M * dI / dt;
      return { text: `Two coils have mutual inductance ${M} H. The current in the first changes by ${dI} A in ${dt} s. Find the emf induced in the second.`, ans: emf, unit: 'V', units: ['V', 'H', 'A', 'Wb'],
        fopts: ['e<sub>2</sub> = M ΔI<sub>1</sub> / Δt', 'e<sub>2</sub> = ΔI<sub>1</sub> / (M Δt)', 'e<sub>2</sub> = M I<sub>1</sub> Δt', 'e<sub>2</sub> = M<sup>2</sup> ΔI<sub>1</sub> / Δt'], hints: ['Same form as self-induction, with M.'], sol: `e = ${M} × ${dI} / ${dt} = ${SZ.fmt(emf)} V` }; } }
  );

  /* ---------- Chapter 7: Alternating Current ---------- */
  Q.push(
  { id: 'C07-rms', ch: 7, topic: 'RMS values', leaf: 'rms', skill: 'numerical', diff: 1,
    gen: r => { const V0 = r.pick([100, 170, 311, 325]); const Vr = V0 / Math.SQRT2;
      return { text: `An AC voltage has a peak value of ${V0} V. What is its rms value?`, ans: Vr, unit: 'V', units: ['V', 'A', 'Hz', 'W'],
        fopts: ['V<sub>rms</sub> = V<sub>0</sub> / √2', 'V<sub>rms</sub> = V<sub>0</sub> √2', 'V<sub>rms</sub> = V<sub>0</sub> / 2', 'V<sub>rms</sub> = 2V<sub>0</sub> / π'], hints: ['2V<sub>0</sub>/π is the average over half a cycle, not rms.'], sol: `V<sub>rms</sub> = ${V0}/√2 = ${SZ.fmt(Vr)} V` }; } },

  { id: 'C07-xl', ch: 7, topic: 'Reactance', leaf: 'reactance', skill: 'numerical', diff: 2,
    gen: r => { const L = r.pick([0.1, 0.2, 0.5]), f = r.pick([50, 60, 100]); const X = 2 * PI * f * L;
      return { text: `Find the reactance of a ${L} H inductor at ${f} Hz.`, ans: X, unit: 'Ω', units: ['Ω', 'H', 'Hz', 'V'],
        fopts: ['X<sub>L</sub> = 2πfL', 'X<sub>L</sub> = 1/(2πfL)', 'X<sub>L</sub> = fL', 'X<sub>L</sub> = 2πf / L'], hints: ['Inductive reactance rises with frequency.'], sol: `X<sub>L</sub> = 2π × ${f} × ${L} = ${SZ.fmt(X)} Ω` }; } },

  { id: 'C07-xc', ch: 7, topic: 'Reactance', leaf: 'reactance', skill: 'numerical', diff: 2,
    gen: r => { const C = r.pick([10, 20, 50, 100]), f = r.pick([50, 100]); const X = 1 / (2 * PI * f * C * 1e-6);
      return { text: `Find the reactance of a ${C} μF capacitor at ${f} Hz.`, ans: X, unit: 'Ω', units: ['Ω', 'F', 'Hz', 'V'],
        fopts: ['X<sub>C</sub> = 1/(2πfC)', 'X<sub>C</sub> = 2πfC', 'X<sub>C</sub> = 1/(fC)', 'X<sub>C</sub> = 2πf / C'], hints: ['Capacitive reactance falls with frequency.'], sol: `X<sub>C</sub> = 1/(2π × ${f} × ${C}×10<sup>-6</sup>) = ${SZ.fmt(X)} Ω` }; } },

  { id: 'C07-lcr', ch: 7, topic: 'LCR series circuit', leaf: 'lcr', skill: 'numerical', diff: 4,
    gen: r => { const R = r.pick([30, 40, 60]), XL = r.pick([80, 100, 120]), XC = r.pick([20, 40, 50]), V = r.pick([100, 200, 220]); const Z = Math.sqrt(R * R + (XL - XC) * (XL - XC)); const I = V / Z;
      return { text: `A series LCR circuit has R = ${R} Ω, X<sub>L</sub> = ${XL} Ω and X<sub>C</sub> = ${XC} Ω across a ${V} V rms supply. Find the rms current.`, ans: I, unit: 'A', units: ['A', 'V', 'Ω', 'W'],
        fopts: ['I = V / √(R<sup>2</sup> + (X<sub>L</sub> − X<sub>C</sub>)<sup>2</sup>)', 'I = V / (R + X<sub>L</sub> + X<sub>C</sub>)', 'I = V / √(R<sup>2</sup> + X<sub>L</sub><sup>2</sup> + X<sub>C</sub><sup>2</sup>)', 'I = V / (R + X<sub>L</sub> − X<sub>C</sub>)'],
        hints: ['X<sub>L</sub> and X<sub>C</sub> are 180° apart on the phasor diagram, so they subtract.'], sol: `Z = √(${R}<sup>2</sup> + ${XL - XC}<sup>2</sup>) = ${SZ.fmt(Z)} Ω; I = ${V}/${SZ.fmt(Z)} = ${SZ.fmt(I)} A` }; } },

  { id: 'C07-resonance', ch: 7, topic: 'Resonance', leaf: 'resonance', skill: 'numerical', diff: 3,
    gen: r => { const L = r.pick([0.1, 0.5, 1]), C = r.pick([1, 10, 100]); const f = 1 / (2 * PI * Math.sqrt(L * C * 1e-6));
      return { text: `Find the resonant frequency of a series circuit with L = ${L} H and C = ${C} μF.`, ans: f, unit: 'Hz', units: ['Hz', 's', 'Ω', 'rad'],
        fopts: ['f<sub>0</sub> = 1 / (2π√(LC))', 'f<sub>0</sub> = 2π√(LC)', 'f<sub>0</sub> = 1 / √(LC)', 'f<sub>0</sub> = √(L/C) / 2π'], hints: ['At resonance X<sub>L</sub> = X<sub>C</sub>. 1/√(LC) gives ω, not f.'], sol: `f<sub>0</sub> = 1/(2π√(${L} × ${C}×10<sup>-6</sup>)) = ${SZ.fmt(f)} Hz` }; } },

  { id: 'C07-res-concept', ch: 7, topic: 'Resonance', leaf: 'resonance', skill: 'concept', diff: 2,
    gen: r => ({ text: 'At resonance in a series LCR circuit:',
      opts: [{ t: 'Current is maximum and power factor is 1', ok: true }, { t: 'Current is minimum and impedance is maximum', mc: 'Confuses series with parallel resonance' }, { t: 'Voltage across L is zero', mc: 'Thinks reactances vanish at resonance' }, { t: 'Power factor is zero', mc: 'Inverted power factor at resonance' }],
      hints: ['X<sub>L</sub> = X<sub>C</sub>, so Z = R.'], sol: 'Z = R is minimum, so I is maximum; φ = 0 and cos φ = 1.' }) },

  { id: 'C07-pf', ch: 7, topic: 'Power in AC', leaf: 'ac-power', skill: 'numerical', diff: 3,
    gen: r => { const R = r.pick([30, 60, 80]), X = r.pick([40, 80, 60]); const Z = Math.sqrt(R * R + X * X); const pf = R / Z;
      return { text: `A circuit has resistance ${R} Ω and net reactance ${X} Ω. Find its power factor.`, ans: pf, unit: 'none', units: ['none', 'W', 'Ω', 'rad'],
        fopts: ['cos φ = R / Z', 'cos φ = Z / R', 'cos φ = X / Z', 'cos φ = R / X'], hints: ['Z = √(R<sup>2</sup> + X<sup>2</sup>).'], sol: `Z = ${SZ.fmt(Z)} Ω; cos φ = ${R}/${SZ.fmt(Z)} = ${SZ.fmt(pf)}` }; } },

  { id: 'C07-inductor-power', ch: 7, topic: 'Power in AC', leaf: 'ac-power', skill: 'concept', diff: 3,
    gen: r => ({ text: 'What is the average power consumed by an ideal inductor in an AC circuit?',
      opts: [{ t: 'Zero', ok: true }, { t: 'V<sub>rms</sub> I<sub>rms</sub>', mc: 'Ignores phase difference in AC power' }, { t: '½ L I<sub>0</sub><sup>2</sup> per cycle', mc: 'Confuses stored energy with power consumed' }, { t: 'I<sub>rms</sub><sup>2</sup> X<sub>L</sub>', mc: 'Treats reactance like resistance' }],
      hints: ['Current lags voltage by 90°. What is cos 90°?'], sol: 'P = V<sub>rms</sub>I<sub>rms</sub> cos 90° = 0. Energy stored in one quarter cycle is returned in the next (wattless current).' }) },

  { id: 'C07-phase', ch: 7, topic: 'Phasors', leaf: 'phasor', skill: 'concept', diff: 2,
    gen: r => ({ text: 'In a purely capacitive AC circuit, the current:',
      opts: [{ t: 'Leads the voltage by π/2', ok: true }, { t: 'Lags the voltage by π/2', mc: 'Swapped inductor and capacitor phase' }, { t: 'Is in phase with the voltage', mc: 'Treats capacitor as a resistor' }, { t: 'Leads the voltage by π', mc: 'Wrong phase angle' }],
      hints: ['Memory hook: CIVIL. In C, I comes before V; in L, V comes before I.'], sol: 'For a capacitor i = C dv/dt, so current peaks a quarter cycle before voltage: leads by π/2.' }) },

  { id: 'C07-transformer', ch: 7, topic: 'Transformer', leaf: 'transformer', skill: 'numerical', diff: 2,
    gen: r => { const Np = r.pick([100, 200, 500]), Ns = r.pick([1000, 2000, 50, 20]), Vp = r.pick([220, 230, 120]); const Vs = Vp * Ns / Np;
      return { text: `An ideal transformer has ${Np} primary and ${Ns} secondary turns. The primary is at ${Vp} V. Find the secondary voltage.`, ans: Vs, unit: 'V', units: ['V', 'A', 'W', 'Hz'],
        fopts: ['V<sub>s</sub>/V<sub>p</sub> = N<sub>s</sub>/N<sub>p</sub>', 'V<sub>s</sub>/V<sub>p</sub> = N<sub>p</sub>/N<sub>s</sub>', 'V<sub>s</sub> = V<sub>p</sub> N<sub>s</sub> N<sub>p</sub>', 'V<sub>s</sub> = V<sub>p</sub> + N<sub>s</sub> − N<sub>p</sub>'], hints: ['Same emf per turn on both coils.'], sol: `V<sub>s</sub> = ${Vp} × ${Ns}/${Np} = ${SZ.fmt(Vs)} V` }; } }
  );

  /* ---------- Chapter 8: Electromagnetic Waves ---------- */
  Q.push(
  { id: 'C08-c', ch: 8, topic: 'EM wave basics', leaf: 'em-basics', skill: 'numerical', diff: 1,
    gen: r => { const f = r.pick([100, 2.4e3, 5e3, 1e3]); const l = c / (f * 1e6);
      return { text: `Find the wavelength of an EM wave of frequency ${f} MHz in vacuum.`, ans: l, unit: 'm', units: ['m', 'Hz', 's', 'm/s'],
        fopts: ['λ = c / f', 'λ = c f', 'λ = f / c', 'λ = 2πc / f'], hints: ['MHz = 10<sup>6</sup> Hz.'], sol: `λ = 3×10<sup>8</sup> / ${f}×10<sup>6</sup> = ${SZ.fmt(l)} m` }; } },

  { id: 'C08-e-b', ch: 8, topic: 'EM wave basics', leaf: 'em-basics', skill: 'numerical', diff: 2,
    gen: r => { const E0 = r.pick([30, 60, 90, 120]); const B0 = E0 / c;
      return { text: `The peak electric field of an EM wave in vacuum is ${E0} N/C. Find the peak magnetic field.`, ans: B0, unit: 'T', units: ['T', 'N/C', 'Wb', 'A/m'],
        fopts: ['B<sub>0</sub> = E<sub>0</sub> / c', 'B<sub>0</sub> = E<sub>0</sub> c', 'B<sub>0</sub> = c / E<sub>0</sub>', 'B<sub>0</sub> = E<sub>0</sub>'], hints: ['E<sub>0</sub>/B<sub>0</sub> = c.'], sol: `B<sub>0</sub> = ${E0} / 3×10<sup>8</sup> = ${SZ.fmt(B0)} T` }; } },

  { id: 'C08-order', ch: 8, topic: 'EM spectrum', leaf: 'spectrum', skill: 'recall', diff: 2,
    gen: r => ({ text: 'Which list is in order of increasing wavelength?',
      opts: [{ t: 'Gamma, X-rays, UV, visible, IR, microwaves, radio', ok: true }, { t: 'Radio, microwaves, IR, visible, UV, X-rays, gamma', mc: 'Order reversed (that is increasing frequency)' }, { t: 'X-rays, gamma, UV, visible, IR, radio, microwaves', mc: 'Neighbouring bands swapped' }, { t: 'UV, gamma, X-rays, visible, microwaves, IR, radio', mc: 'Neighbouring bands swapped' }],
      hints: ['Gamma rays have the shortest wavelength.'], sol: 'Shortest to longest: gamma, X-rays, UV, visible, IR, microwaves, radio.' }) },

  { id: 'C08-uses', ch: 8, topic: 'EM spectrum', leaf: 'spectrum', skill: 'recall', diff: 2,
    gen: r => { const set = r.pick([
      ['Which EM waves are used in LASIK eye surgery and water purification?', 'Ultraviolet', ['Infrared', 'Microwaves', 'Gamma rays'], 'Ultraviolet has short wavelengths, so it can be focused to a narrow, precise spot for LASIK, and its energy kills germs in water.'],
      ['Which EM waves are used in TV remote controls?', 'Infrared', ['Ultraviolet', 'X-rays', 'Radio waves'], 'A remote sends coded pulses of infrared, which the eye cannot see and which a small sensor on the TV picks up.'],
      ['Which EM waves are used in radar and in cooking food?', 'Microwaves', ['Infrared', 'Ultraviolet', 'X-rays'], 'Their short wavelength (compared with radio) lets radar send a narrow beam. In an oven their frequency matches water molecules, which take up the energy and heat the food.'],
      ['Which EM waves are used to destroy cancer cells?', 'Gamma rays', ['Microwaves', 'Infrared', 'Radio waves'], 'Gamma rays have the highest energy in the spectrum, enough to destroy the cells they are aimed at.']]);
      return { text: set[0], opts: [{ t: set[1], ok: true }].concat(set[2].map(t => ({ t, mc: 'Mixed up uses of EM spectrum bands' }))), hints: ['Think of the energy of each band.'], sol: '<b>' + set[1] + '.</b> ' + set[3] }; } },

  { id: 'C08-displacement', ch: 8, topic: 'Displacement current', leaf: 'displacement', skill: 'concept', diff: 3,
    gen: r => ({ text: 'Displacement current exists in the gap of a charging capacitor because:',
      opts: [{ t: 'The electric flux in the gap is changing', ok: true }, { t: 'Electrons jump across the gap', mc: 'Thinks charge physically crosses the gap' }, { t: 'The magnetic flux in the gap is changing', mc: 'Swapped electric and magnetic flux' }, { t: 'The plates are made of conductors', mc: 'Irrelevant property' }],
      hints: ['i<sub>d</sub> = ε<sub>0</sub> dΦ<sub>E</sub>/dt.'], sol: 'No charge crosses the gap. The changing electric flux acts as a current, keeping Ampere-Maxwell law consistent.' }) },

  { id: 'C08-id-num', ch: 8, topic: 'Displacement current', leaf: 'displacement', skill: 'numerical', diff: 3,
    gen: r => { const C = r.pick([1, 2, 5, 10]), dV = r.pick([100, 500, 1000]); const id = C * 1e-6 * dV;
      return { text: `A ${C} μF capacitor is charged so its voltage rises at ${dV} V/s. Find the displacement current between its plates.`, ans: id, unit: 'A', units: ['A', 'V', 'C', 'F'],
        fopts: ['i<sub>d</sub> = C dV/dt', 'i<sub>d</sub> = (dV/dt) / C', 'i<sub>d</sub> = ε<sub>0</sub> C dV/dt', 'i<sub>d</sub> = ½ C (dV/dt)<sup>2</sup>'], hints: ['Displacement current in the gap equals conduction current in the wires.'], sol: `i<sub>d</sub> = ${C}×10<sup>-6</sup> × ${dV} = ${SZ.fmt(id)} A` }; } },

  { id: 'C08-transverse', ch: 8, topic: 'EM wave basics', leaf: 'em-basics', skill: 'concept', diff: 2,
    gen: r => ({ text: 'In a plane EM wave travelling along x, the E and B fields are:',
      opts: [{ t: 'Perpendicular to each other and to x, and in phase', ok: true }, { t: 'Parallel to each other and to x', mc: 'Thinks EM waves are longitudinal' }, { t: 'Perpendicular to each other but 90° out of phase', mc: 'Phase relation of E and B' }, { t: 'E along x, B perpendicular to x', mc: 'Thinks E is along propagation' }],
      hints: ['EM waves are transverse; E × B points along the direction of travel.'], sol: 'E ⟂ B ⟂ direction of travel, and E and B peak together.' }) }
  );
})(typeof window !== 'undefined' ? window : this);
