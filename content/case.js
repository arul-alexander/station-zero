/* Case study questions in the style of Section D of the CBSE board paper: a short passage, then four parts.
   These are original passages written for Station Zero, not copied from board papers.
   Each part is its own template (skill 'case') so it counts towards the topic's mastery; SZCASE lists the parts
   of each case in order for the Case study practice in Board mock. */
(function (root) {
  const Q = root.SZQ = root.SZQ || [], CASES = root.SZCASE = root.SZCASE || [];
  const PRE = { phy: 'C', cs: 'CS', chem: 'CH' };
  const MC = 'Misreads the case or the idea behind it';
  function C(ch, leaf, topic, title, passage, parts) {
    const known = Q.find(q => q.ch === ch && q.leaf === leaf); if (known) topic = known.topic;
    const sub = ch > 200 ? 'chem' : ch > 100 ? 'cs' : 'phy', n = CASES.filter(c => c.ch === ch).length + 1;
    const id = PRE[sub] + String(ch % 100).padStart(2, '0') + '-case' + n, ids = [];
    parts.forEach((p, i) => {
      const [q, right, w1, w2, w3, sol, mc] = p, roman = ['i', 'ii', 'iii', 'iv', 'v'][i];
      const v = { text: `<div class="case"><p class="small mute">Case study · read the passage, then answer part (${roman}).</p><b>${title}</b><div>${passage}</div></div><p><b>(${roman})</b> ${q}</p>`,
        opts: [{ t: right, ok: true }, { t: w1, mc: mc || MC }, { t: w2, mc: mc || MC }, { t: w3, mc: mc || MC }], hints: ['Read the passage again: the answer uses the idea it explains.'], sol };
      Q.push({ id: id + '-' + (i + 1), ch, topic, leaf, skill: 'case', diff: 3, case: id, part: i + 1, gen: () => v });
      ids.push(id + '-' + (i + 1));
    });
    CASES.push({ id, ch, title, ids });
  }

  /* ================= Physics ================= */
  C(1, 'gauss-apps', 'Applications of Gauss\'s law', 'A charged spherical shell',
    '<p>A thin spherical shell of radius R carries a charge Q spread evenly over its surface. Gauss\'s law says that the electric flux through any closed surface equals the charge enclosed divided by ε<sub>0</sub>. Choosing a spherical Gaussian surface centred on the shell makes the field easy to find inside and outside the shell.</p>', [
      ['The electric field at a point inside the shell (r &lt; R) is', 'zero', 'kQ/R²', 'kQ/r²', 'kQ/R', 'A Gaussian sphere inside the shell encloses no charge, so the flux and the field are zero.'],
      ['The electric field just outside the surface (r = R) is', 'kQ/R²', 'zero', 'kQ/(2R²)', '2kQ/R²', 'Outside, the shell acts like a point charge Q at its centre: E = kQ/r², and at r = R this is kQ/R².'],
      ['The electric flux through a concentric Gaussian sphere of radius 2R is', 'Q/ε<sub>0</sub>', 'Q/(2ε<sub>0</sub>)', 'zero', 'Q/(4πε<sub>0</sub>)', 'Flux depends only on the charge enclosed, Q, not on the size of the surface.'],
      ['Outside the shell, the field varies with distance r from the centre as', '1/r²', '1/r', 'r', 'it stays constant', 'E = kQ/r² for r ≥ R.']]);
  C(2, 'dielectric', 'Dielectrics', 'Sliding a slab into a capacitor',
    '<p>A parallel plate capacitor of capacitance C is charged by a battery of voltage V, so it stores energy U. A slab of dielectric constant K that exactly fills the gap is then slid in. What changes depends on whether the battery is still connected.</p>', [
      ['With the slab fully inside, the capacitance becomes', 'KC', 'C/K', 'C', 'C + K', 'A dielectric filling the gap multiplies the capacitance by K.'],
      ['If the battery stays connected, the charge on the plates', 'becomes K times larger', 'becomes K times smaller', 'does not change', 'becomes zero', 'V is fixed by the battery, so Q = (KC)V rises K times.'],
      ['If the battery is disconnected before the slab goes in, the potential difference becomes', 'V/K', 'KV', 'V', 'zero', 'Q is fixed once the battery is removed, so V = Q/(KC) falls to V/K.'],
      ['With the battery disconnected, the energy stored after the slab goes in is', 'U/K', 'KU', 'U', 'K²U', 'U = Q²/2C with Q fixed and C → KC, so the energy falls to U/K.']]);
  C(3, 'emf-internal', 'EMF and internal resistance', 'A torch cell under load',
    '<p>A cell of emf ε and internal resistance r drives a current I through an external resistor R. Some of the emf is used up inside the cell, so the terminal voltage is V = ε − Ir and the current is I = ε/(R + r).</p>', [
      ['When R = r, the current in the circuit is', 'ε/(2r)', 'ε/r', '2ε/r', 'zero', 'I = ε/(R + r) = ε/(r + r) = ε/(2r).'],
      ['When no current is drawn (open circuit), the terminal voltage', 'equals ε', 'is zero', 'is ε/2', 'equals Ir', 'With I = 0 there is no drop inside the cell, so V = ε.'],
      ['A cell of emf 2 V and internal resistance 0.5 Ω is joined to a 3.5 Ω resistor. The current is', '0.5 A', '0.57 A', '4 A', '0.4 A', 'I = 2/(3.5 + 0.5) = 0.5 A.'],
      ['For the circuit in part (iii), the terminal voltage is', '1.75 V', '2 V', '0.25 V', '1.5 V', 'V = ε − Ir = 2 − 0.5 × 0.5 = 1.75 V.']]);
  C(4, 'charge-in-b', 'Charge in a magnetic field', 'A proton in a uniform magnetic field',
    '<p>A proton enters a region of uniform magnetic field B with velocity v at right angles to the field. The magnetic force qvB acts at right angles to the velocity at every instant, so it bends the path but never speeds the proton up or slows it down.</p>', [
      ['The path of the proton inside the field is', 'a circle', 'a straight line', 'a parabola', 'a helix', 'A force always perpendicular to the velocity gives uniform circular motion.'],
      ['If the speed of the proton is doubled, the radius of the path', 'doubles', 'halves', 'stays the same', 'becomes four times', 'r = mv/qB, so r is proportional to v.'],
      ['The time for one revolution', 'does not depend on the speed', 'doubles when the speed doubles', 'halves when the speed doubles', 'is proportional to v²', 'T = 2πm/qB has no v in it.'],
      ['The work done by the magnetic force in one revolution is', 'zero', 'qvB × 2πr', 'positive', 'negative', 'Force ⟂ displacement at every point, so no work is done and the kinetic energy stays constant.']]);
  C(5, 'materials', 'Magnetic materials', 'Sorting magnetic materials',
    '<p>Materials respond to a magnetic field in three main ways. Diamagnetic materials are weakly repelled; their susceptibility is small and negative. Paramagnetic materials are weakly attracted; their susceptibility is small and positive. Ferromagnetic materials are strongly attracted and have a large positive susceptibility, but they lose this above the Curie temperature.</p>', [
      ['Bismuth is weakly repelled by a strong magnet. It is', 'diamagnetic', 'paramagnetic', 'ferromagnetic', 'a permanent magnet', 'Weak repulsion is the sign of a diamagnetic material.'],
      ['A paramagnetic sample placed in a non-uniform magnetic field moves', 'from the weaker to the stronger region', 'from the stronger to the weaker region', 'nowhere', 'at right angles to the field', 'Paramagnets are attracted, so they move towards the stronger field.'],
      ['The susceptibility of a diamagnetic material is', 'small and negative', 'small and positive', 'large and positive', 'exactly zero', 'χ is slightly less than zero for diamagnets.'],
      ['Above its Curie temperature, a ferromagnetic material becomes', 'paramagnetic', 'diamagnetic', 'more strongly ferromagnetic', 'a superconductor', 'Thermal agitation breaks up the domains, and the material behaves as a paramagnet.']]);
  C(6, 'faraday', 'Faraday\'s law', 'A magnet falling through a coil',
    '<p>A bar magnet is dropped through a vertical coil whose ends are joined. As the magnet passes, the magnetic flux through the coil changes and an emf ε = −N dΦ/dt is induced. The induced current produces a magnetic field that opposes the change that caused it (Lenz\'s law).</p>', [
      ['The flux linkage of a coil of N turns and area A in a uniform field B normal to the coil is', 'NBA', 'BA/N', 'NB/A', 'zero', 'Flux through one turn is BA; for N turns the linkage is NBA.'],
      ['While falling through the closed coil, the magnet\'s acceleration is', 'less than g', 'equal to g', 'more than g', 'zero', 'The induced current opposes the motion, so the magnet falls with acceleration less than g.'],
      ['The field through a 100 turn coil of area 0.01 m² falls from 0.5 T to zero in 0.1 s. The average induced emf is', '5 V', '0.5 V', '50 V', '0.05 V', 'ε = N ΔΦ/Δt = 100 × 0.01 × 0.5 / 0.1 = 5 V.'],
      ['The minus sign in Faraday\'s law expresses', 'conservation of energy (Lenz\'s law)', 'conservation of charge', 'Coulomb\'s law', 'Ampere\'s circuital law', 'If the induced current helped the change, energy would come from nothing.']]);
  C(7, 'resonance', 'Resonance in LCR circuits', 'Tuning a radio',
    '<p>The tuning circuit of a radio is a series LCR circuit. When the frequency of the incoming signal matches the resonant frequency of the circuit, the impedance is smallest and the current is largest, so that station is heard. Turning the tuning knob changes the capacitance.</p>', [
      ['At resonance', 'X<sub>L</sub> = X<sub>C</sub>', 'R = 0', 'X<sub>L</sub> = R', 'the impedance is maximum', 'Resonance is where the inductive and capacitive reactances cancel.'],
      ['The resonant frequency is', '1/(2π√(LC))', '2π√(LC)', '√(L/C)/(2π)', '1/(2πLC)', 'X<sub>L</sub> = X<sub>C</sub> gives ω = 1/√(LC), so f = 1/(2π√(LC)).'],
      ['At resonance, the impedance of the circuit is', 'equal to R, its minimum', 'zero', 'its maximum', 'X<sub>L</sub> + X<sub>C</sub>', 'Z = √(R² + (X<sub>L</sub> − X<sub>C</sub>)²) = R when the reactances cancel.'],
      ['To tune in a station of higher frequency, the capacitance should be', 'decreased', 'increased', 'left unchanged', 'made zero', 'f = 1/(2π√(LC)): a smaller C gives a higher f.']]);
  C(8, 'spectrum', 'Electromagnetic spectrum', 'Waves in a modern home',
    '<p>A home uses many parts of the electromagnetic spectrum: radio and microwaves for Wi-Fi and cooking, infrared for remote controls, visible light for seeing, ultraviolet in sterilising lamps, and X-rays at the dentist. All of them travel through vacuum at the same speed, but they differ in frequency and wavelength.</p>', [
      ['A TV remote control uses', 'infrared waves', 'ultraviolet waves', 'X-rays', 'gamma rays', 'Remote controls send infrared pulses.'],
      ['Of these, the radiation with the highest frequency is', 'gamma rays', 'X-rays', 'ultraviolet', 'radio waves', 'Gamma rays sit at the high frequency end of the spectrum.'],
      ['In vacuum, the speed of these waves', 'is the same for all, 3 × 10⁸ m/s', 'is highest for gamma rays', 'is highest for radio waves', 'depends on their amplitude', 'All electromagnetic waves travel at c in vacuum.'],
      ['The ozone layer protects us mainly by absorbing', 'ultraviolet radiation', 'infrared radiation', 'visible light', 'radio waves', 'Ozone absorbs most of the Sun\'s ultraviolet.']]);
  C(9, 'tir', 'Total internal reflection', 'Light in an optical fibre',
    '<p>An optical fibre has a glass core surrounded by cladding of lower refractive index. Light entering one end strikes the core and cladding boundary at angles larger than the critical angle, so it is totally reflected again and again and travels long distances with little loss.</p>', [
      ['Optical fibres work on the principle of', 'total internal reflection', 'refraction alone', 'dispersion', 'diffraction', 'The light is trapped in the core by repeated total internal reflection.'],
      ['For total internal reflection, light must travel', 'from a denser to a rarer medium with i greater than the critical angle', 'from a rarer to a denser medium', 'from a denser to a rarer medium with i less than the critical angle', 'along the normal', 'Both conditions are needed: denser to rarer, and i &gt; c.'],
      ['The critical angle for glass of refractive index 1.5 in air is about', '41.8°', '48.6°', '30°', '60°', 'sin c = 1/n = 1/1.5 = 0.667, so c ≈ 41.8°.'],
      ['The refractive index of the cladding must be', 'less than that of the core', 'greater than that of the core', 'equal to that of the core', 'zero', 'The core must be the denser medium for total internal reflection.']]);
  C(10, 'ydse', 'Young\'s double slit experiment', 'Fringes on the screen',
    '<p>In Young\'s double slit experiment, light of wavelength λ passes through two slits a distance d apart, and fringes form on a screen a distance D away. The fringe width is β = λD/d. Changing the set-up changes how far apart the bright fringes are.</p>', [
      ['If the screen is moved to twice the distance, the fringe width', 'doubles', 'halves', 'stays the same', 'becomes four times', 'β = λD/d is proportional to D.'],
      ['If the whole set-up is placed in water (n = 4/3), the fringe width becomes', '3/4 of its value in air', '4/3 of its value in air', 'unchanged', 'zero', 'The wavelength in water is λ/n, so β falls by the factor n.'],
      ['With λ = 600 nm, D = 1 m and d = 0.5 mm, the fringe width is', '1.2 mm', '0.12 mm', '12 mm', '0.3 mm', 'β = 600 × 10⁻⁹ × 1 / (0.5 × 10⁻³) = 1.2 × 10⁻³ m.'],
      ['If one slit is covered,', 'the interference fringes disappear and a single slit diffraction pattern is seen', 'the fringes become brighter', 'the fringe width doubles', 'the screen goes dark', 'Interference needs two coherent sources; one slit gives only diffraction.']]);
  C(11, 'photoelectric', 'Photoelectric effect', 'Light on a metal plate',
    '<p>When light of frequency ν falls on a clean metal surface, electrons may be emitted. Einstein explained this with photons: each photon gives all its energy hν to one electron, which needs at least the work function φ to escape. So K<sub>max</sub> = hν − φ, and no electrons come out below the threshold frequency.</p>', [
      ['If the intensity of light (above the threshold frequency) is increased, the', 'photocurrent increases', 'maximum kinetic energy increases', 'stopping potential increases', 'threshold frequency changes', 'More photons per second free more electrons; each photon still has the same energy.'],
      ['Einstein\'s photoelectric equation is', 'K<sub>max</sub> = hν − φ', 'K<sub>max</sub> = hν + φ', 'K<sub>max</sub> = φ − hν', 'K<sub>max</sub> = hν/φ', 'Photon energy minus the energy needed to escape.'],
      ['A metal has φ = 2 eV and photons of 5 eV fall on it. The stopping potential is', '3 V', '5 V', '2 V', '7 V', 'K<sub>max</sub> = 5 − 2 = 3 eV, so V<sub>0</sub> = 3 V.'],
      ['Light below the threshold frequency', 'emits no electrons, however bright it is', 'emits electrons after a delay', 'emits slow electrons', 'emits electrons if it is bright enough', 'Each photon has too little energy; brightness only adds more such photons.']]);
  C(12, 'spectra', 'Hydrogen spectrum', 'Lines from a hydrogen lamp',
    '<p>In Bohr\'s model, the energy of the electron in the nth orbit of hydrogen is E<sub>n</sub> = −13.6/n² eV. When the electron falls from a higher orbit to a lower one, a photon with energy equal to the difference is emitted. Lines that end on n = 1 form the Lyman series, and lines that end on n = 2 form the Balmer series.</p>', [
      ['The energy of the electron in the n = 2 orbit is', '−3.4 eV', '−13.6 eV', '−1.51 eV', '−6.8 eV', 'E<sub>2</sub> = −13.6/4 = −3.4 eV.'],
      ['The Balmer series lies in the', 'visible region', 'ultraviolet region', 'infrared region', 'X-ray region', 'Balmer lines (ending on n = 2) are mostly visible.'],
      ['The energy needed to ionise a hydrogen atom from its ground state is', '13.6 eV', '3.4 eV', '10.2 eV', '1.51 eV', 'From −13.6 eV to 0 needs 13.6 eV.'],
      ['The photon emitted when the electron falls from n = 3 to n = 2 has energy', '1.89 eV', '12.09 eV', '10.2 eV', '3.4 eV', 'ΔE = −1.51 − (−3.4) = 1.89 eV.']]);
  C(13, 'binding', 'Binding energy', 'Energy from the nucleus',
    '<p>The binding energy per nucleon tells us how tightly a nucleus is held together. It rises quickly for light nuclei, peaks near iron-56 at about 8.8 MeV, and falls slowly for heavy nuclei. Any process that moves nuclei towards the peak releases energy, because the products are more tightly bound. A mass defect of 1 u is equivalent to 931.5 MeV.</p>', [
      ['The binding energy per nucleon is highest near', 'iron-56', 'uranium-238', 'helium-4', 'hydrogen-2', 'The curve peaks around A ≈ 56.'],
      ['Fission of a heavy nucleus releases energy because the products have', 'a higher binding energy per nucleon', 'a lower binding energy per nucleon', 'more mass than the original nucleus', 'more electrons', 'The products are nearer the peak, so they are more tightly bound and mass is lost as energy.'],
      ['A mass defect of 1 u is equivalent to', '931.5 MeV', '1 MeV', '9.315 MeV', '0.511 MeV', 'E = mc² for 1 u gives 931.5 MeV.'],
      ['Fusion of two light nuclei releases energy because', 'the product nucleus has a higher binding energy per nucleon', 'the product nucleus has a lower binding energy per nucleon', 'neutrons are always released', 'it absorbs heat from the surroundings', 'Light nuclei sit on the rising part of the curve, so joining them moves towards the peak.']]);
  C(14, 'junction', 'p-n junction', 'Inside a diode',
    '<p>When p-type and n-type silicon are joined, electrons and holes diffuse across the junction and recombine. This leaves a thin depletion region of fixed ions with an electric field across it, which creates a barrier potential. Biasing the junction changes the width of this region and so controls the current.</p>', [
      ['The depletion region forms mainly because of', 'diffusion of majority carriers across the junction', 'drift of minority carriers only', 'the applied voltage', 'heating during doping', 'Electrons and holes diffuse across and recombine, leaving fixed ions behind.'],
      ['In forward bias, the width of the depletion region', 'decreases', 'increases', 'does not change', 'becomes zero at any voltage', 'The applied voltage opposes the barrier, so the region narrows.'],
      ['The barrier potential of a silicon diode is about', '0.7 V', '0.3 V', '7 V', '0.07 V', 'About 0.7 V for silicon; 0.3 V is the value for germanium.', 'Mixes up silicon and germanium values'],
      ['For a 50 Hz input, the output of a half-wave rectifier has a frequency of', '50 Hz', '100 Hz', '25 Hz', '0 Hz', 'One pulse per input cycle gives 50 Hz; a full-wave rectifier gives 100 Hz.']]);

  /* ================= Chemistry ================= */
  C(201, 'osmotic', 'Osmotic pressure', 'Drinking water by reverse osmosis',
    '<p>Osmotic pressure π is the pressure that must be applied to a solution to stop solvent flowing into it through a semipermeable membrane. For dilute solutions π = iCRT. If a pressure larger than π is applied on the solution side, pure water is pushed out through the membrane. This reverse osmosis is used to make drinking water from sea water.</p>', [
      ['Osmotic pressure is a colligative property, so it depends on', 'the number of solute particles', 'the nature of the solute', 'the colour of the solution', 'the molar mass of the solvent only', 'Colligative properties depend on how many particles there are, not what they are.'],
      ['Reverse osmosis takes place when the pressure applied on the solution side is', 'greater than the osmotic pressure', 'less than the osmotic pressure', 'equal to the osmotic pressure', 'applied on the solvent side', 'Only a pressure above π reverses the natural flow.'],
      ['The osmotic pressure of 0.1 M glucose at 300 K (R = 0.0821 L atm K⁻¹ mol⁻¹) is about', '2.46 atm', '0.246 atm', '24.6 atm', '4.92 atm', 'π = CRT = 0.1 × 0.0821 × 300 = 2.46 atm.'],
      ['Compared with 0.1 M glucose, 0.1 M NaCl has an osmotic pressure that is', 'about twice as large', 'about half as large', 'the same', 'zero', 'NaCl gives two ions (i ≈ 2), so twice the particles.']]);
  C(202, 'nernst', 'Nernst equation', 'The Daniell cell',
    '<p>In the Daniell cell, zinc dips into zinc sulphate and copper into copper sulphate, with a salt bridge between them: Zn | Zn²⁺ || Cu²⁺ | Cu, E°<sub>cell</sub> = 1.10 V. The cell emf at other concentrations follows the Nernst equation, E = E° − (0.0591/2) log([Zn²⁺]/[Cu²⁺]) at 298 K, and ΔG° = −nFE°.</p>', [
      ['The anode of the Daniell cell is', 'the zinc rod', 'the copper rod', 'the salt bridge', 'the copper sulphate solution', 'Oxidation happens at zinc, so zinc is the anode.'],
      ['ΔG° for the cell reaction (n = 2, F = 96500 C mol⁻¹) is about', '−212.3 kJ mol⁻¹', '−106.2 kJ mol⁻¹', '+212.3 kJ mol⁻¹', '−21.2 kJ mol⁻¹', 'ΔG° = −2 × 96500 × 1.10 J = −212.3 kJ mol⁻¹.'],
      ['The salt bridge', 'completes the circuit and keeps the solutions electrically neutral', 'supplies electrons to the copper', 'raises the cell emf', 'acts as a catalyst', 'Ions move through the salt bridge, balancing charge in the two halves.'],
      ['If [Zn²⁺] is increased with [Cu²⁺] kept the same, the cell emf', 'decreases', 'increases', 'does not change', 'becomes zero at once', 'A larger [Zn²⁺] makes the log term larger, so E falls.']]);
  C(203, 'half-life', 'Half-life', 'How long a medicine lasts',
    '<p>A medicine breaks down in the body by a first order reaction with rate constant k = 0.0693 h⁻¹. For a first order reaction, the half-life is t<sub>½</sub> = 0.693/k, and after every half-life the amount left is halved.</p>', [
      ['The half-life of the medicine is', '10 h', '1 h', '0.1 h', '100 h', 't<sub>½</sub> = 0.693/0.0693 = 10 h.'],
      ['For a first order reaction, the half-life', 'does not depend on the initial concentration', 'is proportional to the initial concentration', 'is inversely proportional to the initial concentration', 'is proportional to the square of the initial concentration', 't<sub>½</sub> = 0.693/k has no concentration term.'],
      ['The fraction of the medicine left after 30 h is', '1/8', '1/3', '1/6', '1/4', '30 h is three half-lives: (1/2)³ = 1/8.'],
      ['The unit of the rate constant of a first order reaction is', 'time⁻¹, for example s⁻¹', 'mol L⁻¹ s⁻¹', 'L mol⁻¹ s⁻¹', 'mol L⁻¹', 'For first order, k = rate/[A], so the unit is time⁻¹.']]);
  C(204, 'properties', 'Properties of transition elements', 'Why transition metals are special',
    '<p>The 3d series elements show variable oxidation states, form coloured ions, act as catalysts and are often paramagnetic. Most of this comes from their partly filled d orbitals. The spin-only magnetic moment is μ = √(n(n + 2)) BM, where n is the number of unpaired electrons.</p>', [
      ['Which of these ions is colourless?', 'Sc³⁺', 'Ti³⁺', 'Cu²⁺', 'Mn²⁺', 'Sc³⁺ is 3d⁰: with no d electrons there is no d-d transition.'],
      ['The spin-only magnetic moment of Mn²⁺ (3d⁵) is about', '5.92 BM', '4.90 BM', '3.87 BM', '1.73 BM', 'n = 5: √(5 × 7) = √35 ≈ 5.92 BM.'],
      ['The highest oxidation state shown by manganese is', '+7', '+5', '+4', '+8', 'Mn uses all its 3d and 4s electrons, as in KMnO₄.'],
      ['Because of the lanthanoid contraction, zirconium and hafnium have', 'almost the same atomic radius', 'very different radii, hafnium much larger', 'very different radii, zirconium much larger', 'no chemistry in common', 'The contraction cancels the expected size increase, so Zr and Hf are nearly the same size.']]);
  C(205, 'cft', 'Crystal field theory', 'Two cobalt complexes',
    '<p>In an octahedral complex, the ligands split the five d orbitals into a lower t<sub>2g</sub> set and a higher e<sub>g</sub> set. Strong field ligands such as NH₃ and CN⁻ give a large splitting and low spin complexes; weak field ligands such as F⁻ give a small splitting and high spin complexes. [Co(NH₃)₆]³⁺ is diamagnetic, while [CoF₆]³⁻ is paramagnetic.</p>', [
      ['In an octahedral field, the d orbitals split into', 't<sub>2g</sub> (lower) and e<sub>g</sub> (higher)', 'e<sub>g</sub> (lower) and t<sub>2g</sub> (higher)', 'five orbitals of equal energy', 'three levels of different energy', 'Ligands point at the e<sub>g</sub> orbitals, raising them.'],
      ['[CoF₆]³⁻ is high spin because F⁻ is', 'a weak field ligand', 'a strong field ligand', 'a neutral ligand', 'a bidentate ligand', 'A small splitting lets electrons stay unpaired.'],
      ['The number of unpaired electrons in low spin [Co(NH₃)₆]³⁺ (Co³⁺, 3d⁶) is', '0', '4', '2', '6', 'All six electrons pair up in t<sub>2g</sub>: t<sub>2g</sub>⁶ e<sub>g</sub>⁰.'],
      ['The colour of most transition metal complexes is due to', 'd-d transitions that absorb visible light', 'light given out by the ligands', 'changes in the nucleus', 's-p transitions', 'An electron jumps from t<sub>2g</sub> to e<sub>g</sub>, absorbing part of the visible light; we see the complementary colour.']]);
  C(206, 'sn', 'SN1 and SN2 reactions', 'Two ways to substitute',
    '<p>Haloalkanes undergo nucleophilic substitution by two paths. In SN2, the nucleophile attacks from the back as the halide leaves, in one step; the rate depends on both reactants and the configuration is inverted. In SN1, the halide leaves first to form a carbocation, which the nucleophile then attacks; the rate depends on the haloalkane only.</p>', [
      ['The rate law for an SN2 reaction is', 'rate = k[RX][Nu⁻]', 'rate = k[RX]', 'rate = k[Nu⁻]', 'rate = k[RX]²', 'Both reactants take part in the single slow step.'],
      ['Which compound reacts fastest by SN1?', '(CH₃)₃CBr', 'CH₃Br', 'CH₃CH₂Br', '(CH₃)₂CHBr', 'The tertiary carbocation is the most stable.'],
      ['SN2 at a chiral carbon gives', 'inversion of configuration', 'racemisation', 'retention of configuration', 'no product', 'Back side attack turns the molecule inside out, like an umbrella in the wind.'],
      ['SN1 is favoured by', 'a stable carbocation and a polar protic solvent', 'a primary haloalkane', 'a strong nucleophile in an aprotic solvent', 'low temperature only', 'Polar protic solvents stabilise the carbocation and the leaving halide.']]);
  C(207, 'acidity', 'Acidity of alcohols and phenols', 'Why phenol is an acid',
    '<p>Phenol is more acidic than ethanol. When phenol loses H⁺, the negative charge on the phenoxide ion spreads over the benzene ring by resonance, which stabilises it. Electron-withdrawing groups such as –NO₂ on the ring stabilise the ion further; electron-releasing groups such as –CH₃ do the opposite.</p>', [
      ['Phenol is more acidic than ethanol because', 'the phenoxide ion is stabilised by resonance', 'the ethoxide ion is stabilised by resonance', 'phenol has more hydrogen atoms', 'ethanol is aromatic', 'The charge in phenoxide spreads over the ring; in ethoxide it stays on oxygen.'],
      ['The most acidic of these is', 'p-nitrophenol', 'phenol', 'p-cresol', 'p-methoxyphenol', '–NO₂ withdraws electrons and stabilises the phenoxide ion.'],
      ['Phenol reacts with NaOH but not with NaHCO₃ because', 'it is a weaker acid than carbonic acid', 'it is a stronger acid than carbonic acid', 'it is neutral', 'it is a base', 'Only acids stronger than H₂CO₃ release CO₂ from bicarbonate.'],
      ['An electron-releasing group such as –CH₃ on the ring', 'decreases the acidity of phenol', 'increases the acidity of phenol', 'has no effect', 'turns phenol into a base', 'It pushes more charge onto the phenoxide oxygen and destabilises it.']]);
  C(208, 'tests', 'Tests for aldehydes and ketones', 'In the school lab',
    '<p>A student has four bottles: ethanal, propanone, benzaldehyde and pentan-3-one. Tollens\' reagent gives a silver mirror with aldehydes. The iodoform test (I₂ and NaOH) gives yellow crystals with methyl ketones and ethanal. Aldehydes and ketones with an α-hydrogen undergo aldol condensation, while those without one, such as benzaldehyde, give the Cannizzaro reaction.</p>', [
      ['Which compound gives a silver mirror with Tollens\' reagent?', 'Ethanal', 'Propanone', 'Pentan-3-one', 'None of these', 'Only aldehydes reduce Tollens\' reagent.'],
      ['Which of these gives the iodoform test?', 'Propanone', 'Benzaldehyde', 'Pentan-3-one', 'Methanal', 'Propanone is a methyl ketone (CH₃CO–).'],
      ['Aldol condensation needs the carbonyl compound to have', 'an α-hydrogen', 'no α-hydrogen', 'a carboxyl group', 'an –NH₂ group', 'The α-hydrogen is removed by base to form the enolate.'],
      ['The Cannizzaro reaction is given by', 'benzaldehyde', 'ethanal', 'propanone', 'propanal', 'Benzaldehyde has no α-hydrogen.']]);
  C(209, 'basicity', 'Basicity of amines', 'Comparing amines',
    '<p>Amines are bases because of the lone pair on nitrogen. Alkyl groups push electrons towards nitrogen, but in water, solvation and crowding also matter; for ethylamines the order is (C₂H₅)₂NH &gt; (C₂H₅)₃N &gt; C₂H₅NH₂ &gt; NH₃. In aniline, the lone pair is spread into the benzene ring, so aniline is a much weaker base.</p>', [
      ['In water, the strongest base of these is', '(C₂H₅)₂NH', '(C₂H₅)₃N', 'C₂H₅NH₂', 'NH₃', 'Diethylamine has the best balance of electron push, solvation and space.'],
      ['Aniline is a weaker base than methylamine because', 'its lone pair is delocalised into the benzene ring', 'aniline is an ionic compound', 'methylamine has no lone pair', 'aniline has more hydrogen atoms', 'The lone pair is less available to take a proton.'],
      ['Hinsberg\'s reagent, used to tell 1°, 2° and 3° amines apart, is', 'benzenesulphonyl chloride', 'chloroform and alcoholic KOH', 'nitrous acid', 'bromine water', 'C₆H₅SO₂Cl reacts differently with each class.'],
      ['The carbylamine test (CHCl₃ and alcoholic KOH) is given by', 'primary amines', 'secondary amines', 'tertiary amines', 'all amines', 'Only primary amines form the foul-smelling isocyanide.']]);
  C(210, 'glucose', 'Glucose', 'Finding the structure of sugars',
    '<p>Chemists worked out the structure of glucose from its reactions. Heating glucose with HI gives n-hexane. Sucrose is made of glucose and fructose joined through their reducing groups, so it does not reduce Tollens\' reagent. In proteins, chains fold into an α-helix or a β-pleated sheet, held by hydrogen bonds.</p>', [
      ['Glucose gives n-hexane with HI on prolonged heating. This shows that', 'the six carbon atoms are in a straight chain', 'glucose has a ring structure', 'glucose has an aldehyde group', 'glucose has five –OH groups', 'n-Hexane is an unbranched six carbon chain.'],
      ['Sucrose is a non-reducing sugar because', 'the glycosidic bond joins C1 of glucose and C2 of fructose, the reducing ends', 'it has no –OH groups', 'it is a monosaccharide', 'it is a polymer of fructose only', 'With both reducing groups used in the link, no free aldehyde or ketone group is left.'],
      ['A base found in DNA but not in RNA is', 'thymine', 'uracil', 'adenine', 'guanine', 'RNA has uracil in place of thymine.'],
      ['The α-helix and β-pleated sheet are examples of the', 'secondary structure of proteins', 'primary structure', 'tertiary structure', 'quaternary structure', 'Secondary structure is the local folding held by hydrogen bonds.']]);

  /* ================= Computer Science ================= */
  C(101, 'dict', 'Dictionaries', 'Class marks in a dictionary',
    '<p>A teacher stores marks in a dictionary:</p><pre class="code">marks = {"Asha": 78, "Ravi": 91, "Meena": 85}</pre><p>Each part starts from this dictionary.</p>', [
      ['What does <code>print(len(marks))</code> show?', '3', '6', '2', 'An error', 'len() of a dictionary counts its keys.'],
      ['After <code>marks["Ravi"] += 4</code>, what does <code>print(marks["Ravi"])</code> show?', '95', '91', '4', 'An error', 'The value for "Ravi" goes from 91 to 95.'],
      ['Which statement adds Arun with 66 marks?', 'marks["Arun"] = 66', 'marks.add("Arun", 66)', 'marks.append("Arun", 66)', 'marks.insert("Arun", 66)', 'Assigning to a new key adds it. Dictionaries have no add, append or insert.'],
      ['What does this print?<pre class="code">for k in marks:\n    if marks[k] &gt; 80:\n        print(k, end=" ")</pre>', 'Ravi Meena', 'Asha Ravi Meena', 'Ravi', 'Meena', 'Ravi (91) and Meena (85) are above 80; keys come out in insertion order.']]);
  C(104, 'modes', 'File modes', 'A notes file',
    '<p>A student keeps revision notes in a text file <code>notes.txt</code> and writes a small Python program to add notes, read them back and start reading again from the top.</p>', [
      ['To add new lines at the end without erasing the old notes, open the file in mode', '"a"', '"w"', '"r"', '"x"', '"w" would erase the file; "a" appends.'],
      ['Which call returns all the lines of the file as a list of strings?', 'f.readlines()', 'f.read()', 'f.readline()', 'f.lines()', 'read() gives one string; readline() gives one line.'],
      ['The main advantage of <code>with open("notes.txt") as f:</code> is that', 'the file is closed automatically', 'the file is read faster', 'the file is encrypted', 'a backup copy is made', 'The with block closes the file even if an error occurs.'],
      ['What does <code>f.seek(0)</code> do?', 'Moves the file pointer to the start of the file', 'Deletes the file', 'Reads the first character', 'Closes the file', 'seek(0) puts the pointer back at byte 0.']]);
  C(105, 'pickle', 'Pickle', 'Saving student records',
    '<p>A school saves student records as Python dictionaries in a binary file <code>students.dat</code> using the pickle module. Records are added one at a time with <code>pickle.dump()</code> and read back with <code>pickle.load()</code>.</p>', [
      ['To write records with <code>pickle.dump()</code> into a new file, open it in mode', '"wb"', '"w"', '"rb"', '"r"', 'pickle writes bytes, so the file must be opened in binary write mode.'],
      ['To read all the records until the end of the file, the program should', 'call pickle.load() in a loop and stop on EOFError', 'call pickle.load() once', 'use readline() in a loop', 'check whether load() returns None', 'pickle.load() raises EOFError when there are no more records.'],
      ['<code>pickle.load(f)</code> returns', 'the next Python object stored in the file', 'a string of bytes', 'one line of text', 'the number of bytes read', 'It rebuilds the object that dump() saved, here a dictionary.'],
      ['To change one record in place, the file is best opened in mode', '"rb+"', '"wb"', '"ab"', '"r"', '"rb+" lets the program read, seek back and overwrite.']]);
  C(107, 'stack-use', 'Uses of a stack', 'The undo button',
    '<p>A text editor keeps every action on a stack so that Undo can reverse the most recent one first. The stack is a Python list: <code>append()</code> pushes an item and <code>pop()</code> removes the top item.</p>', [
      ['A stack follows the order', 'Last In, First Out (LIFO)', 'First In, First Out (FIFO)', 'random order', 'sorted order', 'The newest action is undone first.'],
      ['Starting empty, the editor pushes 10, 20 and 30, pops once, then pushes 40. The top of the stack is', '40', '30', '20', '10', 'After the pop the stack is [10, 20]; pushing 40 makes it the top.'],
      ['Trying to pop from an empty stack is called', 'underflow', 'overflow', 'peek', 'push', 'Underflow means there is nothing to remove.'],
      ['Which task is another natural use of a stack?', 'Reversing a string', 'Serving customers in the order they arrive', 'Printing jobs in the order they were sent', 'Sorting a list of marks', 'Pushing characters then popping them gives the reverse order. The others are queue jobs or sorting.']]);
  C(108, 'case', 'Network case study', 'Wiring a school campus',
    '<p>A school has four blocks with these computers: Admin 120, Science 40, Library 20, Hostel 15. Distances: Admin to Science 80 m, Admin to Library 60 m, Admin to Hostel 150 m, Science to Library 50 m, Library to Hostel 110 m. The head office is in Delhi, about 2000 km away. Cables carry a clean signal for about 100 m.</p>', [
      ['The best block to place the server is', 'Admin', 'Science', 'Library', 'Hostel', 'Place the server where most computers are, to keep most traffic local.'],
      ['The device used to connect the computers inside each block is a', 'switch', 'modem', 'repeater', 'gateway', 'A switch joins computers in a LAN and sends data only to the right port.'],
      ['In a star layout with Admin at the centre, a repeater is needed between', 'Admin and Hostel', 'Admin and Library', 'Admin and Science', 'nowhere', 'Only the 150 m Admin to Hostel link is over 100 m.'],
      ['The network joining the school and the Delhi head office is a', 'WAN', 'LAN', 'PAN', 'MAN', 'A network across cities and 2000 km is a wide area network.']]);
  C(111, 'group', 'GROUP BY and HAVING', 'Staff salaries',
    '<p>Table EMP:</p><pre class="code">EID  NAME    DEPT   SALARY\n1    Anu     HR     40000\n2    Bala    IT     55000\n3    Chitra  IT     62000\n4    Dev     Sales  38000\n5    Esha    HR     45000</pre>', [
      ['What does <code>SELECT COUNT(*) FROM EMP WHERE SALARY &gt; 40000;</code> return?', '3', '4', '2', '5', 'Bala, Chitra and Esha earn more than 40000; Anu earns exactly 40000.'],
      ['What does <code>SELECT DEPT, AVG(SALARY) FROM EMP GROUP BY DEPT HAVING COUNT(*) &gt; 1;</code> return?', 'HR 42500 and IT 58500', 'HR 42500, IT 58500 and Sales 38000', 'IT 58500 only', 'HR 85000 and IT 117000', 'Sales has only one row, so HAVING removes it. The averages are 42500 and 58500.'],
      ['Which condition finds names that start with C?', 'NAME LIKE \'C%\'', 'NAME = \'C%\'', 'NAME LIKE \'C_\'', 'NAME LIKE \'%C\'', '% matches any number of characters after C.'],
      ['Which command raises every IT salary by 10%?', 'UPDATE EMP SET SALARY = SALARY * 1.1 WHERE DEPT = \'IT\';', 'ALTER TABLE EMP SET SALARY = SALARY * 1.1;', 'MODIFY EMP SALARY = SALARY * 1.1;', 'INSERT INTO EMP SALARY * 1.1;', 'UPDATE changes data in rows; ALTER changes the table structure.']]);
  C(112, 'equi', 'Equi-join', 'Students and clubs',
    '<p>Two tables:</p><pre class="code">STUDENT                 CLUB\nRNO  NAME   CLUB_ID     CLUB_ID  CNAME\n1    Ira    C1          C1       Robotics\n2    Kabir  C2          C2       Quiz\n3    Leela  C1          C3       Music\n4    Mohan  C3</pre>', [
      ['How many rows does <code>SELECT * FROM STUDENT, CLUB;</code> return?', '12', '7', '4', '3', 'A Cartesian product gives 4 × 3 = 12 rows.'],
      ['What is the degree of that Cartesian product?', '5', '12', '6', '3', 'Degree is the number of columns: 3 + 2 = 5.'],
      ['How many rows does this return?<pre class="code">SELECT NAME, CNAME FROM STUDENT S, CLUB C\nWHERE S.CLUB_ID = C.CLUB_ID;</pre>', '4', '12', '3', '2', 'Each student matches exactly one club, so the equi-join gives 4 rows.'],
      ['Which students does the join list for Robotics?', 'Ira and Leela', 'Ira only', 'Kabir and Mohan', 'Leela and Mohan', 'Both Ira and Leela have CLUB_ID C1.']]);
  C(113, 'cursor', 'Cursor methods', 'A Python program for the library database',
    '<p>A library program connects to MySQL with <code>mysql.connector</code>, creates a cursor, adds new books and lists the books on loan.</p><pre class="code">import mysql.connector as m\ncon = m.connect(host="localhost", user="lib", passwd="****", database="library")\ncur = con.cursor()</pre>', [
      ['Which call runs an SQL statement?', 'cur.execute(query)', 'con.run(query)', 'cur.query(query)', 'm.execute(query)', 'Statements are run through the cursor\'s execute() method.'],
      ['After an INSERT, which call saves the change to the database?', 'con.commit()', 'cur.save()', 'con.close()', 'cur.fetchall()', 'Changes stay pending until the connection commits them.'],
      ['<code>cur.fetchall()</code> returns', 'a list of tuples, one tuple per row', 'one tuple', 'a dictionary', 'the number of rows', 'Each row comes back as a tuple inside a list.'],
      ['After <code>cur.fetchall()</code> on a SELECT, <code>cur.rowcount</code> gives', 'the number of rows fetched', 'the number of columns', 'always 0', 'an error', 'rowcount counts the rows the cursor has returned.']]);
})(typeof window !== 'undefined' ? window : globalThis);
