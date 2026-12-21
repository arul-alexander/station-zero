/* Board exam focus for CBSE Class 12 (2026-27).
   rel: how often a topic is examined in the board paper. H = asked most years, M = asked in some years,
   L = rarely asked or low marks. These are estimates from the syllabus unit marks and the question patterns
   that recur in recent board and CBSE sample papers. They are not a count of past paper questions.
   focus: per chapter guidance: unit marks, how the chapter is asked, what to be able to do, where marks are lost. */
(function () {
  const rel = {};
  const set = (ch, level, leaves) => leaves.split(' ').forEach(l => { rel[ch + ':' + l] = level; });

  /* ---------- Maths (041) ---------- */
  set(301, 'H', 'relation-types function-types'); set(301, 'M', 'equivalence'); set(301, 'L', 'counting');
  set(302, 'H', 'principal-value properties'); set(302, 'M', 'domain-range');
  set(303, 'H', 'operations transpose'); set(303, 'L', 'equality');
  set(304, 'H', 'inverse linear-system'); set(304, 'M', 'value properties'); set(304, 'L', 'area');
  set(305, 'H', 'continuity chain implicit log-diff parametric'); set(305, 'M', 'product-quotient second-derivative inverse-trig-derivative');
  set(306, 'H', 'increasing maxima-minima'); set(306, 'M', 'rate absolute-extrema');
  set(307, 'H', 'substitution parts partial-fractions definite properties'); set(307, 'M', 'standard special');
  set(308, 'H', 'area-curve');
  set(309, 'H', 'separable homogeneous linear'); set(309, 'M', 'order-degree');
  set(310, 'H', 'dot cross'); set(310, 'M', 'basics');
  set(311, 'H', 'line angle shortest-distance'); set(311, 'M', 'direction');
  set(312, 'H', 'corner-point');
  set(313, 'H', 'conditional bayes'); set(313, 'M', 'independent random-variable');

  /* ---------- Physics ---------- */
  set(1, 'H', 'dipole-field dipole-torque gauss gauss-apps'); set(1, 'M', 'coulomb inverse-square field-point field-direction field-lines'); set(1, 'L', 'quantisation');
  set(2, 'H', 'potential equipotential capacitance dielectric cap-energy cap-combination'); set(2, 'M', 'potential-energy conductors');
  set(3, 'H', 'drift resistivity emf-internal bridge kirchhoff'); set(3, 'M', 'resistor-combination power');
  set(4, 'H', 'b-loop charge-in-b force-wire galvanometer'); set(4, 'M', 'b-wire b-solenoid loop-torque');
  set(5, 'H', 'materials'); set(5, 'M', 'magnet-torque'); set(5, 'L', 'magnet-field');
  set(6, 'H', 'faraday motional inductance lenz'); set(6, 'M', 'generator');
  set(7, 'H', 'lcr resonance ac-power transformer'); set(7, 'M', 'rms reactance phasor');
  set(8, 'H', 'spectrum displacement'); set(8, 'M', 'em-basics');
  set(9, 'H', 'lens tir lensmaker prism instruments'); set(9, 'M', 'mirror lens-power refraction');
  set(10, 'H', 'ydse interference diffraction huygens'); set(10, 'L', 'polarisation');
  set(11, 'H', 'photoelectric debroglie'); set(11, 'M', 'photon');
  set(12, 'H', 'bohr-energy spectra bohr-postulates'); set(12, 'M', 'bohr-radius rutherford');
  set(13, 'H', 'binding'); set(13, 'M', 'nuclear-size nuclear-force fission-fusion');
  set(14, 'H', 'doping junction rectifier bands'); set(14, 'M', 'carriers');

  /* ---------- Computer Science (083) ---------- */
  set(101, 'H', 'slicing str-methods list-methods dict operators random'); set(101, 'M', 'str-loop list-alias list-loop mutability loops');
  set(102, 'H', 'default-args scope calls define func-errors'); set(102, 'M', 'keyword-args mutable-args return str-func'); set(102, 'L', 'func-types');
  set(103, 'H', 'try-flow'); set(103, 'M', 'except-match exc-names'); set(103, 'L', 'raise');
  set(104, 'H', 'readline line-loop words modes'); set(104, 'M', 'read seek write open text-ideas');
  set(105, 'H', 'pickle eof-loop update'); set(105, 'M', 'bin-modes pickle-ideas');
  set(106, 'H', 'writer reader search'); set(106, 'M', 'csv-ideas');
  set(107, 'H', 'push-pop stack-func'); set(107, 'M', 'stack-use stack-ideas');
  set(108, 'H', 'devices device-compare topology protocols fullforms case'); set(108, 'M', 'switching terms address wired wireless net-types web'); set(108, 'L', 'evolution');
  set(109, 'H', 'degree keys foreign ddl-dml'); set(109, 'M', 'terms cartesian'); set(109, 'L', 'dbms');
  set(110, 'H', 'constraints update delete alter'); set(110, 'M', 'types insert commands');
  set(111, 'H', 'where like order aggregate group having write'); set(111, 'M', 'logic between-in null distinct sql-errors');
  set(112, 'H', 'equi natural join-write'); set(112, 'M', 'product join-on join-group join-ideas');
  set(113, 'H', 'fetch commit connect cursor'); set(113, 'M', 'rows params');

  /* ---------- Chemistry ---------- */
  set(201, 'H', 'raoult deviation elevation depression osmotic vanthoff henry'); set(201, 'M', 'molarity molality mole-fraction rlvp colligative');
  set(202, 'H', 'nernst gibbs conductance kohlrausch cell-emf'); set(202, 'M', 'cell-rep faraday electrolysis batteries corrosion');
  set(203, 'H', 'first-order half-life arrhenius order rate-expr'); set(203, 'M', 'zero-pseudo collision');
  set(204, 'H', 'magnetic oxidation-states e-values kmno4 k2cr2o7 contraction properties'); set(204, 'M', 'config colour f-block');
  set(205, 'H', 'nomenclature isomerism vbt cft'); set(205, 'M', 'werner terms oxidation-number colour-cft'); set(205, 'L', 'applications');
  set(206, 'H', 'sn named haloarenes'); set(206, 'M', 'classify preparation elimination ambident physical optical'); set(206, 'L', 'polyhalogen');
  set(207, 'H', 'acidity williamson ether-cleavage phenol-reactions identify'); set(207, 'M', 'prep-alcohol lucas oxidation dehydration phenol-prep physical');
  set(208, 'H', 'tests aldol cannizzaro addition acidity reduction prep'); set(208, 'M', 'acid-reactions acid-prep physical');
  set(209, 'H', 'basicity tests diazonium coupling prep'); set(209, 'M', 'classify nitrous aniline-reactions physical');
  set(210, 'H', 'glucose reducing amino-acids protein-structure denaturation nucleic'); set(210, 'M', 'carb-class polysaccharides peptide enzymes vitamins'); set(210, 'L', 'hormones');

  const focus = {
    1: { marks: 'Unit I and II together (Chapters 1 to 3): 16 of 70 marks.',
      asked: 'One or two MCQs, a 2 or 3 mark numerical, and often a 5 mark question built on a Gauss derivation or the dipole.',
      must: ['Derive the field of an infinite line, an infinite plane sheet and a thin spherical shell from Gauss\'s law.', 'Derive the dipole field on the axial and equatorial line, and the torque on a dipole in a uniform field.', 'Draw field lines for a single charge, a dipole and two like charges.', 'Solve superposition numericals with two or three point charges.'],
      lose: 'Missing the Gaussian surface diagram, dropping the direction of a vector answer, and using cm without converting to m.' },
    2: { marks: 'Unit I and II together (Chapters 1 to 3): 16 of 70 marks.',
      asked: 'Capacitor numericals appear almost every year, usually 2 or 3 marks, with a derivation in the 5 mark slot in some years.',
      must: ['Derive the capacitance of a parallel plate capacitor, with and without a dielectric slab.', 'Derive the energy stored in a capacitor and the energy density.', 'Handle series and parallel networks, and the battery connected versus disconnected cases.', 'State the properties of equipotential surfaces and sketch them.'],
      lose: 'Mixing up what stays constant: charge when the battery is removed, potential when it stays connected.' },
    3: { marks: 'Unit I and II together (Chapters 1 to 3): 16 of 70 marks.',
      asked: 'A Kirchhoff or cell numerical for 3 marks, drift velocity theory for 2 or 3 marks, and MCQs on resistivity and temperature.',
      must: ['Derive I = neAv_d and the expression for resistivity in terms of relaxation time.', 'Apply Kirchhoff\'s rules to a two loop circuit with a clear sign convention.', 'Derive the Wheatstone bridge balance condition.', 'Solve cells in series and parallel with internal resistance.'],
      lose: 'Sign errors in loop equations and forgetting internal resistance in the terminal voltage.' },
    4: { marks: 'Unit III and IV together (Chapters 4 to 7): 17 of 70 marks.',
      asked: 'A derivation (circular loop axis field, force between parallel wires, or torque on a loop) for 3 or 5 marks, plus MCQs on the motion of a charge.',
      must: ['Derive the field on the axis of a circular current loop from the Biot-Savart law.', 'Use Ampere\'s law for a straight wire and a solenoid.', 'Derive the radius and period of a charge moving in a magnetic field.', 'Convert a galvanometer to an ammeter and a voltmeter, with the working.'],
      lose: 'Wrong direction from the right hand rule, and mixing shunt (parallel, small) with series resistance (large).' },
    5: { marks: 'Unit III and IV together (Chapters 4 to 7): 17 of 70 marks.',
      asked: 'Mostly 1 and 2 mark questions on dia, para and ferromagnetic materials. Low marks, quick to secure.',
      must: ['Compare dia, para and ferromagnetic materials: susceptibility, permeability, behaviour in a field, examples.', 'Treat a bar magnet as an equivalent solenoid and write the torque and potential energy in a field.', 'Draw the field lines of a bar magnet and explain why they form closed loops.'],
      lose: 'Confusing the signs of susceptibility for the three classes of materials.' },
    6: { marks: 'Unit III and IV together (Chapters 4 to 7): 17 of 70 marks.',
      asked: 'Lenz\'s law direction questions as MCQs or 2 marks, motional emf and self or mutual inductance derivations for 3 marks.',
      must: ['State Faraday\'s and Lenz\'s laws and predict the direction of induced current.', 'Derive motional emf for a rod moving in a field.', 'Derive the self inductance of a solenoid and the mutual inductance of two coaxial solenoids.', 'Explain the AC generator with its emf expression.'],
      lose: 'Giving the size of the emf without its direction or polarity.' },
    7: { marks: 'Unit III and IV together (Chapters 4 to 7): 17 of 70 marks.',
      asked: 'An LCR series question (impedance, phase, resonance, power factor) is close to certain, often as the 5 mark or the case based question. Transformer theory for 2 or 3 marks.',
      must: ['Draw the phasor diagram of a series LCR circuit and derive the impedance and phase angle.', 'Find the resonant frequency and state what happens to current and impedance at resonance.', 'Derive average power and explain power factor and wattless current.', 'Explain the transformer: principle, turns ratio, and the energy losses.'],
      lose: 'Using peak values where rms is asked, and forgetting that power is used only in the resistor.' },
    8: { marks: 'Unit V and VI together (Chapters 8 to 10): 18 of 70 marks.',
      asked: 'One or two short questions: displacement current, ordering the spectrum, uses of each region.',
      must: ['Explain displacement current and state the Ampere-Maxwell law.', 'Order the EM spectrum by wavelength or frequency and give one use and one source for each part.', 'State the properties of EM waves and relate E0, B0 and c.'],
      lose: 'Ordering the spectrum the wrong way round and mixing up the uses of infrared, ultraviolet and X rays.' },
    9: { marks: 'Unit V and VI together (Chapters 8 to 10): 18 of 70 marks.',
      asked: 'The highest scoring optics chapter. A ray diagram of an instrument or a derivation (lens maker, prism, refraction at a spherical surface) for 3 or 5 marks, plus a lens numerical.',
      must: ['Derive refraction at a spherical surface and the lens maker\'s formula.', 'Derive the prism formula and draw the i versus deviation graph.', 'Draw ray diagrams of the compound microscope and the astronomical telescope with magnifying power.', 'Solve lens and mirror numericals with the Cartesian sign convention.', 'State the conditions for total internal reflection and its uses.'],
      lose: 'Sign convention slips, and ray diagrams without arrows or labels.' },
    10: { marks: 'Unit V and VI together (Chapters 8 to 10): 18 of 70 marks.',
      asked: 'Young\'s double slit fringe width numericals and theory nearly every year, Huygens constructions for 2 or 3 marks, single slit diffraction for 2 or 3 marks.',
      must: ['Use Huygens\' principle to prove the laws of reflection and refraction.', 'Derive the conditions for bright and dark fringes and the fringe width in the double slit experiment.', 'Describe single slit diffraction and the width of the central maximum.', 'State the conditions for sustained interference and what coherent sources are.'],
      lose: 'Confusing the interference and diffraction patterns, and unit slips between mm, nm and m.' },
    11: { marks: 'Unit VII and VIII together (Chapters 11 to 13): 12 of 70 marks.',
      asked: 'Photoelectric graphs and Einstein\'s equation almost every year, and a de Broglie wavelength numerical.',
      must: ['Write Einstein\'s photoelectric equation and explain threshold frequency and stopping potential.', 'Draw and read the graphs: current versus intensity, current versus potential, stopping potential versus frequency.', 'Find the de Broglie wavelength of a particle and of an electron accelerated through V volts.'],
      lose: 'Saying that intensity changes the stopping potential, and mixing eV with joule.' },
    12: { marks: 'Unit VII and VIII together (Chapters 11 to 13): 12 of 70 marks.',
      asked: 'Bohr model postulates and energy levels for 2 or 3 marks, and a spectral line numerical.',
      must: ['State Bohr\'s postulates and derive the radius of the nth orbit.', 'Use E = -13.6/n² eV to find transition energies and wavelengths.', 'Name the spectral series and the region each lies in.', 'Describe the alpha scattering experiment and its conclusions.'],
      lose: 'Dropping the negative sign of the energy and reversing n1 and n2 in the series formula.' },
    13: { marks: 'Unit VII and VIII together (Chapters 11 to 13): 12 of 70 marks.',
      asked: 'The binding energy per nucleon curve and mass defect numericals, and short questions on nuclear force. Radioactivity is not in the 2026-27 syllabus.',
      must: ['Calculate mass defect and binding energy in MeV.', 'Draw the binding energy per nucleon curve and use it to explain fission and fusion.', 'State the properties of the nuclear force and sketch the potential energy graph.', 'Use R = R0 A^(1/3) and explain why nuclear density is constant.'],
      lose: 'Using atomic mass units without converting with 931.5 MeV, and revising decay law topics that are no longer examined.' },
    14: { marks: 'Unit IX (Chapter 14): 7 of 70 marks.',
      asked: 'Seven marks from a short chapter: p-n junction characteristics, rectifier circuits, energy band diagrams. Often the case based question.',
      must: ['Draw energy band diagrams for conductors, insulators and semiconductors, and for n type and p type.', 'Explain how the depletion region and the barrier potential form.', 'Draw the forward and reverse bias circuits and the I-V characteristic.', 'Draw half wave and full wave rectifier circuits with input and output waveforms.'],
      lose: 'Circuit diagrams with the diode or battery the wrong way round, and unlabelled waveforms.' },

    101: { marks: 'Unit 1, Computational Thinking and Programming: 40 of 70 marks across Chapters 1 to 7.',
      asked: 'Several 1 mark questions (valid identifiers, operators, output of an expression) and 2 mark output or error correction questions on strings, lists and dictionaries.',
      must: ['Predict the output of slicing with negative indexes and steps.', 'Know what each string, list and dictionary method returns, and which ones change the object in place.', 'Evaluate expressions using operator precedence, including //, %, ** and not, and, or.', 'Find the possible outputs of a random.randint or randrange program and the minimum and maximum values.'],
      lose: 'Treating strings and tuples as changeable, and forgetting that the stop index of a slice or range is excluded.' },
    102: { marks: 'Unit 1, Computational Thinking and Programming: 40 of 70 marks across Chapters 1 to 7.',
      asked: 'An output question with default arguments or global variables for 2 or 3 marks, an error correction question for 2 marks, and writing a function for 3 marks.',
      must: ['Trace calls with positional, keyword and default arguments.', 'Tell local from global variables and use the global keyword correctly.', 'Rewrite a program after correcting syntax and logical errors, underlining each correction.', 'Write a function that takes a list or string and returns or displays a result.'],
      lose: 'Not underlining corrections, and forgetting that a function without return gives None.' },
    103: { marks: 'Unit 1, Computational Thinking and Programming: 40 of 70 marks across Chapters 1 to 7.',
      asked: 'Usually a 1 mark question on which block runs or which exception is raised, and a 2 mark question on try, except, finally.',
      must: ['Say which of try, except, else and finally run for a given input.', 'Name the exception raised by common errors: ZeroDivisionError, ValueError, TypeError, IndexError, KeyError, NameError.', 'Write a try block that handles one or two named exceptions.'],
      lose: 'Forgetting that finally always runs and that else runs only when no exception is raised.' },
    104: { marks: 'Unit 1, Computational Thinking and Programming: 40 of 70 marks across Chapters 1 to 7.',
      asked: 'A 3 mark question to write a function that reads a text file and counts or displays lines, words or characters. One MCQ on file modes or seek and tell.',
      must: ['Write functions that count words, lines starting with a letter, or occurrences of a word.', 'Tell read(), readline() and readlines() apart by what they return.', 'Know each file mode: r, w, a, r+, w+, a+, and which ones erase the file.', 'Use with open(...) or close the file.'],
      lose: 'Forgetting split() for words, not stripping the newline, and opening in w mode when the task is to add.' },
    105: { marks: 'Unit 1, Computational Thinking and Programming: 40 of 70 marks across Chapters 1 to 7.',
      asked: 'A 4 or 5 mark question to write functions that add, search, count or update records in a binary file with pickle.',
      must: ['Write records with pickle.dump() and read them back with pickle.load().', 'Read all records with a while True loop inside try and except EOFError.', 'Update a record: load, change, then write back.', 'Open with the right mode: rb, wb, ab, rb+.'],
      lose: 'Leaving out import pickle, using text modes, and missing the EOFError handling.' },
    106: { marks: 'Unit 1, Computational Thinking and Programming: 40 of 70 marks across Chapters 1 to 7.',
      asked: 'A 4 mark question to write functions that add rows to a CSV file and then read, search or count them.',
      must: ['Create csv.writer and use writerow() and writerows().', 'Read with csv.reader and loop over the rows, remembering every value is a string.', 'Skip the header row and convert numbers with int() or float() before comparing.', 'Open the file with newline=\'\' when writing.'],
      lose: 'Comparing a string from the file with a number, and leaving out import csv.' },
    107: { marks: 'Unit 1, Computational Thinking and Programming: 40 of 70 marks across Chapters 1 to 7.',
      asked: 'A 3 mark question to write push and pop functions on a list based stack, often with a condition on what gets pushed.',
      must: ['Write push with append() and pop with pop(), checking for an empty stack first.', 'Display the stack from the top downwards.', 'Push only the items that meet a condition from a list or dictionary.', 'Explain LIFO, overflow and underflow.'],
      lose: 'Popping without the empty check, and displaying the stack from the bottom.' },
    108: { marks: 'Unit 2, Computer Networks: 10 of 70 marks.',
      asked: 'A 5 mark case study on a campus network (cable layout, server location, hub or switch, repeater, type of network), plus full forms and a 2 mark comparison.',
      must: ['Solve the case study: server goes in the building with the most computers, repeater where a cable run is over 100 m, switch or hub in every building.', 'Give full forms: HTTP, HTTPS, FTP, SMTP, POP3, TCP/IP, PPP, VoIP, URL, WWW, LAN, MAN, WAN, XML, HTML.', 'Compare hub with switch, router with gateway, and the star, bus and tree topologies.', 'State what each protocol is for.'],
      lose: 'Giving a layout with no reason for the server location, and loose full forms.' },
    109: { marks: 'Unit 3, Database Management: 20 of 70 marks across Chapters 9 to 13.',
      asked: 'One or two 1 mark questions on degree, cardinality and keys, and a 2 mark question telling keys or command categories apart.',
      must: ['Find the degree (columns) and cardinality (rows) of a table, also after rows or columns are added.', 'Tell primary, candidate, alternate and foreign keys apart with an example.', 'Sort commands into DDL and DML.'],
      lose: 'Swapping degree and cardinality.' },
    110: { marks: 'Unit 3, Database Management: 20 of 70 marks across Chapters 9 to 13.',
      asked: 'Commands to write for 1 or 2 marks each: add a column or a primary key, change a value, delete rows, remove a table.',
      must: ['Write ALTER TABLE to add, modify or drop a column and to add or drop a primary key.', 'Write UPDATE ... SET ... WHERE and DELETE FROM ... WHERE.', 'Tell DELETE from DROP, and ALTER from UPDATE.', 'Use the constraints: PRIMARY KEY, NOT NULL, UNIQUE, DEFAULT.'],
      lose: 'Leaving out WHERE in UPDATE or DELETE, and writing ALTER where UPDATE is needed.' },
    111: { marks: 'Unit 3, Database Management: 20 of 70 marks across Chapters 9 to 13.',
      asked: 'The core of the SQL marks: write four queries on a given table for 4 marks, or give the output of four queries for 4 marks.',
      must: ['Write queries with WHERE, LIKE patterns (% and _), BETWEEN, IN and IS NULL.', 'Sort with ORDER BY ... DESC.', 'Use COUNT, SUM, AVG, MAX and MIN, and know that they skip NULL.', 'Group with GROUP BY and filter groups with HAVING.'],
      lose: 'Using WHERE where HAVING is needed, = NULL in place of IS NULL, and COUNT(*) versus COUNT(column).' },
    112: { marks: 'Unit 3, Database Management: 20 of 70 marks across Chapters 9 to 13.',
      asked: 'One or two of the query parts use two tables: an equi-join or natural join, and a question on the rows and columns of a Cartesian product.',
      must: ['Write an equi-join with the join condition and a table prefix on the common column.', 'Write the same query with NATURAL JOIN.', 'Find the degree and cardinality of a Cartesian product.'],
      lose: 'Leaving out the join condition, which gives a Cartesian product.' },
    113: { marks: 'Unit 3, Database Management: 20 of 70 marks across Chapters 9 to 13.',
      asked: 'A 4 or 5 mark question: complete or write a program that connects to MySQL and inserts, updates or displays records.',
      must: ['Write the fixed steps: import mysql.connector, connect(host, user, passwd, database), cursor(), execute(), then fetch or commit(), close().', 'Tell fetchone(), fetchmany(n) and fetchall() apart, and use rowcount.', 'Pass values into a query with %s or format().', 'Call commit() after INSERT, UPDATE or DELETE.'],
      lose: 'Forgetting commit() after a change, and calling execute() on the connection in place of the cursor.' },
    301: { marks: 'Unit I, Relations and Functions: 8 of 80 marks with Chapter 2 (about 4 here).',
      asked: 'A 1 mark MCQ on the type of a relation or function, and often a 2 or 3 mark proof that a relation is an equivalence relation or that a function is one-one and onto.',
      must: ['Prove reflexive, symmetric and transitive in turn, with a counter example when a property fails.', 'Prove one-one with f(x₁) = f(x₂) ⇒ x₁ = x₂, and onto by solving y = f(x) inside the domain.', 'Write an equivalence class such as [1] for congruence modulo n.', 'Count relations and functions between finite sets.'],
      lose: 'Testing one-one with an example in place of the general x₁, x₂ proof, and ignoring the codomain when deciding onto.' },
    302: { marks: 'Unit I, Inverse Trigonometric Functions: 8 of 80 marks with Chapter 1 (about 4 here).',
      asked: 'A 1 mark principal value MCQ and a 2 mark evaluation that combines principal values, often with sin⁻¹(sin x) for x outside the branch.',
      must: ['Know the six principal value branches by heart.', 'Evaluate sums such as tan⁻¹(1) + cos⁻¹(−½).', 'Simplify sin⁻¹(sin θ) and cos⁻¹(cos θ) when θ is outside the branch.', 'Find the domain of an expression such as sin⁻¹(2x − 1).'],
      lose: 'Giving an angle outside the branch, especially negative angles for cos⁻¹ and cot⁻¹.' },
    303: { marks: 'Unit II, Algebra: 10 of 80 marks with Chapter 4 (about 5 here).',
      asked: 'MCQs on order, transpose and types of matrices, plus a 2 or 3 mark question on matrix products or writing a matrix as symmetric plus skew-symmetric.',
      must: ['Multiply matrices and check the orders first.', 'Use (AB)ᵀ = BᵀAᵀ.', 'Split a square matrix into symmetric and skew-symmetric parts.', 'Show that a given matrix satisfies an equation such as A² − 5A + 7I = O.'],
      lose: 'Assuming AB = BA, and arithmetic slips in products of 3 × 3 matrices.' },
    304: { marks: 'Unit II, Algebra: 10 of 80 marks with Chapter 3 (about 5 here).',
      asked: 'A 5 mark question solving three equations by the matrix method almost every year, plus MCQs on |kA|, |adj A| and invertibility.',
      must: ['Find adj A and A⁻¹ for a 3 × 3 matrix.', 'Solve AX = B with X = A⁻¹B and verify.', 'Use |kA| = kⁿ|A| and |adj A| = |A|ⁿ⁻¹.', 'Find the area of a triangle with a determinant.'],
      lose: 'Forgetting to transpose the cofactor matrix, and computing BA⁻¹ in place of A⁻¹B.' },
    305: { marks: 'Unit III, Calculus: 35 of 80 marks across Chapters 5 to 9 (about 8 here).',
      asked: 'A 3 mark continuity question (find k), and 2 or 3 mark derivatives by the chain rule, implicit, logarithmic and parametric differentiation, often with a second derivative.',
      must: ['Find k so that a piecewise function is continuous.', 'Differentiate implicitly and by taking logs for xˣ type functions.', 'Find dy/dx and d²y/dx² for parametric equations.', 'Show that y satisfies a given second order relation.'],
      lose: 'Dropping the inner derivative in the chain rule, and treating a variable power like a constant power.' },
    306: { marks: 'Unit III, Calculus: about 6 of the 35 calculus marks.',
      asked: 'Rate of change, increasing and decreasing intervals, and a 5 mark maxima or minima word problem (often a case study).',
      must: ['Find intervals where f is increasing or decreasing from the sign of f′.', 'Use the second derivative test and state the maximum or minimum value.', 'Set up and solve an optimisation problem in one variable.', 'Find a rate with dA/dt = (dA/dr)(dr/dt).'],
      lose: 'Giving x where the value of f is asked, and not checking the second derivative.' },
    307: { marks: 'Unit III, Calculus: the largest single chapter, about 10 of the 35 calculus marks.',
      asked: 'Several 2 or 3 mark integrals (substitution, parts, partial fractions) and a definite integral using a property, often for 5 marks.',
      must: ['Choose between substitution, parts (ILATE) and partial fractions.', 'Use the special integrals of quadratics after completing the square.', 'Use ∫₀ᵃ f(x)dx = ∫₀ᵃ f(a − x)dx and the odd and even rules.', 'Evaluate integrals of |x − c| by splitting the range.'],
      lose: 'Forgetting + C, not changing the limits after a substitution, and sign slips in parts.' },
    308: { marks: 'Unit III, Calculus: about 5 of the 35 calculus marks.',
      asked: 'A 3 or 5 mark area under a parabola, circle, ellipse or line, with the sketch.',
      must: ['Sketch the curve and shade the region.', 'Write the area as ∫ y dx or ∫ x dy with the right limits.', 'Use symmetry to double a half region.', 'Recall ∫√(a² − x²) dx for circle and ellipse areas.'],
      lose: 'Skipping the sketch, and counting area below the x-axis as negative.' },
    309: { marks: 'Unit III, Calculus: about 6 of the 35 calculus marks.',
      asked: 'A 1 mark order and degree question and a 3 or 5 mark solution of a homogeneous or linear differential equation, sometimes with a particular solution.',
      must: ['Find order and degree, and know when the degree is not defined.', 'Solve variable separable and homogeneous equations (y = vx).', 'Solve dy/dx + Py = Q with the integrating factor e^∫P dx.', 'Use an initial condition to find the particular solution.'],
      lose: 'Getting the integrating factor wrong by the sign of P, and forgetting the constant before applying the condition.' },
    310: { marks: 'Unit IV, Vectors and 3D: 14 of 80 marks with Chapter 11 (about 7 here).',
      asked: 'MCQs on dot and cross products and a 2 or 3 mark question on projection, angle or area with the cross product.',
      must: ['Find a unit vector and the angle between two vectors.', 'Find the projection of one vector on another.', 'Find a × b and the area of a triangle or parallelogram.', 'Use a · b = 0 for perpendicular vectors.'],
      lose: 'The sign of the ĵ term in the cross product, and dividing by the wrong magnitude for a projection.' },
    311: { marks: 'Unit IV, Vectors and 3D: 14 of 80 marks with Chapter 10 (about 7 here).',
      asked: 'Direction cosines, the angle between two lines, and a 5 mark shortest distance between skew lines or foot of a perpendicular.',
      must: ['Write the vector and Cartesian equations of a line.', 'Find the angle between lines and test for perpendicular and parallel lines.', 'Find the shortest distance between skew or parallel lines.', 'Turn direction ratios into direction cosines.'],
      lose: 'Using points in place of direction ratios, and dividing by |b₁||b₂| in the shortest distance.' },
    312: { marks: 'Unit V, Linear Programming: 5 of 80 marks.',
      asked: 'A 1 mark MCQ on corner points and a 3 or 5 mark graphical solution with the corner point method.',
      must: ['Draw the constraint lines and shade the feasible region.', 'Find every corner point by solving pairs of equations.', 'Evaluate Z at each corner and state the optimum.', 'Handle an unbounded region with the half plane check.'],
      lose: 'Missing a corner point, and shading the wrong side of a line.' },
    313: { marks: 'Unit VI, Probability: 8 of 80 marks.',
      asked: 'Conditional probability and independent events for 2 or 3 marks, and total probability or Bayes\' theorem as a 5 mark question or a case study.',
      must: ['Use P(A|B) = P(A ∩ B)/P(B) and count inside the given event.', 'Test and use independence.', 'Draw a tree and apply total probability and Bayes\' theorem.', 'Say clearly which events split the sample space before using Bayes\' theorem.'],
      lose: 'Confusing independent with mutually exclusive events, and dividing by the wrong total in Bayes.' },
    201: { marks: 'Unit 1, Solutions: 7 of 70 marks.',
      asked: 'A 3 mark numerical on a colligative property (boiling point elevation, freezing point depression or osmotic pressure), often with the van \'t Hoff factor, plus 1 mark questions on Raoult\'s law deviations and Henry\'s law.',
      must: ['Solve ΔTb = i Kb m, ΔTf = i Kf m and π = iCRT, and find molar mass from them.', 'Find i for an electrolyte that dissociates or a solute that associates.', 'Tell positive from negative deviation with an example and the sign of ΔH and ΔV.', 'Explain Henry\'s law with uses such as soda bottles and scuba diving.'],
      lose: 'Forgetting to convert grams to kg of solvent for molality, leaving out i, and using °C where kelvin is needed for π.' },
    202: { marks: 'Unit 2, Electrochemistry: 9 of 70 marks, the highest of any chapter.',
      asked: 'A 3 or 5 mark Nernst equation numerical, often with ΔG° = −nFE°, plus questions on molar conductivity against concentration and Kohlrausch\'s law.',
      must: ['Apply the Nernst equation to a cell and find E, E° or a concentration.', 'Link ΔG° = −nFE°cell and ΔG° = −RT ln K.', 'Explain why Λm rises on dilution for strong and weak electrolytes, and use Kohlrausch\'s law to find Λm° of a weak electrolyte.', 'Use Faraday\'s laws to find the mass deposited, and name the products of electrolysis.'],
      lose: 'Wrong n in the Nernst equation, writing the reaction quotient upside down, and unit slips between S cm² mol⁻¹ and S m² mol⁻¹.' },
    203: { marks: 'Unit 3, Chemical Kinetics: 7 of 70 marks.',
      asked: 'A 3 mark first order numerical (rate constant, time for a given fraction, half-life) and a question on the Arrhenius equation, plus 1 mark questions on order and molecularity.',
      must: ['Use k = (2.303/t) log([R]₀/[R]) and t½ = 0.693/k.', 'Find the order from a rate law or from units of k.', 'Use log(k₂/k₁) = Ea/(2.303R) (1/T₁ − 1/T₂).', 'Tell order from molecularity and explain pseudo first order reactions.'],
      lose: 'Log slips, using °C in place of K in the Arrhenius equation, and mixing up order with molecularity.' },
    204: { marks: 'Unit 4, The d- and f-Block Elements: 7 of 70 marks.',
      asked: 'Reasoning questions: give reasons for high melting points, variable oxidation states, coloured ions, catalytic and magnetic behaviour, E° trends; plus the preparation of KMnO₄ or K₂Cr₂O₇ and lanthanoid contraction.',
      must: ['Count unpaired electrons and find the spin only magnetic moment √(n(n+2)) BM.', 'Explain the E° trend, including the special values for Cu, Mn and Zn.', 'Write the preparation steps and the acid medium reactions of KMnO₄ and K₂Cr₂O₇.', 'State the causes and effects of lanthanoid contraction, and compare lanthanoids with actinoids.'],
      lose: 'Reasons that restate the question, and unbalanced ionic equations for KMnO₄ and K₂Cr₂O₇.' },
    205: { marks: 'Unit 5, Coordination Compounds: 7 of 70 marks.',
      asked: 'IUPAC names and formulas, a hybridisation and magnetic behaviour question by valence bond theory, a crystal field splitting diagram, and isomers of a given complex.',
      must: ['Name a complex in IUPAC style and write its formula from the name.', 'Predict hybridisation, shape and magnetic behaviour with VBT, using strong and weak field ligands.', 'Draw the octahedral d orbital splitting and fill electrons by Δo versus P.', 'Find the geometrical and optical isomers of a complex.'],
      lose: 'Wrong oxidation number of the metal, ligands not in alphabetical order, and forgetting that strong field ligands pair electrons.' },
    206: { marks: 'Unit 6, Haloalkanes and Haloarenes: 6 of 70 marks.',
      asked: 'SN1 versus SN2 questions (which reacts faster and why), named reactions (Wurtz, Fittig, Sandmeyer, Finkelstein, Swarts) and reasons why haloarenes are less reactive.',
      must: ['Predict whether a halide reacts by SN1 or SN2 and order halides by rate.', 'Write the named reactions with reagents.', 'Explain why haloarenes resist nucleophilic substitution, and why electrophilic substitution goes ortho and para.', 'Explain the KCN versus AgCN products.'],
      lose: 'Confusing the SN1 and SN2 orders of reactivity, and leaving out the conditions in named reactions.' },
    207: { marks: 'Unit 7, Alcohols, Phenols and Ethers: 6 of 70 marks.',
      asked: 'Acidity of phenols with the effect of substituents, the Williamson synthesis, cleavage of ethers by HI, and reactions of phenol (Kolbe, Reimer Tiemann, bromination), often as conversions.',
      must: ['Rank phenols by acidity and explain the effect of electron withdrawing groups.', 'Choose the right halide and alkoxide for a Williamson synthesis.', 'Write the products of an ether with HI.', 'Tell primary, secondary and tertiary alcohols apart with the Lucas test.'],
      lose: 'Choosing a tertiary halide in Williamson synthesis, and wrong products in ether cleavage.' },
    208: { marks: 'Unit 8, Aldehydes, Ketones and Carboxylic Acids: 8 of 70 marks.',
      asked: 'Named reactions (Rosenmund, Stephen, Etard, Clemmensen, Wolff Kishner, aldol, Cannizzaro, HVZ), tests that tell two compounds apart, and the acidity of substituted acids. Conversions and a 5 mark question appear often.',
      must: ['Write every named reaction with reagent and product.', 'Distinguish pairs with Tollens\', Fehling\'s and the iodoform test.', 'Decide whether a compound gives aldol or Cannizzaro.', 'Rank carboxylic acids by acidity with substituent effects.'],
      lose: 'Mixing up which compounds give aldol and which give Cannizzaro, and forgetting that only methyl ketones and ethanal give iodoform.' },
    209: { marks: 'Unit 9, Amines: 6 of 70 marks.',
      asked: 'Basicity order of amines in water and in the gas phase, the Hofmann bromamide and Gabriel reactions, the Hinsberg test, and diazonium salt conversions.',
      must: ['Rank amines by basicity and explain why aniline is weaker than methylamine.', 'Write Hofmann bromamide degradation and Gabriel phthalimide synthesis.', 'Use the Hinsberg test to tell 1°, 2° and 3° amines apart.', 'Convert through a diazonium salt, including the coupling reaction.'],
      lose: 'Using the gas phase order for aqueous solution, and forgetting that the Gabriel method cannot make aromatic amines.' },
    210: { marks: 'Unit 10, Biomolecules: 7 of 70 marks.',
      asked: 'Mostly short direct questions: reactions of glucose that its open chain cannot explain, reducing sugars, structure of proteins and denaturation, peptide bond, DNA versus RNA, and vitamins. Often a case based question.',
      must: ['Give the reactions of glucose and the facts that show its cyclic structure.', 'Tell reducing from non reducing sugars, and name the glycosidic link in sucrose, maltose and lactose.', 'Describe the four levels of protein structure and what denaturation changes.', 'Compare DNA with RNA, and name the deficiency diseases of vitamins.'],
      lose: 'Vague one word answers where a reason is asked, and mixing up the bases of DNA and RNA.' }
  };

  /* Not in the CBSE 2026-27 syllabus. Checked on 21 Dec 2026 against the official syllabus PDFs
     (cbseacademic.nic.in, SecPart2) and the 2026-27 reprint of the NCERT books. These questions are left out of practice,
     mocks and the score estimate. In a past paper they stay in their place, with a label.
     Maths: Unit VI stops at Bayes' theorem, and NCERT Chapter 13 has no section on random variables.
     Physics: hysteresis, eddy currents, the cyclotron, polarisation and the meter bridge (practical work only) are out. */
  const off = {
    leaves: ['10:polarisation', '313:random-variable'],
    ids: ['C03-meterbridge', 'C04-cyclotron', 'C05-d-loops', 'C05-ar-materials2', 'C06-tube'],
    part: ['PYQ-C06-Y2018-Q25a', 'PYQ-C09-Y2020-Q37a'],
    keep: ['PYQ-MA13-Y2026-Q37'] /* filed under random variables, but answered with basic probability alone */
  };
  const isOff = q => !off.keep.includes(q.id) && (off.leaves.includes(q.ch + ':' + q.leaf) || off.ids.includes(q.id));

  window.SZB = { rel, focus, off, isOff, label: { H: 'High', M: 'Medium', L: 'Low' } };
})();
