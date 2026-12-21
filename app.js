/* Board Ready 12 (formerly Station Zero) revision app UI. Data is saved on this device (localStorage) first, synced to the student's Google account when signed in (sync.js), with export/import backups as a fallback. */
{
  const $ = s => document.querySelector(s);
  const app = $('#app');
  const DAY = SZ.DAY;
  /* Trial mode: a guardian's sandbox. Its own history on this device only, no sign-in or sync, so nothing
     reaches the student's progress or the guardian view. Entered from the guardian view; Exit returns to it. */
  const TRIAL_FLAG = 'stationzero.trialmode';
  const TRIAL = (() => { try { return localStorage.getItem(TRIAL_FLAG) === '1'; } catch (e) { return false; } })();
  const KEY = TRIAL ? 'stationzero.trial' : 'stationzero.v1';
  const BRAND = (document.getElementById('brand-name') || {}).textContent || 'Board Ready 12';
  /* Theme: light, dark or the device setting. Saved per device (not synced): a shared family PC may differ from a phone. */
  function applyTheme() { const t = (() => { try { return localStorage.getItem('sz-theme') || 'auto'; } catch (e) { return 'auto'; } })(); const dark = t === 'dark' || (t === 'auto' && matchMedia('(prefers-color-scheme: dark)').matches); document.documentElement.dataset.theme = dark ? 'dark' : 'light'; const m = document.querySelector('meta[name=theme-color]'); if (m) m.content = dark ? '#262421' : '#ffffff'; }
  applyTheme(); matchMedia('(prefers-color-scheme: dark)').addEventListener('change', applyTheme);
  /* Header switch: one tap flips between light and dark (an explicit choice). Settings still offers Match this device. */
  function themeButton() { const b = document.getElementById('theme-btn'); if (!b) return; const dark = document.documentElement.dataset.theme === 'dark'; const next = dark ? 'light' : 'dark'; b.setAttribute('aria-label', 'Switch to ' + next + ' theme'); b.title = 'Switch to ' + next + ' theme'; b.querySelector('.tlabel').textContent = dark ? 'Light' : 'Dark'; const sel = document.getElementById('theme'); if (sel) sel.value = (() => { try { return localStorage.getItem('sz-theme') || 'auto'; } catch (e) { return 'auto'; } })(); }
  { const b = document.getElementById('theme-btn'); if (b) b.addEventListener('click', () => { const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark'; try { localStorage.setItem('sz-theme', next); } catch (e) {} applyTheme(); themeButton(); }); }
  themeButton(); matchMedia('(prefers-color-scheme: dark)').addEventListener('change', themeButton);
  /* ---------- subjects ----------
     Each subject is a pack: its chapters, board marks, exam date and practice modes. Chapter numbers are unique
     across subjects (Computer Science uses 101 onwards), so one saved history holds every subject. */
  const SUBJECTS = {
    phy: { id: 'phy', name: 'Physics', base: 0, examKey: 'exam', examDefault: '2027-02-16', total: 70, sheets: true, notes: true, core: 2,
      pages: ch => [1, 2].map(pg => `ref/ch${String(ch).padStart(2, '0')}-${pg}.jpg`), pageW: 1055, pageH: 1491,
      chapters: ['Electric Charges and Fields', 'Electrostatic Potential and Capacitance', 'Current Electricity', 'Moving Charges and Magnetism', 'Magnetism and Matter', 'Electromagnetic Induction', 'Alternating Current', 'Electromagnetic Waves', 'Ray Optics and Optical Instruments', 'Wave Optics', 'Dual Nature of Radiation and Matter', 'Atoms', 'Nuclei', 'Semiconductor Electronics'],
      /* Unit marks (CBSE 2026-27) shared across the chapters of each unit group */
      marks: [16 / 3, 16 / 3, 16 / 3, 17 / 4, 17 / 4, 17 / 4, 17 / 4, 6, 6, 6, 4, 4, 4, 7],
      areas: [['Electrostatics and current', [1, 2, 3]], ['Magnetism, EMI and AC', [4, 5, 6, 7]], ['EM waves and optics', [8, 9, 10]], ['Modern physics', [11, 12, 13]], ['Semiconductors', [14]]],
      types: [['Concepts', ['concept', 'recall']], ['Numericals', ['numerical', 'units']], ['Application', ['application', 'manipulation', 'selection', 'written']], ['Graphs and diagrams', ['graph', 'derivation', 'diagram']], ['Assertion and reason', ['assertion']]],
      pattern: [['A', 1, 16], ['B', 2, 5], ['C', 3, 7], ['D', 4, 2], ['E', 5, 3]], paperQ: 33,
      arena: { title: 'Formula Arena', text: 'Numericals only: pick the formula, rearrange, solve, choose the unit.', kind: 'num' },
      fresh: 'each with fresh numbers every time' },
    chem: { id: 'chem', name: 'Chemistry', base: 200, examKey: 'examChem', examDefault: '2027-02-27', total: 70, sheets: true, notes: true, core: 2,
      /* NCERT differences still on the corrected Chemistry sheets (16 Dec); the other errors are now corrected on the pages themselves */
      sheetFix: {
        204: ['[Cr(H<sub>2</sub>O)<sub>6</sub>]<sup>3+</sup> is <b>violet</b> in NCERT, not green.',
          'Highest oxidation states: NCERT gives cobalt up to <b>+4</b> and copper up to <b>+2</b> (the sheet says +5 and +3).',
          'Many Ln<sup>3+</sup> ions <b>are coloured</b> (NCERT); the sheet calls them mostly colourless.'],
        207: ['Williamson synthesis needs a <b>primary alkyl halide</b>; aryl halides do not react (page 1 wrongly says "alkyl or aryl").'],
      },
      chapters: ['Solutions', 'Electrochemistry', 'Chemical Kinetics', 'The d- and f-Block Elements', 'Coordination Compounds', 'Haloalkanes and Haloarenes', 'Alcohols, Phenols and Ethers', 'Aldehydes, Ketones and Carboxylic Acids', 'Amines', 'Biomolecules'],
      /* Unit marks, CBSE 2026-27 (70 marks) */
      marks: [7, 9, 7, 7, 7, 6, 6, 8, 6, 7],
      /* ref/chem-NN.jpg: two pages per chapter, in chapter order */
      pages: ch => [1, 2].map(pg => `ref/chem-${String(2 * (ch - 200) - 2 + pg).padStart(2, '0')}.jpg`), pageW: 1086, pageH: 1448,
      areas: [['Physical chemistry', [201, 202, 203]], ['Inorganic chemistry', [204, 205]], ['Halides, alcohols and ethers', [206, 207]], ['Carbonyls and amines', [208, 209]], ['Biomolecules', [210]]],
      types: [['Concepts', ['concept', 'recall']], ['Numericals', ['numerical', 'units', 'selection']], ['Reactions', ['reaction']], ['Reasoning and graphs', ['application', 'graph', 'diagram', 'written']], ['Assertion and reason', ['assertion']]],
      pattern: [['A', 1, 16], ['B', 2, 5], ['C', 3, 7], ['D', 4, 2], ['E', 5, 3]], paperQ: 33,
      arena: { title: 'Numerical Arena', text: 'Numericals only: pick the formula, solve, choose the unit.', kind: 'num' },
      fresh: 'each with several variants' },
    cs: { id: 'cs', name: 'Computer Science', base: 100, examKey: 'examCS', examDefault: '2027-03-31', total: 70, sheets: true, notes: true, core: 2,
      /* 22 cheat sheet pages cover 14 topics; some pages serve two chapters */
      sheetMap: { 101: [1, 2, 3, 4], 102: [5, 6], 103: [7], 104: [8, 9], 105: [10], 106: [11], 107: [12], 108: [13, 14, 15, 16], 109: [17], 110: [18, 19], 111: [19, 20], 112: [20, 21], 113: [22] },
      pages: ch => (SUBJECTS.cs.sheetMap[ch] || []).map(n => `ref/cs-${String(n).padStart(2, '0')}.jpg`), pageW: 1086, pageH: 1448,
      chapters: ['Python Revision Tour', 'Functions', 'Exception Handling', 'Text Files', 'Binary Files', 'CSV Files', 'Stack', 'Computer Networks', 'Database Concepts', 'SQL: Tables and Data', 'SQL: Queries and Aggregates', 'SQL: Joins', 'Python with MySQL'],
      /* Unit 1 Python 40 marks, Unit 2 Networks 10, Unit 3 Databases 20 (CBSE 2026-27) */
      marks: [6, 7, 4, 6, 6, 5, 6, 10, 3, 4, 6, 4, 3],
      areas: [['Python core', [101, 102, 103]], ['File handling', [104, 105, 106]], ['Stack', [107]], ['Networks', [108]], ['Databases and SQL', [109, 110, 111, 112, 113]]],
      types: [['Output tracing', ['output']], ['Writing code', ['code', 'written']], ['Finding errors', ['debug']], ['SQL queries', ['query']], ['Theory', ['concept', 'recall', 'assertion']]],
      pattern: [['A', 1, 21], ['B', 2, 7], ['C', 3, 3], ['D', 4, 4], ['E', 5, 2]], paperQ: 37,
      arena: { title: 'Output Arena', text: 'Read the code or the query and type exactly what it gives.', kind: 'text' },
      fresh: 'each with several variants' },
    math: { id: 'math', name: 'Maths', base: 300, examKey: 'examMath', examDefault: '2027-03-09', total: 80, caseSec: 'E', sheets: true, notes: true, core: 2,
      sheetMap: { 301: [1, 2], 302: [3], 303: [4, 5], 304: [6, 7], 305: [8, 9], 306: [10, 11], 307: [12, 13], 308: [14], 309: [15, 16], 310: [17, 18], 311: [19, 20], 312: [21, 22], 313: [23, 24] },
      pages: ch => (SUBJECTS.math.sheetMap[ch] || []).map(n => `ref/math-${String(n).padStart(2, '0')}.jpg`), pageW: 1086, pageH: 1448,
      sheetFix: {
        301: ['Rational function f(x) = p(x)/q(x): only the domain rule, q(x) ≠ 0, is general. The range is not always ℝ − {0}; work it out for each function.',
          'Equivalence example a ≡ b (mod n) is a relation on ℤ, not on ℝ.',
          'Page 2, box 12(b): the set B should read a, b, c (the sheet prints a twice).',
          'Composition of functions and inverse of a function are not in the 2026-27 syllabus. Those boxes are greyed out; skip them.'],
        302: ['cosec⁻¹x is decreasing, not increasing, on (−∞, −1] and on [1, ∞).',
          'cosec⁻¹x is an odd function: cosec⁻¹(−x) = −cosec⁻¹x (box 4 lists it as neither).'],
        303: ['Page 2, example 4: it should read A² − 6A + I = O, with I the identity matrix, not the number 1.'],
        304: ['Page 1, box 3: the minor Mᵢⱼ deletes the i-th row and the j-th column (the sheet says j-th row).',
          'Page 1, example 2: the rows of the determinant should be (0, 0, 1), (4, 0, 1), (0, 3, 1). The area, 6 square units, is right. Always take the absolute value.',
          'Not on these sheets but in the syllabus: solving AX = B by X = A⁻¹B. If |A| ≠ 0 there is a unique solution. If |A| = 0 and (adj A)B ≠ O, the system is inconsistent.',
          'Properties of determinants (page 2, box 6) are no longer a syllabus topic, but they are quick checks in MCQs, for example |kA| = kⁿ|A| and |adj A| = |A|ⁿ⁻¹.'],
        306: ['Page 1, mistakes box: writing (−∞, −1] and [1, ∞) is not wrong. A function increasing on (1, ∞) is also increasing on [1, ∞), and NCERT often includes the end points.',
          'Page 2, example (ii): V″(x) = 24x − 96, so V″(2) = −48, not −24. The answer, maximum at x = 2 cm, stands.',
          'Page 2, example (iv): S′(x) = 1 − 36/x² and S″(x) = 72/x³. The answer, minimum sum 12 at x = 6, stands.'],
        307: ['Page 1, partial fractions (ii): x + 1 = A(x − 2) + B gives B = 3 and A = 1 (put x = 0: 1 = −2A + 3). So the integral is log|x − 2| − 3/(x − 2) + C.',
          'Page 2, mistakes box: x² + 4x + 5 = (x + 2)² + 1 is the correct completed square, not an example of a mistake.'],
        308: ['Box 2 and the memory tips: the area under the upper half of y² = 4ax from x = 0 to x = h is (4/3)√a·h^(3/2), not (4/3)a·h^(3/2). Check with h = a: (4/3)a², half of the latus rectum answer 8a²/3.'],
        309: ['Page 1: dy/dx = √(1 + y) does have a degree. The derivative appears only to the power 1, so the degree is 1; a root of y does not matter. The degree is undefined for sin(dy/dx) + y = 0, where the derivative sits inside a function.'],
        311: ['Page 1: writing (z − 3)/0 in the Cartesian form is an accepted convention meaning z = 3, so it is not a mistake. Writing z = 3 separately is clearer.'],
        312: ['Page 2, example 1: the corner D(0, 4), where y = 4 meets the y-axis, is missing; Z = 8 there. The maximum, 10 at (2, 4), is unchanged.',
          'Page 2, box 2: x − y ≥ 0 means y ≤ x, so the feasible region is below the line y = x (between it and the x-axis), not above it. Z min = 0 at O still holds.'],
        313: ['Page 2, boxes 6, 7 and 8 (random variables, probability distribution and the mean) are not in the 2026-27 syllabus or in the 2026-27 NCERT book. Skip them.']
      },
      chapters: ['Relations and Functions', 'Inverse Trigonometric Functions', 'Matrices', 'Determinants', 'Continuity and Differentiability', 'Application of Derivatives', 'Integrals', 'Application of Integrals', 'Differential Equations', 'Vector Algebra', 'Three Dimensional Geometry', 'Linear Programming', 'Probability'],
      /* CBSE 041, 2026-27 (80 marks): Relations and Functions 8, Algebra 10, Calculus 35, Vectors and 3D 14, LP 5, Probability 8.
         The board gives marks per unit only; the split across the chapters of a unit is our estimate. */
      marks: [4, 4, 5, 5, 8, 6, 10, 5, 6, 7, 7, 5, 8],
      areas: [['Relations and inverse trig', [301, 302]], ['Matrices and determinants', [303, 304]], ['Calculus', [305, 306, 307, 308, 309]], ['Vectors and 3D', [310, 311]], ['LP and probability', [312, 313]]],
      types: [['Concepts', ['concept', 'recall']], ['Calculation', ['numerical', 'calc']], ['Methods', ['method', 'application']], ['Graphs and regions', ['graph', 'diagram', 'written']], ['Assertion and reason', ['assertion']]],
      pattern: [['A', 1, 20], ['B', 2, 5], ['C', 3, 6], ['D', 5, 4], ['E', 4, 3]], paperQ: 38,
      arena: { title: 'Method Arena', text: 'Pick the method, work it out by hand, type the exact answer (fractions like 3/4 are fine).', kind: 'num' },
      fresh: 'each with several verified variants' }
  };
  const CHAPTERS = {}, MARKS = {};
  for (const s of Object.values(SUBJECTS)) s.chapters.forEach((n, i) => { CHAPTERS[s.base + i + 1] = n; MARKS[s.base + i + 1] = s.marks[i]; });
  const subOf = ch => ch > 300 ? SUBJECTS.math : ch > 200 ? SUBJECTS.chem : ch > 100 ? SUBJECTS.cs : SUBJECTS.phy;
  const chNo = ch => ch - subOf(ch).base;
  const maxMark = Math.max(...Object.values(MARKS));
  const SZPQ = window.SZPQ || [], PAPERS = window.SZPAPERS || [], SZPAPERS_LINKS = PAPERS.links || {};
  const BYID = Object.fromEntries(SZQ.concat(SZPQ).map(q => [q.id, q]));
  /* Questions on topics that are not in this year's syllabus stay in the past papers, with a label, and nowhere else. */
  const BOARD = window.SZB || { rel: {}, focus: {}, label: { H: 'High', M: 'Medium', L: 'Low' } };
  const isOff = q => !!(q && BOARD.isOff && BOARD.isOff(q));
  const BANK = SZQ.filter(q => !isOff(q)), WRITTEN = SZPQ.filter(q => !isOff(q));
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  /* ---------- storage ---------- */
  const blank = () => ({ v: 1, profile: { name: '', exam: '2027-02-16', created: Date.now() }, attempts: [], srs: {}, mistakes: {}, sessions: [], tests: [], guided: true });
  let S;
  try { S = JSON.parse(localStorage.getItem(KEY)) || blank(); } catch (e) { S = blank(); }
  S = Object.assign(blank(), S);
  if (TRIAL && !S.profile.name) S.profile.name = 'Trial';
  /* Guardian view: a parent or guardian signed in with their own Google account sees the student's progress, read-only. */
  let guardian = false, guardianAt = 0;
  const persist = () => { if (guardian) return; try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { toast('Could not save. Export a backup now.'); } };
  const SYNC = TRIAL ? null : window.SZSync || null;
  const save = () => { if (guardian) return; persist(); if (SYNC) SYNC.markDirty(); };
  if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(() => {});
  let SUB = SUBJECTS[S.subject] || SUBJECTS.phy;
  const inSub = ch => subOf(ch) === SUB;
  const CHS = () => SUB.chapters.map((n, i) => SUB.base + i + 1);
  const examDate = sub => { const d = S.profile[sub.examKey]; return d === undefined ? sub.examDefault : d; };
  const examFor = sub => examDate(sub) ? Date.parse(examDate(sub) + 'T10:30:00+05:30') : null;
  const examMs = () => examFor(SUB);
  /* Attempts and open mistakes of the subject on screen */
  const AT = () => S.attempts.filter(a => inSub(a.ch));
  const MIS = () => Object.values(S.mistakes).filter(m => BYID[m.qid] && inSub(BYID[m.qid].ch) && !isOff(BYID[m.qid]));
  const daysToExam = () => { const e = examMs(); return e ? Math.ceil((e - Date.now()) / DAY) : null; };

  function toast(msg) { const t = $('#toast'); t.textContent = msg; t.classList.add('show'); clearTimeout(t._h); t._h = setTimeout(() => t.classList.remove('show'), 2600); }

  /* ---------- learning state ---------- */
  /* Choosing the right formula first is logged as its own small record beside the answer. It is
     never counted as a question. Told apart by its skill: a random answer id can end in any letter. */
  const isExtra = a => a.skill === 'selection';
  const leafKey = q => q.ch + ':' + q.leaf + ':' + (q.skill || 'concept');
  /* Answers grouped by topic skill, rebuilt only when the log changes: every screen reads mastery for hundreds of skills */
  let LIDX = null, LIDXat = null, LIDXn = -1, LST = {}, LSTm = 0;
  function leafAttempts(key) {
    if (LIDXat !== S.attempts || LIDXn !== S.attempts.length) { LIDX = {}; LIDXat = S.attempts; LIDXn = S.attempts.length; LST = {}; for (const a of S.attempts) (LIDX[a.leaf] = LIDX[a.leaf] || []).push(a); }
    return LIDX[key] || [];
  }
  function leafState(key) {
    const at = leafAttempts(key), min = Math.floor(Date.now() / 60000);
    if (LSTm !== min) { LST = {}; LSTm = min; }
    const m = Object.assign({}, LST[key] || (LST[key] = SZ.mastery(at, Date.now())));
    return Object.assign(m, { key, seen: at.length > 0, srs: S.srs[key], last: at.length ? at[at.length - 1].t : null });
  }
  function allLeaves() {
    const map = {};
    for (const q of BANK) { if (!inSub(q.ch)) continue; const k = leafKey(q); (map[k] = map[k] || { key: k, ch: q.ch, leaf: q.leaf, skill: q.skill, topic: q.topic, qs: [] }).qs.push(q); }
    return Object.values(map);
  }
  let LEAVES = allLeaves();
  function chapterMastery(ch) {
    const ls = LEAVES.filter(l => l.ch === ch).map(l => leafState(l.key));
    const seen = ls.filter(l => l.seen);
    if (!seen.length) return { m: null, band: 'New', seen: 0, total: ls.length };
    /* Unseen leaves count at the prior so a chapter cannot look strong from a few leaves */
    const avg = ls.reduce((s, l) => s + l.m, 0) / ls.length;
    /* Until half the chapter's skills are tried, show it as started rather than judge it */
    const band = seen.length * 2 < ls.length ? 'Started' : SZ.band(avg);
    return { m: Math.round(avg), band, seen: seen.length, total: ls.length };
  }

  /* ---------- adaptive weighting (guardians set the strength) ----------
     A topic skill he keeps missing comes up more often; one he has answered on his own several times in a row,
     with good mastery, comes up less. Question types (numericals, graphs, assertion and reason...) are weighted
     the same way from his recent accuracy. Guardians choose: weak 'off' | 'normal' | 'strong', ease = streak length. */
  const ADAPT_KEY = 'sz-adapt';
  let ADAPT = { weak: 'normal', ease: 3 };
  try { Object.assign(ADAPT, JSON.parse(localStorage.getItem(ADAPT_KEY) || '{}')); } catch (e) {}
  let AIDX = null, AIDXn = -1, AIDXat = null;
  function attIndex() {
    if (AIDXn === S.attempts.length && AIDXat === S.attempts && AIDX) return AIDX;
    AIDX = { leaf: {}, type: {} }; AIDXn = S.attempts.length; AIDXat = S.attempts;
    for (const a of S.attempts) { if (isExtra(a)) continue; (AIDX.leaf[a.leaf] = AIDX.leaf[a.leaf] || []).push(a); (AIDX.type[subOf(a.ch).id + ':' + a.skill] = AIDX.type[subOf(a.ch).id + ':' + a.skill] || []).push(a); }
    return AIDX;
  }
  function adaptW(q) {
    if (ADAPT.weak === 'off') return 1;
    const strong = ADAPT.weak === 'strong', I = attIndex(), at = I.leaf[leafKey(q)] || [];
    let w = 1;
    if (at.length) {
      const last = at.slice(-ADAPT.ease), m = leafState(leafKey(q)).m;
      if (last.length >= ADAPT.ease && last.every(a => SZ.independent(a)) && m >= 70) w = strong ? 0.15 : 0.35;
      else if (m < 60 || at.slice(-5).some(a => !a.correct)) w = strong ? 2.6 : 1.7;
    }
    const ty = (I.type[subOf(q.ch).id + ':' + q.skill] || []).slice(-12);
    if (ty.length >= 4) { const acc = ty.filter(a => a.correct).length / ty.length; if (acc <= 0.5) w *= strong ? 1.8 : 1.4; else if (ty.length >= 8 && acc >= 0.9) w *= strong ? 0.5 : 0.7; }
    return w;
  }

  /* ---------- session composer ---------- */
  const LEN = { 5: 4, 15: 10, 30: 18, 60: 34 };
  function compose(minutes, opts) {
    opts = opts || {};
    const now = Date.now(), n = LEN[minutes] || 10;
    let pool = BANK.filter(q => inSub(q.ch)).filter(q => !opts.ch || q.ch === opts.ch).filter(q => !opts.kind || (opts.kind === 'num' ? q.gen(SZ.rng(1)).ans !== undefined : q.gen(SZ.rng(1)).out !== undefined));
    const used = new Set(), items = [];
    const take = (q, why, bucket) => { if (!q || used.has(q.id) || items.length >= n) return false; used.add(q.id); items.push({ id: q.id, seed: (Math.random() * 1e9) | 0, why, bucket }); return true; };
    const states = {};
    const st = q => states[leafKey(q)] || (states[leafKey(q)] = leafState(leafKey(q)));
    const dToE = daysToExam();
    const due = pool.filter(q => st(q).seen && st(q).srs && st(q).srs.due <= now);
    const overdueShare = due.length / n;
    const mix = minutes === 5 ? { review: 1, weak: 0, fresh: 0, mixed: 0, stretch: 0 } : SZ.sessionMix(overdueShare, dToE);
    if (minutes !== 5 && ADAPT.weak === 'off') { mix.fresh += mix.weak; mix.weak = 0; }
    if (minutes !== 5 && ADAPT.weak === 'strong') { const d = Math.min(0.15, mix.mixed + mix.stretch); mix.weak += d; mix.mixed = Math.max(0, mix.mixed - d / 2); mix.stretch = Math.max(0, mix.stretch - d / 2); }
    const pr = q => { const s = st(q); return adaptW(q) * SZ.priority({ m: s.m, srs: s.srs, lastT: s.last, examWeight: MARKS[q.ch] / maxMark, centrality: chNo(q.ch) <= SUB.core ? 0.5 : 0.2, recurrence: recurrence(leafKey(q)) }, now); };
    const byPr = arr => arr.slice().sort((a, b) => pr(b) - pr(a));
    const quota = k => Math.round(mix[k] * n);
    const ago = t => { const d = Math.round((now - t) / DAY); return d <= 0 ? 'earlier today' : d === 1 ? 'yesterday' : d + ' days ago'; };

    let c = 0; for (const q of byPr(due)) { if (c >= quota('review')) break; if (take(q, `Due for revision: last seen ${ago(st(q).last)}`, 'review')) c++; }
    c = 0; for (const q of byPr(pool.filter(q => st(q).seen && st(q).m < 60))) { if (c >= quota('weak')) break; if (take(q, `Weak spot, now at ${st(q).m} of 100`, 'weak')) c++; }
    const fresh = pool.filter(q => !st(q).seen).sort((a, b) => (MARKS[b.ch] - MARKS[a.ch]) || (a.ch - b.ch) || (a.diff - b.diff));
    c = 0; const chSeen = {};
    for (const q of fresh) { if (c >= quota('fresh')) break; if ((chSeen[q.ch] = (chSeen[q.ch] || 0) + 1) > 2) continue; if (take(q, 'New topic', 'fresh')) c++; }
    c = 0; for (const q of SZ.rng(now).shuffle(pool.filter(q => st(q).seen && st(q).m >= 40))) { if (c >= quota('mixed')) break; if (take(q, 'Mixed practice', 'mixed')) c++; }
    c = 0; for (const q of pool.filter(q => (q.diff >= 3 || q.novel) && (!st(q).seen || st(q).m >= 60))) { if (c >= quota('stretch')) break; if (take(q, 'Stretch question', 'stretch')) c++; }
    /* Fill the rest: new content first, then lowest mastery */
    for (const q of fresh) take(q, 'New topic', 'fresh');
    for (const q of pool.slice().sort((a, b) => st(a).m / adaptW(a) - st(b).m / adaptW(b))) take(q, `Now at ${st(q).m} of 100`, 'weak');
    return SZ.rng(now ^ 99).shuffle(items).map((it, i) => Object.assign(it, { mixed: it.bucket === 'mixed' || opts.mixed }));
  }
  function recurrence(key) { const at = leafAttempts(key).slice(-10).filter(a => !a.correct && a.error); if (!at.length) return 0; const c = {}; at.forEach(a => c[a.error] = (c[a.error] || 0) + 1); return Math.min(1, (Math.max(...Object.values(c)) - 1) / 3); }

  /* ---------- board exam focus ---------- */
  const relOf = q => BOARD.rel[q.ch + ':' + q.leaf] || 'M';
  const pyqTag = q => q.pyq ? `<span class="tag pyq" title="Asked in this CBSE board paper. Reworded for practice; some questions stay close to the original.">${esc(q.pyq.paper)} · ${esc(q.pyq.q)}</span>` : '';
  const relTag = q => `<span class="tag b-${relOf(q)}" title="How often this topic is examined in the board paper (estimate)">Board: ${BOARD.label[relOf(q)]}</span>`;
  const REL_ORDER = { H: 0, M: 1, L: 2 };
  /* ---------- NCERT textbooks: links to the official free PDFs ---------- */
  const NC = window.SZN || null;
  function ncertBooks() {
    if (!NC || !NC.books[SUB.id]) return '';
    return `<div class="card ncert"><h2>NCERT textbooks</h2><p class="small mute">The official ${SUB.name} books, free from NCERT. Board questions are set from these books, so read the chapter once before the exam. Needs internet.</p>
      ${NC.books[SUB.id].map(b => `<p><b>${esc(b.title)}</b><br><a class="btn" href="${NC.bookPage(b)}" target="_blank" rel="noopener">Open on NCERT</a> <a class="btn" href="${NC.zip(b)}" target="_blank" rel="noopener">Download whole book${b.mb ? ` (zip, about ${b.mb} MB)` : ''}</a></p>`).join('')}</div>`;
  }
  function ncertLinks(ch) {
    const L = NC && NC.map[ch]; if (!L) return '';
    return `<p class="ncertl small"><b>NCERT:</b> ${L.map(([c, t]) => `<a href="${NC.url(c)}" target="_blank" rel="noopener">${esc(t)} (PDF)</a>`).join(' · ')}</p>`;
  }
  /* Guidance text is plain text: show v_d and E0 with proper subscripts (not in Computer Science, where names carry underscores) */
  const sci = (t, ch) => subOf(ch).id === 'cs' ? esc(t) : esc(t).replace(/([A-Za-zμεΔ])_([A-Za-z0-9]{1,3})\b/g, '$1<sub>$2</sub>').replace(/\b([EBIVTKkRr])0\b/g, '$1<sub>0</sub>');
  function focusCard(ch) {
    const f = BOARD.focus[ch]; if (!f) return '';
    return `<section class="card focus"><h2>Exam focus</h2>
      <p class="lab">Marks</p><p>${sci(f.marks, ch)}</p>
      <p class="lab">How it is asked</p><p>${sci(f.asked, ch)}</p>
      <p class="lab">Be able to</p><ul>${f.must.map(x => `<li>${sci(x, ch)}</li>`).join('')}</ul>
      <p class="lab">Where marks are lost</p><p>${sci(f.lose, ch)}</p></section>`;
  }
  /* A board mock leans on the topics the board asks most: High three parts, Medium two, Low a rare one.
     No hints and one attempt, like the chapter test. */
  const MOCK_W = { H: 3, M: 2, L: 0.4 };
  function pickMock(pool, n) {
    const r = SZ.rng(Date.now()), out = [], usedLeaf = {};
    let left = r.shuffle(pool.slice());
    while (out.length < n && left.length) {
      const w = left.map(q => MOCK_W[relOf(q)] * adaptW(q) / (1 + 2 * (usedLeaf[q.ch + ':' + q.leaf] || 0)));
      let x = Math.random() * w.reduce((a, b) => a + b, 0), i = 0;
      while (i < left.length - 1 && (x -= w[i]) > 0) i++;
      const q = left.splice(i, 1)[0]; usedLeaf[q.ch + ':' + q.leaf] = (usedLeaf[q.ch + ':' + q.leaf] || 0) + 1; out.push(q);
    }
    return out.map(q => ({ id: q.id, seed: (Math.random() * 1e9) | 0, why: 'No hints, one attempt', bucket: 'mock' }));
  }
  const mockTitle = ch => 'Board mock: Ch ' + chNo(ch);
  const PAPER = () => 'Board pattern paper: ' + SUB.name, ONEMARK = () => 'One mark mock: ' + SUB.name, CASEMOCK = () => 'Case study practice: ' + SUB.name, RXDRILL = () => 'Reactions drill: ' + SUB.name;
  /* ---------- past board papers ---------- */
  const SECOF = { mcq: 'A', ar: 'A', vsa: 'A', sa2: 'B', sa3: 'C', case4: 'D', la5: 'E' };
  const papersFor = sub => PAPERS.filter(p => p.sub === sub.id).sort((a, b) => b.year - a.year || a.key.localeCompare(b.key));
  const paperLabel = p => p.series ? `Series ${p.series}, Set ${p.set} <span class="small mute">(${esc(p.code)})</span>` : esc(p.paper);
  function pastPaperList() {
    // CBSE sets a different paper for each group of regions (series), each in three sets. Group them by year so the list stays short.
    const all = papersFor(SUB), years = [...new Set(all.map(p => p.year))];
    const row = p => `<li class="prow"><div><b>${paperLabel(p)}</b><span class="small mute">${p.order.length} questions, ${p.marks} marks${p.marks < SUB.total ? '. Shorter than the original: old topics and questions that need a printed figure are left out' : ''}</span></div><div class="pres">${lastResult(paperTitle(p))}</div><div class="row"><button class="btn" data-exam="${p.key}" aria-label="Sit ${esc(p.paper)} as an exam">Exam</button><button class="btn link" data-past="${p.key}" aria-label="Practise ${esc(p.paper)} question by question">Practise</button></div></li>`;
    return years.map(y => { const ps = all.filter(p => p.year === y).sort((a, b) => (a.set - b.set) || (a.series - b.series) || a.key.localeCompare(b.key)), done = ps.filter(p => mockHistory(paperTitle(p)).length).length, ser = new Set(ps.map(p => p.series)).size;
      return `<details class="card pastyear"><summary><b>${y}</b> <span class="small mute">${ps.length} paper${ps.length > 1 ? 's' : ''}${ser > 1 ? ` from ${ser} regional series` : ''}${done ? `, ${done} done` : ''}</span></summary><ul class="plist">${ps.map(row).join('')}</ul></details>`; }).join('');
  }
  /* The next paper to sit: newest year first, first set of each series before the sets that repeat most of it */
  function nextPaper() { const all = papersFor(SUB).filter(p => p.marks >= SUB.total * 0.9).sort((a, b) => (b.year - a.year) || (a.set - b.set) || (a.series - b.series)); return all.find(p => !mockHistory(paperTitle(p)).length) || all[0] || null; }
  const SQP = { phy: 'Physics', chem: 'Chemistry', math: 'Maths', cs: 'ComputerScience' };
  const sqpUrl = (sub, kind) => `https://cbseacademic.nic.in/web_material/SQP/ClassXII_2026_27/${SQP[sub.id]}-${kind}.pdf`;
  /* Papers sat on paper: the official sample paper, a school pre-board. Marks typed in by hand feed the estimate. */
  const myPapers = sub => (S.papers || []).filter(p => !p.del && p.sub === sub.id).sort((a, b) => b.t - a.t);
  function officialCard() {
    const list = myPapers(SUB), today = dayKey(Date.now());
    return `<section class="card official"><h2>This year's official sample paper</h2>
      <p>CBSE has published a ${SUB.name} sample paper for 2026-27 with its marking scheme. It shows the exact pattern of the paper you will sit. Write it on paper in three hours, mark it with the scheme, then add your marks here.</p>
      <p class="row"><a class="btn" href="${sqpUrl(SUB, 'SQP')}" target="_blank" rel="noopener">Open the sample paper</a><a class="btn" href="${sqpUrl(SUB, 'MS')}" target="_blank" rel="noopener">Open the marking scheme</a></p>
      <details class="logp"${list.length ? '' : ''}><summary>Add marks from a paper you wrote <span class="small mute">sample paper or school pre-board</span></summary>
        <form id="logf" class="logf"><label>Paper<input type="text" id="lg-n" maxlength="60" value="CBSE sample paper 2026-27" required></label><label>Date<input type="date" id="lg-d" value="${today}" max="${today}" required></label><label>Marks<input type="number" id="lg-g" min="0" max="100" step="0.5" inputmode="decimal" required></label><label>Out of<input type="number" id="lg-o" min="10" max="100" step="1" value="${SUB.total}" required></label><button class="btn primary" type="submit"${guardian ? ' disabled' : ''}>Add</button></form></details>
      ${list.length ? `<ul class="plist">${list.map(p => `<li class="prow"><div><b>${esc(p.title)}</b><span class="small mute">${fmtDate(p.t)}</span></div><div class="pres"><b>${halfTxt(p.got)} of ${p.of}</b></div><div class="row"><button class="btn link" data-dellog="${p.id}"${guardian ? ' disabled' : ''}>Remove</button></div></li>`).join('')}</ul>` : ''}</section>`;
  }
  function bindOfficial() {
    const f = $('#logf'); if (f) f.addEventListener('submit', e => { e.preventDefault(); const got = +$('#lg-g').value, of = +$('#lg-o').value; if (!(of >= 10) || !(got >= 0) || got > of) return toast('Check the marks: they cannot be more than the total'); const now = Date.now();
      S.papers = (S.papers || []).concat({ id: now.toString(36) + Math.random().toString(36).slice(2, 6), u: now, t: Date.parse($('#lg-d').value + 'T12:00:00') || now, sub: SUB.id, title: $('#lg-n').value.trim() || 'Paper', got: Math.round(got * 2) / 2, of }); save(); toast('Added. Your score estimate now uses it.'); render(); });
    app.querySelectorAll('[data-dellog]').forEach(b => b.addEventListener('click', () => { const p = (S.papers || []).find(x => x.id === b.dataset.dellog); if (p) { p.del = true; p.u = Date.now(); save(); render(); } }));
  }
  const paperTitle = p => 'Past paper: ' + p.paper;
  function buildPastPaper(p) { return p.order.map(id => { const q = BYID[id]; return { id, seed: 1, sec: q.pyq.sec, marks: q.pyq.marks, why: 'Question ' + q.pyq.q.replace(/^Q/, '') }; }); }
  function chapterPyq(ch) { return BANK.concat(WRITTEN).filter(q => q.pyq && q.ch === ch); }
  function buildPyqPractice(ch, n) {
    const r = SZ.rng(Date.now() % 1e9), seen = new Set(S.attempts.map(a => a.qid));
    const all = chapterPyq(ch), fresh = r.shuffle(all.filter(q => !seen.has(q.id))), old = r.shuffle(all.filter(q => seen.has(q.id))).sort((a, b) => adaptW(b) - adaptW(a));
    return fresh.concat(old).slice(0, n).map(q => ({ id: q.id, seed: 1, why: q.pyq.paper + ' · ' + q.pyq.q + ' · ' + q.pyq.marks + ' mark' + (q.pyq.marks > 1 ? 's' : '') }));
  }
  function pyqCard(ch) {
    const qs = chapterPyq(ch); if (!qs.length) return '';
    const w = qs.filter(q => q.written).length, seen = new Set(S.attempts.filter(a => a.ch === ch).map(a => a.qid)), tried = qs.filter(q => seen.has(q.id)).length, ys = qs.map(q => q.pyq.year);
    return `<section class="card pyqcard"><h2>Asked in past board papers</h2>
      <p>${qs.length} questions from ${Math.min(...ys)} to ${Math.max(...ys)}: ${w} written and ${qs.length - w} objective. You have tried ${tried}.</p>
      <div class="row"><button class="btn" id="pyqgo">Practise 8 of them</button>${w ? '<button class="btn" id="wrgo">Write 3 answers</button>' : ''}</div>
      <p class="small mute">Questions are reworded for practice, and some stay close to the original. Each one shows its paper and question number.</p></section>`;
  }

  function buildMock(ch) { return pickMock(BANK.filter(q => q.ch === ch), 10); }

  /* ----- board pattern paper and one mark mock ----- */
  const KIND = {};
  const kindOf = q => KIND[q.id] || (KIND[q.id] = q.type === 'order' ? 'order' : (v => v.opts ? 'mcq' : v.out !== undefined ? 'text' : 'num')(q.gen(SZ.rng(7))));
  /* One mark questions in the board paper are MCQs, assertion and reason, and for Computer Science short outputs */
  const oneMark = q => !q.case && kindOf(q) === 'mcq' || (subOf(q.ch).id === 'cs' && kindOf(q) === 'text' && q.diff <= 2);
  const SEC_FIT = { B: q => q.diff <= 2 ? 1 : 0.25, C: q => q.diff === 3 ? 1 : 0.3, D: q => (q.diff >= 3 ? 1 : 0.2) * (q.leaf === 'case' || kindOf(q) === 'order' ? 2 : 1), E: q => q.diff >= 4 ? 2 : q.diff === 3 ? 1 : 0.1 };
  /* Weighted draw without repeats: board relevance, chapter marks share, and a penalty for repeating a topic */
  function draw(pool, n, extra, used) {
    const perCh = {}; pool.forEach(q => perCh[q.ch] = (perCh[q.ch] || 0) + 1);
    const leafN = {}, out = []; let left = pool.filter(q => !used.has(q.id));
    if (left.length < n) left = left.concat(pool.filter(q => used.has(q.id)));
    while (out.length < n && left.length) {
      const w = left.map(q => MOCK_W[relOf(q)] * adaptW(q) * (MARKS[q.ch] / perCh[q.ch]) * extra(q) / (1 + 2 * (leafN[q.ch + ':' + q.leaf] || 0)) + 1e-6);
      let x = Math.random() * w.reduce((p, c) => p + c, 0), i = 0;
      while (i < left.length - 1 && (x -= w[i]) > 0) i++;
      const q = left.splice(i, 1)[0]; leafN[q.ch + ':' + q.leaf] = (leafN[q.ch + ':' + q.leaf] || 0) + 1; used.add(q.id); out.push(q);
    }
    return out;
  }
  const mockSel = {};
  const selChs = () => { const set = mockSel[SUB.id] || (mockSel[SUB.id] = new Set(CHS())); return CHS().filter(ch => set.has(ch)); };
  function paperPlan(chs) {
    const all = chs.length === CHS().length, frac = chs.reduce((a, ch) => a + MARKS[ch], 0) / CHS().reduce((a, ch) => a + MARKS[ch], 0);
    const secs = SUB.pattern.map(([sec, marks, n]) => ({ sec, marks, n: all ? n : Math.max(1, Math.round(n * frac)) }));
    return { secs, q: secs.reduce((a, x) => a + x.n, 0), marks: secs.reduce((a, x) => a + x.n * x.marks, 0) };
  }
  function buildPaper(chs) {
    const pool = BANK.filter(q => chs.includes(q.ch)), used = new Set(), items = [];
    for (const { sec, marks, n } of paperPlan(chs).secs) {
      /* Section D in Physics and Chemistry is case based: whole case studies, four one mark parts each */
      if (sec === (SUB.caseSec || 'D') && SUB.id !== 'cs') { const cs = buildCases(chs, n, used, sec); if (cs.length) { items.push(...cs); continue; } }
      const cand = sec === 'A' ? pool.filter(oneMark) : pool.filter(q => !q.ar && !q.case);
      const fit = sec === 'A' ? (q => q.ar ? 1.6 : 1) : (q => SEC_FIT[sec](q) * (kindOf(q) === 'mcq' ? 0.3 : 1));
      for (const q of draw(cand, n, fit, used)) items.push({ id: q.id, seed: (Math.random() * 1e9) | 0, why: '', bucket: 'mock', sec, marks });
    }
    return items;
  }
  /* Case studies: n whole cases from the chosen chapters, parts in order */
  const casesFor = chs => (window.SZCASE || []).filter(c => chs.includes(c.ch));
  function buildCases(chs, n, used, sec) {
    const pool = SZ.rng(Date.now()).shuffle(casesFor(chs).slice()), seen = new Set(S.attempts.filter(a => /-case\d+-/.test(a.qid || '')).map(a => a.qid.replace(/-\d+$/, '')));
    pool.sort((a, b) => (seen.has(a.id) ? 1 : 0) - (seen.has(b.id) ? 1 : 0));
    const pick = pool.slice(0, n), roman = ['i', 'ii', 'iii', 'iv', 'v'];
    return pick.flatMap((c, k) => c.ids.map((id, j) => { if (used) used.add(id); return { id, seed: 1, why: `Case study ${k + 1} of ${pick.length}, part (${roman[j]})`, bucket: 'mock', sec: sec || SUB.caseSec || 'D', marks: 1 }; }));
  }
  /* Chemistry reactions drill: 15 quick name-reaction and reagent questions, least recently seen first */
  function buildRx(chs) {
    let pool = BANK.filter(q => q.rx && chs.includes(q.ch)); if (pool.length < 5) pool = BANK.filter(q => q.rx && subOf(q.ch) === SUB);
    const last = {}; for (const a of S.attempts) if (a.qid) last[a.qid] = Math.max(last[a.qid] || 0, a.t || 0);
    const R = SZ.rng(Date.now());
    return R.shuffle(pool).sort((a, b) => (last[a.id] || 0) - (last[b.id] || 0)).slice(0, 15).map(q => ({ id: q.id, seed: (Math.random() * 1e9) | 0, why: '', bucket: 'mock', sec: 'A', marks: 1 }));
  }
  function buildOneMark(chs) {
    const pool = BANK.filter(q => chs.includes(q.ch) && oneMark(q));
    return SZ.rng(Date.now()).shuffle(draw(pool, 20, q => q.ar ? 1.6 : 1, new Set())).map(q => ({ id: q.id, seed: (Math.random() * 1e9) | 0, why: '', bucket: 'mock', sec: 'A', marks: 1 }));
  }
  function mockHistory(title) {
    const runs = {};
    for (const a of S.attempts) if (a.mode === title && a.sid && !isExtra(a)) (runs[a.sid] = runs[a.sid] || []).push(a);
    return Object.entries(runs).map(([sid, at]) => { const mk = at.some(a => a.mk); return { t: +sid, n: mk ? at.reduce((p, a) => p + (a.mk || 0), 0) : at.length, ok: mk ? at.reduce((p, a) => p + (a.got != null ? a.got : a.correct ? a.mk || 0 : 0), 0) : at.filter(a => a.correct).length, unit: mk ? ' marks' : '', q: at.length }; }).filter(x => x.q >= 3).sort((a, b) => a.t - b.t);
  }
  function lastResult(title) {
    const h = mockHistory(title), last = h[h.length - 1], best = h.reduce((m, x) => Math.max(m, x.ok / x.n), 0);
    return last ? `<b>${last.unit ? halfTxt(last.ok) : last.ok} of ${last.n}</b> <span class="small mute">${fmtDate(last.t)}${h.length > 1 ? `, best ${Math.round(best * 100)}% in ${h.length} tries` : ''}</span>` : '<span class="small mute">Not taken yet</span>';
  }
  function renderMock() {
    const chs = selChs(), plan = paperPlan(chs), all = chs.length === CHS().length, np = nextPaper(), open = openSessions().filter(s => subOf(BYID[s.items[0].id].ch) === SUB && (s.exam || s.paper));
    const ones = BANK.filter(q => chs.includes(q.ch) && oneMark(q)).length, nAll = papersFor(SUB).length, nDone = papersFor(SUB).filter(p => mockHistory(paperTitle(p)).length).length;
    const tile = (id, h, text, title, btn, dis) => `<div class="card tile"><h3>${h}</h3><p class="small">${text}</p><p class="small tres">${lastResult(title)}</p><button class="btn" id="${id}"${dis ? ' disabled' : ''}>${btn}</button></div>`;
    app.innerHTML = `<div class="pagehead"><div><h1>Papers and mocks in ${esc(SUB.name)}</h1><p>Whole papers build speed and stamina. Short mocks fix one thing at a time.</p></div></div>
      ${open.length ? resumeCard(open) : ''}
      ${np ? `<section class="card nextpaper"><div><p class="lab">${nDone ? 'Next paper' : 'Start here'}</p><h2>${esc(np.paper)}</h2><p class="small mute">${np.order.length} questions, ${np.marks} marks, ${Math.round(180 * np.marks / SUB.total / 30) / 2} hours. ${nDone ? `You have done ${nDone} of ${nAll}.` : `One of ${nAll} real papers here.`}</p>
        <p class="small"><b>As an exam:</b> a clock, answers in any order, skip and flag, marking at the end. You can pause and come back. <b>As practice:</b> the answer shows after every question.</p></div>
        <div class="row"><button class="btn primary" data-exam="${np.key}">Sit it as an exam</button><button class="btn" data-past="${np.key}">Practise it</button></div></section>` : ''}
      ${officialCard()}
      <h2>All past papers</h2>
      <p class="small mute">CBSE sets a different paper for each group of regions (a series), in three sets that share most questions. A question that appears in several sets counts once in your progress.</p>
      ${pastPaperList()}
      <p class="small mute credit">Questions are based on CBSE Class 12 board papers. Copyright in the original papers and marking schemes belongs to the Central Board of Secondary Education (CBSE), <a href="https://www.cbse.gov.in" target="_blank" rel="noopener">www.cbse.gov.in</a>. Questions are reworded for practice, and some stay close to the original. Questions marked "Corrected" differ from the printed paper because the original had an error. See the original <a href="${SZPAPERS_LINKS.qp}" target="_blank" rel="noopener">question papers</a> and <a href="${SZPAPERS_LINKS.ms}" target="_blank" rel="noopener">marking schemes</a>.</p>
      <h2>Short mocks</h2>
      <div class="grid tiles">
        ${tile('onemark', 'One mark mock', `${Math.min(20, ones)} questions of the Section A type. Section A carries ${SUB.pattern[0][2]} of the ${SUB.total} marks.`, ONEMARK(), 'Start', ones < 5)}
        ${tile('casemock', 'Case studies', `Two passages with four parts each, as in Section ${SUB.caseSec || 'D'}.`, CASEMOCK(), 'Start', !casesFor(chs).length)}
        ${tile('paper', 'Board pattern paper', `${plan.q} on-screen questions for ${plan.marks} marks, in the board's sections.`, PAPER(), 'Start', !chs.length)}
        ${BANK.some(q => q.rx && subOf(q.ch) === SUB) ? tile('rxdrill', 'Reactions drill', '15 quick questions on name reactions, reagents and conversions.', RXDRILL(), 'Start') : ''}
      </div>
      <details class="card more" id="chsel"${mockSel[SUB.id + ':open'] ? ' open' : ''}><summary><b>Chapters in these mocks</b> <span class="small mute">${all ? 'all chapters' : chs.length + ' of ' + CHS().length + ' chosen'}</span></summary>
        <div class="chips">${CHS().map(ch => `<button class="chip ${chs.includes(ch) ? 'on' : ''}" data-sel="${ch}" aria-pressed="${chs.includes(ch)}">${chNo(ch)}. ${esc(CHAPTERS[ch])}</button>`).join('')}</div>
        <p class="row"><button class="btn" id="selall">All chapters</button><button class="btn" id="selnone">Clear</button></p></details>
      <details class="card more"><summary><b>Chapter mocks</b> <span class="small mute">ten questions from one chapter, weighted to what the board asks most</span></summary>
        <ul class="plist">${CHS().map(ch => `<li class="prow"><div><b>Ch ${chNo(ch)}: ${esc(CHAPTERS[ch])}</b></div><div class="pres">${lastResult(mockTitle(ch))}</div><div class="row"><button class="btn" data-mock="${ch}">${mockHistory(mockTitle(ch)).length ? 'Retake' : 'Start'}<span class="sr"> chapter ${chNo(ch)} mock</span></button></div></li>`).join('')}</ul></details>
      <details class="card more marking"><summary><b>How answers are marked here</b> <span class="small mute">the CBSE step-marking method</span></summary>
        <ul class="small"><li>Marks go to value points, in half marks. A correct method in your own words earns the same as the model answer.</li>
        <li>A right value with a missing or wrong unit loses half a mark, not the whole question.</li>
        <li>In a longer numerical, the right formula earns half a mark even when the final value is wrong.</li>
        <li>In an ordering question, each step in the right place earns its share, rounded down to the half mark.</li>
        <li>A wrong option scores zero. There is no negative marking.</li></ul>
        <p class="small mute">Written answers are marked by you against the value points. Topic labels such as "Board: High" are estimates from unit marks and the questions that recur in recent papers.</p></details>`;
    const set = mockSel[SUB.id];
    const reSel = () => { mockSel[SUB.id + ':open'] = 1; const y = window.scrollY; renderMock(); subTabs(); window.scrollTo(0, y); };
    app.querySelectorAll('[data-sel]').forEach(b => b.addEventListener('click', () => { const ch = +b.dataset.sel; if (set.has(ch)) set.delete(ch); else set.add(ch); reSel(); }));
    $('#selall').addEventListener('click', () => { CHS().forEach(ch => set.add(ch)); reSel(); });
    $('#selnone').addEventListener('click', () => { set.clear(); reSel(); });
    $('#paper').addEventListener('click', () => startSession(buildPaper(selChs()), PAPER(), { test: true, mock: true, paper: true, exam: true }));
    $('#onemark').addEventListener('click', () => startSession(buildOneMark(selChs()), ONEMARK(), { test: true, mock: true, paper: true }));
    $('#casemock').addEventListener('click', () => startSession(buildCases(selChs(), 2), CASEMOCK(), { test: true, mock: true, paper: true }));
    if ($('#rxdrill')) $('#rxdrill').addEventListener('click', () => startSession(buildRx(selChs()), RXDRILL(), { test: true, mock: true }));
    const paperGo = (b, exam) => { const p = PAPERS.find(x => x.key === (b.dataset.past || b.dataset.exam)), was = openSessions().find(s => s.title === paperTitle(p) && !!s.exam === exam); if (was) { session = was; return go('play'); } startSession(buildPastPaper(p), paperTitle(p), { test: true, mock: true, paper: true, exam }); };
    app.querySelectorAll('[data-past]').forEach(b => b.addEventListener('click', () => paperGo(b, false)));
    app.querySelectorAll('[data-exam]').forEach(b => b.addEventListener('click', () => paperGo(b, true)));
    app.querySelectorAll('[data-mock]').forEach(b => b.addEventListener('click', () => { const ch = +b.dataset.mock; startSession(buildMock(ch), mockTitle(ch), { test: true, mock: true }); }));
    bindResume(); bindOfficial();
  }

  function reviewCard(q, open, bare) {
    const r = (window.SZR || {})[q.ch + ':' + q.leaf]; if (!r) return '';
    return `<details class="review" ${open ? 'open' : ''}><summary>${bare ? '' : 'Read up: '}${esc(r.title)} ${relTag(q)}</summary>
      <p>${r.idea}</p>
      ${((window.SZF || {})[q.ch + ':' + q.leaf] || []).map(f => `<figure class="fig">${f.svg}<figcaption>${f.cap}</figcaption></figure>`).join('')}
      <div class="formulas">${r.f.map(x => `<div>${x}</div>`).join('')}</div>
      <p><b>Common trap.</b> ${r.trap}</p>
      <p class="hook"><b>Remember.</b> ${r.hook}</p></details>`;
  }

  /* ---------- tests built from mistakes ---------- */
  function weakLeafKeys(ch) {
    const keys = new Set();
    for (const m of Object.values(S.mistakes)) { const q = BYID[m.qid]; if (q && q.ch === ch && m.status !== 'closed') keys.add(q.ch + ':' + q.leaf); }
    for (const a of S.attempts) if (a.ch === ch && !a.correct && Date.now() - a.t < 21 * DAY) keys.add(a.leaf.split(':').slice(0, 2).join(':'));
    for (const l of LEAVES) if (l.ch === ch) { const st = leafState(l.key); if (st.seen && st.m < 60) keys.add(l.ch + ':' + l.leaf); }
    const live = new Set(BANK.filter(q => q.ch === ch).map(q => q.ch + ':' + q.leaf));
    return new Set([...keys].filter(k => live.has(k)));
  }
  function buildTest(ch) {
    const keys = weakLeafKeys(ch);
    const r = SZ.rng(Date.now());
    let pool = r.shuffle(BANK.filter(q => q.ch === ch && keys.has(q.ch + ':' + q.leaf)));
    /* Top up with other questions from the chapter so a test is never tiny */
    if (pool.length < 8) pool = pool.concat(r.shuffle(BANK.filter(q => q.ch === ch && !pool.includes(q))).slice(0, 8 - pool.length));
    return pool.slice(0, 10).map(q => ({ id: q.id, seed: (Math.random() * 1e9) | 0, why: 'No hints, one attempt', bucket: 'test' }));
  }
  function testChapters() { return CHS().map(ch => ({ ch, n: weakLeafKeys(ch).size })).filter(x => x.n > 0).sort((a, b) => b.n - a.n); }

  /* Spaced revision is packed towards the exam of the subject each attempt belongs to */
  const srsFor = (s, a, now) => SZ.srsUpdate(s, a, now, examFor(subOf(a.ch || 1)));

  /* ---------- views ---------- */
  let view = 'home', session = null;
  function setSubject(id) {
    if (!SUBJECTS[id] || SUB.id === id) return;
    if (view === 'play' && session) { if (session.exam && session.exam.phase === 'write') examTime(Date.now()); keepSession(); if (readOpen().some(s => s.start === session.start)) toast('Saved. Continue from the Today page.'); }
    SUB = SUBJECTS[id]; S.subject = id; LEAVES = allLeaves(); persist();
    const t = progTab; chOpen = refCh = 0; stopClock(); session = null; CUR = null; progTab = view === 'progress' ? t : 'overview';
    view = view === 'play' || view === 'setup' ? 'home' : view; push(); render(); window.scrollTo(0, 0);
  }
  document.querySelectorAll('#subj button').forEach(b => b.addEventListener('click', () => setSubject(b.dataset.sub)));
  /* Every screen has its own address (#/papers, #/chapter/5), so the browser's back button and a reload work as expected. */
  const TITLES = { home: 'Today', weeks: 'Week by week', blueprint: 'Exam plan', chapters: 'Chapters', reference: 'Reference sheets', mock: 'Papers and mocks', notebook: 'Mistakes', progress: 'Progress', settings: 'Settings', about: 'About and sources', play: 'Practice', setup: 'Welcome' };
  const PATHS = { home: 'today', weeks: 'weeks', blueprint: 'plan', chapters: 'chapters', reference: 'sheets', mock: 'papers', notebook: 'mistakes', progress: 'progress', settings: 'settings', about: 'about', play: 'practice', setup: 'welcome' };
  const pathOf = () => '#/' + (view === 'chapters' && chOpen ? 'chapter/' + chOpen : view === 'reference' && refCh ? 'sheet/' + refCh : view === 'progress' && progTab !== 'overview' ? 'progress/' + progTab : PATHS[view]);
  function readPath() {
    const [p, x] = location.hash.replace(/^#\/?/, '').split('/'), n = +x;
    if (p === 'chapter' && CHAPTERS[n]) return { v: 'chapters', ch: n };
    if (p === 'sheet' && CHAPTERS[n]) return { v: 'reference', ch: n };
    const v = Object.keys(PATHS).find(k => PATHS[k] === p); if (!v || v === 'play' || v === 'setup') return null;
    return { v, tab: v === 'progress' && PTABS.some(t => t[0] === x) ? x : 'overview' };
  }
  function push(replace) { try { const u = pathOf(); if (location.hash === u) return; history[replace ? 'replaceState' : 'pushState'](null, '', u); } catch (e) {} }
  function applyPath(r) {
    chOpen = refCh = 0; progTab = r.tab || 'overview'; view = r.v;
    if (r.ch) { if (subOf(r.ch) !== SUB) { SUB = subOf(r.ch); S.subject = SUB.id; LEAVES = allLeaves(); } if (view === 'chapters') chOpen = r.ch; else refCh = r.ch; }
  }
  window.addEventListener('popstate', () => {
    if (view === 'play' && session) { if (session.exam && session.exam.phase === 'write') examTime(Date.now()); keepSession(); stopClock(); if (readOpen().some(s => s.start === session.start)) toast('Saved. Continue from the Today page.'); session = null; CUR = null; }
    applyPath(readPath() || { v: 'home' }); render(); window.scrollTo(0, 0);
  });
  function go(v) { view = v; push(); render(); window.scrollTo(0, 0); app.focus({ preventScroll: true }); }
  /* keep: leave the open chapter or sheet as set by the caller */
  function nav(v, replace, keep) {
    if (v !== 'play') { stopClock(); session = null; CUR = null; }
    if (!keep) { chOpen = refCh = 0; progTab = 'overview'; }
    view = v; push(replace); render(); window.scrollTo(0, 0); app.focus({ preventScroll: true });
  }
  /* Header, badge and page colour follow the subject on screen */
  function syncSubjectUI() {
    document.body.dataset.sub = SUB.id;
    document.querySelectorAll('#subj button').forEach(b => { const on = b.dataset.sub === SUB.id; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false'); });
    const sn = $('#subj-now'); if (sn) sn.innerHTML = `<small>Studying</small><b>${SUB.name}</b>`;
    $('#nb-count').textContent = MIS().filter(m => m.status !== 'closed').length || '';
  }
  /* Dates: always day and month in words, so 2 March never reads as 3 February */
  const fmtDate = t => new Date(t).toLocaleDateString('en-GB', { day: 'numeric', month: 'short' });
  const fmtLong = t => new Date(t).toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'short', year: 'numeric' });
  const fmtTime = t => new Date(t).toLocaleString('en-GB', { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' });
  const midnight = t => { const d = new Date(t); d.setHours(0, 0, 0, 0); return d.getTime(); };
  const dayDiff = ds => Math.round((midnight(ds + 'T12:00:00') - midnight(Date.now())) / DAY);
  const dayDiffT = t => Math.round((midnight(Date.now()) - midnight(t)) / DAY);
  const svgI = (d, x) => `<svg class="ic" viewBox="0 0 20 20" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"${x || ''}><path d="${d}"/></svg>`;
  const ICON = { tick: svgI('M4.5 10.5l3.6 3.6 7.4-8'), up: svgI('M4 13.5l4-4 3 3 5.5-6 M12.5 6.5h4v4'), clock: svgI('M10 5.5V10l3 2 M17 10a7 7 0 1 1-14 0 7 7 0 0 1 14 0z'), goal: svgI('M5 17V3.5 M5 4h9.5l-2 3 2 3H5'), chart: svgI('M4 16.5h12 M6 14v-3 M10 14V6 M14 14V9'), dot: svgI('M6 10h8') };
  /* Past paper questions that differ from the printed paper, or whose answer differs from the published key */
  const fixTag = q => !q.pyq || !q.pyq.fix ? '' : q.pyq.fix === 'q' ? '<span class="tag fixq" title="The printed question had an error. It is corrected here.">Corrected</span>' : '<span class="tag fixq" title="The published key looks wrong. The solution explains why.">Answer differs from CBSE\'s key</span>';
  /* Tap a diagram to open it large; on a phone it can be panned and pinch zoomed */
  document.addEventListener('click', e => {
    const z = document.querySelector('.figzoom'); if (z) { z.remove(); return; }
    const f = e.target.closest && e.target.closest('figure.fig:not(.xfig)'); if (!f || e.target.closest('a,button')) return;
    const d = document.createElement('div'); d.className = 'figzoom'; d.setAttribute('role', 'dialog');
    const fc = f.querySelector('figcaption'); d.innerHTML = `<p class="small">Tap anywhere to close</p>${f.querySelector('svg').outerHTML}${fc ? `<p>${fc.innerHTML}</p>` : ''}`;
    document.body.appendChild(d);
  });
  document.querySelectorAll('#nav button').forEach(b => b.addEventListener('click', () => nav(b.dataset.view)));
  document.querySelectorAll('[data-foot]').forEach(b => b.addEventListener('click', () => nav(b.dataset.foot)));
  if ($('#set-btn')) $('#set-btn').addEventListener('click', () => nav('settings'));
  $('#go-home').addEventListener('click', () => nav('home'));

  function render() {
    const gb = $('#gbanner');
    if (gb && TRIAL) { gb.hidden = false; gb.classList.add('trial'); gb.innerHTML = 'Trial mode: practise freely. Nothing here reaches the student\'s progress or the guardian view. <button class="btn" id="tr-reset">Start over</button> <button class="btn" id="tr-exit">Exit trial</button>'; $('#tr-exit').onclick = trialExit; $('#tr-reset').onclick = trialReset; }
    else if (gb) { gb.hidden = !guardian; if (guardian) { gb.innerHTML = ''; gb.append(document.createTextNode( S.profile.name ? `Guardian view: ${S.profile.name}'s progress, read-only.${guardianAt ? ' Last saved ' + fmtTime(guardianAt) + '.' : ''}` : 'Guardian view: no progress has been saved to the cloud yet. It appears here after the student signs in and practises.')); const t = document.createElement('button'); t.className = 'btn'; t.id = 'tr-go'; t.textContent = 'Try it as a student'; t.onclick = trialEnter; gb.append(' ', t); } }
    if (guardian && !S.profile.name) { app.innerHTML = '<div class="card narrow"><h1>Nothing to show yet</h1><p class="mute">Progress appears here once the student has signed in to ' + BRAND + ' with their Google account and answered a few questions.</p><div class="row"><button class="btn primary" id="g-ref0">Check again</button><button class="btn" id="g-try0">Try it as a student</button><button class="btn" id="g-out0">Sign out</button></div></div>'; $('#g-ref0').addEventListener('click', () => SYNC.syncNow()); $('#g-out0').addEventListener('click', guardianOut); $('#g-try0').addEventListener('click', trialEnter); return; }
    if (!S.profile.name) view = 'setup'; else if (view === 'setup') view = 'home';
    document.body.dataset.view = view;
    document.title = (view === 'chapters' && chOpen ? CHAPTERS[chOpen] : TITLES[view]) + ' | ' + BRAND;
    syncSubjectUI();
    const phone = matchMedia('(max-width:700px)').matches, grp = { blueprint: 'weeks', reference: 'chapters', notebook: 'mock' };
    document.querySelectorAll('#nav button').forEach(b => { const on = b.dataset.view === view || (phone && grp[view] === b.dataset.view); b.classList.toggle('on', on); if (on) b.setAttribute('aria-current', 'page'); else b.removeAttribute('aria-current'); });
    const gear = $('#set-btn'); if (gear) gear.classList.toggle('on', view === 'settings');
    ({ home: renderHome, weeks: renderWeeks, blueprint: renderBlueprint, chapters: renderChapters, notebook: renderNotebook, progress: renderProgress, reference: renderReference, mock: renderMock, settings: renderSettings, about: renderAbout, play: renderPlay, setup: renderSetup })[view]();
    subTabs();
  }
  /* Wide tables and code scroll sideways: let the keyboard reach them. Options that hold a formula get it in words. */
  { let queued = false; new MutationObserver(() => { if (queued) return; queued = true; requestAnimationFrame(() => { queued = false;
    app.querySelectorAll('.scroll:not([tabindex]),pre.code:not([tabindex]),table.data:not([tabindex])').forEach(s => { if (s.closest('.opt') || s.scrollWidth <= s.clientWidth + 1) return; s.tabIndex = 0; if (s.tagName !== 'TABLE') { s.setAttribute('role', 'region'); s.setAttribute('aria-label', s.tagName === 'PRE' ? 'Code, scrolls sideways' : 'Table, scrolls sideways'); } });
    if (window.SZTeX && window.SZTeX.say) app.querySelectorAll('.opt:not([aria-label])').forEach(b => { if (b.querySelector('.katex')) b.setAttribute('aria-label', window.SZTeX.say(b)); });
  }); }).observe(app, { childList: true, subtree: true }); }
  /* On a phone the side menu becomes five tabs; Exam plan, Reference and Mistakes are reached through these section tabs */
  const TABS = { weeks: [['weeks', 'Week by week'], ['blueprint', 'Exam plan']], blueprint: 'weeks', chapters: [['chapters', 'Chapters'], ['reference', 'Reference sheets']], reference: 'chapters', mock: [['mock', 'Papers and mocks'], ['notebook', 'Mistakes']], notebook: 'mock' };
  function subTabs() {
    const g = typeof TABS[view] === 'string' ? TABS[view] : view; const tabs = TABS[g];
    if (!Array.isArray(tabs) || (view === 'reference' && refCh) || (view === 'chapters' && chOpen)) return;
    const n = MIS().filter(m => m.status !== 'closed').length;
    app.insertAdjacentHTML('afterbegin', `<nav class="subtabs" aria-label="In this section">${tabs.map(([v, t]) => `<button data-tab="${v}" class="${v === view ? 'on' : ''}"${v === view ? ' aria-current="page"' : ''}>${t}${v === 'notebook' && n ? ` (${n})` : ''}</button>`).join('')}</nav>`);
    app.querySelectorAll('[data-tab]').forEach(b => b.addEventListener('click', () => nav(b.dataset.tab)));
  }

  function renderSetup() {
    app.innerHTML = `<div class="setup"><div class="setupcopy"><p class="eyebrow">CBSE Class 12, boards 2027</p>
      <h1>One good session a day. Ready for the board exam.</h1>
      <ul class="winlist"><li>${ICON.tick}<span><b>A clear plan each day.</b> A warm-up, a main session and one written answer.</span></li><li>${ICON.tick}<span><b>Real board questions.</b> Past papers from ${Math.min(...PAPERS.map(p => p.year))} to ${Math.max(...PAPERS.map(p => p.year))}, marked by the CBSE step-marking method.</span></li><li>${ICON.tick}<span><b>Mistakes that turn into marks.</b> Every miss comes back until you have beaten it twice.</span></li></ul></div>
      <form id="f-setup" class="card">
        <label class="fld">Your first name<input type="text" id="s-name" required maxlength="30" autocomplete="given-name" value="${esc(S.profile.name)}"></label>
        <details><summary>Exam dates <span class="small mute">set to the CBSE 2027 date sheet</span></summary><div class="flds">${bySoon().map(s => `<label class="fld">${esc(s.name)}<input type="date" data-exd="${s.id}" value="${esc(examDate(s) || '')}"></label>`).join('')}</div></details>
        <button class="btn primary big" type="submit">Start</button>
        <div class="setupalt">${SYNC && SYNC.ready ? `<p class="small mute">Used ${BRAND} before? Bring your progress back.</p><div class="row"><button class="btn" type="button" id="g-in0">${SYNC.user ? 'Restoring your progress…' : 'Sign in with Google'}</button>` : '<div class="row">'}<label class="btn" for="imp0">Restore a backup file</label><input type="file" id="imp0" accept="application/json,.json" hidden></div></div>
      </form></div>`;
    if ($('#g-in0')) $('#g-in0').addEventListener('click', () => SYNC.signIn());
    $('#f-setup').addEventListener('submit', e => { e.preventDefault(); const n = $('#s-name').value.trim(); if (!n) return $('#s-name').focus(); S.profile.name = n; app.querySelectorAll('[data-exd]').forEach(i => { const s = SUBJECTS[i.dataset.exd]; if (i.value !== (examDate(s) || '')) S.profile[s.examKey] = i.value; }); S.profile.u = Date.now(); save(); nav('home', true); });
    $('#imp0').addEventListener('change', importFile);
  }

  function countdownStrip() {
    const subs = Object.values(SUBJECTS).filter(s => examFor(s) && examFor(s) > Date.now() - DAY).sort((a, b) => examFor(a) - examFor(b)); if (!subs.length) return '';
    return `<ul class="cds">${subs.map(s => { const d = Math.max(0, dayDiff(examDate(s))); return `<li style="--c:var(--${s.id})"${s === SUB ? ' class="cur"' : ''}><b>${d === 0 ? 'Today' : d}</b><span>${d === 0 ? '' : d === 1 ? 'day to ' : 'days to '}${esc(s.name)}<small>${fmtDate(Date.parse(examDate(s) + 'T00:00:00'))}</small></span></li>`; }).join('')}</ul>`;
  }
  function renderHome() {
    morningSubject(); syncSubjectUI();
    const h = new Date().getHours(), P = planState(), I = streakInfo(), open = openSessions(), r = recommend();
    const hello = h < 4 ? 'Good evening' : h < 12 ? 'Good morning' : h < 17 ? 'Good afternoon' : 'Good evening';
    const last = S.attempts.length ? S.attempts[S.attempts.length - 1].t : null, away = last ? Math.floor((Date.now() - last) / DAY) : null;
    const mLen = mainLen(), light = isLight(dayKey(Date.now()), planSet()), left = P.steps.filter(s => !s.done), mins = left.reduce((a, s) => a + (s.id === 'warm' ? 5 : s.id === 'main' ? mLen : 10), 0);
    const lead = (h >= 23 || h < 4) && !P.all && S.attempts.length ? 'It is late. One short step at most, then sleep: rest is when memory settles.' : !S.attempts.length ? 'Three short steps a day. Start with the first one: it takes five minutes and shows where to begin.'
      : P.all ? 'All three steps are done for today.'
      : P.done ? `${P.done === 2 ? 'One step' : 'Two steps'} left today, about ${mins} minutes.`
      : away >= 3 ? `Welcome back. A five minute warm-up is enough to get going again.`
      : light ? `A light day: three short steps, about ${mins} minutes in all.`
      : `Three steps today, about ${mins} minutes in all.`;
    const recTxt = r && r.sub !== SUB && !P.done ? `<p class="small rec">Suggested today: <button class="btn link" data-gosub="${r.sub.id}">${esc(r.sub.name)}</button> because ${esc(r.why)}.</p>` : r && r.sub === SUB && !P.done && S.attempts.length ? `<p class="small rec mute">${esc(SUB.name)} is suggested today because ${esc(r.why)}.</p>` : '';
    app.innerHTML = `
      <header class="hello"><div><h1>${hello}, ${esc(S.profile.name)}</h1><p class="lead">${lead}</p>${recTxt}</div>${countdownStrip()}</header>
      ${open.length ? resumeCard(open) : ''}
      <div class="home">
        <div class="hcol">${planCard()}${estimateCard(SUB)}</div>
        <div class="hcol">${weekCard()}${winsCard()}${tipCard()}</div>
      </div>
      ${SYNC && SYNC.ready && !SYNC.user && S.attempts.length ? `<div class="card syncnudge"><p><b>Keep your progress safe.</b> <span class="mute">Sign in with Google once and your practice history follows you to any device.</span></p><button class="btn" id="g-in1">Sign in with Google</button></div>` : ''}
      <h2>More ways to practise ${esc(SUB.name)}</h2>
      <div class="ways">
        <button class="way" data-mode="formula"><b>${SUB.arena.title}</b><span>${SUB.arena.text}</span></button>
        <button class="way" data-mode="mixed"><b>Mixed questions</b><span>Any chapter, with no chapter label, as in the exam.</span></button>
        <button class="way" data-mode="notebook"><b>Your mistakes</b><span>Beat each one twice with new numbers to close it.</span></button>
        <button class="way" data-mode="mock"><b>Papers and mocks</b><span>Sit a past paper against the clock.</span></button>
      </div>`;
    app.querySelectorAll('[data-len]').forEach(b => b.addEventListener('click', () => { const n = +b.dataset.len, d = dayKey(Date.now()), lt = isLight(d, planSet()); if (!lt) planLen = n; try { localStorage.setItem(lt ? 'sz-len-light' : 'sz-len', lt ? d + '|' + n : n); } catch (e) {} const y = window.scrollY; renderHome(); window.scrollTo(0, y); const on = app.querySelector('.len.on'); if (on) on.focus({ preventScroll: true }); }));
    app.querySelectorAll('[data-step]').forEach(b => b.addEventListener('click', () => startStep(b.dataset.step)));
    app.querySelectorAll('[data-gosub]').forEach(b => b.addEventListener('click', () => setSubject(b.dataset.gosub)));
    app.querySelectorAll('[data-view-go]').forEach(b => b.addEventListener('click', () => nav(b.dataset.viewGo)));
    app.querySelectorAll('[data-openfocus]').forEach(b => b.addEventListener('click', () => openChapter(+b.dataset.openfocus)));
    if ($('#nextwin')) $('#nextwin').addEventListener('click', () => nextWinNow && nextWinNow.go());
    if ($('#g-in1')) $('#g-in1').addEventListener('click', () => SYNC.signIn());
    bindResume();
    app.querySelectorAll('[data-mode]').forEach(b => b.addEventListener('click', () => {
      const m = b.dataset.mode;
      if (m === 'notebook' || m === 'mock') return nav(m);
      if (m === 'formula') startSession(compose(15, { kind: SUB.arena.kind }), SUB.arena.title);
      if (m === 'mixed') startSession(compose(15, { mixed: true }).map(i => Object.assign(i, { mixed: true })), 'Mixed Challenge');
    }));
  }

  /* ---------- board score estimate (out of 100) ----------
     Theory: each chapter's board marks times how well its topics are known. The range is honest about coverage:
     the low end counts untried topics as zero, the high end assumes they go as well as the tried ones. Recent
     papers and mocks with marks (last 45 days) pull both ends towards the paper score. Internal: practical or
     internal assessment marks, full marks unless set in Settings. Goals: 95 for Physics, Chemistry and Maths, 90 for Computer Science. */
  const GOAL = { phy: 95, chem: 95, math: 95, cs: 90 };
  const internalOf = sub => { const v = ((S.profile || {}).internal || {})[sub.id], max = 100 - sub.total; return v != null && v !== '' && !isNaN(v) ? Math.max(0, Math.min(max, +v)) : max; };
  /* Leaves of a subject with their attempts, built once per screen and reused for every date of the trend */
  function leafIndex(sub) {
    const leaves = {}; for (const q of BANK) if (subOf(q.ch) === sub) { const k = leafKey(q); leaves[k] = leaves[k] || { key: k, ch: q.ch, at: [] }; }
    for (const a of S.attempts) if (leaves[a.leaf]) leaves[a.leaf].at.push(a);
    return Object.values(leaves);
  }
  /* The estimate as it stood at time t. Mastery is recomputed from the answers given by then. The likely range
     adds the sampling spread of the paper score (about 2 standard errors) to the coverage range. */
  function boardEstimate(sub, t, idx) {
    t = t || Date.now(); idx = idx || leafIndex(sub);
    const T = sub.total, inn = internalOf(sub);
    const ls = idx.map(l => { const at = l.at.filter(a => a.t <= t); return { ch: l.ch, seen: at.length > 0, m: at.length ? SZ.mastery(at, t).m : 0 }; });
    const seenAll = ls.filter(l => l.seen), avg = seenAll.length ? seenAll.reduce((p, l) => p + l.m, 0) / seenAll.length / 100 : 0;
    let lo = 0, hi = 0;
    for (const ch of subChs(sub)) {
      const c = ls.filter(l => l.ch === ch); if (!c.length) continue;
      const known = c.filter(l => l.seen).reduce((p, l) => p + l.m / 100, 0), unseen = c.length - c.filter(l => l.seen).length;
      lo += MARKS[ch] * known / c.length; hi += MARKS[ch] * (known + unseen * avg) / c.length;
    }
    const recent = S.attempts.filter(a => a.t <= t && t - a.t < 45 * DAY && subOf(a.ch) === sub && a.mk && a.got != null && /^(Past paper|Board pattern paper|One mark mock|Case study)/.test(a.mode || ''));
    const own = (S.papers || []).filter(p => !p.del && p.sub === sub.id && p.t <= t && t - p.t < 45 * DAY), nq = recent.length + own.reduce((p, x) => p + x.of / 2, 0);
    const mk = recent.reduce((p, a) => p + a.mk, 0) + own.reduce((p, x) => p + x.of, 0), pr = mk ? (recent.reduce((p, a) => p + a.got, 0) + own.reduce((p, x) => p + x.got, 0)) / mk : 0, w = Math.min(0.6, mk / (2 * T));
    if (mk) { const se = 2 * Math.sqrt(Math.max(pr * (1 - pr), 0.02) / nq) * T * w; lo = (1 - w) * lo + w * pr * T - se; hi = (1 - w) * hi + w * pr * T + se; }
    lo = Math.max(inn, Math.round(lo + inn)); hi = Math.min(100, Math.round(hi + inn));
    const goal = GOAL[sub.id] || 90, n = ls.length ? S.attempts.filter(a => a.t <= t && subOf(a.ch) === sub && !isExtra(a)).length : 0;
    return { sub, lo, hi, mid: Math.round((lo + hi) / 2), goal, inn, innMax: 100 - T, T, coverage: ls.length ? Math.round(100 * seenAll.length / ls.length) : 0, papers: new Set(recent.map(a => a.sid)).size + own.length, paperPct: mk ? Math.round(100 * pr) : null, needT: goal - inn, n };
  }
  /* Mocks and papers with marks, one entry per sitting: board equivalent = share of marks x theory + internal */
  function mockSittings(sub) {
    const by = {};
    for (const a of S.attempts) { if (subOf(a.ch) !== sub || !a.mk || a.got == null || !/^(Past paper|Board pattern paper|One mark mock|Case study)/.test(a.mode || '')) continue; const s = by[a.sid] = by[a.sid] || { sid: a.sid, title: a.mode, t: a.t, mk: 0, got: 0, n: 0 }; s.mk += a.mk; s.got += a.got; s.n++; s.t = Math.max(s.t, a.t); }
    for (const p of (S.papers || [])) if (!p.del && p.sub === sub.id) by['own' + p.id] = { sid: p.id, title: p.title, t: p.t, mk: p.of, got: p.got, n: 1 };
    return Object.values(by).filter(s => s.mk >= 10).sort((a, b) => a.t - b.t).map(s => Object.assign(s, { eq: Math.round(s.got / s.mk * sub.total + internalOf(sub)) }));
  }
  function estimateTrend(sub) {
    const idx = leafIndex(sub), days = [...new Set(S.attempts.filter(a => subOf(a.ch) === sub).map(a => dayKey(a.t)))].sort().slice(-60);
    const col = SUBCOL[sub.id], goal = GOAL[sub.id] || 90, mocks = mockSittings(sub);
    if (days.length < 2) return `<div class="card"><h3>Estimate over time: ${esc(sub.name)}</h3><p class="small mute">The trend appears after practice on two different days. Each mock or past paper adds a dot and narrows the range.</p></div>`;
    const noon = t => new Date(dayKey(t) + 'T12:00:00').getTime();
    const pts = days.map(d => { const t = Math.min(Date.now(), new Date(d + 'T23:59:59').getTime()); return Object.assign(boardEstimate(sub, t, idx), { t, xt: noon(t) }); });
    /* Drawn at the width it is shown at, so the labels keep their size on a phone */
    const phone = innerWidth < 700, W = phone ? 330 : 720, H = phone ? 200 : 250, L = 34, R = 12, Tp = 12, B = 28, t0 = pts[0].xt - DAY / 2, t1 = pts[pts.length - 1].xt + DAY / 2;
    const x = t => L + (W - L - R) * (t - t0) / Math.max(1, t1 - t0), y = v => Tp + (H - Tp - B) * (1 - v / 100);
    const band = pts.map(p => `${x(p.xt).toFixed(1)},${y(p.hi).toFixed(1)}`).concat(pts.slice().reverse().map(p => `${x(p.xt).toFixed(1)},${y(p.lo).toFixed(1)}`)).join(' ');
    const line = pts.map(p => `${x(p.xt).toFixed(1)},${y(p.mid).toFixed(1)}`).join(' ');
    const fmt = t => new Date(t).toLocaleDateString('en-GB', { day: 'numeric', month: 'short' });
    const grid = [0, 25, 50, 75, 100].map(v => `<line x1="${L}" x2="${W - R}" y1="${y(v)}" y2="${y(v)}" class="tg"/><text x="${L - 6}" y="${y(v) + 4}" text-anchor="end" class="tl">${v}</text>`).join('');
    const xl = [pts[0].xt, pts[Math.floor(pts.length / 2)].xt, pts[pts.length - 1].xt].map((t, i) => i === 1 && Math.min(x(t) - L, W - R - x(t)) < 90 ? '' : `<text x="${x(t)}" y="${H - 8}" text-anchor="${['start', 'middle', 'end'][i]}" class="tl">${fmt(t)}</text>`).join('');
    const dots = mocks.filter(m => noon(m.t) >= t0).map(m => `<circle cx="${x(noon(m.t)).toFixed(1)}" cy="${y(m.eq).toFixed(1)}" r="5" class="md" style="fill:${col}"><title>${esc(m.title)} · ${fmt(m.t)} · ${Math.round(m.got * 2) / 2} of ${m.mk} marks · about ${m.eq}/100</title></circle>`).join('');
    const last = pts[pts.length - 1], first = pts[0];
    const svg = `<svg class="trend" viewBox="0 0 ${W} ${H}" role="img" aria-label="Estimated board score for ${esc(sub.name)} from ${first.lo}-${first.hi} to ${last.lo}-${last.hi}, goal ${goal}">
      ${grid}<line x1="${L}" x2="${W - R}" y1="${y(goal)}" y2="${y(goal)}" class="tgoal"/><text x="${W - R}" y="${y(goal) - 5}" text-anchor="end" class="tgl">Goal ${goal}</text>
      <polygon points="${band}" style="fill:${col}" class="tband"/><polyline points="${line}" style="stroke:${col}" class="tline"/>${dots}${xl}</svg>`;
    const list = mocks.slice(-6).reverse().map(m => `<tr><td>${fmt(m.t)}</td><td>${esc(m.title.replace(/: (Physics|Chemistry|Maths|Computer Science)$/, ''))}</td><td>${Math.round(m.got * 2) / 2} / ${m.mk}</td><td><b>${m.eq}</b> / 100</td></tr>`).join('');
    const width = last.hi - last.lo, width0 = first.hi - first.lo;
    return `<div class="card"><h3>Estimate over time: ${esc(sub.name)}</h3>
      <p class="small mute" style="margin:0 0 6px">Now <b>${last.lo}–${last.hi}</b> (was ${first.lo}–${first.hi} on ${fmt(first.t)}). ${width < width0 ? `The range has narrowed from ${width0} to ${width} points.` : 'The range narrows as more topics are tried and more mocks are sat.'}</p>
      ${svg}
      <p class="small mute"><span class="key" style="background:${col};opacity:.35"></span>likely range <span class="key" style="background:${col}"></span>estimate <span class="key" style="background:${col};border-radius:50%"></span>a mock or past paper (its board equivalent) <span class="key tgk"></span>goal</p>
      ${list ? `<div class="scroll"><table class="mock"><thead><tr><th>Date</th><th>Mock or paper</th><th>Marks</th><th>Board equivalent</th></tr></thead><tbody>${list}</tbody></table></div>` : '<p class="small mute">No full mocks yet. Sit a board pattern paper or a past paper to add the first dot.</p>'}</div>`;
  }
  function estimateCard(sub, compact) {
    const E = boardEstimate(sub), gap = E.goal - E.mid, own = internalOf(sub), full = own === 100 - sub.total;
    const bar = `<div class="est-bar" role="img" aria-label="${E.n ? `Estimate ${E.lo} to ${E.hi}, goal ${E.goal}` : `Goal ${E.goal}`}">${E.n ? `<i class="band" style="left:${E.lo}%;width:${Math.max(1, E.hi - E.lo)}%"></i><i class="mid" style="left:${E.mid}%"></i>` : ''}<i class="goal" style="left:${E.goal}%"><span>Goal ${E.goal}</span></i></div>`;
    const h = compact ? `<h3>${esc(sub.name)}</h3>` : `<h2>Board score estimate</h2>`;
    if (!E.n) return `<section class="card est" style="--c:var(--${sub.id})">${h}<p class="est-none">No estimate yet</p>${bar}<p class="small mute">Twenty or so answers in ${esc(sub.name)} are enough for a first estimate.</p></section>`;
    return `<section class="card est" style="--c:var(--${sub.id})">${h}
      <p class="est-line"><b class="est-big">${E.lo === E.hi ? E.mid : E.lo + ' to ' + E.hi}</b> <span class="mute">of 100</span></p>
      ${bar}
      <p class="small">${gap <= 0 ? 'On goal at this level. Keep it there with papers.' : `For ${E.goal} you need <b>${E.needT} of ${E.T}</b> in the theory paper${full ? ', with full ' + (sub.id === 'math' ? 'internal' : 'practical') + ' marks' : ''}.`}</p>
      ${compact ? '' : `<p class="small mute">Based on ${E.coverage}% of topics tried${E.papers ? ` and ${E.papers} paper${E.papers > 1 ? 's' : ''} or mock${E.papers > 1 ? 's' : ''} in the last 45 days` : ''}. ${E.coverage < 100 ? 'Trying new topics is the fastest way to raise the low end.' : 'Full papers narrow the range most.'}</p>`}</section>`;
  }
  /* ---------- engagement: practice rating, levels, badges, daily challenge and streak ----------
     Everything here is worked out from the answer log, which sync merges as a union, so every device and the
     guardian view show the same figures. */
  /* Practice rating: chess-style. Each answer is a game against the question: a question's rating comes from its
     difficulty, the result is 1 for a clean solve, 0.5 with hints or a partial answer, 0 when wrong. */
  /* Level names describe practice only. None of them may sound like a verdict on the board exam: the board score
     estimate is the separate, labelled view of that. Thresholds unchanged since v44. */
  const LEVELS = [[0, 'Beginner'], [900, 'Developing'], [1050, 'Intermediate'], [1200, 'Proficient'], [1350, 'Advanced'], [1500, 'Expert']];
  const lvlTag = name => 'Practice: ' + name;
  const levelOf = r => { let i = 0; while (i + 1 < LEVELS.length && r >= LEVELS[i + 1][0]) i++; return { i, name: LEVELS[i][1], next: LEVELS[i + 1] || null, floor: LEVELS[i][0] }; };
  const RATING_MIN = 10;
  function ratingLog(sub) {
    let r = 1000, n = 0; const out = [];
    for (const a of S.attempts) {
      if (subOf(a.ch) !== sub || isExtra(a)) continue;
      const d = a.mk >= 5 ? 3 : a.mk >= 3 ? Math.max(a.diff || 2, 2) : (a.diff || 2);
      const qr = 850 + 150 * Math.min(4, Math.max(1, d));
      const s = a.mk && a.got != null ? Math.max(0, Math.min(1, a.got / a.mk)) : a.correct ? (a.hints || a.solutionViewed ? 0.5 : 1) : Math.min(0.5, (a.partial || 0) * 0.5);
      const e = 1 / (1 + Math.pow(10, (qr - r) / 400));
      r = Math.max(400, Math.min(2400, r + (n < 30 ? 32 : 20) * (s - e))); n++;
      out.push({ t: a.t, r });
    }
    return out;
  }
  function ratingOf(sub) {
    const log = ratingLog(sub), r = log.length ? log[log.length - 1].r : 1000;
    const wk = log.filter(x => x.t < Date.now() - 7 * DAY), r7 = wk.length ? wk[wk.length - 1].r : 1000;
    return { r: Math.round(r), n: log.length, newWeek: !wk.length, provisional: log.length < RATING_MIN, delta: Math.round(r - r7), best: Math.round(log.reduce((m, x) => Math.max(m, x.r), 1000)), log };
  }
  function spark(log, col) {
    if (log.length < 2) return '';
    const days = []; const t0 = Date.now() - 30 * DAY; let last = 1000;
    for (const x of log) if (x.t < t0) last = x.r;
    for (let i = 30; i >= 0; i--) { const end = Date.now() - i * DAY; for (const x of log) if (x.t <= end && x.t > end - DAY) last = x.r; days.push(last); }
    const lo = Math.min(...days) - 10, hi = Math.max(...days) + 10, W = 220, H = 44;
    const pts = days.map((v, i) => (i * W / 30).toFixed(1) + ',' + (H - (v - lo) / (hi - lo) * H).toFixed(1)).join(' ');
    return `<svg class="spark" viewBox="0 0 ${W} ${H}" preserveAspectRatio="none" role="img" aria-label="Rating over the last 30 days"><polyline points="${pts}" fill="none" stroke="${col}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/></svg>`;
  }
  function ratingCard(sub, small) {
    const R = ratingOf(sub), L = levelOf(R.r), col = SUBCOL[sub.id];
    const lo = L.i ? L.floor : 750, pct = L.next ? Math.max(0, Math.round(100 * (R.r - lo) / (L.next[0] - lo))) : 100;
    if (R.provisional) return `<div class="card rate${small ? ' small' : ''}" style="--c:${col}"><h3>${small ? esc(sub.name) : 'Practice rating'}</h3><div class="rbig mute">–</div>
      <p class="small mute">${R.n ? `Answer ${RATING_MIN - R.n} more ${sub.name} question${RATING_MIN - R.n === 1 ? '' : 's'} to get a rating.` : `Answer ${RATING_MIN} ${sub.name} questions to get a rating.`}</p></div>`;
    return `<div class="card rate${small ? ' small' : ''}" style="--c:${col}"><h3>${small ? esc(sub.name) : 'Practice rating: ' + esc(sub.name)}</h3>
      <div class="row" style="align-items:flex-end;gap:12px"><div class="rbig">${R.r}</div><div><span class="lvl">${lvlTag(L.name)}</span><div class="small ${R.newWeek || !R.delta ? 'mute' : R.delta > 0 ? 'up' : 'down'}">${R.newWeek ? 'first week: still settling' : !R.delta ? 'no change this week' : (R.delta > 0 ? 'up ' : 'down ') + Math.abs(R.delta) + ' this week'}</div></div></div>
      ${small ? '' : spark(R.log, col)}
      <div class="pbar-track" style="margin-top:8px"><i style="width:${pct}%;background:${col}"></i></div>
      <p class="small mute" style="margin-top:4px">${L.next ? `${L.next[0] - R.r} points to <b>${L.next[1]}</b>` : 'Top level reached'}. Best ${R.best}</p></div>`;
  }
  /* Daily challenge: five one-mark questions from high relevance topics, weakest first, chosen fresh each day */
  const DC = 'Daily challenge', DC_N = 5;
  /* The log keeps the first names of these two modes; the screens call them what the daily plan calls them */
  const showTitle = t => ({ 'Daily challenge': 'Warm up', 'Daily practice': 'Main session' })[t] || t;
  const dayKey = t => { const d = new Date(t); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };
  function dcItems(sub) {
    const key = dayKey(Date.now()), again = new Set(todayAnswers().filter(a => a.mode === DC && subOf(a.ch) === sub).map(a => a.sid)).size; let h = 2166136261; for (const c of key + sub.id + (again || '')) h = Math.imul(h ^ c.charCodeAt(0), 16777619);
    const rnd = SZ.rng(h >>> 0);
    const ok = q => subOf(q.ch) === sub && relOf(q) === 'H' && !q.written && q.skill !== 'case' && q.skill !== 'selection' && oneMark(q);
    const byLeaf = {}; for (const q of BANK) if (ok(q)) (byLeaf[leafKey(q)] = byLeaf[leafKey(q)] || []).push(q);
    const leaves = Object.keys(byLeaf).map(k => { const s = leafState(k); return { k, w: (s.seen ? s.m : 40) + rnd() * 45 }; }).sort((a, b) => a.w - b.w).slice(0, DC_N);
    return leaves.map(l => { const qs = byLeaf[l.k], q = qs[Math.floor(rnd() * qs.length)]; return { id: q.id, seed: (rnd() * 1e9) | 0, why: 'Asked often in the board', bucket: 'challenge' }; });
  }
  /* A study day is any day with at least five answers, in any mode and any subject */
  const STUDY_MIN = 5, WEEK_GOAL = 5;
  function studyDays() {
    const n = {}, days = new Set();
    for (const a of S.attempts) { if (isExtra(a) || a.blank) continue; const k = dayKey(a.t); n[k] = (n[k] || 0) + 1; }
    for (const [k, v] of Object.entries(n)) if (v >= STUDY_MIN) days.add(k);
    return days;
  }
  /* Streak: days in a row with a challenge done (any subject). One missed day a week is forgiven (a freeze). */
  const weekOf = ds => { const d = new Date(ds + 'T12:00:00'); d.setDate(d.getDate() - (d.getDay() + 6) % 7); return dayKey(d); };
  const addDays = (ds, n) => { const d = new Date(ds + 'T12:00:00'); d.setDate(d.getDate() + n); return dayKey(d); };
  function streakFrom(days, end) {
    let d = end, n = 0; const used = {}, frozen = [];
    if (!days.has(d)) d = addDays(d, -1);
    for (let i = 0; i < 800; i++) {
      if (days.has(d)) n++;
      else if (n > 0 && !used[weekOf(d)] && days.has(addDays(d, -1))) { used[weekOf(d)] = 1; frozen.push(d); }
      else break;
      d = addDays(d, -1);
    }
    return { n, frozen };
  }
  function streakInfo() {
    const days = studyDays(), today = dayKey(Date.now()), cur = streakFrom(days, today);
    let best = 0; for (const d of days) best = Math.max(best, streakFrom(days, d).n);
    const mon = weekOf(today), week = [...Array(7)].map((_, i) => addDays(mon, i));
    return { days, today, n: cur.n, frozen: cur.frozen, best: Math.max(best, cur.n), week, weekDone: week.filter(d => days.has(d)).length, freezeLeft: !cur.frozen.some(d => weekOf(d) === mon) };
  }
  /* ---------- today's plan ----------
     Three steps a day: a warm-up of five questions, a main session, and one written answer on paper, because most board
     marks are for written work. A step counts whichever way it was done (a past paper covers all three), and it is worked
     out from the answer log, so every device and the guardian view agree. */
  const MAIN_N = 10, WARM_ALT = 15;
  const isWritten = a => { const q = BYID[a.qid]; return !!(q && q.written); };
  function todayAnswers() { const k = dayKey(Date.now()); return S.attempts.filter(a => dayKey(a.t) === k && !a.blank && !isExtra(a)); }
  function planState() {
    const T = todayAnswers(), dc = new Set(T.filter(a => a.mode === DC).map(a => a.ch && subOf(a.ch).id + a.qid)).size;
    const main = T.filter(a => a.mode !== DC && !isWritten(a)).length, wr = T.filter(isWritten).length;
    const steps = [
      { id: 'warm', done: dc >= DC_N || T.length >= WARM_ALT, n: Math.min(DC_N, dc), of: DC_N },
      { id: 'main', done: main >= MAIN_N, n: Math.min(MAIN_N, main), of: MAIN_N },
      { id: 'write', done: wr >= 1, n: Math.min(1, wr), of: 1 }];
    return { steps, done: steps.filter(s => s.done).length, all: steps.every(s => s.done), next: steps.find(s => !s.done) || null, T };
  }
  /* Which subject deserves today: marks still to gain, how close the paper is, and how long the subject has waited.
     In the last week before a paper that subject always comes first. */
  function recommend() {
    const now = Date.now(), list = Object.values(SUBJECTS).map(sub => {
      const ex = examFor(sub), days = ex ? Math.ceil((ex - now) / DAY) : null; if (days != null && days <= 0) return null;
      const at = S.attempts.filter(a => subOf(a.ch) === sub), last = at.length ? at[at.length - 1].t : null;
      const idle = last ? Math.floor((now - last) / DAY) : null, E = at.length ? boardEstimate(sub) : null, gap = E ? Math.max(2, E.goal - E.mid) : 40;
      return { sub, days, idle, gap, tried: !!E, score: gap * (1 + 30 / Math.max(days == null ? 90 : days, 3)) * (1 + Math.min(idle == null ? 4 : idle, 6) * 0.2) };
    }).filter(Boolean).sort((a, b) => b.score - a.score);
    if (!list.length) return null;
    const first = list.filter(x => x.days != null).sort((a, b) => a.days - b.days)[0];
    /* Outside the last week before a paper, the week plan decides */
    const f = first && first.days <= 7 ? null : focusItem(), byPlan = f && list.find(x => x.sub === subOf(f.ch));
    if (byPlan) { byPlan.why = `${CHAPTERS[f.ch]} is next in this week's plan`; return byPlan; }
    const r = first && first.days <= 7 ? first : list[0];
    r.why = r === first && r.days <= 7 ? `the paper is ${r.days === 1 ? 'tomorrow' : 'in ' + r.days + ' days'}` : !r.tried ? 'you have not started it here yet' : r.idle >= 3 ? `you last practised it ${r.idle} days ago` : r === first ? `its paper comes first, in ${r.days} days` : 'it has the most marks still to gain';
    return r;
  }
  /* First visit of the day opens on the recommended subject. After that the subject is whatever the student picks. */
  function morningSubject() {
    const k = dayKey(Date.now()), KEYD = 'sz-day' + (TRIAL ? '-trial' : '');
    try { if (localStorage.getItem(KEYD) === k) return; localStorage.setItem(KEYD, k); } catch (e) { return; }
    if (!S.attempts.length || todayAnswers().length || openSessions().length) return;
    const r = recommend(); if (r && r.sub !== SUB) { SUB = r.sub; S.subject = r.sub.id; LEAVES = allLeaves(); persist(); }
  }
  /* One written board question: a high relevance chapter topic that has not been written lately, 2 or 3 marks by default */
  function writtenItem(sub) {
    const last = {}; for (const a of S.attempts) if (isWritten(a)) last[a.qid] = a.t;
    const chLast = {}; for (const a of S.attempts) if (isWritten(a)) chLast[a.ch] = Math.max(chLast[a.ch] || 0, a.t);
    const pool = WRITTEN.filter(q => subOf(q.ch) === sub && q.pyq.marks >= 2 && q.pyq.marks <= 3 && !last[q.id]);
    const use = pool.length ? pool : WRITTEN.filter(q => subOf(q.ch) === sub); if (!use.length) return [];
    const r = SZ.rng(Date.now()), W = { H: 3, M: 1.6, L: 0.4 }, now = Date.now();
    const cm = {}; const m = ch => cm[ch] != null ? cm[ch] : (cm[ch] = chapterMastery(ch).m || 30);
    const perCh = {}; use.forEach(q => perCh[q.ch] = (perCh[q.ch] || 0) + 1);
    const w = use.map(q => W[relOf(q)] * MARKS[q.ch] / perCh[q.ch] * (chLast[q.ch] ? Math.min(1, (now - chLast[q.ch]) / (7 * DAY)) + 0.1 : 1.2) * (1.2 - m(q.ch) / 200));
    let x = r() * w.reduce((a, b) => a + b, 0), i = 0; while (i < use.length - 1 && (x -= w[i]) > 0) i++;
    const q = use[i]; return [{ id: q.id, seed: 1, why: 'Written board question', bucket: 'written' }];
  }
  const WR = 'Written answer';
  /* The length the student picked for the main session; 0 until then, so that the week plan can suggest one */
  let planLen = (() => { try { return +localStorage.getItem('sz-len') || 0; } catch (e) { return 0; } })();
  function startStep(id) {
    if (id === 'warm') return startSession(dcItems(SUB), DC);
    if (id === 'main') return startSession(mainItems(), 'Daily practice');
    return startSession(writtenItem(SUB), WR);
  }
  function planCard() {
    const len = mainLen(), focus = focusItem(SUB), P = planState(), I = streakInfo(), n = P.T.length, ok = P.T.filter(a => a.correct).length;
    /* A step done in another subject says so, because the card is headed with the subject on screen */
    const where = { warm: a => a.mode === DC, main: a => a.mode !== DC && !isWritten(a), write: isWritten }, doneIn = id => { const ss = [...new Set(P.T.filter(where[id]).map(a => subOf(a.ch)))]; return ss.length && !ss.includes(SUB) ? 'Done in ' + ss.map(x => x.name).join(' and ') : 'Done'; };
    const TXT = {
      warm: ['Warm up', `Five one mark questions on topics the board asks often, weakest first.`, '5 min'],
      main: ['Main session', focus ? `<b>${esc(CHAPTERS[focus.ch])}</b> from this week's plan, plus revision that is due.` : 'Revision that is due, your weak spots and one or two new topics.', len + ' min'],
      write: ['Write one answer', 'One past board question on paper. Then mark it step by step.', '10 min'] };
    const row = (s, i) => { const [h, t, m] = TXT[s.id], now = P.next === s;
      return `<li class="pstep${s.done ? ' done' : now ? ' now' : ''}"><span class="pnum" aria-hidden="true">${s.done ? ICON.tick : i + 1}</span>
        <div class="pbody"><h3>${h}${s.done ? ' <span class="sr">done</span>' : ''} <span class="pmin">${s.done ? doneIn(s.id) : s.n ? `${s.n} of ${s.of} answered` : 'about ' + m}</span></h3><p class="small mute">${t}</p>
        ${s.id === 'main' && !s.done ? `<div class="lens" role="group" aria-label="Length of the main session">${[15, 30, 60].map(x => `<button type="button" class="len${x === len ? ' on' : ''}" data-len="${x}" aria-pressed="${x === len}">${x} min</button>`).join('')}</div>` : ''}</div>
        <button class="btn ${now ? 'primary' : ''}" data-step="${s.id}"${guardian ? ' disabled' : ''}>${s.done ? 'Do more' : now ? (s.n ? 'Continue' : 'Start') : 'Start'}<span class="sr"> ${h}</span></button></li>`; };
    return `<section class="card plan" aria-labelledby="plan-h"><div class="planhead"><h2 id="plan-h">Today in ${esc(SUB.name)}</h2><span class="planct" aria-label="${P.done} of 3 steps done">${P.steps.map(s => `<i class="${s.done ? 'on' : ''}"></i>`).join('')}${P.done} of 3</span></div>
      ${P.all ? `<p class="plandone">${ICON.tick} <span><b>Today is complete.</b> ${n} answers, ${ok} right${I.n > 1 ? `, and ${I.n} study days in a row` : ''}. Rest is part of the plan too.</span></p>` : ''}
      <ol class="psteps">${P.steps.map(row).join('')}</ol>
      ${!P.done && !P.all ? '<p class="small mute planfoot">Short on time? Step 1 alone keeps your study streak going.</p>' : ''}</section>`;
  }
  function weekCard() {
    const I = streakInfo(), first = S.attempts.length ? dayKey(S.attempts[0].t) : I.today;
    const dots = I.week.map((d, i) => { const st = I.days.has(d) ? 'on' : I.frozen.includes(d) ? 'fz' : d === I.today ? 'now' : d < I.today && d >= first ? 'miss' : '';
      const nm = new Date(d + 'T12:00:00').toLocaleDateString('en-GB', { weekday: 'long' });
      return `<li class="${st}"><i aria-hidden="true">${I.days.has(d) ? ICON.tick : ''}</i><span aria-hidden="true">${'MTWTFSS'[i]}</span><span class="sr">${nm}: ${I.days.has(d) ? 'studied' : I.frozen.includes(d) ? 'rest day used' : d === I.today ? 'today' : d < I.today ? 'no study' : 'ahead'}</span></li>`; }).join('');
    return `<section class="card week"><h2>Your week</h2>
      <div class="streak"><b>${I.n}</b><span>${I.n === 1 ? 'study day' : 'study days'} in a row${I.best > I.n ? `<small>Best so far: ${I.best}</small>` : I.n > 1 ? '<small>Your best run yet</small>' : ''}</span></div>
      <ol class="wdots">${dots}</ol>
      <p class="small mute">${I.weekDone} of ${weekGoal(I.week[0])} study days this week${I.weekDone >= weekGoal(I.week[0]) ? ': goal reached' : ''}. Five answers make a study day. ${I.freezeLeft ? 'One missed day a week does not break the run.' : 'This week\'s rest day has been used.'}</p>${weekChapters()}</section>`;
  }
  /* ---------- week plan ----------
     Every chapter is met once by a set day, then full papers up to each exam. Days marked light carry a short session only.
     The chapters of a week are worked out from the answers given before its Monday, so the list holds still all week and
     is the same on every device. Whatever is left over moves into the next week by itself. */
  const PLAN0 = { from: '2026-12-22', to: '2027-01-04', light: 30, finish: '2027-01-31' }, PLAN_START = '2026-12-21', FOCUS_SHARE = 0.6;
  /* Fixed dates outside the four papers (CBSE circulars for 2027). show: when to bring it up on this week's card */
  const PLAN_NOTES = [
    { on: '2027-01-01', show: ['2026-12-21', '2027-02-13'], t: '<b>School practicals</b> run from 1 January to 13 February. Ask your school for your dates early: a missed practical cannot be held after the window closes.' },
    { on: '2027-03-05', show: ['2027-02-22', '2027-03-05'], t: '<b>English Core</b> is on 5 March, if it is one of your papers. Keep two evenings free for it.' }];
  const isDay = s => /^\d{4}-\d\d-\d\d$/.test(s || '');
  function cleanPlan(p) {
    const o = {}; if (!p || typeof p !== 'object') return o;
    if (isDay(p.from) && isDay(p.to) && p.from <= p.to) { o.from = p.from; o.to = p.to; } else if (p.from === '' || p.to === '') o.from = o.to = '';
    if (p.light === 30 || p.light === 45) o.light = p.light;
    if (isDay(p.finish)) o.finish = p.finish;
    return o;
  }
  /* The student or a guardian may change the plan. The change made last counts. */
  function planSet() { const own = S.profile.plan, g = ADAPT.plan; return Object.assign({}, PLAN0, cleanPlan((g && g.u || 0) > (own && own.u || 0) ? g : own)); }
  const isLight = (ds, P) => !!P.from && ds >= P.from && ds <= P.to;
  const lightMain = P => P.light >= 45 ? 30 : 15, focusN = len => Math.round(LEN[len] * FOCUS_SHARE);
  const daysBetween = (a, b) => Math.round((Date.parse(b + 'T12:00:00') - Date.parse(a + 'T12:00:00')) / DAY);

  /* Each chapter as it stood at time t. Covered: at least two thirds of its skills tried. */
  let CHAT = {}, CHATat = null;
  function chaptersAt(t) {
    const last = S.attempts[S.attempts.length - 1], k = t + ':' + S.attempts.length + ':' + (last ? last.id : '');
    if (CHATat !== S.attempts) { CHAT = {}; CHATat = S.attempts; }
    if (CHAT[k]) return CHAT[k];
    if (Object.keys(CHAT).length > 5) CHAT = {};
    const out = {};
    for (const sub of Object.values(SUBJECTS)) for (const l of leafIndex(sub)) {
      const c = out[l.ch] = out[l.ch] || { ch: l.ch, seen: 0, total: 0, sum: 0 }, at = l.at.filter(a => a.t < t);
      c.total++; if (at.length) c.seen++; c.sum += SZ.mastery(at, t).m;
    }
    for (const c of Object.values(out)) { c.m = Math.round(c.sum / c.total); c.goal = Math.ceil(c.total * 2 / 3); c.need = Math.max(0, c.goal - c.seen); }
    return CHAT[k] = out;
  }
  const soon = () => Math.floor(Date.now() / 60000) * 60000 + 60000;

  function weekPlan(mon) {
    const P = planSet(), st = chaptersAt(Date.parse(mon + 'T00:00:00')), weeks = [];
    const exams = bySoon().filter(s => examDate(s) && examDate(s) >= mon); if (!exams.length) return weeks;
    const first = examDate(exams[0]), fin = P.finish < first ? P.finish : addDays(first, -1), end = weekOf(examDate(exams[exams.length - 1]));
    for (let d = mon; d <= end && weeks.length < 60; d = addDays(d, 7)) {
      const days = [...Array(7)].map((_, i) => addDays(d, i)), light = days.filter(x => isLight(x, P)).length;
      weeks.push({ mon: d, sun: days[6], light, learn: d <= fin, full: Math.min(6, days.filter(x => !isLight(x, P) && x <= fin).length), items: [], papers: [], exams: exams.filter(s => examDate(s) >= d && examDate(s) <= days[6]), notes: PLAN_NOTES.filter(n => n.on >= d && n.on <= days[6]) });
    }
    /* Chapters still to meet: within a subject the most marks for the least time come first; subjects take turns, the earliest paper slightly ahead */
    const worth = c => MARKS[c.ch] * (1 - c.m / 100) / (c.need + 3), cover = [];
    exams.forEach((s, i) => { const cs = subChs(s).map(ch => st[ch]).filter(c => c && c.need).sort((a, b) => worth(b) - worth(a)); cs.forEach((c, j) => cover.push({ ch: c.ch, kind: 'cover', need: c.need, pos: (j + 0.5) / cs.length * (0.82 + 0.12 * i) })); });
    cover.sort((a, b) => a.pos - b.pos);
    const lift = s => subChs(s).map(ch => st[ch]).filter(c => c && !c.need && c.m < 60).sort((a, b) => MARKS[b.ch] * (60 - b.m) - MARKS[a.ch] * (60 - a.m)).map(c => ({ ch: c.ch, kind: 'lift' }));
    /* Light weeks take four chapters at most. The rest is spread evenly over the full days left before the finish date. */
    const learn = weeks.filter(w => w.learn), perLight = focusN(lightMain(P)); let k = 0, turn = 0;
    learn.forEach((w, i) => {
      const rest = learn.slice(i), light = rest.reduce((a, x) => a + x.light, 0) * perLight, full = rest.reduce((a, x) => a + x.full, 0), need = cover.slice(k).reduce((a, c) => a + c.need, 0);
      const perFull = full ? Math.max(0, need - light) / full : 0, cap = w.light * perLight + w.full * perFull, max = w.light >= 4 ? 4 : Math.max(12, Math.ceil((cover.length - k) / rest.filter(x => x.light < 4).length)), end = i === learn.length - 1; let used = 0;
      while (k < cover.length && (end || w.items.length < max && used + cover[k].need / 2 <= cap)) { used += cover[k].need; w.items.push(cover[k++]); }
      w.main = perFull > focusN(30) ? 60 : 30; w.heavy = perFull > focusN(60) * 1.15 || used > cap * 1.5 + 10;
      if (w.full >= 4) w.papers.push({ sub: exams[turn++ % exams.length], n: 1 });
    });
    /* With few chapters left to meet, the weakest ones fill the week */
    if (learn.length && learn[0].items.length < 3) { const pool = exams.map(lift); for (let r = 0; learn[0].items.length < 3 && pool.some(p => p[r]); r++) for (const p of pool) if (p[r] && learn[0].items.length < 3) learn[0].items.push(p[r]); }
    weeks.filter(w => !w.learn).forEach((w, i) => {
      const ahead = exams.filter(s => examDate(s) >= w.mon), a = ahead[0], b = ahead[1], ex = daysBetween(w.mon, examDate(a)), inWeek = ex <= 6, after = inWeek ? 6 - ex : 0;
      /* No full paper on the day before an exam, and fewer in a week that also holds another one */
      let nA = !inWeek ? 3 : ex >= 6 ? 3 : ex >= 4 ? 2 : ex >= 2 ? 1 : 0; if (w.notes.length || w.light >= 4) nA = Math.min(nA, 2);
      const nB = !b ? 0 : inWeek ? (after >= 4 ? 2 : after >= 2 ? 1 : 0) : daysBetween(w.mon, examDate(b)) <= 28 ? 1 : 0;
      w.focus = a; w.main = 30; if (nA) w.papers.push({ sub: a, n: nA }); if (nB) w.papers.push({ sub: b, n: nB });
      if (i || weeks[0].learn) return;
      const todo = s => cover.filter(c => subOf(c.ch) === s).concat(lift(s)); w.items = todo(a).slice(0, inWeek && ex < 2 ? 1 : 4); if (inWeek && b) w.items = w.items.concat(todo(b).slice(0, 2));
    });
    return weeks;
  }
  /* A full paper sat here, or one written on paper and logged */
  function papersIn(sub, w) {
    const by = {}, a = Date.parse(w.mon + 'T00:00:00'), z = Date.parse(addDays(w.sun, 1) + 'T00:00:00');
    for (const x of S.attempts) if (x.t >= a && x.t < z && /^(Past paper: |Board pattern paper)/.test(x.mode || '') && subOf(x.ch) === sub) by[x.sid] = (by[x.sid] || 0) + 1;
    return Object.values(by).filter(n => n >= sub.paperQ * 0.6).length + (S.papers || []).filter(p => !p.del && p.sub === sub.id && p.t >= a && p.t < z && p.of >= sub.total * 0.8).length;
  }
  const itemDone = (it, now) => { const c = now[it.ch]; return !!c && (it.kind === 'cover' ? !c.need : c.m >= 60); };
  /* Study days to aim for: every day of a light week, five in a full one */
  const weekGoal = mon => { const P = planSet(), n = [...Array(7)].filter((_, i) => isLight(addDays(mon, i), P)).length; return n >= 4 ? n : WEEK_GOAL; };
  function thisWeek() {
    const mon = weekOf(dayKey(Date.now())), w = weekPlan(mon)[0]; if (!w) return null;
    const now = chaptersAt(soon()); w.items.forEach(it => { it.done = itemDone(it, now); it.c = now[it.ch]; });
    return w;
  }
  function focusItem(sub) { const w = thisWeek(); return w && w.items.find(it => !it.done && (!sub || subOf(it.ch) === sub)) || null; }
  /* One question from each skill of the chapter: untried skills first, those the board asks most ahead, then the weakest */
  function coverItems(ch, n, why) {
    const by = {}; for (const q of BANK) if (q.ch === ch) (by[leafKey(q)] = by[leafKey(q)] || []).push(q);
    const ls = Object.entries(by).map(([k, qs]) => { const s = leafState(k); return { qs, r: (s.seen ? 100 + s.m : 0) + REL_ORDER[relOf(qs[0])] * 5 + Math.random() * 6 }; }).sort((a, b) => a.r - b.r).slice(0, n);
    return ls.map(l => { const easy = Math.min(...l.qs.map(q => q.diff || 2)), c = l.qs.filter(q => (q.diff || 2) <= easy + (l.r >= 100 ? 1 : 0)), q = c[Math.floor(Math.random() * c.length)]; return { id: q.id, seed: (Math.random() * 1e9) | 0, why: why || 'This week\'s chapter: ' + CHAPTERS[ch], bucket: l.r >= 100 ? 'weak' : 'fresh' }; });
  }
  /* The main session: more than half on this week's chapter, the rest due revision and weak spots from the whole subject */
  function mainItems() {
    const len = mainLen(), f = focusItem(SUB); if (!f) return compose(len);
    const a = coverItems(f.ch, focusN(len)), rest = compose(len).filter(x => BYID[x.id].ch !== f.ch).slice(0, LEN[len] - a.length);
    return SZ.rng(Date.now()).shuffle(a.concat(rest));
  }
  function mainLen() {
    const today = dayKey(Date.now()), P = planSet();
    if (!isLight(today, P)) return planLen || (thisWeek() || {}).main || 30;
    try { const [d, l] = (localStorage.getItem('sz-len-light') || '').split('|'); if (d === today && LEN[l]) return +l; } catch (e) {}
    return lightMain(P);
  }

  const dayName = ds => new Date(ds + 'T12:00:00').toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'short' });
  const span = (a, b) => { const x = new Date(a + 'T12:00:00'), y = new Date(b + 'T12:00:00'), m = d => d.toLocaleDateString('en-GB', { month: 'short' }); return x.getMonth() === y.getMonth() ? `${x.getDate()} to ${y.getDate()} ${m(y)}` : `${x.getDate()} ${m(x)} to ${y.getDate()} ${m(y)}`; };
  const papersTxt = w => { const s = w.papers.map(paperTxt).join(' and '); return s[0] + s.slice(1).replace(/ and (One|Two|Three)/, x => x.toLowerCase()) + ', timed and marked.'; };
  const paperTxt = p => `${['', 'One', 'Two', 'Three'][p.n]} full ${p.sub.name} paper${p.n > 1 ? 's' : ''}`;
  const weekKind = w => w.light >= 4 ? ['light', 'Light week'] : w.learn ? ['learn', 'Finish the syllabus'] : ['papers', w.focus.name + (w.exams.includes(w.focus) ? ' exam week' : ' papers')];
  function weekTime(w) {
    const P = planSet(), light = `${P.light} minutes a day`;
    if (w.light >= 7) return light;
    const full = `${15 + w.main} minutes a day${w.papers.length ? w.learn ? ', plus one full paper' : ', plus the papers' : ''}`;
    return w.light ? `${light} to ${fmtDate(Date.parse(P.to + 'T12:00:00'))}, then ${full}` : full;
  }
  /* On the Today page: this week's chapters, the next ones first */
  function weekChapters() {
    const w = thisWeek(); if (!w || !w.items.length) return '';
    const done = w.items.filter(x => x.done).length, show = w.items.filter(x => !x.done).concat(w.items.filter(x => x.done)).slice(0, 4), more = w.items.length - show.length;
    return `<div class="wkmini"><h3>This week's chapters <span class="small mute">${done} of ${w.items.length} done</span></h3><ul>${show.map(it => `<li class="${it.done ? 'done' : ''}" style="--c:var(--${subOf(it.ch).id})"><i aria-hidden="true">${it.done ? ICON.tick : ''}</i><button class="btn link" data-openfocus="${it.ch}">${esc(CHAPTERS[it.ch])}</button><span class="small mute">${esc(subOf(it.ch).name)}${it.done ? ', done' : ''}</span></li>`).join('')}</ul><button class="btn link" data-view-go="weeks">${more > 0 ? `${more} more in the week plan` : 'See the week plan'}</button></div>`;
  }

  function renderWeeks() {
    const today = dayKey(Date.now()), mon = weekOf(today), weeks = weekPlan(mon), P = planSet(), w = thisWeek(), now = chaptersAt(soon()), all = Object.values(now), met = all.filter(c => !c.need).length;
    if (!w) { app.innerHTML = '<div class="pagehead"><div><h1>Week by week</h1><p>The last paper is behind you. There is nothing left to plan here.</p></div></div>'; return; }
    const wr = S.attempts.filter(a => isWritten(a) && !a.blank && dayKey(a.t) >= w.mon && dayKey(a.t) <= w.sun).length, I = streakInfo(), lightNow = isLight(today, P), wrGoal = w.light >= 4 ? 3 : w.learn ? 4 : 2, dayGoal = weekGoal(mon), shown = PLAN_NOTES.filter(n => today >= n.show[0] && today <= n.show[1]);
    const [kind, label] = weekKind(w), lightWeeks = weeks.filter(x => x.light >= 4 && x.items.length), sheets = [...new Set(lightWeeks.flatMap(x => x.items).flatMap(it => subOf(it.ch).pages(it.ch)))];
    /* How last week went, from the plan as it stood then */
    const lm = addDays(mon, -7), lw = lm >= PLAN_START && S.attempts.length ? weekPlan(lm)[0] : null, atMon = chaptersAt(Date.parse(mon + 'T00:00:00')), lwDone = lw ? lw.items.filter(it => itemDone(it, atMon)).length : 0;
    const row = it => { const s = subOf(it.ch), c = it.c, next = w.items.find(x => !x.done) === it, mk = Math.round(MARKS[it.ch]);
      return `<li class="wki${it.done ? ' done' : ''}" style="--c:var(--${s.id})"><span class="wkdot" aria-hidden="true">${it.done ? ICON.tick : ''}</span><div><h3>${esc(CHAPTERS[it.ch])}</h3><p class="small mute">${esc(s.name)}, chapter ${chNo(it.ch)}. About ${mk} mark${mk === 1 ? '' : 's'}. ${it.kind === 'cover' ? it.done ? 'Covered.' : `${c.seen} of ${c.goal} skills tried, about ${Math.max(10, Math.round(c.need * 2.5 / 5) * 5)} min to go.` : it.done ? `Now at ${c.m} of 100.` : `Covered but weak: ${c.m} of 100, aim for 60.`}</p></div>
        <div class="row"><button class="btn${next ? ' primary' : ''}" data-cover="${it.ch}"${guardian ? ' disabled' : ''}>Practise<span class="sr"> ${esc(CHAPTERS[it.ch])}</span></button><button class="btn" data-open="${it.ch}">Notes<span class="sr"> for ${esc(CHAPTERS[it.ch])}</span></button></div></li>`; };
    const goal = (n, of, t) => `<li class="${n >= of ? 'on' : ''}"><b>${Math.min(n, of)} of ${of}</b><span>${t}</span></li>`;
    const names = x => { const by = {}; x.items.forEach(it => (by[subOf(it.ch).id] = by[subOf(it.ch).id] || []).push(CHAPTERS[it.ch])); return bySoon().filter(s => by[s.id]).map(s => [s.id, by[s.id]]).map(([id, cs]) => `<p class="wkl" style="--c:var(--${id})"><b>${esc(SUBJECTS[id].name)}</b> ${cs.map(esc).join(', ')}</p>`).join(''); };
    const ahead = weeks.slice(1).map(x => { const [k, l] = weekKind(x);
      return `<li class="wk ${k}"><div class="wkh"><h3>${span(x.mon, x.sun)}</h3><span class="tag">${esc(l)}</span></div><div class="wkb">
        ${x.items.length ? names(x) : x.learn ? '<p>Your weakest chapters, picked from your answers when the week starts.</p>' : ''}
        ${!x.learn && !x.papers.some(p => p.sub === x.focus) ? `<p>${esc(x.focus.name)}: reference sheets, formulas and open mistakes. No full paper this close to the exam.</p>` : ''}
        ${x.papers.length ? `<p>${papersTxt(x)}${x.learn ? '' : ' Then the weakest chapters from your answers.'}</p>` : ''}
        ${x.exams.map(s => `<p class="wkx" style="--c:var(--${s.id})">${ICON.goal}<span><b>${esc(s.name)} board paper</b>, ${dayName(examDate(s))}, 10:30 am</span></p>`).join('')}
        ${x.notes.filter(n => !shown.includes(n)).map(n => `<p class="small mute">${n.t}</p>`).join('')}
        <p class="small mute">${weekTime(x)}</p></div></li>`; }).join('');
    const recipe = lightNow ? `<b>${P.light} minutes is enough today:</b> five for the warm-up, ${lightMain(P)} on one chapter, ten for one written answer.` : `<b>${weekTime(w)[0].toUpperCase() + weekTime(w).slice(1)}.</b> The Today page splits it into three steps.`;
    app.innerHTML = `<div class="pagehead"><div><h1>Week by week</h1><p>${met === all.length ? 'Every chapter is covered. From here it is weak spots and full papers.' : today > P.finish ? `${all.length - met} chapters are still to be covered. They come first in each subject's weeks, next to the full papers.` : `Every chapter covered by ${fmtDate(Date.parse(P.finish + 'T12:00:00'))}, then full papers up to each exam. The plan follows your answers, and what is left over moves into the next week.`}</p></div></div>
      <div class="wkmet"><p><b>${met} of ${all.length}</b> chapters covered <span class="small mute">at least two thirds of the skills tried, all four subjects</span></p><span class="pbar-track" aria-hidden="true"><i style="width:${100 * met / all.length}%"></i></span></div>
      <section class="card wknow"><div class="wkh"><h2>This week, ${span(w.mon, w.sun)}</h2><span class="tag ${kind}">${esc(label)}</span></div>
        <p>${recipe}</p>${w.heavy ? `<p class="small mute">This is a heavy pace. A later finish date below makes the weeks lighter.</p>` : ''}
        ${w.exams.map(s => `<p class="wkx" style="--c:var(--${s.id})">${ICON.goal}<span><b>${esc(s.name)} board paper</b>, ${dayName(examDate(s))}, 10:30 am</span></p>`).join('')}
        ${w.items.length ? `<ol class="wkitems">${w.items.map(row).join('')}</ol>` : '<p class="mute">No chapter is waiting this week. Use the time for papers and your open mistakes.</p>'}
        <ul class="wkgoals">${goal(I.weekDone, dayGoal, 'study days')}${goal(wr, wrGoal, 'written answers')}${w.papers.map(p => goal(papersIn(p.sub, w), p.n, `full ${esc(p.sub.name)} paper${p.n > 1 ? 's' : ''}`)).join('')}</ul>
        ${lw && lw.items.length ? `<p class="small mute">${lwDone === lw.items.length ? `Last week: all ${lwDone} chapters done.` : lwDone ? `Last week: ${lwDone} chapter${lwDone > 1 ? 's' : ''} done. The rest is spread over the weeks ahead.` : 'Chapters from last week are not lost: they are spread over the weeks ahead.'}</p>` : ''}
        ${shown.map(n => `<p class="wknote">${n.t}</p>`).join('')}
        ${sheets.length ? `<div class="wkoff"><p class="small"><b>No internet on the way?</b> Questions and notes work offline once this site has been opened on the device. Reference sheets need saving first.</p><button class="btn" id="wk-save">Save ${sheets.length} sheet pages</button></div>` : ''}</section>
      ${ahead ? `<h2>The weeks ahead</h2><ol class="wks">${ahead}</ol>` : ''}
      <details class="card wkset"><summary><b>Change the plan</b> <span class="small mute">light days and finish date</span></summary><form id="wk-form"><div class="flds">
        <label class="fld">Light days from<input type="date" id="wk-from" value="${P.from}"></label><label class="fld">to<input type="date" id="wk-to" value="${P.to}"></label>
        <label class="fld">Time on a light day<select id="wk-light"><option value="30"${P.light === 30 ? ' selected' : ''}>30 minutes</option><option value="45"${P.light === 45 ? ' selected' : ''}>45 minutes</option></select></label>
        <label class="fld">Cover every chapter by<input type="date" id="wk-fin" value="${P.finish}" required></label></div>
        <p class="small mute">Leave both light dates empty for no light days. Exam dates are in Settings.</p><button class="btn primary" type="submit">Save the plan</button></form></details>
      <p class="small mute">How chapters are ordered: marks still to gain for the time needed, with the subjects taking turns. This is our plan, not a CBSE one. School work and homework come on top.</p>`;
    app.querySelectorAll('[data-open]').forEach(b => b.addEventListener('click', () => openChapter(+b.dataset.open)));
    app.querySelectorAll('[data-cover]').forEach(b => b.addEventListener('click', () => { const ch = +b.dataset.cover; if (subOf(ch) !== SUB) { SUB = subOf(ch); S.subject = SUB.id; LEAVES = allLeaves(); } startSession(coverItems(ch, 10), 'Ch ' + chNo(ch) + ' practice'); }));
    bindSaveSheets(sheets);
    $('#wk-form').addEventListener('submit', async e => {
      e.preventDefault(); const f = $('#wk-from').value, t = $('#wk-to').value, none = !f && !t, first = bySoon().map(examDate).filter(d => d && d >= today)[0];
      if (!none && (!f || !t || f > t)) return toast('Check the light days: the first date must come before the last.');
      if (first && $('#wk-fin').value >= first) return toast('Choose a finish date before the first paper.');
      const p = { from: none ? '' : f, to: none ? '' : t, light: +$('#wk-light').value, finish: $('#wk-fin').value, u: Date.now() };
      if (guardian) { const ok = SYNC && SYNC.saveAdapt ? await SYNC.saveAdapt(Object.assign({}, ADAPT, { plan: p })) : false; if (!ok) return toast('Could not save. Check the connection and try again.'); setAdapt(Object.assign({}, ADAPT, { plan: p, at: Date.now() })); toast('Saved. It applies on the student\'s next sync.'); }
      else { S.profile.plan = p; S.profile.u = Date.now(); save(); toast('Plan updated'); }
      render(); window.scrollTo(0, 0);
    });
  }
  /* Reference sheets are pictures, saved for offline use only when opened. This saves the ones for the light weeks in one go. */
  async function bindSaveSheets(urls) {
    const b = $('#wk-save'); if (!b) return;
    const missing = async () => { if (!window.caches) return urls; const r = await Promise.all(urls.map(u => caches.match(u))); return urls.filter((u, i) => !r[i]); };
    const saved = () => { if (!b.isConnected) return; b.disabled = true; b.textContent = 'Sheets saved on this device'; };
    try { if (!(await missing()).length) return saved(); } catch (e) { return; }
    b.addEventListener('click', async () => {
      b.disabled = true; b.textContent = 'Saving';
      try { for (const u of await missing()) { const r = await fetch(u); if (!r.ok) throw new Error(u); await (await caches.open('sz-sheets-1')).put(u, r); } saved(); toast('Saved. The sheets now open without internet.'); }
      catch (e) { b.disabled = false; b.textContent = 'Try again'; toast('Not all sheets were saved. Check the connection and try again.'); }
    });
  }

  /* What is working: only things the answer log can prove. Nothing here is general praise. */
  function wins(sub) {
    const now = Date.now(), wk = now - 7 * DAY, out = [], act = S.attempts.filter(a => subOf(a.ch) === sub && a.t >= wk && !isExtra(a));
    const rank = m => m >= 80 ? 3 : m >= 60 ? 2 : m >= 40 ? 1 : 0, topics = {};
    for (const key of new Set(act.map(a => a.leaf))) { const at = leafAttempts(key), q = BYID[at[at.length - 1].qid]; if (!q || q.written || isOff(q)) continue;
      const before = at.filter(a => a.t < wk), b = before.length ? SZ.mastery(before, wk).m : 30, m = leafState(key).m; if (rank(m) > rank(b) && m - b >= 8 && (!topics[q.topic] || topics[q.topic].m - topics[q.topic].b < m - b)) topics[q.topic] = { b, m, fresh: !before.length, q }; }
    const up = Object.entries(topics).sort((a, b) => (b[1].m - b[1].b) - (a[1].m - a[1].b)).slice(0, 3);
    for (const [t, x] of up) out.push(x.fresh ? `New this week: <b>${esc(t)}</b>, already at ${x.m} of 100.` : `<b>${esc(t)}</b> went from ${x.b} to ${x.m} of 100.`);
    const beat = Object.values(S.mistakes).filter(m => m.status === 'closed' && BYID[m.qid] && subOf(BYID[m.qid].ch) === sub && act.some(a => a.qid === m.qid && a.correct)).length;
    if (beat) out.push(`<b>${beat} old mistake${beat > 1 ? 's' : ''}</b> beaten twice and closed.`);
    const prev = S.attempts.filter(a => subOf(a.ch) === sub && a.t >= wk - 7 * DAY && a.t < wk && !isExtra(a)), pc = x => Math.round(100 * x.filter(a => a.correct).length / x.length);
    if (act.length >= 15 && prev.length >= 15 && pc(act) >= pc(prev) + 3) out.push(`<b>${pc(act)}%</b> right this week, up from ${pc(prev)}% the week before.`);
    const wr = act.filter(a => isWritten(a) && !a.blank); if (wr.length >= 2) { const mk = wr.reduce((p, a) => p + (a.mk || 0), 0), got = wr.reduce((p, a) => p + (a.got || 0), 0); out.push(`<b>${wr.length} written answers</b> this week, ${got} of ${mk} marks by your own marking.`); }
    return { list: out.slice(0, 4), n: act.length };
  }
  function nextWin(sub) {
    const near = MIS().filter(m => m.status === 'beaten once').sort((a, b) => b.t - a.t)[0];
    if (near) return { t: `One more right answer closes your mistake on <b>${esc(BYID[near.qid].topic)}</b>.`, b: 'Beat it now', go: () => startSession([{ id: near.qid, seed: (Math.random() * 1e9) | 0, why: 'Second time right closes this mistake.', bucket: 'notebook' }], 'Mistake notebook') };
    const l = LEAVES.map(x => Object.assign(leafState(x.key), { l: x })).filter(x => x.seen && x.m >= 45 && x.m < 80 && relOf(x.l) === 'H').sort((a, b) => b.m - a.m)[0];
    if (l) return { t: `<b>${esc(l.l.topic)}</b> is at ${l.m} of 100. A few clean answers take it to secure.`, b: 'Practise Ch ' + chNo(l.l.ch), go: () => startSession(compose(15, { ch: l.l.ch }), 'Ch ' + chNo(l.l.ch) + ' practice') };
    const open = MIS().filter(m => m.status !== 'closed')[0];
    if (open) return { t: `Try <b>${esc(BYID[open.qid].topic)}</b> again with new numbers.`, b: 'Retry it', go: () => startSession([{ id: open.qid, seed: (Math.random() * 1e9) | 0, why: 'A new version of a question you missed.', bucket: 'notebook' }], 'Mistake notebook') };
    return null;
  }
  let nextWinNow = null;
  function winsCard() {
    const w = wins(SUB); nextWinNow = nextWin(SUB);
    return `<section class="card wins"><h2>What is working</h2>
      ${w.list.length ? `<ul class="winlist">${w.list.map(x => `<li>${ICON.up}<span>${x}</span></li>`).join('')}</ul>` : `<p class="mute">${w.n ? 'Your gains show here once a topic moves up. Topics rise fastest when you answer on your own.' : S.attempts.some(a => subOf(a.ch) === SUB) ? `No ${esc(SUB.name)} in the last seven days. One short session brings this back to life.` : `Start with the warm-up. Every gain in ${esc(SUB.name)} will be listed here with the numbers behind it.`}</p>`}
      ${nextWinNow ? `<div class="nextwin"><p><b>Closest win.</b> ${nextWinNow.t}</p><button class="btn" id="nextwin"${guardian ? ' disabled' : ''}>${esc(nextWinNow.b)}</button></div>` : ''}</section>`;
  }
  /* One marks tip a day, from the chapter guidance and the marking rules, leaning on chapters in progress */
  function tipCard() {
    const day = Math.floor(Date.now() / DAY), tried = CHS().filter(ch => S.attempts.some(a => a.ch === ch)), chs = tried.length >= 3 ? tried : CHS(), ch = chs[day % chs.length], f = BOARD.focus[ch], rules = RULES[SUB.id] || [];
    if (!f) return ''; const useRule = day % 3 === 2 && rules.length, r = rules[day % Math.max(1, rules.length)];
    return `<section class="card tip"><h2>Marks tip for today</h2>${useRule ? `<p><b>${esc(r[0])}.</b> ${esc(r[1])}</p>` : `<p class="small mute">Ch ${chNo(ch)}, ${esc(CHAPTERS[ch])}: where marks are lost</p><p>${sci(f.lose, ch)}</p><button class="btn link" data-openfocus="${ch}">See the exam focus for this chapter</button>`}</section>`;
  }
  function badges() {
    const out = [], A = S.attempts.filter(a => !isExtra(a) && !a.blank);
    const I = streakInfo();
    for (const [n, name] of [[3, '3 study days in a row'], [7, '7 study days in a row'], [14, '14 study days in a row'], [30, '30 study days in a row']]) out.push({ name, got: I.best >= n, how: `Study ${n} days in a row, five answers or more a day` });
    const wr = A.filter(isWritten).length;
    for (const [n, name] of [[100, '100 answers'], [500, '500 answers'], [1000, '1000 answers'], [2500, '2500 answers']]) out.push({ name, got: A.length >= n, how: `Answer ${n} questions` });
    for (const [n, name] of [[10, '10 written answers'], [50, '50 written answers']]) out.push({ name, got: wr >= n, how: `Write and mark ${n} board answers` });
    const papers = {}; for (const a of A) if (/^Past paper/.test(a.mode || '')) papers[a.sid] = (papers[a.sid] || 0) + 1;
    out.push({ name: 'Full past paper', got: Object.values(papers).some(n => n >= 30), how: 'Sit a whole past board paper' });
    for (const sub of Object.values(SUBJECTS)) {
      const R = ratingOf(sub), st = subjectStats(sub);
      out.push({ name: sub.name + ' practice: Advanced', got: !R.provisional && R.best >= 1350, how: `Reach a ${sub.name} practice rating of 1350`, col: SUBCOL[sub.id] });
      for (const c of st.chapters) if (c.total && c.seen === c.total && c.v >= 80) out.push({ name: `${sub.name} Ch ${chNo(c.ch)} secure`, got: true, col: SUBCOL[sub.id] });
    }
    return out;
  }
  function badgeShelf() {
    const b = badges(), got = b.filter(x => x.got), next = b.filter(x => !x.got).slice(0, 3);
    return `<div class="card"><h3>Milestones <span class="small mute">${got.length} reached</span></h3>
      ${got.length ? `<ul class="badges">${got.map(x => `<li class="badge on" style="--c:${x.col || 'var(--ink)'}">${ICON.tick}${esc(x.name)}</li>`).join('')}</ul>` : '<p class="small mute">The first one is three study days in a row.</p>'}
      ${next.length ? `<p class="small mute" style="margin:12px 0 4px">Next</p><ul class="nextb">${next.map(x => `<li><b>${esc(x.name)}</b> <span class="mute">${esc(x.how)}</span></li>`).join('')}</ul>` : ''}</div>`;
  }
  function heatmap() {
    return `<div class="heat">${CHS().map(ch => { const c = chapterMastery(ch), n = CHAPTERS[ch], v = c.m == null ? 0 : c.band === 'Started' ? Math.round(100 * c.seen / c.total) : c.m;
      return `<button class="cell" data-ch="${ch}"><b>Chapter ${chNo(ch)}</b><span class="cn">${esc(n)}</span><span class="pbar-track" aria-hidden="true"><i style="width:${v}%;background:${BAND_COL[c.band]}"></i></span><i class="cv">${c.m == null ? 'Not started' : c.band === 'Started' ? c.seen + ' of ' + c.total + ' skills tried' : c.m + ' of 100'}</i></button>`; }).join('')}</div>`;
  }
  function bindHeat() { app.querySelectorAll('.heat [data-ch]').forEach(b => b.addEventListener('click', () => openChapter(+b.dataset.ch))); }

  /* ---------- Exam plan: the paper's shape, where the marks are, and what to do first ---------- */
  const SEC_TYPE = {
    phy: ['Multiple choice and assertion-reason', 'Very short answers: a definition, a reason or a one-step numerical', 'Short answers: derivations in brief, numericals, diagrams', 'Case-based: read a passage, answer four parts', 'Long answers: full derivations, multi-step numericals, ray diagrams'],
    chem: ['Multiple choice and assertion-reason', 'Very short answers: reasons, structures, one-step numericals', 'Short answers: mechanisms, conversions, numericals', 'Case-based: read a passage or data, answer the parts', 'Long answers: reaction sequences, numericals, explanations'],
    math: ['Multiple choice and assertion-reason', 'Very short answers: one idea, two or three lines of working', 'Short answers: a full method in three or four steps', 'Long answers: integrals, matrices for a system of equations, 3D lines, area', 'Case-based: a real situation with three parts (1 + 1 + 2 marks)'],
    cs: ['Multiple choice, true/false, assertion-reason, outputs', 'Very short answers: outputs, error finding, definitions', 'Short answers: functions on lists, text files, stacks', 'Case-based: SQL queries, CSV files, Python with MySQL', 'Long answers: binary files, network design']
  };
  const RULES = {
    phy: [['Value points, in half marks', 'Each correct step earns its share. Your own wording is fine if the physics is right.'], ['Units carry half a mark', 'A correct value with a missing or wrong unit loses ½.'], ['The formula earns marks', 'In 2 mark and longer numericals the right formula earns ½ even if the arithmetic slips.'], ['Diagrams need labels and arrows', 'Unlabelled ray diagrams or missing arrows lose ½ each.']],
    chem: [['Value points, in half marks', 'Each correct step or fact earns its share.'], ['Units and signs count', 'A numerical with a wrong or missing unit loses ½.'], ['Write the structures', 'Name and draw the product; a correct name with a wrong structure loses marks.'], ['Conditions on arrows', 'Reagents and conditions over the arrow are often a separate ½.']],
    math: [['Method marks', 'Each correct step earns its share, even if the final answer slips. Show every step.'], ['Write the formula first', 'The rule you use (product rule, integration by parts, Bayes) is often its own ½ or 1 mark.'], ['Constants and limits', 'A missing + C in an indefinite integral or wrong limits after substitution costs marks.'], ['Draw and shade', 'In area and linear programming questions the sketch with the region shaded earns marks of its own.']],
    cs: [['Marks per part of the code', 'Function header, loop, condition and output each earn their own share.'], ['Output must be exact', 'Separators, brackets and line breaks matter: wrong formatting costs ½.'], ['SQL in two halves', 'Usually ½ for the SELECT part and ½ for the WHERE / GROUP BY part.'], ['Explain with an example', 'Differences and definitions score fully with one clear example.']]
  };
  function renderBlueprint() {
    const d = daysToExam(), chs = CHS(), total = SUB.total, minPerMark = 165 / SUB.total, ex = examMs();
    const secs = SUB.pattern.map(([sec, mk, n], i) => ({ sec, mk, n, tot: mk * n, type: (SEC_TYPE[SUB.id] || [])[i] || '' }));
    const nQ = secs.reduce((a, x) => a + x.n, 0);
    const mk = ch => MARKS[ch] || 0, fmt = m => Math.abs(m - Math.round(m)) < 0.05 ? String(Math.round(m)) : 'about ' + Math.round(m);
    const units = SUB.areas.map(([name, list]) => ({ name, list, m: list.reduce((a, ch) => a + mk(ch), 0) })).sort((a, b) => b.m - a.m);
    const maxCh = Math.max(...chs.map(mk));
    const chRow = ch => { const c = chapterMastery(ch), w = 100 * mk(ch) / maxCh;
      return `<button class="bp-ch" data-ch="${ch}"><span class="nm">Ch ${chNo(ch)}: ${esc(CHAPTERS[ch])}</span><span class="tr" aria-hidden="true"><i style="width:${w.toFixed(1)}%;background:${BAND_COL[c.band]}"></i></span><span class="mk">${fmt(mk(ch))}<span class="sr"> marks, ${c.m == null ? 'not started' : 'mastery ' + c.m}</span></span></button>`; };
    /* Where to start: board marks weighted by how much is still to gain */
    const pri = chs.map(ch => { const c = chapterMastery(ch); return { ch, c, score: mk(ch) * (1 - (c.m == null ? 0 : c.m) / 100) }; }).sort((a, b) => b.score - a.score).slice(0, 4);
    const pp = papersFor(SUB);
    app.innerHTML = `<div class="pagehead"><div><h1>${esc(SUB.name)} exam plan</h1>
      <p>${ex ? `${fmtLong(Date.parse(examDate(SUB) + 'T12:00:00'))}, 10:30 am.${d > 0 ? ` ${d} day${d === 1 ? '' : 's'} to go.` : ''}` : 'No exam date set.'} Where the ${total} marks are, and where to put your time.</p></div></div>
      <section class="card"><h2>The paper at a glance</h2>
        <ul class="bp-facts"><li><b>${total}</b><span>theory marks</span></li><li><b>${100 - total}</b><span>${SUB.id === 'math' ? 'internal assessment marks' : 'practical marks'}</span></li><li><b>${nQ}</b><span>questions, five sections</span></li><li><b>3 h</b><span>plus 15 min to read</span></li></ul>
        <div class="bp-stack" role="img" aria-label="Marks by section: ${secs.map(x => x.sec + ' ' + x.tot).join(', ')}">${secs.map((x, i) => `<div style="flex:${x.tot};--k:${i}">${x.sec}<small>${x.tot}</small></div>`).join('')}</div>
        <div class="scroll"><table class="bp-secs"><thead><tr><th>Section</th><th>Questions</th><th>Marks</th><th class="t">Time</th><th>What it asks</th></tr></thead><tbody>
        ${secs.map(x => `<tr><th scope="row">${x.sec}</th><td class="t">${x.n} × ${x.mk} mark${x.mk > 1 ? 's' : ''}</td><td><b>${x.tot}</b></td><td class="mute t">${Math.round(x.tot * minPerMark)} min</td><td class="small">${esc(x.type)}</td></tr>`).join('')}
        </tbody></table></div><p class="small mute">The times leave 15 minutes at the end to check. Some questions in sections B to E offer a choice.</p></section>
      <h2>Start with these four chapters</h2>
      <p class="small mute sub">They have the most marks still to gain: board marks weighed against what you have secured so far.</p>
      <div class="bp-pri">${pri.map(({ ch, c }) => { const f = BOARD.focus[ch] || {};
        return `<section class="card"><p class="eyebrow">${fmt(mk(ch))} marks, ${c.m == null ? 'not started' : c.band === 'Started' ? c.seen + ' of ' + c.total + ' skills tried' : c.m + ' of 100 so far'}</p><h3>Ch ${chNo(ch)}: ${esc(CHAPTERS[ch])}</h3>
          ${f.must ? `<ul class="small">${f.must.slice(0, 3).map(x => `<li>${sci(x, ch)}</li>`).join('')}</ul>` : ''}
          <div class="row"><button class="btn primary" data-prac="${ch}">Practise 15 min<span class="sr">, chapter ${chNo(ch)}</span></button><button class="btn" data-open="${ch}">Open chapter<span class="sr"> ${chNo(ch)}</span></button></div></section>`; }).join('')}</div>
      <h2>Marks by unit</h2>
      <section class="card"><div class="bp-units">${units.map(u => `<div class="bp-unit"><h3>${esc(u.name)} <span>${fmt(u.m)} marks</span></h3>${u.list.slice().sort((a, b) => mk(b) - mk(a)).map(chRow).join('')}</div>`).join('')}</div>
        <p class="small mute">Bar length is the chapter's share of the board marks. CBSE gives marks per unit; the split between the chapters of a unit is our estimate. Colour is your mastery: <span class="key" style="background:${BAND_COL.Secure}"></span>secure <span class="key" style="background:${BAND_COL.Developing}"></span>developing <span class="key" style="background:${BAND_COL.Emerging}"></span>emerging <span class="key" style="background:${BAND_COL.Gap}"></span>needs work <span class="key" style="background:${BAND_COL.New}"></span>not started.</p></section>
      <h2>How marks are awarded</h2>
      <div class="bp-rules">${(RULES[SUB.id] || []).map(([h, t]) => `<div><b>${esc(h)}</b><span>${esc(t)}</span></div>`).join('')}</div>
      <h2>All four papers</h2>
      ${examCalendar()}
      <p class="small mute">Dates can be changed in <button class="btn link" id="bp-set">Settings</button>.</p>
      <section class="card nextpaper"><div><h2>Past board papers</h2><p class="small mute">${pp.length ? `${pp.length} ${esc(SUB.name)} papers from ${pp.map(p => p.year).sort()[0]} to ${pp.map(p => p.year).sort().slice(-1)[0]}, plus this year's official sample paper.` : 'Past papers for this subject are being added.'}</p></div>
        <div class="row"><button class="btn primary" id="bp-papers">Papers and mocks</button></div></section>`;
    app.querySelectorAll('[data-ch],[data-open]').forEach(b => b.addEventListener('click', () => openChapter(+(b.dataset.ch || b.dataset.open))));
    app.querySelectorAll('[data-prac]').forEach(b => b.addEventListener('click', () => { const ch = +b.dataset.prac; startSession(compose(15, { ch }), 'Ch ' + chNo(ch) + ' practice'); }));
    $('#bp-papers').addEventListener('click', () => nav('mock'));
    $('#bp-set').addEventListener('click', () => nav('settings'));
  }

  let chOpen = 0;
  function renderChapters() {
    if (chOpen && subOf(chOpen) === SUB) return renderChapter(chOpen);
    chOpen = 0;
    const st = CHS().map(chapterMastery), tried = st.filter(c => c.seen).length, sec = st.filter(c => c.band === 'Secure').length;
    app.innerHTML = `<div class="pagehead"><div><h1>${esc(SUB.name)} chapters</h1><p>${tried} of ${CHS().length} started${sec ? `, ${sec} secure` : ''}. Open any chapter for its exam focus, notes, topics and past questions.</p></div></div>${heatmap()}
      <p class="small mute keyrow"><span class="key" style="background:${BAND_COL.Secure}"></span>secure, 80 and above <span class="key" style="background:${BAND_COL.Developing}"></span>developing, 60 and above <span class="key" style="background:${BAND_COL.Emerging}"></span>emerging, 40 and above <span class="key" style="background:${BAND_COL.Gap}"></span>needs work <span class="key" style="background:${BAND_COL.Started}"></span>started</p>`;
    bindHeat();
  }

  function exploreCards(ch) {
    const xs = (window.SZX || {})[ch] || []; if (!xs.length) return '';
    return `<h2>Explore</h2><p class="mute small">Move the controls and watch what changes. Open one to start.</p>` + xs.map((x, i) => `<details class="card explore" data-x="${ch}:${i}"><summary><b>${esc(x.title)}</b> <span class="mute small">${esc(x.desc)}</span></summary><div class="xbody"></div></details>`).join('');
  }
  function bindExplore() {
    app.querySelectorAll('details.explore').forEach(d => d.addEventListener('toggle', () => { if (!d.open || d._m) return; d._m = 1; const [c, i] = d.dataset.x.split(':'); window.SZX[c][+i].mount(d.querySelector('.xbody')); }));
  }
  function openChapter(ch) { view = 'chapters'; chOpen = ch; if (subOf(ch) !== SUB) { SUB = subOf(ch); S.subject = SUB.id; LEAVES = allLeaves(); } push(); render(); window.scrollTo(0, 0); }
  function renderChapter(ch) {
    const leaves = LEAVES.filter(l => l.ch === ch).map(l => Object.assign(leafState(l.key), { l })), c = chapterMastery(ch), weakN = weakLeafKeys(ch).size;
    /* One row per topic; the skills inside it (concept, numerical, graph) are averaged */
    const topics = {}; for (const s of leaves) { const k = s.l.leaf; (topics[k] = topics[k] || { name: s.l.topic, rel: relOf(s.l), leaf: s.l.leaf, ls: [] }).ls.push(s); }
    const rows = Object.values(topics).map(t => { const seen = t.ls.filter(s => s.seen); return Object.assign(t, { seen: seen.length, m: seen.length ? Math.round(t.ls.reduce((a, s) => a + s.m, 0) / t.ls.length) : null }); }).sort((a, b) => REL_ORDER[a.rel] - REL_ORDER[b.rel] || (a.m == null ? 101 : a.m) - (b.m == null ? 101 : b.m));
    const weak = weakLeafKeys(ch), list = CHS(), at = list.indexOf(ch);
    app.innerHTML = `<p class="crumb"><button class="btn link" id="back">All chapters</button>${at > 0 ? `<button class="btn link" data-goch="${list[at - 1]}">Previous</button>` : ''}${at < list.length - 1 ? `<button class="btn link" data-goch="${list[at + 1]}">Next</button>` : ''}</p>
      <div class="pagehead"><div><p class="eyebrow">${esc(SUB.name)}, chapter ${chNo(ch)}</p><h1>${esc(CHAPTERS[ch])}</h1>
      <p>${c.m == null ? 'Not started yet. Read the exam focus, then try a short session.' : c.band === 'Started' ? `Under way: ${c.seen} of ${c.total} skills tried.` : `${c.m} of 100. ${c.seen} of ${c.total} skills tried.`}</p></div>
        <div class="row"><button class="btn primary" data-n="15">Practise, 15 min</button><button class="btn" id="ctest">${weakN ? 'Test my weak spots' : 'Chapter test'}</button><button class="btn" id="cmock">Board mock</button><button class="btn" id="csheet">${SUB.sheets ? 'Reference sheet' : 'Quick notes'}</button></div></div>
      <div class="home"><div class="hcol">${focusCard(ch)}</div><div class="hcol">
        <section class="card topics"><h2>Topics</h2><ul class="tlist">${rows.map(t => `<li><span class="tn">${esc(t.name)}${weak.has(ch + ':' + t.leaf) ? ' <span class="tag t-Emerging">revise</span>' : ''}<small>Board: ${BOARD.label[t.rel]}</small></span><span class="pbar-track" aria-hidden="true"><i style="width:${t.m || 0}%"></i></span><b>${t.m == null ? '<span class="mute">New</span>' : t.m}</b></li>`).join('')}</ul></section>
        ${pyqCard(ch)}</div></div>
      <h2>Notes</h2>
      <p class="mute small">The idea, the formulas and the usual trap for each topic. Open one before you practise it.</p>
      ${[...new Map(BANK.filter(q => q.ch === ch).map(q => [q.leaf, q])).values()].map(q => reviewCard(q, false, true)).join('')}
      ${ncertLinks(ch)}
      ${exploreCards(ch)}
      ${tutorBox('Ask any doubt from this chapter.')}`;
    if ($('#pyqgo')) $('#pyqgo').addEventListener('click', () => startSession(buildPyqPractice(ch, 8), 'Past paper questions: Ch ' + chNo(ch)));
    if ($('#wrgo')) $('#wrgo').addEventListener('click', () => { const last = {}; for (const a of S.attempts) if (isWritten(a)) last[a.qid] = a.t; const r = SZ.rng(Date.now()); startSession(r.shuffle(WRITTEN.filter(q => q.ch === ch)).sort((a, b) => (last[a.id] || 0) - (last[b.id] || 0)).slice(0, 3).map(q => ({ id: q.id, seed: 1, why: 'Written board question', bucket: 'written' })), 'Written answers: Ch ' + chNo(ch)); });
    $('#ctest').addEventListener('click', () => startSession(buildTest(ch), 'Ch ' + chNo(ch) + ' test', { test: true }));
    $('#back').addEventListener('click', () => { chOpen = 0; nav('chapters'); });
    app.querySelectorAll('[data-goch]').forEach(b => b.addEventListener('click', () => openChapter(+b.dataset.goch)));
    app.querySelectorAll('[data-n]').forEach(b => b.addEventListener('click', () => startSession(compose(+b.dataset.n, { ch }), 'Ch ' + chNo(ch) + ' practice')));
    $('#cmock').addEventListener('click', () => startSession(buildMock(ch), mockTitle(ch), { test: true, mock: true }));
    $('#csheet').addEventListener('click', () => { refCh = ch; nav('reference', false, true); });
    bindExplore(); bindTutor(() => `Subject: ${SUB.name}. The student is reading Chapter ${chNo(ch)}: ${CHAPTERS[ch]}.`, '', SUB.id);
  }

  /* ---------- reference: two-page cheat sheet per chapter ---------- */
  let refCh = 0;
  const allSheets = () => [...new Set(CHS().flatMap(ch => SUB.pages(ch)))];
  const leafNotes = ch => [...new Map(BANK.filter(q => q.ch === ch).map(q => [q.leaf, q])).values()].map(q => reviewCard(q, true, true)).join('');
  function renderReference() {
    if (!SUB.sheets) return renderNotes();
    if (!refCh) {
      app.innerHTML = `<div class="pagehead"><div><h1>${esc(SUB.name)} reference sheets</h1>
        <p>One or two pages per chapter: key points, formulas, traps and memory tips. Best the night before a test.</p></div></div>
        <div class="refgrid">${CHS().map(ch => `<button class="cell" data-ref="${ch}"><b>Chapter ${chNo(ch)}</b><span class="cn">${esc(CHAPTERS[ch])}</span></button>`).join('')}</div>
        <p class="small mute">Made with ChatGPT and checked against the syllabus. If a sheet and your NCERT book disagree, follow the book.</p>
        <div class="card" style="margin-top:16px"><p class="small mute">A sheet is kept for offline use once you have opened it. To have all ${allSheets().length} pages ready without internet (about ${Math.round(allSheets().length * 0.55)} MB), save them now while you are online.</p>
        <button class="btn" id="refall">Save all sheets for offline use</button> <span class="small mute" id="refprog"></span></div>${ncertBooks()}`;
      app.querySelectorAll('[data-ref]').forEach(b => b.addEventListener('click', () => { refCh = +b.dataset.ref; nav('reference', false, true); }));
      $('#refall').addEventListener('click', async e => {
        e.target.disabled = true; const btn = e.target; let ok = 0, n = 0; const all = allSheets(), T = all.length;
        for (const src of all) { try { const r = await fetch(src); if (r.ok) { await r.blob(); ok++; } } catch (x) {} n++; if ($('#refprog')) $('#refprog').textContent = `${n} of ${T}`; }
        if ($('#refprog')) $('#refprog').textContent = ok === T ? `All ${T} pages saved.` : `${ok} of ${T} saved. Check the connection and try again.`;
        e.target.disabled = false;
      });
      return;
    }
    const ch = refCh, list = CHS(), at = list.indexOf(ch), pages = SUB.pages(ch), P = pages.length;
    app.innerHTML = `<p class="crumb"><button class="btn link" id="refback">All sheets</button>${at > 0 ? `<button class="btn link" data-go="${list[at - 1]}">Previous</button>` : ''}${at < list.length - 1 ? `<button class="btn link" data-go="${list[at + 1]}">Next</button>` : ''}</p>
      <div class="pagehead"><div><p class="eyebrow">${esc(SUB.name)}, chapter ${chNo(ch)}</p><h1>${esc(CHAPTERS[ch])}</h1></div><button class="btn primary" id="refprac">Open the chapter</button></div>
      <p class="small mute">Made with ChatGPT and checked against the syllabus. If a sheet and your NCERT book disagree, follow the book.</p>
      ${ncertLinks(ch)}
      ${(SUB.sheetFix || {})[ch] ? `<div class="card fix"><h2>Corrections to this sheet</h2><p class="small mute">Where the sheet differs from the NCERT textbook, go by NCERT:</p><ul>${SUB.sheetFix[ch].map(x => `<li>${x}</li>`).join('')}</ul></div>` : ''}
      ${SUB.id === 'phy' && [5, 6, 9, 10, 11, 13].includes(ch) ? '<p class="small mute">Boxes greyed out with a red SKIP tag are not in the 2026-27 CBSE syllabus. Skip them for the board exam.</p>' : ''}
      ${pages.map((src, i) => `<figure class="sheet"><a href="${src}" target="_blank" rel="noopener"><img src="${src}" width="${SUB.pageW}" height="${SUB.pageH}" loading="${i === 0 ? 'eager' : 'lazy'}" alt="Chapter ${chNo(ch)} ${esc(CHAPTERS[ch])} reference sheet, page ${i + 1} of ${P}"></a><figcaption class="small mute">Page ${i + 1} of ${P}. Open the sheet to see it full size.</figcaption></figure>`).join('')}
      ${SUB.notes && leafNotes(ch) ? `<h2>Quick notes</h2>${leafNotes(ch)}` : ''}`;
    app.querySelectorAll('.sheet img').forEach(im => im.addEventListener('error', () => { im.closest('figure').innerHTML = '<p class="card small mute">This page is not saved on this device yet. Open it once while online.</p>'; }));
    $('#refback').addEventListener('click', () => nav('reference'));
    $('#refprac').addEventListener('click', () => openChapter(ch));
    app.querySelectorAll('[data-go]').forEach(b => b.addEventListener('click', () => { refCh = +b.dataset.go; nav('reference', false, true); }));
  }

  /* Subjects without picture sheets show the topic notes of each chapter instead */
  function renderNotes() {
    const notes = ch => [...new Map(BANK.filter(q => q.ch === ch).map(q => [q.leaf, q])).values()].map(q => reviewCard(q, true)).join('');
    if (!refCh) {
      app.innerHTML = `<h1>Reference</h1>
        <p class="mute">Notes for every chapter of ${SUB.name}: the idea, the syntax to remember, the common trap. Use them for a fast look before practice or the night before a test.</p>
        <div class="grid">${CHS().map(ch => `<button class="card refcard" data-ref="${ch}"><span class="mute small">Chapter ${chNo(ch)}</span><br><b>${esc(CHAPTERS[ch])}</b></button>`).join('')}</div>${ncertBooks()}`;
      app.querySelectorAll('[data-ref]').forEach(b => b.addEventListener('click', () => { refCh = +b.dataset.ref; nav('reference', false, true); }));
      return;
    }
    const ch = refCh;
    app.innerHTML = `<p class="row"><button class="btn" id="refback">All chapters</button><button class="btn primary" id="refprac">Practise this chapter</button></p>
      <h1>Ch ${chNo(ch)}: ${esc(CHAPTERS[ch])}</h1>${ncertLinks(ch)}${notes(ch) || '<p class="mute">Notes for this chapter are on the way.</p>'}`;
    $('#refback').addEventListener('click', () => nav('reference'));
    $('#refprac').addEventListener('click', () => openChapter(ch));
  }

  /* ---------- session player ---------- */
  /* ---------- unfinished sessions ----------
     A session is saved on this device after every answer, so a closed tab or a phone call never loses a paper.
     Answers already marked are in the log as before; this only remembers the place, the clock and unmarked answers. */
  const OPENKEY = KEY + '.open';
  function readOpen() { try { return JSON.parse(localStorage.getItem(OPENKEY)) || []; } catch (e) { return []; } }
  function openSessions() { return readOpen().filter(s => s && s.items && s.items.length && s.items.every(i => BYID[i.id]) && Date.now() - s.start < 21 * DAY).sort((a, b) => (b.at || b.start) - (a.at || a.start)); }
  function keepSession() {
    if (!session || guardian) return;
    const started = session.exam ? Object.keys(session.exam.ans).length || session.exam.used > 60000 || session.exam.phase === 'mark' : session.results.some(Boolean);
    if (!started) return;
    session.at = Date.now();
    /* An answered question is behind us: come back to the next one */
    const now = !session.exam && session.results[session.i] ? Object.assign({}, session, { i: session.i + 1 }) : session;
    const list = readOpen().filter(s => s.start !== session.start); list.unshift(now);
    try { localStorage.setItem(OPENKEY, JSON.stringify(list.slice(0, 4))); } catch (e) {}
  }
  function dropSession(start) { try { localStorage.setItem(OPENKEY, JSON.stringify(readOpen().filter(s => s.start !== start))); } catch (e) {} }
  const hms = ms => { const t = Math.max(0, Math.round(ms / 1000)), h = Math.floor(t / 3600), m = Math.floor(t % 3600 / 60), s = t % 60; return (h ? h + ':' + String(m).padStart(2, '0') : m) + ':' + String(s).padStart(2, '0'); };
  function resumeCard(list) {
    return `<section class="card resume" aria-label="Unfinished work">${list.slice(0, 3).map(s => { const E = s.exam, sub = subOf(BYID[s.items[0].id].ch), n = E ? Object.keys(E.ans).length : s.results.filter(Boolean).length;
      return `<div class="resrow"><div><p><b>${esc(showTitle(s.title))}</b></p><p class="small mute">${esc(sub.name)}. ${E && E.phase === 'mark' ? 'Finished: your written answers are waiting to be marked.' : `${n} of ${s.items.length} answered${E ? `, ${hms(Math.max(0, E.dur - E.used))} left on the clock` : ''}. Last opened ${ago(s.at || s.start)}.`}</p></div>
        <div class="row"><button class="btn primary" data-resume="${s.start}"${guardian ? ' disabled' : ''}>Continue</button><button class="btn link" data-drop="${s.start}"${guardian ? ' disabled' : ''}>Remove</button></div></div>`; }).join('')}</section>`;
  }
  const ago = t => { const d = dayDiffT(t); return d === 0 ? 'today' : d === 1 ? 'yesterday' : d + ' days ago'; };
  function bindResume() {
    app.querySelectorAll('[data-resume]').forEach(b => b.addEventListener('click', () => { const s = openSessions().find(x => x.start === +b.dataset.resume); if (!s) return render(); const sub = subOf(BYID[s.items[0].id].ch); if (sub !== SUB) { SUB = sub; S.subject = sub.id; LEAVES = allLeaves(); } session = s; go('play'); }));
    app.querySelectorAll('[data-drop]').forEach(b => b.addEventListener('click', () => { if (b.dataset.sure) { dropSession(+b.dataset.drop); toast('Removed. Answers already marked stay in your history.'); render(); } else { b.dataset.sure = 1; b.textContent = 'Tap again to remove'; } }));
  }

  function startSession(items, title, opts) {
    if (guardian) return toast('This is the read-only guardian view. Practice is switched off here.');
    if (!items.length) return toast('No questions available for this choice yet.');
    session = { title, items, i: 0, results: [], start: Date.now(), m0: {}, test: !!(opts && opts.test), mock: !!(opts && opts.mock), paper: !!(opts && opts.paper) };
    if (opts && opts.exam) { const marks = items.reduce((a, x) => a + (x.marks || 1), 0); session.exam = { phase: 'write', ans: {}, flag: {}, ms: {}, used: 0, marks, dur: Math.round(180 * marks / SUB.total) * 60000 }; }
    items.forEach(it => { const k = leafKey(BYID[it.id]); session.m0[k] = leafState(k).m; });
    go('play');
  }

  /* Typed minus signs in the question bank are hyphens; show a real minus before a number (never in code) */
  const RAW = /(<pre[\s\S]*?<\/pre>|<code[\s\S]*?<\/code>|<svg[\s\S]*?<\/svg>|<[^>]+>|\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\])/;
  function typo(html, ch) {
    if (html == null || subOf(ch).id === 'cs') return html;
    return String(html).split(RAW).map((p, i, all) => { if (i % 2) return p; if (/^<sup/i.test(all[i - 1] || '')) p = p.replace(/^-(?=\d)/, '−'); return p.replace(/(^|[\s(=×·,:;≈|/])-(?=\d)/g, (m, a, at) => at === 0 && !a && i ? m : a + '−'); }).join('');
  }
  /* Past paper questions carry no hints of their own: offer the key idea and the formulas of the topic */
  function hintsOf(st) {
    if ((st.v.hints || []).length) return st.v.hints;
    const r = (window.SZR || {})[st.q.ch + ':' + st.q.leaf]; if (!r) return [];
    return ['<b>Key idea.</b> ' + r.idea].concat(r.f && r.f.length ? ['<b>Useful here.</b> ' + r.f.join(' &nbsp;·&nbsp; ')] : []);
  }
  const typeOf = (q, v) => q.type === 'order' ? 'order' : v.opts ? 'mcq' : v.scheme ? 'self' : v.out !== undefined ? 'text' : 'num';
  function qMeta(q, it) {
    const bits = it.sec ? [`<b>Section ${it.sec}</b>`, `${it.marks} mark${it.marks > 1 ? 's' : ''}`, esc(it.why)] : it.mixed ? ['Mixed practice: chapter hidden'] : [`Ch ${chNo(q.ch)}`, esc(q.topic), esc(it.why.replace(/\.$/, ''))];
    return `<p class="why">${bits.filter(Boolean).join(' · ')} ${it.sec ? '' : relTag(q)} ${session && /^Past paper: /.test(session.title) ? '' : pyqTag(q)}${fixTag(q)}${isOff(q) ? '<span class="tag off" title="This topic is not in the CBSE 2026-27 syllabus. It is kept here because it was in the original paper.">Not in the 2027 syllabus</span>' : ''}</p>`;
  }
  function leavePlayer() { keepSession(); const kept = session && readOpen().some(s => s.start === session.start); nav('home'); if (kept) toast('Saved. Continue from the Today page.'); }
  function renderPlay() {
    if (!session) return nav('home', true);
    if (session.exam) return session.exam.phase === 'write' ? renderExam() : renderMarking();
    if (session.i >= session.items.length) return renderSummary();
    const it = session.items[session.i], q = BYID[it.id], v = q.gen(SZ.rng(it.seed));
    const st = { q, it, v, type: typeOf(q, v), hints: 0, tries: 0, sol: false, t0: Date.now(), formulaOk: null, done: false };
    CUR = st;
    const n = session.items.length, prog = session.items.map((x, j) => `<i class="${j < session.i ? (session.results[j] && session.results[j].correct ? 'done' : 'miss') : j === session.i ? 'now' : ''}"></i>`).join('');
    app.innerHTML = `<div class="player">
      <div class="phead"><div><b>${esc(showTitle(session.title))}</b><span class="small mute">Question ${session.i + 1} of ${n}</span></div><button class="btn link" id="leave">Save and leave</button></div>
      <div class="progress" aria-hidden="true">${prog}</div>
      ${qMeta(q, it)}
      <div class="qtext" id="qtext">${typo(v.text, q.ch)}</div>
      <div id="work"></div>
      <div id="hints" aria-live="polite"></div>
      <div id="fb" role="status" aria-live="polite" tabindex="-1"></div>
      <div class="ctl" id="ctl"></div>
      <div class="pextra">${session.test ? '' : `<details class="mpoints" id="mp"><summary>What earns the marks</summary><div class="mbody" id="mpb"></div></details>`}
      ${reportBox(q, it)}</div></div>`;
    $('#leave').addEventListener('click', leavePlayer);
    bindPoints(st); bindReport(q, it);
    if (st.type === 'num') playNum(st); else if (st.type === 'mcq') playMcq(st); else if (st.type === 'self') playSelf(st); else if (st.type === 'text') playText(st); else playOrder(st);
  }
  let CUR = null;
  /* Keyboard: A to D or 1 to 4 pick an option, Enter checks or moves on, H shows a hint */
  document.addEventListener('keydown', e => {
    if (view !== 'play' || e.ctrlKey || e.metaKey || e.altKey) return;
    const t = e.target, typing = t && /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName) && t.type !== 'radio' && t.type !== 'checkbox';
    if (typing) return;
    const k = e.key.toLowerCase(), i = 'abcd'.indexOf(k) >= 0 ? 'abcd'.indexOf(k) : '1234'.indexOf(k);
    const opts = document.querySelectorAll('#work .opts:not(.locked) .opt');
    if (k.length === 1 && i >= 0 && opts[i] && opts.length <= 5) { e.preventDefault(); opts[i].click(); return; }
    if (k === 'h' && $('#hintb') && !$('#hintb').disabled) { e.preventDefault(); $('#hintb').click(); return; }
    if (k === 'enter' && !(t && (t.tagName === 'BUTTON' || t.tagName === 'A' || t.tagName === 'SUMMARY') && !t.classList.contains('opt'))) { const b = $('#next') || $('#sure') || $('#exnext'); if (b && !b.disabled) { e.preventDefault(); b.click(); } }
  });

  /* ---------- report a problem with a question ---------- */
  const REASONS = ['The answer looks wrong', 'The question is unclear', 'Not in my syllabus', 'Typing or display error', 'Something else'];
  function reportBox(q, it) {
    if (guardian) return '';
    const had = (S.reports || []).some(r => r.qid === q.id && !r.del);
    return `<details class="report" id="rep"><summary>${had ? 'You reported this question. Add another note' : 'Report a problem with this question'}</summary><form id="repf"><div class="repr">${REASONS.map((x, i) => `<label><input type="radio" name="rr" value="${i}"${i ? '' : ' checked'}> ${x}</label>`).join('')}</div>
      <label class="small" for="repn">What did you notice? (optional)</label><input type="text" id="repn" maxlength="300" autocomplete="off"><button class="btn" type="submit">Save report</button></form></details>`;
  }
  function bindReport(q, it) {
    const f = $('#repf'); if (!f) return;
    f.addEventListener('submit', e => { e.preventDefault(); const now = Date.now(); S.reports = S.reports || [];
      S.reports.push({ id: now.toString(36) + Math.random().toString(36).slice(2, 6), t: now, qid: q.id, seed: it.seed, why: REASONS[+f.rr.value], note: $('#repn').value.trim() }); save();
      $('#rep').innerHTML = '<p class="small">Thank you. The report is saved with your progress, and a guardian can see it under Settings.</p>'; });
  }

  /* ---------- exam mode: the whole paper against the clock, answers marked at the end ----------
     Questions can be answered in any order, skipped and flagged. Written answers go on paper; after the paper is
     handed in, they are marked one by one against the value points. */
  let exTick = null, exT = 0;
  function stopClock() { if (exTick) { clearInterval(exTick); exTick = null; } }
  function examTime(now) { const E = session.exam, d = Math.min(now - exT, 5000); exT = now; if (d > 0) { E.used += d; E.ms[session.i] = (E.ms[session.i] || 0) + d; } }
  function clockText() { const E = session.exam, l = E.dur - E.used; return l >= 0 ? hms(l) : '+' + hms(-l); }
  function exAnswered(j) { const a = session.exam.ans[j]; return !!a && (a.pick != null || a.done || (a.val != null && String(a.val).trim() !== '') || (a.order && a.order.length)); }
  function renderExam() {
    const E = session.exam, j = session.i, it = session.items[j], q = BYID[it.id], v = q.gen(SZ.rng(it.seed)), type = typeOf(q, v), N = session.items.length, a = E.ans[j] || {};
    CUR = null; stopClock(); exT = Date.now();
    const answered = session.items.filter((x, k) => exAnswered(k)).length;
    const cells = session.items.map((x, k) => `<button type="button" class="qn${exAnswered(k) ? ' ans' : ''}${E.flag[k] ? ' flag' : ''}${k === j ? ' cur' : ''}" data-goq="${k}" aria-label="Question ${k + 1}${exAnswered(k) ? ', answered' : ''}${E.flag[k] ? ', flagged' : ''}"${k === j ? ' aria-current="true"' : ''}>${k + 1}</button>`);
    const secs = [...new Set(session.items.map(x => x.sec))].map(s => `<div class="qsec"><span>${s ? 'Section ' + s : ''}</span><div>${cells.filter((c, k) => session.items[k].sec === s).join('')}</div></div>`).join('');
    app.innerHTML = `<div class="exam">
      <div class="exhead"><div class="ext"><b>${esc(session.title.replace('Past paper: ', ''))}</b><span class="small mute">${E.marks} marks. ${answered} of ${N} answered</span></div>
        <div class="clock${E.used > E.dur ? ' over' : E.dur - E.used < 15 * 60000 ? ' soon' : ''}" role="timer" aria-label="Time left"><b id="exclock">${clockText()}</b><span>${E.used > E.dur ? 'over time' : 'left'}</span></div>
        <button class="btn" id="exsubmit">Finish paper</button></div>
      <div class="exbody"><div class="exq">
        ${qMeta(q, it)}
        <div class="qtext">${typo(v.text, q.ch)}</div><div id="work"></div>
        <div class="ctl" id="ctl"><button class="btn" id="exprev"${j ? '' : ' disabled'}>Previous</button><button class="btn${E.flag[j] ? ' sel' : ''}" id="exflag" aria-pressed="${!!E.flag[j]}">${E.flag[j] ? 'Flagged' : 'Flag for later'}</button><button class="btn primary" id="exnext">${j + 1 < N ? 'Next' : 'Finish paper'}</button></div>
        <p class="small mute exfoot"><button class="btn link" id="leave">Save and leave</button> The clock stops while you are away.</p></div>
        <details class="card pal"${matchMedia('(min-width:1001px)').matches ? ' open' : ''}><summary><b>All questions</b></summary>${secs}<p class="small mute palkey"><i class="ans"></i>answered <i class="flag"></i>flagged <i></i>open</p></details></div></div>`;
    const put = o => { E.ans[j] = Object.assign({}, E.ans[j], o); const c = app.querySelector(`[data-goq="${j}"]`); if (c) c.classList.toggle('ans', exAnswered(j)); keepSession(); };
    const w = $('#work');
    if (type === 'mcq') { const opts = shuffledOpts(it, v); w.innerHTML = optList(opts, q.ch, a.pick);
      bindOpts(w, i => put({ pick: i })); }
    else if (type === 'num') { const units = SZ.rng(it.seed + 5).shuffle(v.units), noUnit = v.unit === 'none';
      w.innerHTML = `<div class="answer"><input id="val" inputmode="decimal" autocomplete="off" value="${esc(a.val || '')}" placeholder="Your answer" aria-label="Your answer">${noUnit ? '' : `<select id="unit" aria-label="Unit"><option value="">Unit</option>${units.map(u => `<option${a.unit === u ? ' selected' : ''}>${esc(u)}</option>`).join('')}</select>`}</div><p class="kbd">Powers of ten as e, for example 3.2e-19. Fractions such as 3/4 are fine.</p>`;
      $('#val').addEventListener('input', e => put({ val: e.target.value })); if ($('#unit')) $('#unit').addEventListener('change', e => put({ unit: e.target.value })); }
    else if (type === 'text') { const multi = String(v.out).includes('\n');
      w.innerHTML = `<div class="answer textans">${multi ? `<textarea id="val" rows="${Math.min(8, String(v.out).split('\n').length + 1)}" spellcheck="false" autocapitalize="off" aria-label="Your answer">${esc(a.val || '')}</textarea>` : `<input id="val" spellcheck="false" autocapitalize="off" autocomplete="off" aria-label="Your answer" value="${esc(a.val || '')}">`}</div><p class="kbd">${esc(v.note || 'Type the answer exactly as it would appear.')}</p>`;
      $('#val').addEventListener('input', e => put({ val: e.target.value })); }
    else if (type === 'order') orderUI(w, st0(q, it, v), a.order || [], ids => put({ order: ids }));
    else { const mins = Math.max(1, Math.round(it.marks * 180 / SUB.total * 0.9));
      w.innerHTML = `<p class="small">Write this answer on paper${it.marks < 2 ? '' : SUB.id === 'cs' ? ', with the code neatly indented' : SUB.id === 'math' ? ', with every step shown' : ', with working, units and any diagram'}. Allow about ${mins} minute${mins > 1 ? 's' : ''}. You mark it after the paper.</p><label class="donepaper"><input type="checkbox" id="pdone"${a.done ? ' checked' : ''}> I have written this answer</label>`;
      $('#pdone').addEventListener('change', e => put({ done: e.target.checked })); }
    const move = k => { examTime(Date.now()); session.i = k; keepSession(); renderExam(); window.scrollTo(0, 0); };
    app.querySelectorAll('[data-goq]').forEach(b => b.addEventListener('click', () => move(+b.dataset.goq)));
    $('#exprev').addEventListener('click', () => move(j - 1));
    $('#exnext').addEventListener('click', () => j + 1 < N ? move(j + 1) : askFinish());
    $('#exflag').addEventListener('click', () => { if (E.flag[j]) delete E.flag[j]; else E.flag[j] = 1; move(j); });
    $('#exsubmit').addEventListener('click', askFinish);
    $('#leave').addEventListener('click', () => { examTime(Date.now()); leavePlayer(); });
    exTick = setInterval(() => { if (view !== 'play' || !session || !session.exam) return stopClock(); if (document.hidden) { exT = Date.now(); return; }
      const was = E.dur - E.used; examTime(Date.now()); const l = E.dur - E.used, c = $('#exclock'); if (c) c.textContent = clockText();
      if (was > 15 * 60000 && l <= 15 * 60000) { toast('15 minutes left'); renderClockState(); } if (was > 0 && l <= 0) { toast('Time is up. In the hall you would stop here.'); renderClockState(); }
      if (Math.floor(E.used / 15000) !== Math.floor((E.used - 1000) / 15000)) keepSession(); }, 1000);
  }
  function renderClockState() { const E = session.exam, c = app.querySelector('.clock'); if (!c) return; c.className = 'clock' + (E.used > E.dur ? ' over' : ' soon'); c.querySelector('span').textContent = E.used > E.dur ? 'over time' : 'left'; }
  const st0 = (q, it, v) => ({ q, it, v });
  function askFinish() {
    examTime(Date.now()); const E = session.exam, N = session.items.length, blank = session.items.filter((x, k) => !exAnswered(k)).length, fl = Object.keys(E.flag).length;
    stopClock();
    app.innerHTML = `<div class="player"><div class="card finish"><h1>Finish the paper?</h1>
      <p>${blank ? `<b>${blank} of ${N}</b> question${blank > 1 ? 's have' : ' has'} no answer yet.` : 'Every question has an answer.'}${fl ? ` ${fl} ${fl > 1 ? 'are' : 'is'} flagged for another look.` : ''} ${E.used < E.dur ? `You have ${hms(E.dur - E.used)} left.` : 'The time is over.'}</p>
      ${blank ? '<p class="small mute">In the board exam a blank answer scores zero, and there is no negative marking. An attempt is always worth it.</p>' : ''}
      <div class="row"><button class="btn primary" id="fin">${blank ? 'Finish, blanks score zero' : 'Finish and mark'}</button>${blank && blank < N ? '<button class="btn" id="finpart">Mark only what I answered</button>' : ''}<button class="btn" id="finback">Keep working</button></div></div></div>`;
    $('#finback').addEventListener('click', () => { renderExam(); });
    $('#fin').addEventListener('click', () => markExam(false));
    if ($('#finpart')) $('#finpart').addEventListener('click', () => markExam(true));
    window.scrollTo(0, 0);
  }
  function markExam(onlyAnswered) {
    const E = session.exam, N = session.items.length; E.phase = 'mark'; E.skip = {}; E.queue = [];
    for (let j = 0; j < N; j++) {
      const it = session.items[j], q = BYID[it.id], v = q.gen(SZ.rng(it.seed)), type = typeOf(q, v), a = E.ans[j] || {}, st = { q, it, v, type, hints: 0, tries: 1, sol: false, formulaOk: null, ms: E.ms[j] || 0 };
      if (!exAnswered(j)) { if (onlyAnswered) { E.skip[j] = 1; continue; } session.results[j] = record(st, { correct: false, error: 'Left blank', blank: true }).a; continue; }
      if (type === 'self') { E.queue.push(j); continue; }
      session.results[j] = record(st, gradeExam(st, a)).a; session.results[j].ansText = undefined;
    }
    keepSession(); save();
    renderPlay(); window.scrollTo(0, 0);
  }
  function gradeExam(st, a) {
    const v = st.v;
    if (st.type === 'mcq') { const o = shuffledOpts(st.it, v)[a.pick]; return { correct: !!(o && o.ok), error: o && o.ok ? null : (o && o.mc) || st.q.topic }; }
    if (st.type === 'num') { const g = SZ.parseNum(a.val), noUnit = v.unit === 'none', valOk = SZ.close(g, v.ans, v.tol || 0.02), unitOk = noUnit || a.unit === v.unit; if (valOk && unitOk) return { correct: true, partial: 1 };
      return { correct: false, partial: unitOk ? 0.2 : 0, valOk, unitOk, error: valOk ? 'Unit error' : isFinite(g) ? SZ.diagnose({}, g, { expected: v.ans, tol: v.tol || 0.02 }).error : 'Calculation error' }; }
    if (st.type === 'text') { const r = checkText(v, a.val); return { correct: r.ok, partial: r.ok ? 1 : 0, error: r.ok ? null : r.error }; }
    const right = (a.order || []).filter((x, k) => x === k).length, ok = right === v.steps.length; return { correct: ok, partial: right / v.steps.length, error: ok ? null : 'Derivation step order' };
  }
  function yourAnswer(j) {
    const E = session.exam, it = session.items[j], q = BYID[it.id], v = q.gen(SZ.rng(it.seed)), type = typeOf(q, v), a = E && E.ans[j]; if (!a || !exAnswered(j)) return '';
    if (type === 'mcq') { const o = shuffledOpts(it, v)[a.pick]; return o ? typo(o.t, q.ch) : ''; }
    if (type === 'num') return esc(a.val) + (a.unit ? ' ' + esc(a.unit) : ''); if (type === 'text') return `<pre class="code">${esc(a.val)}</pre>`; if (type === 'order') return '<ol>' + a.order.map(i => `<li>${v.steps[i]}</li>`).join('') + '</ol>'; return 'Written on paper';
  }
  /* After the paper: mark the written answers one at a time */
  function renderMarking() {
    const E = session.exam, j = E.queue.find(k => !session.results[k]); stopClock();
    if (j === undefined) return renderSummary();
    const it = session.items[j], q = BYID[it.id], v = q.gen(SZ.rng(it.seed)), left = E.queue.filter(k => !session.results[k]).length, st = { q, it, v, type: 'self', hints: 0, tries: 1, sol: false, formulaOk: null, done: false, ms: E.ms[j] || 0 };
    CUR = st;
    app.innerHTML = `<div class="player"><div class="phead"><div><b>Mark your written answers</b><span class="small mute">${left} to go</span></div><button class="btn link" id="leave">Save and leave</button></div>
      ${qMeta(q, it)}<div class="qtext">${typo(v.text, q.ch)}</div><div id="work"></div><div id="fb" role="status" aria-live="polite"></div><div class="ctl" id="ctl"></div>${reportBox(q, it)}</div>`;
    $('#leave').addEventListener('click', leavePlayer); bindReport(q, it);
    schemeUI(st, res => { session.results[j] = record(st, res).a; keepSession(); renderPlay(); window.scrollTo(0, 0); });
  }

  /* What earns the marks: how an examiner splits the marks for this kind of question, before the student answers.
     The static part works offline; the AI part (when a tutor key is set up) turns it into value points for this exact question, without the answer. */
  const mpCache = {};
  const halfTxt = x => { const w = Math.floor(x), f = x - w > 0.25; return (w ? w : '') + (f ? '½' : '') || '0'; };
  function marksFor(st) {
    if (st.it.marks) return st.it.marks;
    if (st.q.pyq) return st.q.pyq.marks;
    if (st.type === 'self') return st.v.scheme.reduce((a, x) => a + x[1], 0);
    if (st.type === 'mcq') return 1;
    return st.type === 'num' ? 2 : st.type === 'order' ? 2 : 2;
  }
  function staticPoints(st) {
    const M = marksFor(st), q = st.q, ar = q.skill === 'assertion' || q.ar, cs = SUB.id === 'cs';
    const li = a => `<ul>${a.map(x => `<li>${x}</li>`).join('')}</ul>`;
    if (st.type === 'self') { const sc = st.v.scheme; return `<p><b>${M} mark${M > 1 ? 's' : ''}, ${sc.length} value point${sc.length > 1 ? 's' : ''}:</b> ${sc.map(x => halfTxt(x[1])).join(' + ')}.</p><p class="small mute">Write it on paper first. Cover one point per step, in order; the full value points open when you mark yourself.</p>`; }
    if (st.type === 'mcq' && ar) return `<p><b>1 mark, all or nothing.</b></p>${li(['Decide if Assertion A is true on its own.', 'Decide if Reason R is true on its own.', 'Only if both are true: does R actually explain why A is true?'])}`;
    if (st.type === 'mcq') return `<p><b>1 mark, all or nothing.</b> No marks for working, so spend under a minute.</p>${li(['Rule out options that break a unit, a sign or a limiting case.', 'Watch the words NOT, always, only and both.'])}`;
    if (st.type === 'num') return `<p><b>Typical split for a ${M} mark numerical:</b></p>${li([M >= 2 ? '½ for the correct formula, written before numbers' : 'The method is not marked separately in a 1 mark numerical', '½ for substituting values in SI units', `${halfTxt(Math.max(M - 1, 0.5))} for the final value with the correct unit`, 'A missing or wrong unit costs ½; an error is penalised only once'])}`;
    if (st.type === 'text') return `<p><b>${cs ? 'Output and code questions' : 'Short answers'} are marked part by part.</b></p>${li(cs ? ['Every printed value, separator and line break counts.', 'Formatting slips (missing #, brackets, new lines) cost ½.', 'For SQL: about ½ for the SELECT part and ½ for the condition or grouping.'] : ['Use the exact term the syllabus uses.', 'One idea per value point.'])}`;
    return `<p><b>Each step in the right place earns its share</b>, rounded down to the half mark.</p>`;
  }
  function bindPoints(st) {
    const d = $('#mp'); if (!d) return;
    d.addEventListener('toggle', () => {
      if (!d.open || d.dataset.done) return; d.dataset.done = '1';
      const can = TUTOR && TUTOR.hasKey() && !guardian;
      $('#mpb').innerHTML = staticPoints(st) + (can ? `<button class="btn" type="button" id="mp-ai">Value points for this question (AI)</button><div id="mp-out"></div>` : `<p class="small mute">With the AI tutor switched on, this panel can list the value points for this exact question.</p>`);
      if (mpCache[st.q.id]) { $('#mp-out').innerHTML = mpCache[st.q.id]; $('#mp-ai').remove(); }
      if (!$('#mp-ai')) return;
      $('#mp-ai').addEventListener('click', async e => {
        const b = e.target; b.disabled = true; b.textContent = 'Working out the value points…';
        const plain = h => { const x = document.createElement('div'); x.innerHTML = h; x.querySelectorAll('br').forEach(br => br.replaceWith('\n')); return x.textContent.replace(/\n{3,}/g, '\n\n').trim(); };
        const M = marksFor(st), kind = { mcq: 'multiple choice (one correct option)', num: 'numerical', text: 'short written or output answer', order: 'put the steps in order', self: 'written answer' }[st.type];
        let ctx = `Subject: ${SUB.name}\nMarks: ${M}\nType: ${kind}${st.q.pyq ? `\nFrom: CBSE ${st.q.pyq.year} board paper, ${st.q.pyq.q}` : ''}\nChapter: ${CHAPTERS[st.q.ch]}, topic: ${st.q.topic}\n\nQuestion:\n${plain(st.v.text)}`;
        if (st.v.opts && st.type === 'mcq') ctx += '\n\nOptions:\n' + st.v.opts.map((o, i) => String.fromCharCode(97 + i) + ') ' + plain(o.t || o)).join('\n');
        if (st.type === 'self') ctx += '\n\nOfficial value points (for your reference only, never reveal their content):\n' + st.v.scheme.map(x => `(${x[1]}) ${plain(x[0])}`).join('\n');
        try {
          const reply = await TUTOR.ask([{ role: 'user', content: ctx + '\n\nWhat earns the marks here?' }], 'points');
          mpCache[st.q.id] = `<div class="ai">${tutorText(reply)}</div>`; const out = $('#mp-out'); if (out) out.innerHTML = mpCache[st.q.id]; b.remove();
        } catch (err) { b.disabled = false; b.textContent = 'Try again'; const out = $('#mp-out'); if (out) out.innerHTML = `<p class="small" style="color:var(--bad)">${esc(err.message)}</p>`; }
      });
    });
  }

  function hintButton(st, onHint) {
    const v = st.v, ctl = $('#ctl'), hs = hintsOf(st);
    if (session.test) return;
    const b = document.createElement('button'); b.className = 'btn'; b.id = 'hintb'; b.textContent = hs.length ? 'Hint' : 'Show solution';
    const show = html => { const h = document.createElement('div'); h.className = 'hint'; h.innerHTML = html; $('#hints').appendChild(h); };
    b.addEventListener('click', () => {
      if (st.done) return;
      if (st.hints < hs.length) { show(typo(hs[st.hints], st.q.ch)); st.hints++; }
      else { st.sol = true; show('<b>Solution.</b> ' + typo(v.sol, st.q.ch)); b.disabled = true; }
      if (st.hints >= hs.length) b.textContent = 'Show solution';
      onHint && onHint();
    });
    ctl.appendChild(b);
  }

  const shuffledOpts = (it, v) => v.fixed ? v.opts : SZ.rng(it.seed + 7).shuffle(v.opts);
  /* Options as a radio group: arrow keys move, the letter shows which key picks it */
  function optList(opts, ch, pick) {
    return `<div class="opts" role="radiogroup" aria-label="Options">${opts.map((o, i) => { const own = /^\s*\(?[a-dA-D]\)/.test(o.t.replace(/<[^>]+>/g, '')); return `<button type="button" class="opt${pick === i ? ' sel' : ''}" role="radio" aria-checked="${pick === i}" tabindex="${pick === i || (pick == null && !i) ? 0 : -1}" data-i="${i}">${own ? '' : `<span class="ltr" aria-hidden="true">${'ABCDEF'[i]}</span>`}<span class="ot">${typo(o.t, ch)}</span></button>`; }).join('')}</div>`;
  }
  function bindOpts(w, cb) {
    const all = [...w.querySelectorAll('.opt')];
    const pick = i => { if (w.querySelector('.opts').classList.contains('locked')) return; all.forEach((x, k) => { x.classList.toggle('sel', k === i); x.setAttribute('aria-checked', k === i); x.tabIndex = k === i ? 0 : -1; }); cb(i); };
    all.forEach((b, i) => { b.addEventListener('click', () => pick(i));
      b.addEventListener('keydown', e => { const d = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key]; if (!d) return; e.preventDefault(); const n = (i + d + all.length) % all.length; pick(n); all[n].focus(); }); });
  }
  function playMcq(st) {
    const opts = shuffledOpts(st.it, st.v), w = $('#work'); let pick = null;
    w.innerHTML = optList(opts, st.q.ch, null);
    $('#ctl').innerHTML = `<button class="btn primary" id="sure" disabled>Check answer</button><button class="btn" id="guess" disabled title="Marks it the same way, and brings the topic back sooner">Check, but I am not sure</button>`;
    const sure = $('#sure'), guess = $('#guess');
    bindOpts(w, i => { if (st.done) return; pick = i; sure.disabled = guess.disabled = false; });
    hintButton(st);
    const check = low => {
      if (st.done || pick == null) return;
      st.tries++;
      const o = opts[pick], ok = !!o.ok, all = w.querySelectorAll('.opt'), gap = o.mc || st.q.topic;
      if (!ok && st.tries === 1 && !st.sol && !session.test) {
        all[pick].classList.add('wrong'); st.firstError = gap;
        feedback(false, `<b>Not yet.</b> ${o.mc ? 'Likely gap: ' + esc(o.mc) + '.' : 'Look at it once more.'}` + nudge(st), true); return;
      }
      w.querySelector('.opts').classList.add('locked');
      all.forEach((x, i) => { if (opts[i].ok) x.classList.add('right'); else if (i === pick) x.classList.add('wrong'); });
      finish(st, { correct: ok, lowConfidence: low, error: ok ? null : (gap || st.firstError), guess: ok && low && (Date.now() - st.t0) < 4000 });
    };
    sure.addEventListener('click', () => check(false));
    guess.addEventListener('click', () => check(true));
  }

  /* Phone number pads have no minus sign, no power of ten and no slash: these keys add them at the cursor */
  const keyRow = exact => `<div class="keys" role="group" aria-label="Extra keys">${(exact ? [['-', '−', 'minus'], ['/', '/', 'fraction bar']] : [['-', '−', 'minus'], ['e', '×10ⁿ', 'times ten to the power'], ['/', '/', 'fraction bar']]).map(([k, t, n]) => `<button type="button" class="key-b" data-key="${k}" aria-label="${n}">${t}</button>`).join('')}</div>`;
  function bindKeys(inp) {
    document.querySelectorAll('.keys [data-key]').forEach(b => { b.addEventListener('mousedown', e => e.preventDefault()); b.addEventListener('click', () => { const a = inp.selectionStart == null ? inp.value.length : inp.selectionStart, z = inp.selectionEnd == null ? a : inp.selectionEnd; inp.value = inp.value.slice(0, a) + b.dataset.key + inp.value.slice(z); inp.focus(); try { inp.setSelectionRange(a + 1, a + 1); } catch (e) {} inp.dispatchEvent(new Event('input', { bubbles: true })); }); });
  }
  function playNum(st) {
    const v = st.v, w = $('#work');
    const fopts = SZ.rng(st.it.seed + 3).shuffle(v.fopts.map((t, i) => ({ t, ok: i === 0 })));
    const guided = S.guided && !session.test;
    const units = SZ.rng(st.it.seed + 5).shuffle(v.units);
    const noUnit = v.unit === 'none', exact = subOf(st.q.ch).id === 'math';
    w.innerHTML = `
      ${guided ? `<div class="step" id="s1"><h3>1. Pick the ${exact ? 'method' : 'formula'}</h3><div class="opts fopts">${fopts.map((o, i) => `<button type="button" class="opt" data-f="${i}"><span class="ot">${typo(o.t, st.q.ch)}</span></button>`).join('')}</div></div>` : ''}
      <div class="step" id="s2" ${guided ? 'hidden' : ''}><h3>${guided ? '2. ' : ''}${exact ? 'Work it out' : noUnit ? 'Solve' : 'Solve and give the unit'}</h3>
        <form class="answer" id="ans"><input id="val" inputmode="decimal" autocomplete="off" placeholder="Your answer" aria-label="Your answer" aria-describedby="numhelp">
        ${noUnit ? '' : `<select id="unit" aria-label="Unit"><option value="">Unit</option>${units.map(u => `<option>${esc(u)}</option>`).join('')}</select>`}
        <button class="btn primary" type="submit">Check answer</button></form>${keyRow(exact)}
        <p class="kbd" id="numhelp">${exact ? 'Exact values only: a whole number, a fraction such as 3/4, or a decimal to at least 3 places.' : 'For 3.2 × 10⁻¹⁹ type 3.2e-19. Answers within about 2% are accepted.'}</p></div>
      ${session.test ? '' : `<p class="small guidedt"><label><input type="checkbox" id="guided" ${guided ? 'checked' : ''}> Ask me for the ${exact ? 'method' : 'formula'} first</label></p>`}`;
    if ($('#guided')) $('#guided').addEventListener('change', e => { S.guided = e.target.checked; save(); if (!st.tries && st.formulaOk === null) { $('#ctl').innerHTML = ''; $('#hints').innerHTML = ''; st.hints = 0; playNum(st); } });
    hintButton(st); bindKeys($('#val'));
    if (guided) w.querySelectorAll('[data-f]').forEach(b => b.addEventListener('click', () => {
      if (st.formulaOk !== null) return;
      const o = fopts[+b.dataset.f]; st.formulaOk = o.ok;
      w.querySelector('.fopts').classList.add('locked');
      w.querySelectorAll('[data-f]').forEach((x, i) => { if (fopts[i].ok) x.classList.add('right'); else if (x === b) x.classList.add('wrong'); });
      $('#s1 h3').insertAdjacentHTML('afterend', `<p class="small" role="status">${o.ok ? 'Right choice.' : 'That one does not fit here. Use the one marked in green.'}</p>`);
      $('#s2').hidden = false; $('#val').focus();
    }));
    $('#ans').addEventListener('submit', e => {
      e.preventDefault(); if (st.done) return;
      const g = SZ.parseNum($('#val').value);
      if (!isFinite(g)) return toast(exact ? 'Enter a number, for example 3/4 or -2' : 'Enter a number, for example 0.025 or 2.5e-2');
      const u = noUnit ? 'none' : $('#unit').value;
      if (!u) return toast('Choose a unit');
      st.tries++;
      const valOk = SZ.close(g, v.ans, v.tol || 0.02), unitOk = u === v.unit;
      if (valOk && unitOk) return finish(st, { correct: true, partial: 1 });
      const d = !valOk ? SZ.diagnose({ formulaPicked: st.formulaOk === false ? false : undefined }, g, { expected: v.ans, tol: v.tol || 0.02 }) : { error: 'Unit error', conf: 'Likely' };
      st.lastError = d.error;
      if (st.tries === 1 && !st.sol && !session.test) {
        const msg = valOk ? '<b>Nearly there.</b> The number is right, the unit is not.' : `<b>Not yet.</b> ${d.conf === 'Likely' ? 'Likely cause: ' : 'Possible cause: '}${esc(d.error)}.`;
        return feedback(false, msg + nudge(st), true);
      }
      finish(st, { correct: false, partial: (st.formulaOk ? 0.3 : 0) + (unitOk ? 0.2 : 0), error: d.error, given: g, valOk, unitOk });
    });
  }

  /* Typed answer: the output of a program, a query result or a short line of code. Checked by fixed rules. */
  const normOut = s => String(s).replace(/\r/g, '').replace(/"/g, "'").split('\n').map(l => l.trim().replace(/\s+/g, ' ').replace(/\s*([,:()\[\]{}=<>])\s*/g, '$1')).join('\n').replace(/^\n+|\n+$/g, '');
  function checkText(v, raw) {
    const want = [v.out].concat(v.alts || []).map(normOut), low = x => x.toLowerCase(), g = normOut(raw || '');
    if (want.includes(g) || (v.ci && want.map(low).includes(low(g)))) return { ok: true, g };
    const trap = (v.traps || []).find(t => normOut(t.o) === g || (v.ci && low(normOut(t.o)) === low(g)));
    return { ok: false, g, trap: !!trap, error: trap ? trap.mc : want.map(low).includes(low(g)) ? 'Capital and small letters' : want.some(x => x.replace(/\s/g, '') === g.replace(/\s/g, '')) ? 'Spaces or line breaks in the output' : (v.err || 'Tracing slip') };
  }
  function playText(st) {
    const v = st.v, w = $('#work'), multi = String(v.out).includes('\n');
    w.innerHTML = `<form class="answer textans" id="ans">${multi ? `<textarea id="val" rows="${Math.min(8, String(v.out).split('\n').length + 1)}" spellcheck="false" autocapitalize="off" autocomplete="off" aria-label="Your answer"></textarea>` : '<input id="val" spellcheck="false" autocapitalize="off" autocomplete="off" aria-label="Your answer">'}
      <button class="btn primary" type="submit">Check answer</button></form>
      <p class="kbd">${esc(v.note || (multi ? 'Type the output exactly, one line of output per line.' : 'Type the answer exactly as it would appear.'))} Extra spaces are ignored${v.ci ? ', and so are capital letters' : ', capital letters count'}.</p>`;
    hintButton(st);
    $('#ans').addEventListener('submit', e => {
      e.preventDefault(); if (st.done) return;
      const r = checkText(v, $('#val').value);
      if (!r.g) return toast('Type your answer first');
      st.tries++;
      if (r.ok) return finish(st, { correct: true, partial: 1 });
      st.lastError = r.error;
      if (st.tries === 1 && !st.sol && !session.test) return feedback(false, `<b>Not yet.</b> ${r.trap ? 'Likely gap' : 'Possible cause'}: ${esc(r.error)}.` + nudge(st), true);
      finish(st, { correct: false, error: r.error, given: r.g });
    });
  }

  /* Written board answer, self-marked the CBSE way: write it on paper, then tick the value points it contains.
     Marks are the sum of the ticked points, in half marks, exactly as an examiner adds them up. */
  /* The value points of a written answer, ticked by the student. calls done(result) with the marks. */
  function schemeUI(st, done) {
    const v = st.v, w = $('#work'), M = st.it.marks || st.q.pyq.marks;
    w.innerHTML = `<div class="scheme"><p><b>Mark your answer</b> <span class="small mute">Tick only what your answer clearly shows. A correct method in your own words earns the same marks.</span></p>
      ${v.scheme.map((p, i) => `<label class="vp"><input type="checkbox" data-vp="${i}"> <span>${typo(p[0], st.q.ch)}</span> <b class="mk">${halfTxt(p[1])}</b></label>`).join('')}
      <p class="vptotal">Your marks: <b id="vpgot">0</b> of ${M}</p><p class="small mute">Value points in our own words, based on the CBSE marking scheme.</p></div>
      <details class="card model-card" open><summary><b>Model answer</b></summary><div class="model">${typo(v.sol, st.q.ch)}</div></details>`;
    const total = () => v.scheme.reduce((a, p, i) => a + (w.querySelector(`[data-vp="${i}"]`).checked ? p[1] : 0), 0);
    w.querySelectorAll('[data-vp]').forEach(c => c.addEventListener('change', () => { $('#vpgot').textContent = halfTxt(total()); }));
    $('#ctl').innerHTML = '<button class="btn primary" id="savems">Save my marks</button>';
    $('#savems').addEventListener('click', () => {
      if (st.done) return; st.done = true;
      const got = Math.min(M, Math.floor(total() * 2 + 1e-9) / 2);
      done({ correct: got >= M, partial: M ? got / M : 0, selfGot: got, error: got >= M ? null : got === 0 ? 'Written answer: no value points' : 'Written answer: missed value points' });
    });
  }
  function playSelf(st) {
    const M = st.it.marks || st.q.pyq.marks, mins = Math.max(1, Math.round(M * 180 / subOf(st.q.ch).total * 0.9));
    $('#work').innerHTML = `<div class="writebox"><p><b>Write this one on paper</b>, as in the exam${subOf(st.q.ch).id === 'cs' ? '' : subOf(st.q.ch).id === 'math' ? ': the rule, every step, then the answer' : ': formula, working, unit and any diagram'}. Aim for about ${mins} minute${mins > 1 ? 's' : ''}.</p><p class="small mute">When you are done, open the marking points and mark your own answer.</p></div>`;
    $('#ctl').innerHTML = '<button class="btn primary" id="showms">I have written it, show the marking points</button>';
    $('#showms').addEventListener('click', () => { st.tries = 1; st.sol = false; const ms = Date.now() - st.t0; schemeUI(st, res => { st.ms = ms; st.done = false; finish(st, res); }); });
  }

  /* Put the steps in order. ids: the steps placed so far; cb(ids) after every change */
  function orderUI(w, st, ids, cb) {
    const v = st.v, shuffled = SZ.rng(st.it.seed + 11).shuffle(v.steps.map((t, i) => ({ t, i })));
    let chosen = ids.map(i => shuffled.find(s => s.i === i)).filter(Boolean);
    const draw = () => {
      w.innerHTML = `<p class="small mute">Tap the steps in the right order. Tap a placed step to remove it.</p>
        <div class="chosen">${chosen.map((s, j) => `<button type="button" class="opt" data-c="${j}"><span class="ot">${typo(s.t, st.q.ch)}</span></button>`).join('')}</div>
        <div class="orderlist">${shuffled.filter(s => !chosen.includes(s)).map(s => `<button type="button" class="opt" data-s="${s.i}"><span class="ot">${typo(s.t, st.q.ch)}</span></button>`).join('')}</div>`;
      w.querySelectorAll('[data-s]').forEach(b => b.addEventListener('click', () => { if (st.done) return; chosen.push(shuffled.find(s => s.i === +b.dataset.s)); draw(); cb(chosen.map(s => s.i)); }));
      w.querySelectorAll('[data-c]').forEach(b => b.addEventListener('click', () => { if (st.done) return; chosen.splice(+b.dataset.c, 1); draw(); cb(chosen.map(s => s.i)); }));
     
    };
    draw();
  }
  function playOrder(st) {
    const v = st.v, w = $('#work'); let chosen = [];
    $('#ctl').innerHTML = '<button class="btn primary" id="chk" disabled>Check order</button>';
    const chk = $('#chk');
    hintButton(st);
    orderUI(w, st, [], ids => { chosen = ids; chk.disabled = ids.length !== v.steps.length; });
    chk.addEventListener('click', () => {
      st.tries++;
      const right = chosen.filter((s, j) => s === j).length, ok = right === v.steps.length;
      if (!ok && st.tries === 1 && !st.sol && !session.test) {
        const firstWrong = chosen.findIndex((s, j) => s !== j);
        return feedback(false, `<b>Not yet.</b> ${right} of ${v.steps.length} steps are in place. Step ${firstWrong + 1} is the first one out of order.` + nudge(st), true);
      }
      w.querySelectorAll('.chosen .opt').forEach((b, j) => b.classList.add(chosen[j] === j ? 'right' : 'wrong'));
      finish(st, { correct: ok, partial: right / v.steps.length, error: ok ? null : 'Derivation step order' });
    });
  }

  function feedback(ok, html, retry) {
    const f = $('#fb'); f.innerHTML = `<div class="feedback ${ok ? 'ok' : retry ? 'retry' : 'no'}">${html}</div>`;
    if (!retry) f.querySelector('.feedback').scrollIntoView({ block: 'nearest' });
  }

  /* ---------- CBSE value point marking ----------
     The board marks by value points in steps of half a mark: formula, working and final answer with unit.
     An error is penalised once only, and a fully correct answer gets full marks. On screen we can see the
     formula picked (guided step), the final value and the unit, so a numerical of M marks earns:
     right value and unit = M; right value, wrong unit = M - 1/2; wrong value but right formula = 1/2 (M >= 2).
     Ordered derivation steps earn their share of M for steps in the right place, rounded down to 1/2. */
  const half = x => Math.floor(x * 2 + 1e-9) / 2;
  function valuePoints(st, res, M) {
    if (!M) return undefined;
    if (res.selfGot != null) return res.selfGot;
    if (res.correct) return M;
    if (st.type === 'num') { if (res.valOk && !res.unitOk) return Math.max(0, M - 0.5); return M >= 2 && st.formulaOk ? 0.5 : 0; }
    if (st.type === 'order') return half(M * (res.partial || 0));
    return 0;
  }
  function answerText(st) {
    const v = st.v;
    if (st.type === 'mcq') { const o = v.opts.find(x => x.ok); return o ? o.t : ''; }
    if (st.type === 'num') return (v.show || SZ.fmt(v.ans)) + (v.unit && v.unit !== 'none' ? ' ' + esc(v.unit) : '');
    if (st.type === 'text') return `<pre class="code">${esc(v.out)}</pre>`;
    if (st.type === 'order') return '<ol>' + v.steps.map(t => `<li>${t}</li>`).join('') + '</ol>';
    return '';
  }
  /* First wrong try in practice: show the next hint straight away, so he tries again with a nudge */
  function nudge(st) { if (session.test || st.sol) return ''; const b = $('#hintb'); if (b && st.hints < hintsOf(st).length) { b.click(); return ' Read the hint below and try again.'; } return ' Try once more.'; }

  /* Writes one answer to the log and updates revision dates and the mistake notebook. Used by practice and by exam mode. */
  function record(st, res) {
    const q = st.q, key = leafKey(q), now = Date.now(), prevAll = leafAttempts(key), seenQ = prevAll.some(a => a.qid === q.id);
    const mkd = st.it.marks || (q.written ? q.pyq.marks : undefined);
    const a = { id: now.toString(36) + Math.random().toString(36).slice(2, 7), t: now, qid: q.id, seed: st.it.seed, leaf: key, ch: q.ch, skill: q.skill, diff: q.diff,
      correct: !!res.correct, partial: res.partial || 0, hints: st.hints, solutionViewed: st.sol, tries: st.tries, ms: st.ms != null ? Math.round(st.ms) : now - st.t0,
      error: res.error || null, guess: !!res.guess, lowConfidence: !!res.lowConfidence, novel: !!q.novel && !seenQ, seen: seenQ, mode: session.title, sid: session.start, mk: mkd, got: valuePoints(st, res, mkd), formulaOk: st.formulaOk };
    if (res.blank) a.blank = 1;
    if (session.exam) a.exam = 1;
    S.attempts.push(a);
    /* Formula selection is its own skill */
    if (st.formulaOk !== null) S.attempts.push(Object.assign({}, a, { id: a.id + 'f', leaf: q.ch + ':' + q.leaf + ':selection', skill: 'selection', correct: st.formulaOk, partial: 0, tries: 1, hints: 0, solutionViewed: false, error: st.formulaOk ? null : 'Wrong formula chosen', diff: Math.max(1, q.diff - 1) }));
    const exam = examFor(subOf(q.ch));
    S.srs[key] = SZ.srsUpdate(S.srs[key], a, now, exam);
    if (st.formulaOk !== null) { const fk = q.ch + ':' + q.leaf + ':selection'; S.srs[fk] = SZ.srsUpdate(S.srs[fk], { correct: st.formulaOk }, now, exam); }
    /* Mistake notebook */
    const mk = S.mistakes[q.id]; let closed = false;
    if (!a.correct || a.solutionViewed) S.mistakes[q.id] = { qid: q.id, seed: st.it.seed, error: a.error, t: now, status: 'open', wins: 0, count: (mk ? mk.count : 0) + 1 };
    else if (mk && mk.status !== 'closed' && SZ.independent(a)) { mk.wins++; if (mk.wins >= 2) { mk.status = 'closed'; closed = true; } else mk.status = 'beaten once'; }
    const ms = leafState(key), d = ms.m - (session.m0[key] != null ? session.m0[key] : ms.m);
    session.m0[key] = ms.m;
    return { a, ms, d, key, closed };
  }
  function finish(st, res) {
    st.done = true;
    const q = st.q, v = st.v, { a, ms, d, key, closed } = record(st, res);
    /* A missed question comes back a few items later with new numbers */
    if (!a.correct || a.solutionViewed) {
      if (!session.retried) session.retried = {};
      if (!session.test && !q.written && !session.retried[q.id] && session.items.length - session.i > 1) { session.retried[q.id] = 1; session.items.splice(Math.min(session.items.length, session.i + 3), 0, { id: q.id, seed: (Math.random() * 1e9) | 0, why: q.pyq ? 'Second try at a question you missed earlier' : 'Second try, with new numbers', bucket: 'retry' }); }
    }
    session.results[session.i] = a;
    save(); keepSession();
    let run = 0; for (let j = session.i; j >= 0 && session.results[j] && session.results[j].correct; j--) run++;
    const back = nextReview(S.srs[key]), moved = d > 0 && !q.written ? `<p class="small gain">${ICON.up}<span>${esc(q.topic)}: ${ms.m - d} to <b>${ms.m}</b> of 100</span></p>` : '';
    const nextBtn = () => { $('#ctl').innerHTML = `<button class="btn primary" id="next">${session.i + 1 < session.items.length ? 'Next question' : 'See how it went'}</button>`;
      $('#next').addEventListener('click', () => { session.i++; renderPlay(); window.scrollTo(0, 0); }); $('#next').focus({ preventScroll: true }); };
    if (st.type === 'self') {
      feedback(a.got >= a.mk, `<h3>${halfTxt(a.got)} of ${a.mk} mark${a.mk > 1 ? 's' : ''}</h3><p>${a.got >= a.mk ? 'Full marks by your own marking.' : a.got > 0 ? 'Rewrite the points you left out once, now, while they are fresh. The question is in your mistake notebook.' : 'Read the model answer, close it, and write it once from memory. The question is in your mistake notebook.'}</p>
        ${a.got >= a.mk ? '' : reviewCard(q)}`);
      return nextBtn();
    }
    const right = a.hints || a.tries > 1 ? '<h3>Correct</h3><p>You got there with help. Solving it alone next time moves the topic further.</p>' : `<h3>Correct, on your own${run >= 3 ? `. ${run} in a row` : ''}</h3>`;
    const wrong = `<h3>Not this time</h3><p>${a.error && errText(a.error, q) !== q.topic ? 'Likely gap: ' + esc(errText(a.error, q)) + '. ' : ''}${session.test ? '' : `This question comes back ${back} so you can beat it.`}</p><div class="answer-box"><b>Correct answer:</b> ${typo(answerText(st), q.ch)}</div>`;
    feedback(a.correct, `${a.correct ? right : wrong}${closed ? `<p class="gain">${ICON.tick}<span>Second time right: this mistake is closed.</span></p>` : ''}
      ${a.mk ? `<p class="small">Practice marks, using the CBSE step-marking method: <b>${halfTxt(a.got)} of ${a.mk}</b>${!a.correct && a.got ? ' (for the parts you got right)' : ''}.</p>` : ''}
      <div class="expl"><p class="lab">${a.correct ? 'Solution' : 'Why'}</p><div>${typo(v.sol, q.ch)}</div></div>
      ${moved}`);
    $('#fb').insertAdjacentHTML('beforeend', `${a.correct && !a.hints ? '' : reviewCard(q)}${tutorBox()}`);
    bindTutor(() => `Subject: ${subOf(q.ch).name}. Chapter ${chNo(q.ch)}: ${CHAPTERS[q.ch]}. Topic: ${q.topic}.
Question shown to the student: ${plain(v.text)}
The app's worked solution: ${plain(v.sol)}
Result: ${a.correct ? 'answered correctly' + (a.hints || a.tries > 1 ? ' but needed help' : '') : 'answered incorrectly'}.${a.error ? ' The app thinks the likely gap is: ' + errText(a.error, q) + '.' : ''}`, a.correct ? '' : 'Explain my mistake', subOf(q.ch).id);
    nextBtn();
  }
  /* Old answers carry a generic label for past paper questions; show the topic instead */
  const errText = (e, q) => !e ? '' : /^Past paper/.test(e) ? (q ? q.topic : 'Past paper question') : e;
  function nextReview(s) { if (!s) return 'soon'; const d = (s.due - Date.now()) / DAY; return d < 0.05 ? 'later in this session' : d < 1.5 ? 'tomorrow' : 'in ' + Math.round(d) + ' days'; }

  /* ---------- session results: what went well, strengths and one next step ---------- */
  const scoreOf = a => a.mk && a.got != null ? Math.max(0, Math.min(1, a.got / a.mk)) : a.correct ? 1 : Math.min(1, a.partial || 0);
  function sessionInsights(r, start, title) {
    const sub = subOf(r[0].ch), col = SUBCOL[sub.id], big = r.length >= 10;
    const pct = xs => xs.length ? Math.round(100 * xs.reduce((p, a) => p + scoreOf(a), 0) / xs.length) : 0;
    const qn = k => k + (k === 1 ? ' question' : ' questions');
    const good = [], facts = [];
    /* What went well: only what this session shows */
    const topics = {}; for (const a of r) { const q = BYID[a.qid]; if (q.written) continue; (topics[a.leaf] = topics[a.leaf] || { q, at: [] }).at.push(a); }
    const rises = Object.entries(topics).map(([k, x]) => { const all = leafAttempts(k), pre = all.filter(a => a.t < start); return { q: x.q, b: pre.length ? SZ.mastery(pre, start).m : 30, m: leafState(k).m }; }).filter(x => x.m > x.b + 4).sort((a, b) => (b.m - b.b) - (a.m - a.b)).slice(0, 2);
    for (const x of rises) good.push(`<b>${esc(x.q.topic)}</b> moved from ${x.b} to ${x.m} of 100.`);
    let run = 0, best = 0; for (const a of r) { run = a.correct ? run + 1 : 0; best = Math.max(best, run); }
    if (best >= 3) good.push(`<b>${best} right in a row</b> at your best stretch.`);
    const beat = r.filter(a => { const m = S.mistakes[a.qid]; return a.correct && m && m.status === 'closed' && S.attempts.some(b => b.qid === a.qid && !b.correct && b.t < a.t); }).length;
    if (beat) good.push(`<b>${beat} old mistake${beat > 1 ? 's' : ''}</b> closed for good.`);
    const wr = r.filter(a => BYID[a.qid].written && a.mk && !a.blank); if (wr.length) good.push(`<b>${wr.length} written answer${wr.length > 1 ? 's' : ''}</b> done on paper: ${halfTxt(wr.reduce((p, a) => p + (a.got || 0), 0))} of ${wr.reduce((p, a) => p + a.mk, 0)} marks. This is the work that moves board marks most.`);
    const solo = r.filter(a => SZ.independent(a)).length;
    if (solo && good.length < 3) good.push(`<b>${solo}</b> solved first time with no help.`);
    if (!good.length) good.push(`You worked through ${qn(r.length)}. Every miss is now in your notebook with a date to try it again.`);
    /* Figures worth knowing */
    const before = S.attempts.filter(a => subOf(a.ch) === sub && a.t < start && !isExtra(a)), now = pct(r);
    if (big && before.length >= 20) { const was = pct(before), d = now - was; facts.push(['chart', `${now}% this session. Your ${sub.name} average is ${was}%${d > 0 ? `, so this was <b>${d} points better</b>` : d < 0 ? ': this set was harder than usual for you' : ''}.`]); }
    const log = ratingLog(sub), pre = log.filter(x => x.t < start), r0 = pre.length ? pre[pre.length - 1].r : 1000, r1 = log.length ? log[log.length - 1].r : 1000;
    if (big && log.length >= RATING_MIN) { const L0 = levelOf(r0), L1 = levelOf(r1), d = Math.round(r1 - r0); facts.push(['rate', `Practice rating <b>${Math.round(r1)}</b>${d > 0 ? `, up ${d}` : ''}${L1.i > L0.i ? `. New practice level: <b>${L1.name}</b>` : L1.next ? `. ${L1.next[0] - Math.round(r1)} points to ${L1.next[1]}` : ''}.`]); }
    const marks = r.reduce((p, a) => p + (a.mk || 0), 0), secs = r.reduce((p, a) => p + (a.ms || 0), 0) / 1000;
    if (marks >= 5) { const pace = 180 * 60 / sub.total * marks; facts.push(['clock', `Board pace for ${marks} marks is about ${Math.round(pace / 60)} min. You took ${Math.max(1, Math.round(secs / 60))} min${secs < pace ? ', <b>inside the pace</b>' : ''}.`]); }
    const mkSum = r.reduce((p, a) => p + (a.mk && a.got != null ? a.mk : 0), 0);
    if (mkSum >= 20) { const gotSum = r.reduce((p, a) => p + (a.mk && a.got != null ? a.got : 0), 0), eq = Math.round(gotSum / mkSum * sub.total + internalOf(sub)), g = GOAL[sub.id] || 90; facts.push(['goal', `At this level the board paper works out to about <b>${eq} of 100</b> with internal marks${eq >= g ? `: <b>on your goal of ${g}</b>` : `. The goal is ${g}`}.`]); }
    const prevSame = S.sessions.filter(x => x.title === title && x.t < start && x.n >= 10);
    if (big && prevSame.length) { const bestPrev = Math.max(...prevSame.map(x => Math.round(100 * x.ok / x.n))), cur = Math.round(100 * r.filter(a => a.correct).length / r.length); if (cur > bestPrev) facts.push(['best', `<b>Your best yet</b> on this one: ${cur}%, up from ${bestPrev}%.`]); }
    let charts = '', wch = null;
    if (big) {
      const areas = sub.areas.map(([name, chs]) => { const xs = r.filter(a => chs.includes(a.ch)); return { name, v: pct(xs), has: xs.length > 0, sub: xs.length ? qn(xs.length) : 'none this time', cnt: xs.length, raw: name }; });
      const types = sub.types.map(([name, skills]) => { const xs = r.filter(a => skills.includes(a.skill)); return { name, v: pct(xs), has: xs.length > 0, sub: xs.length ? qn(xs.length) : 'none this time', cnt: xs.length, raw: name }; });
      const weak = areas.filter(x => x.cnt >= 2).sort((a, b) => a.v - b.v)[0], chs = weak && weak.v < 90 ? sub.areas.find(x => x[0] === weak.raw)[1] : [];
      wch = chs.filter(ch => r.some(a => a.ch === ch)).sort((a, b) => pct(r.filter(x => x.ch === a)) - pct(r.filter(x => x.ch === b)))[0] || null;
      charts = `<details class="card more"><summary><b>Break it down</b> <span class="small mute">by area and by type of question</span></summary><div class="grid two"><div><h3>By area</h3>${radar(areas, col)}</div><div><h3>By type of question</h3>${radar(types, col)}</div></div><p class="small mute">Share of marks earned in this session, from 0 to 100%. One or two questions are a hint, not a pattern.</p></details>`;
    }
    const icon = { chart: ICON.chart, rate: ICON.up, clock: ICON.clock, goal: ICON.goal, best: ICON.tick };
    return { good: `<section class="card wins"><h2>What went well</h2><ul class="winlist">${good.slice(0, 4).map(x => `<li>${ICON.up}<span>${x}</span></li>`).join('')}</ul></section>`,
      facts: facts.length ? `<section class="card facts"><h2>Worth knowing</h2><ul class="winlist plain">${facts.map(([i, t]) => `<li>${icon[i]}<span>${t}</span></li>`).join('')}</ul></section>` : '', charts, wch };
  }
  function renderSummary() {
    stopClock();
    const E = session.exam, r = session.results.filter(Boolean); dropSession(session.start);
    if (!r.length) { session = null; return nav('home', true); }
    const ok = r.filter(a => a.correct).length, solo = r.filter(a => SZ.independent(a)).length, spent = E ? E.used : r.reduce((p, a) => p + Math.min(a.ms || 0, 20 * 60000), 0), mins = Math.max(1, Math.round(spent / 60000));
    if (!S.sessions.some(s => s.t === session.start)) S.sessions.push({ t: session.start, title: session.title, n: r.length, ok, solo, mins });
    const isTest = session.test, isMock = session.mock, score = r.length ? Math.round(100 * ok / r.length) : 0, sub = subOf(r[0].ch);
    if (isTest) { S.tests = S.tests || []; if (!S.tests.some(s => s.t === session.start)) S.tests.push({ t: session.start, title: session.title, score, n: r.length }); }
    save();
    const items = session.items, results = session.results, mkOf = j => (items[j] && items[j].marks) || 0;
    const gotOf = (a, j) => a ? (a.got != null ? a.got : a.correct ? mkOf(j) : 0) : 0, got = results.reduce((p, a, j) => p + gotOf(a, j), 0), outOf = results.reduce((p, a, j) => p + (a ? mkOf(j) : 0), 0);
    const bySec = session.paper ? [...new Set(items.map(x => x.sec))].map(sec => { const idx = items.map((x, j) => x.sec === sec && results[j] ? j : -1).filter(j => j >= 0); const g = idx.reduce((p, j) => p + gotOf(results[j], j), 0), o = idx.reduce((p, j) => p + mkOf(j), 0); return idx.length ? `<tr><th scope="row">Section ${sec}</th><td>${halfTxt(g)} of ${o}</td><td class="bar"><span class="pbar-track"><i style="width:${o ? 100 * g / o : 0}%"></i></span></td></tr>` : ''; }).join('') : '';
    const errs = {}; r.filter(a => a.error && !a.blank && !/^Written/.test(a.error)).forEach(a => { const e = errText(a.error, BYID[a.qid]); errs[e] = (errs[e] || 0) + 1; });
    const missed = [...new Map(r.filter(a => !a.correct).map(a => [BYID[a.qid].ch + ':' + BYID[a.qid].leaf, BYID[a.qid]])).values()].filter(q => !isOff(q));
    missed.sort((a, b) => REL_ORDER[relOf(a)] - REL_ORDER[relOf(b)]);
    const ins = sessionInsights(r, session.start, session.title), P = planState(), long = !!(isMock || isTest || r.length >= 8);
    const head = session.paper ? `${halfTxt(got)} of ${outOf} marks` : isTest ? `${ok} of ${r.length} right` : session.title === WR ? `${halfTxt(r[0].got || 0)} of ${r[0].mk} marks` : `${ok} of ${r.length} right`;
    const line = isTest ? (score >= 80 ? 'Strong. These topics will now come back less often.' : score >= 50 ? 'A solid base. Read the notes below and take it again in a day or two.' : 'This one shows where to work. Read the notes below first, then try again tomorrow.') : solo === r.length && r.length > 1 ? 'All of it on your own.' : '';
    const TXT = { warm: 'Warm up', main: 'Main session', write: 'Write one answer' };
    const planNext = sub === SUB ? (P.all ? `<section class="card next done"><p>${ICON.tick}<span><b>Today is complete.</b> All three steps are done.</span></p><button class="btn primary" id="home">Back to Today</button></section>`
      : `<section class="card next"><div><p class="lab">Today's plan: ${P.done} of 3 done</p><p><b>Next: ${TXT[P.next.id]}</b></p></div><div class="row"><button class="btn primary" id="pnext">Start</button><button class="btn" id="home">Back to Today</button></div></section>`) : `<div class="row"><button class="btn primary" id="home">Back to Today</button></div>`;
    const review = (session.paper || isTest) ? `<h2>Every question</h2><div class="allq">${items.map((it, j) => { const a = results[j], q = BYID[it.id]; if (!a) return ''; const v = q.gen(SZ.rng(it.seed)), st = { q, it, v, type: typeOf(q, v) }, mine = E ? yourAnswer(j) : '';
      return `<details class="card qrev ${a.correct ? 'ok' : a.got ? 'part' : 'no'}"><summary><span class="qi" aria-hidden="true">${a.correct ? ICON.tick : ICON.dot}</span><span><b>${j + 1}. ${esc(q.topic)}</b> <span class="small mute">${a.blank ? 'left blank' : a.mk ? `${halfTxt(a.got)} of ${a.mk}` : a.correct ? 'right' : 'missed'}</span></span></summary>
        <div class="qtext sm">${typo(v.text, q.ch)}</div>${mine && st.type !== 'self' ? `<p><b>Your answer:</b> ${mine}</p>` : ''}${st.type === 'self' ? '' : `<div class="answer-box"><b>Correct answer:</b> ${typo(answerText(st), q.ch)}</div>`}<div class="expl"><p class="lab">${st.type === 'self' ? 'Model answer' : 'Why'}</p><div${st.type === 'self' ? ' class="model"' : ''}>${typo(v.sol, q.ch)}</div></div></details>`; }).join('')}</div>` : '';
    app.innerHTML = `<div class="player summary-page"><p class="eyebrow">${esc(showTitle(session.title))}</p><h1>${head}</h1>
      <p class="lead">${[line, `${mins} minute${mins === 1 ? '' : 's'}${E ? ` of ${Math.round(E.dur / 60000)}` : ''}, ${solo} answered alone.`].filter(Boolean).join(' ')}</p>
      ${planNext}
      ${ins.good}
      ${bySec ? `<section class="card"><h2>By section</h2><table class="secs"><tbody>${bySec}</tbody></table><p class="small mute">${/^Past paper/.test(session.title) ? 'Written answers are marked by you, so these are practice marks, not a board result.' : 'Objective questions only. The board paper also has written work, so this is not a predicted board mark.'}</p></section>` : ''}
      ${ins.facts}
      ${missed.length ? `<section class="card fixnext"><h2>Fix next</h2><p class="small mute">Start with the topics the board asks most. They also come back in your next sessions.</p>${missed.slice(0, 5).map(q => reviewCard(q)).join('')}${ins.wch ? `<button class="btn" id="nudge-go">Practise Ch ${chNo(ins.wch)}: ${esc(CHAPTERS[ins.wch])}, 15 min</button>` : ''}${long && Object.keys(errs).length ? `<details class="more"><summary>What the misses had in common</summary><ul>${Object.entries(errs).sort((a, b) => b[1] - a[1]).slice(0, 6).map(([e, n]) => `<li>${esc(e)}${n > 1 ? ` <span class="mute">${n} times</span>` : ''}</li>`).join('')}</ul></details>` : ''}</section>` : ''}
      ${ins.charts}${review}
      <p class="row"><button class="btn link" id="nb">Open the mistake notebook</button></p></div>`;
    session = null; CUR = null;
    $('#home').addEventListener('click', () => nav('home'));
    if ($('#pnext')) $('#pnext').addEventListener('click', () => startStep(P.next.id));
    $('#nb').addEventListener('click', () => nav('notebook'));
    if ($('#nudge-go')) $('#nudge-go').addEventListener('click', () => { if (subOf(ins.wch) !== SUB) setSubject(subOf(ins.wch).id); startSession(compose(15, { ch: ins.wch }), 'Ch ' + chNo(ins.wch) + ' practice'); });
  }

  /* ---------- notebook ---------- */
  function renderNotebook() {
    const list = MIS().sort((a, b) => (a.status === 'closed') - (b.status === 'closed') || b.t - a.t);
    const open = list.filter(m => m.status !== 'closed'), half1 = open.filter(m => m.status === 'beaten once'), closed = list.filter(m => m.status === 'closed'), tests = testChapters();
    const retry = ms => startSession(ms.map(m => ({ id: m.qid, seed: BYID[m.qid].written ? 1 : (Math.random() * 1e9) | 0, why: BYID[m.qid].pyq ? 'A question you missed' : 'A question you missed, with new numbers', bucket: 'notebook' })), 'Mistake notebook');
    const row = m => { const q = BYID[m.qid]; return `<li class="prow"><div><b>${esc(q.topic)}</b><span class="small mute">Ch ${chNo(q.ch)}. ${esc(errText(m.error, q) && errText(m.error, q) !== q.topic ? errText(m.error, q) : q.written ? 'Written answer: some points missing' : m.error ? 'Missed' : 'Needed the solution')}${m.count > 1 ? `. Missed ${m.count} times` : ''}</span></div><div class="pres">${m.status === 'beaten once' ? '<span class="tag t-Developing">Beaten once</span>' : `<span class="small mute">${fmtDate(m.t)}</span>`}</div><div class="row"><button class="btn" data-q="${esc(m.qid)}">Try again</button></div></li>`; };
    const first = half1.concat(open.filter(m => m.status !== 'beaten once')).slice(0, 10);
    app.innerHTML = `<div class="pagehead"><div><h1>Mistakes in ${esc(SUB.name)}</h1><p>${open.length ? `${open.length} open${half1.length ? `, ${half1.length} of them one right answer away from closing` : ''}. ${closed.length ? closed.length + ' closed so far.' : ''}` : list.length ? `All ${closed.length} closed. New misses will appear here.` : 'Every miss lands here with a date to try it again. Get it right twice, on your own, to close it.'}</p></div>
      ${open.length ? `<button class="btn primary" id="retry">Work on ${first.length === open.length ? (open.length === 1 ? 'this one' : 'all ' + open.length) : 'the next ' + first.length}</button>` : ''}</div>
      ${open.length ? `<section class="card"><ul class="plist">${half1.concat(open.filter(m => m.status !== 'beaten once')).slice(0, nbAll ? 999 : 12).map(row).join('')}</ul>${open.length > 12 && !nbAll ? `<button class="btn link" id="nball">Show all ${open.length}</button>` : ''}</section>` : list.length ? '' : `<section class="card empty"><p>Nothing here yet for ${esc(SUB.name)}. A miss is useful: it shows exactly where the next marks are.</p><button class="btn primary" id="nbgo">Go to today's plan</button></section>`}
      ${tests.length ? `<h2>Chapter tests from your weak topics</h2><p class="mute small">Up to ten questions, no hints, one attempt each.</p>
      <section class="card"><ul class="plist">${tests.slice(0, 8).map(x => `<li class="prow"><div><b>Ch ${chNo(x.ch)}: ${esc(CHAPTERS[x.ch])}</b><span class="small mute">${x.n} weak topic${x.n > 1 ? 's' : ''}</span></div><div class="row"><button class="btn" data-test="${x.ch}">Take the test</button></div></li>`).join('')}</ul></section>` : ''}
      ${closed.length ? `<details class="card more"><summary><b>Closed</b> <span class="small mute">${closed.length} mistakes you have beaten twice</span></summary><ul class="closed">${closed.slice(0, 60).map(m => `<li>${ICON.tick}<span>${esc(BYID[m.qid].topic)} <span class="small mute">Ch ${chNo(BYID[m.qid].ch)}</span></span></li>`).join('')}</ul></details>` : ''}`;
    if ($('#retry')) $('#retry').addEventListener('click', () => retry(first));
    if ($('#nbgo')) $('#nbgo').addEventListener('click', () => nav('home'));
    if ($('#nball')) $('#nball').addEventListener('click', () => { nbAll = true; render(); });
    app.querySelectorAll('[data-test]').forEach(b => b.addEventListener('click', () => startSession(buildTest(+b.dataset.test), 'Ch ' + chNo(+b.dataset.test) + ' test', { test: true })));
    app.querySelectorAll('[data-q]').forEach(b => b.addEventListener('click', () => retry([S.mistakes[b.dataset.q]])));
  }
  let nbAll = false;

  /* ---------- progress dashboard: exam tracker, radar charts, bars, summaries ---------- */
  const BAND_COL = { Secure: '#26a066', Developing: '#4f7cf0', Emerging: '#e3a52d', Gap: '#e0605e', New: '#d0d8e5', Started: '#97a3b8' };
  const subChs = sub => sub.chapters.map((n, i) => sub.base + i + 1);
  function subjectStats(sub) {
    const map = {}; for (const q of BANK) if (subOf(q.ch) === sub) { const k = leafKey(q); map[k] = map[k] || { key: k, ch: q.ch, q }; }
    const leaves = Object.values(map).map(l => Object.assign(leafState(l.key), l));
    const seen = leaves.filter(l => l.seen), secure = seen.filter(l => l.m >= 80);
    const high = leaves.filter(l => relOf(l.q) === 'H'), highSecure = high.filter(l => l.seen && l.m >= 80);
    const score = ls => ls.length ? Math.round(ls.reduce((p, l) => p + (l.seen ? l.m : 0), 0) / ls.length) : 0;
    const A = S.attempts.filter(a => subOf(a.ch) === sub && !isExtra(a));
    const areas = sub.areas.map(([name, chs]) => { const ls = leaves.filter(l => chs.includes(l.ch)); const tried = ls.filter(l => l.seen).length; return { name, v: score(ls), has: true, sub: tried + '/' + ls.length + ' topics', note: tried + ' of ' + ls.length + ' topics tried' }; });
    const types = sub.types.map(([name, skills]) => { const at = A.filter(a => skills.includes(a.skill)); return { name, v: at.length >= 3 ? Math.round(100 * at.filter(a => a.correct).length / at.length) : 0, n: at.length, has: at.length >= 3, sub: at.length >= 3 ? at.length + ' answers' : at.length ? 'only ' + at.length + ' so far' : 'none yet', note: at.length >= 3 ? at.length + ' answers' : 'not enough answers yet' }; });
    const chapters = subChs(sub).map(ch => { const ls = leaves.filter(l => l.ch === ch); return { ch, v: score(ls), seen: ls.filter(l => l.seen).length, total: ls.length }; });
    const ex = examFor(sub), days = ex ? Math.ceil((ex - Date.now()) / DAY) : null;
    return { sub, leaves, seen: seen.length, secure: secure.length, total: leaves.length, high: high.length, highSecure: highSecure.length, mastery: score(leaves), areas, types, chapters, A, days };
  }
  const pbar = (label, n, total, col) => `<div class="pbar"><div class="pbar-top"><span>${label}</span><span><b>${n}</b> of ${total}</span></div><div class="pbar-track"><i style="width:${total ? Math.round(100 * n / total) : 0}%;background:${col}"></i></div></div>`;
  /* Exam calendar: one small month grid per month from today to the last paper. Exam days carry the subject colour,
     past days fade, today is ringed. Above it, a bar splits the run-in into the gaps between papers. */
  const SUBCOL = { phy: 'var(--phy)', chem: 'var(--chem)', cs: 'var(--cs)', math: 'var(--math)' };
  const SUBSHORT = { phy: 'Phy', chem: 'Chem', cs: 'CS', math: 'Math' };
  function examCalendar() {
    const ymd = d => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
    const now = new Date(), today = ymd(now), t0 = new Date(now.getFullYear(), now.getMonth(), now.getDate());
    const exams = Object.values(SUBJECTS).filter(sub => examDate(sub)).map(sub => ({ sub, d: examDate(sub) })).sort((a, b) => a.d < b.d ? -1 : 1);
    const ahead = exams.filter(e => e.d >= today);
    if (!ahead.length) return '';
    const dayN = s => Math.round((new Date(s + 'T00:00:00') - t0) / DAY);
    const byDay = {}; exams.forEach(e => (byDay[e.d] = byDay[e.d] || []).push(e.sub));
    const last = new Date(ahead[ahead.length - 1].d + 'T00:00:00');
    /* Run-in bar */
    let prev = 0; const total = Math.max(1, dayN(ahead[ahead.length - 1].d));
    const segs = ahead.map((e, i) => { const n = dayN(e.d), w = n - prev; prev = n;
      const tip = i === 0 ? `${w} days until ${e.sub.name}` : `${w} days between ${ahead[i - 1].sub.name} and ${e.sub.name}`;
      return `<div class="runseg" style="flex:${Math.max(w, 1)} 1 0;--c:${SUBCOL[e.sub.id]}" title="${esc(tip)}"><b>${w}</b><span>${i === 0 ? 'days to ' + e.sub.name : 'to ' + (e.sub.id === 'math' ? 'Maths' : SUBSHORT[e.sub.id])}</span></div>`; }).join('');
    /* Month grids, Monday first */
    const months = []; const wk = ['M', 'T', 'W', 'T', 'F', 'S', 'S'];
    for (let m = new Date(now.getFullYear(), now.getMonth(), 1); m <= last; m = new Date(m.getFullYear(), m.getMonth() + 1, 1)) {
      const lead = (m.getDay() + 6) % 7, dim = new Date(m.getFullYear(), m.getMonth() + 1, 0).getDate();
      let cells = wk.map(w => `<i class="wd">${w}</i>`).join('') + '<i></i>'.repeat(lead);
      for (let d = 1; d <= dim; d++) {
        const ds = ymd(new Date(m.getFullYear(), m.getMonth(), d)), subs = byDay[ds], we = (lead + d - 1) % 7 >= 5;
        const cls = ['d', ds < today ? 'past' : '', ds === today ? 'now' : '', we ? 'we' : '', subs ? 'ex' : ''].filter(Boolean).join(' ');
        const tip = subs ? subs.map(x => x.name).join(', ') + ' paper' + (ds >= today ? ` · ${dayN(ds)} days to go` : '') : ds === today ? 'Today' : '';
        cells += `<i class="${cls}"${subs ? ` style="--c:${SUBCOL[subs[0].id]}"` : ''}${tip ? ` title="${esc(tip)}"` : ''}>${d}${subs ? `<small>${subs.map(x => SUBSHORT[x.id]).join('/')}</small>` : ''}</i>`;
      }
      months.push(`<div class="cal"><h4>${m.toLocaleDateString('en-GB', { month: 'long', year: 'numeric' })}</h4><div class="calg">${cells}</div></div>`);
    }
    const legend = ahead.map(e => `<span class="calkey" style="--c:${SUBCOL[e.sub.id]}"><i></i>${e.sub.name} · ${new Date(e.d + 'T00:00:00').toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'short' })} · <b>${dayN(e.d)}</b> days</span>`).join('');
    return `<div class="card examcal"><h3>Exam calendar</h3>
      <div class="runin" role="img" aria-label="${esc(ahead.map((e, i) => (i ? 'then ' : '') + (dayN(e.d) - (i ? dayN(ahead[i - 1].d) : 0)) + ' days to ' + e.sub.name).join(', '))}">${segs}</div>
      <p class="small mute" style="margin:4px 0 0">${total} days from today to the last paper.</p>
      <div class="cals">${months.join('')}</div>
      <div class="calkeys">${legend}<span class="calkey now"><i></i>Today</span></div></div>`;
  }
  /* Strengths chart. axes: { name, v (0 to 100), has (enough data to plot), sub (what the value rests on) }.
     A pentagon is drawn only when every axis has data: an axis without data drawn at the centre would read as a
     zero, and a shape with a hole in it means nothing. Otherwise the same figures are shown as labelled bars.
     Rings are 25, 50, 75 and 100 and are labelled on the top axis, so the shape can be read against a scale. */
  function radar(axes, col, unit = '%') {
    const fmt = x => x.has ? x.v + unit : '–';
    if (axes.some(x => !x.has)) return `<div class="rbars" role="img" aria-label="${esc(axes.map(x => x.name + ' ' + (x.has ? x.v + unit : 'no data')).join(', '))}">${axes.map(x => `<div class="rbar${x.has ? '' : ' none'}">
      <span class="rb-name">${esc(x.name)}</span><span class="rb-track">${x.has && x.v > 0 ? `<i style="width:${x.v}%;background:${col}"></i>` : ''}</span>
      <span class="rb-val"><b>${fmt(x)}</b><small>${esc(x.sub || '')}</small></span></div>`).join('')}</div>`;
    const narrow = window.matchMedia && matchMedia('(max-width: 520px)').matches; /* phones: smaller drawing, so the text renders larger */
    const n = axes.length, W = narrow ? 400 : 460, H = narrow ? 290 : 310, cx = W / 2, cy = narrow ? 150 : 160, Rr = narrow ? 70 : 84;
    const pt = (i, f) => { const a = -Math.PI / 2 + i * 2 * Math.PI / n; return [cx + Rr * f * Math.cos(a), cy + Rr * f * Math.sin(a)]; };
    const poly = f => axes.map((x, i) => pt(i, typeof f === 'function' ? f(x) : f).map(v => v.toFixed(1)).join(',')).join(' ');
    const wrap = t => { const out = []; for (const w of t.split(' ')) { if (out.length && (out[out.length - 1] + ' ' + w).length <= 14) out[out.length - 1] += ' ' + w; else out.push(w); } return out; };
    const lab = (x, i) => {
      const [px, py] = pt(i, 1.17), dx = px - cx, anchor = Math.abs(dx) < 12 ? 'middle' : dx > 0 ? 'start' : 'end';
      const lines = wrap(x.name), top = py < cy - Rr * 0.5, lh = 17, block = (lines.length + 1) * lh;
      const y0 = top ? py - block + lh : Math.abs(py - cy) < Rr * 0.6 ? py - block / 2 + lh * 0.8 : py + lh * 0.6;
      return `<text x="${px.toFixed(1)}" y="${y0.toFixed(1)}" text-anchor="${anchor}" font-size="15" fill="#33415c">${lines.map((l, j) => `<tspan x="${px.toFixed(1)}"${j ? ` dy="${lh}"` : ''}>${esc(l)}</tspan>`).join('')}<tspan x="${px.toFixed(1)}" dy="${lh + 1}" font-size="16" font-weight="800" fill="#16203a">${fmt(x)}</tspan>${x.sub ? `<tspan font-size="13" fill="#5d6880"> · ${esc(x.sub)}</tspan>` : ''}</text>`;
    };
    return `<svg class="radar" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(axes.map(x => x.name + ' ' + x.v + unit).join(', '))}">
      ${[1, 0.75, 0.5, 0.25].map(f => `<polygon points="${poly(f)}" fill="${f === 1 ? '#f5f7fb' : 'none'}" stroke="#d6dce7" stroke-width="1"/>`).join('')}
      ${axes.map((x, i) => { const [px, py] = pt(i, 1); return `<line x1="${cx}" y1="${cy}" x2="${px.toFixed(1)}" y2="${py.toFixed(1)}" stroke="#d6dce7"/>`; }).join('')}
      ${[0.5, 1].map(f => `<text x="${cx + 4}" y="${(cy - Rr * f + 11).toFixed(1)}" font-size="11" fill="#5d6880">${f * 100}</text>`).join('')}
      <polygon points="${poly(x => x.v / 100)}" fill="${col}" fill-opacity="0.22" stroke="${col}" stroke-width="2.5" stroke-linejoin="round"/>
      ${axes.map((x, i) => { const [px, py] = pt(i, x.v / 100); return `<circle cx="${px.toFixed(1)}" cy="${py.toFixed(1)}" r="4" fill="${col}"/>`; }).join('')}
      ${axes.map(lab).join('')}</svg>`;
  }
  function chapterBars(st) {
    return `<div class="cbars">${st.chapters.map(c => { const band = !c.seen ? 'New' : c.seen * 2 < c.total ? 'Started' : SZ.band(c.v);
      return `<button class="cbar" data-ch="${c.ch}" title="Open chapter"><span class="cbar-name">Ch ${chNo(c.ch)} <span class="mute">${esc(CHAPTERS[c.ch])}</span></span>
        <span class="cbar-track"><i class="cov" style="width:${Math.round(100 * c.seen / c.total)}%"></i><i style="width:${c.v}%;background:${BAND_COL[band]}"></i></span>
        <span class="cbar-val"><b>${c.v}</b> <small>${c.seen} of ${c.total} tried</small></span></button>`; }).join('')}</div>
      <p class="small mute"><span class="key" style="background:#26a066"></span>Secure <span class="key" style="background:#4f7cf0"></span>Developing <span class="key" style="background:#e3a52d"></span>Emerging <span class="key" style="background:#e0605e"></span>Gap <span class="key" style="background:#97a3b8"></span>Started <span class="key cov"></span>Share of topics tried. The number is mastery across all topics in the chapter, with untried topics counted as zero.</p>`;
  }
  function activityChart(A) {
    const days = []; const t0 = new Date(); t0.setHours(0, 0, 0, 0);
    for (let i = 13; i >= 0; i--) { const d = new Date(t0 - i * DAY), k = d.toDateString(), at = A.filter(a => new Date(a.t).toDateString() === k); days.push({ d, n: at.length, ok: at.filter(a => a.correct).length }); }
    const max = Math.max(10, ...days.map(x => x.n)), W = 26, H = 110;
    return `<svg class="act" viewBox="0 0 ${14 * W} ${H + 34}" role="img" aria-label="Questions answered on each of the last 14 days">
      ${days.map((x, i) => { const h = x.n / max * H, hk = x.ok / max * H; return `<rect x="${i * W + 4}" y="${H - h}" width="${W - 8}" height="${Math.max(h, x.n ? 2 : 0)}" rx="3" fill="#cdd6e6"/><rect x="${i * W + 4}" y="${H - hk}" width="${W - 8}" height="${hk}" rx="3" fill="#26a066"/>${x.n ? `<text x="${i * W + W / 2}" y="${H - h - 4}" text-anchor="middle" font-size="9" fill="#5d6880">${x.n}</text>` : `<rect x="${i * W + 4}" y="${H - 2}" width="${W - 8}" height="2" fill="#e9edf4"/>`}
        <text x="${i * W + W / 2}" y="${H + 14}" text-anchor="middle" font-size="9" fill="#5d6880">${x.d.getDate()}</text><text x="${i * W + W / 2}" y="${H + 26}" text-anchor="middle" font-size="8" fill="#8a94a8">${'SMTWTFS'[x.d.getDay()]}</text>`; }).join('')}</svg>
      <p class="small mute"><span class="key" style="background:#26a066"></span>Correct <span class="key" style="background:#cdd6e6"></span>Answered</p>`;
  }
  /* The facts every summary is written from. The same lines go to the AI tutor, so it cannot invent numbers. */
  function summaryFacts(st) {
    const now = Date.now(), week = st.A.filter(a => now - a.t < 7 * DAY), pct = at => at.length ? Math.round(100 * at.filter(a => a.correct).length / at.length) : 0;
    const tried = st.leaves.filter(l => l.seen), weak = tried.slice().sort((a, b) => a.m - b.m).slice(0, 4), strong = tried.slice().sort((a, b) => b.m - a.m).slice(0, 3);
    const weakHigh = tried.filter(l => relOf(l.q) === 'H' && l.m < 60).sort((a, b) => a.m - b.m).slice(0, 4);
    const untouched = st.chapters.filter(c => !c.seen).map(c => 'Ch ' + chNo(c.ch) + ' ' + CHAPTERS[c.ch]);
    const errs = {}; st.A.filter(a => a.error).forEach(a => errs[a.error] = (errs[a.error] || 0) + 1);
    const mocks = {}; st.A.filter(a => a.sid && /^(Board|One mark)/.test(a.mode || '')).forEach(a => (mocks[a.mode + '|' + a.sid] = mocks[a.mode + '|' + a.sid] || []).push(a));
    const mockList = Object.entries(mocks).filter(([k, at]) => at.length >= 3).sort((a, b) => b[1][0].t - a[1][0].t).slice(0, 4).map(([k, at]) => k.split('|')[0] + ' ' + at.filter(a => a.correct).length + '/' + at.length);
    const areasSorted = st.areas.slice().sort((a, b) => b.v - a.v);
    return { week, weak, strong, weakHigh, untouched, mockList, areasSorted, days: new Set(week.map(a => new Date(a.t).toDateString())).size, weekPct: pct(week), allPct: pct(st.A),
      topErr: Object.entries(errs).sort((a, b) => b[1] - a[1]).slice(0, 2).map(e => e[0] + ' (' + e[1] + ' times)') };
  }
  function autoSummary(st) {
    const f = summaryFacts(st), name = S.profile.name || 'The student', t = l => l.q.topic + ' (Ch ' + chNo(l.ch) + ')';
    if (!st.A.length) return `<p>${esc(name)} has not started ${st.sub.name} in ${BRAND} yet${st.days > 0 ? ', with ' + st.days + ' days to the paper' : ''}. A first 15 minute session will fill this page in.</p>`;
    const out = [];
    out.push(`<b>Where things stand.</b> ${st.days > 0 ? st.days + ' days to the paper. ' : ''}${st.seen} of ${st.total} topics tried and ${st.secure} secure. Of the ${st.high} high relevance topics, ${st.highSecure} are secure. Overall ${f.allPct}% of ${st.A.length} answers were correct.`);
    out.push(`<b>This week.</b> ${f.week.length ? `Practised on ${f.days} day${f.days === 1 ? '' : 's'} (goal ${WEEK_GOAL} study days), ${f.week.length} questions, ${f.weekPct}% correct.` : 'No practice in the last 7 days.'}`);
    if (f.strong.length) out.push(`<b>Strengths.</b> Strongest area: ${esc(f.areasSorted[0].name)} (${f.areasSorted[0].v}). Best topics: ${f.strong.map(l => esc(t(l)) + ' ' + l.m).join(', ')}.`);
    out.push(`<b>Weak areas.</b> Lowest area: ${esc(f.areasSorted[f.areasSorted.length - 1].name)} (${f.areasSorted[f.areasSorted.length - 1].v}).${f.weak.length ? ' Lowest topics tried: ' + f.weak.map(l => esc(t(l)) + ' ' + l.m).join(', ') + '.' : ''}${f.untouched.length ? ' Not started: ' + esc(f.untouched.slice(0, 5).join(', ')) + (f.untouched.length > 5 ? ' and ' + (f.untouched.length - 5) + ' more' : '') + '.' : ''}`);
    if (f.mockList.length) out.push(`<b>Mocks.</b> ${esc(f.mockList.join(', '))}.`);
    out.push(`<b>Next steps.</b> ${f.weakHigh.length ? 'Fix these high relevance topics first: ' + f.weakHigh.map(l => esc(t(l))).join(', ') + '. ' : ''}${f.untouched.length ? 'Start ' + esc(f.untouched[0]) + '. ' : ''}${f.days < WEEK_GOAL ? `Aim for ${WEEK_GOAL} study days this week.` : 'Keep this rhythm and take a chapter mock.'}`);
    return out.map(x => `<p>${x}</p>`).join('');
  }
  function aiPrompt(st) {
    const f = summaryFacts(st), t = l => l.q.topic + ' (Ch ' + chNo(l.ch) + ', board relevance ' + BOARD.label[relOf(l.q)] + ') mastery ' + l.m;
    return `Student: a Class 12 student (write "the student"). Subject: ${st.sub.name}, CBSE Class 12. Days to the board paper: ${st.days == null ? 'not set' : st.days}.
Topics tried: ${st.seen} of ${st.total}. Topics secure (mastery 80 or more): ${st.secure}. High relevance topics secure: ${st.highSecure} of ${st.high}.
Answers so far: ${st.A.length}, ${f.allPct}% correct. Last 7 days: ${f.week.length} answers on ${f.days} days, ${f.weekPct}% correct. Target is ${WEEK_GOAL} practice days a week.
Areas (0 to 100, untried topics count as zero): ${st.areas.map(a => a.name + ' ' + a.v + ' (' + a.note + ')').join('; ')}.
Accuracy by question type: ${st.types.map(a => a.name + ' ' + (a.n >= 3 ? a.v + '% of ' + a.n : 'too few answers')).join('; ')}.
Strongest topics: ${f.strong.map(t).join('; ') || 'none yet'}.
Weakest topics tried: ${f.weak.map(t).join('; ') || 'none yet'}.
Chapters not started: ${f.untouched.join('; ') || 'none'}.
Most frequent mistakes: ${f.topErr.join('; ') || 'none recorded'}.
Recent mocks (right answers out of questions): ${f.mockList.join('; ') || 'none taken'}.`;
  }
  let aiBusy = false;
  async function makeAiSummary(sub, quiet) {
    if (aiBusy || guardian || !TUTOR || !TUTOR.hasKey()) return;
    aiBusy = true; const st = subjectStats(sub), box = $('#ai-status'); if (box) box.textContent = 'Writing the summary…';
    try {
      const text = await TUTOR.ask([{ role: 'user', content: aiPrompt(st) }], 'summary');
      S.ai = S.ai || {}; S.ai[sub.id] = { t: Date.now(), n: st.A.length, text }; save();
      aiBusy = false; if (view === 'progress' && SUB === sub) render();
    } catch (e) { aiBusy = false; if (box) box.textContent = quiet ? '' : e.message; }
  }
  function aiSummaryCard(st) {
    const ai = (S.ai || {})[st.sub.id], can = !guardian && TUTOR && TUTOR.hasKey();
    return `<div class="card summary"><h2>AI summary</h2>${ai ? `<p class="small mute">Written ${new Date(ai.t).toLocaleDateString('en-GB', { day: 'numeric', month: 'short' })} from ${ai.n} answers</p>` : ''}
      ${ai ? `<p>${tutorText(ai.text)}</p>` : `<p class="mute small">${guardian ? 'Not written yet. It appears here after the student opens the Progress page on a device where the AI tutor is on.' : can ? (st.A.length >= 10 ? 'Not written yet.' : 'Available after 10 answers in this subject.') : 'Needs the AI tutor to be on for this device (see Settings).'}</p>`}
      ${can && st.A.length >= 10 ? `<p class="row"><button class="btn" id="ai-go">${ai ? 'Update AI summary' : 'Write AI summary'}</button><span class="small mute" id="ai-status"></span></p>` : '<span id="ai-status"></span>'}
      <p class="small mute">Written by the AI tutor from the figures on this page only. It refreshes about once a week and counts as one tutor question.</p></div>`;
  }
  /* ---------- progress: three tabs, so each screen answers one question ---------- */
  const PTABS = [['overview', 'Overview'], ['strengths', 'Strengths and gaps'], ['activity', 'Activity']];
  let progTab = 'overview';
  const bySoon = () => Object.values(SUBJECTS).sort((a, b) => (examFor(a) || 9e15) - (examFor(b) || 9e15));
  function progOverview(st) {
    return `<h2>Where each subject stands</h2>
      <div class="grid four">${bySoon().map(sub => estimateCard(sub, true)).join('')}</div>
      <details class="card more"><summary><b>How the estimate works</b> <span class="small mute">it is an estimate, not a promise</span></summary><p class="small">Theory comes from how well each chapter's topics are known, weighted by the chapter's board marks, and is pulled towards your recent papers and mocks. The low end counts topics you have not tried as zero. The high end assumes they go as well as the ones you have tried. Practical and internal marks count as full marks unless you change them in <button class="btn link" data-view-go="settings">Settings</button>. Written answers are marked by you.</p></details>
      ${estimateTrend(SUB)}
      ${(ai => `<div class="${ai ? 'grid two' : 'solo'}"><section class="card summary"><h2>${esc(SUB.name)} in words</h2>${autoSummary(st)}</section>${ai}</div>`)((S.ai || {})[SUB.id] || guardian || (TUTOR && TUTOR.hasKey()) ? aiSummaryCard(st) : '')}`;
  }
  function progStrengths(st, A) {
    const errs = {}; A.filter(a => a.error && !a.blank && !/^Written/.test(a.error)).forEach(a => { const e = errText(a.error, BYID[a.qid]); errs[e] = (errs[e] || 0) + 1; });
    const top = Object.entries(errs).sort((a, b) => b[1] - a[1]).slice(0, 6);
    return `<div class="grid two"><section class="card"><h2>By area of the syllabus</h2>${radar(st.areas, SUBCOL[SUB.id], '')}<p class="small mute">Mastery from 0 to 100 across every topic in the area. Topics you have not tried count as zero, so the shape grows as you cover the syllabus.</p></section>
        <section class="card"><h2>By type of question</h2>${radar(st.types, SUBCOL[SUB.id])}<p class="small mute">Share of correct answers. A type needs three answers before it counts.</p></section></div>
      <h2>Chapter by chapter</h2><section class="card">${chapterBars(st)}</section>
      <h2>What misses have in common</h2><section class="card">${top.length ? `<ul class="errs">${top.map(([e, n]) => `<li><span>${esc(e)}</span><b>${n}</b></li>`).join('')}</ul><p class="small mute">The most frequent gaps in ${esc(SUB.name)}, with the number of times each came up.</p>` : '<p class="mute">Nothing yet.</p>'}</section>`;
  }
  function progActivity(st, A) {
    const now = Date.now(), pct = arr => arr.length ? Math.round(100 * arr.filter(a => a.correct).length / arr.length) + '%' : '–';
    const ret = gap => { const out = [], last = {}; for (const a of A) { if (last[a.leaf] && (a.t - last[a.leaf]) >= gap * DAY) out.push(a); if (a.correct) last[a.leaf] = a.t; } return out; };
    const r7 = ret(7), r30 = ret(30), week = A.filter(a => now - a.t < 7 * DAY), mins = Math.round(week.reduce((s, a) => s + msOf(a), 0) / 60000);
    const solo = A.length ? Math.round(100 * A.filter(SZ.independent).length / A.length) : 0;
    const f = summaryFacts(st), I = streakInfo(), wrote = week.filter(isWritten).length;
    weekReport = `${BRAND}: weekly report for ${S.profile.name}, ${SUB.name}, ${fmtLong(now)}
Study days this week, all subjects: ${I.weekDone} (goal ${WEEK_GOAL}).
${SUB.name} in the last 7 days: ${week.length ? `${week.length} questions in ${mins} minutes, ${pct(week)} right, ${wrote} written on paper` : 'no practice'}.
Solved without help so far: ${solo}%.
Remembered after a week: ${r7.length ? `${pct(r7)} of ${r7.length} checks` : 'not checked yet'}.
Strongest topics: ${f.strong.map(l => l.q.topic).join(', ') || 'not enough answers yet'}.
Topics to work on: ${f.weak.map(l => l.q.topic).join(', ') || 'not enough answers yet'}.
Mistakes: ${MIS().filter(m => m.status !== 'closed').length} open, ${MIS().filter(m => m.status === 'closed').length} beaten.`;
    const stat = (v, t) => `<div><b>${v}</b><span>${t}</span></div>`;
    return `<div class="grid two">${weekCard()}<section class="card"><h2>${esc(SUB.name)} in the last 14 days</h2>${activityChart(A)}</section></div>
      <section class="card statrow">${stat(A.length, 'questions answered')}${stat(solo + '%', 'solved without help')}${stat(pct(r7), 'still right after a week')}${stat(pct(r30), 'still right after a month')}${stat(mins, 'minutes this week')}</section>
      <h2>Practice rating</h2>
      <div class="grid four">${bySoon().map(sub => ratingCard(sub, true)).join('')}</div>
      <p class="small mute">The rating works like a chess rating: each answer is a game against the question. A clean solve of a hard question raises it most. Levels describe practice here, not readiness for the board exam.</p>
      ${badgeShelf()}
      <h2>Weekly report for parents</h2>
      <section class="card"><pre class="report-t">${esc(weekReport)}</pre><button class="btn" id="copy">Copy report</button></section>
      <h2>Study record</h2>${studyRecord()}`;
  }
  let weekReport = '';
  function bindDashboard() {
    app.querySelectorAll('.cbar').forEach(b => b.addEventListener('click', () => openChapter(+b.dataset.ch)));
    app.querySelectorAll('[data-view-go]').forEach(b => b.addEventListener('click', () => nav(b.dataset.viewGo)));
    const go = $('#ai-go'); if (go) go.addEventListener('click', () => makeAiSummary(SUB));
    if (progTab !== 'overview') return;
    /* Weekly refresh for the guardian view: only with a key, online, and enough new answers to say something new */
    const st = subjectStats(SUB), ai = (S.ai || {})[SUB.id];
    if (!guardian && TUTOR && TUTOR.hasKey() && navigator.onLine !== false && st.A.length >= 20 && (!ai || (Date.now() - ai.t > 7 * DAY && st.A.length - ai.n >= 15))) makeAiSummary(SUB, true);
  }

  function renderProgress() {
    const st = subjectStats(SUB), A = st.A;
    app.innerHTML = `<div class="pagehead"><div><h1>Progress</h1><p>${A.length ? `${esc(SUB.name)}: ${st.seen} of ${st.total} topics tried, ${st.secure} secure.` : `Nothing in ${esc(SUB.name)} yet. The first session fills this page in.`}</p></div></div>
      <nav class="ptabs" aria-label="Progress views">${PTABS.map(([id, t]) => `<button data-ptab="${id}" class="${id === progTab ? 'on' : ''}"${id === progTab ? ' aria-current="page"' : ''}>${t}</button>`).join('')}</nav>
      ${progTab === 'strengths' ? progStrengths(st, A) : progTab === 'activity' ? progActivity(st, A) : progOverview(st)}`;
    app.querySelectorAll('[data-ptab]').forEach(b => b.addEventListener('click', () => { progTab = b.dataset.ptab; push(); render(); const n = app.querySelector('.ptabs .on'); if (n) n.focus({ preventScroll: true }); }));
    bindDashboard();
    if ($('#copy')) $('#copy').addEventListener('click', () => navigator.clipboard.writeText(weekReport).then(() => toast('Report copied'), () => toast('Copy failed: select the text instead')));
    if ($('#csv')) $('#csv').addEventListener('click', exportCSV);
  }

  /* ---------- settings ---------- */
  function reportList() {
    const rs = (S.reports || []).filter(r => !r.del).sort((a, b) => b.t - a.t);
    if (!rs.length) return '<p class="small mute">None. Under every question there is a link to report a problem with it.</p>';
    return `<ul class="plist">${rs.map(r => { const q = BYID[r.qid]; return `<li class="prow"><div><b>${q ? esc(q.topic) : 'Question no longer in the app'}</b><span class="small mute">${esc(r.why)}${r.note ? ': ' + esc(r.note) : ''}. ${fmtDate(r.t)}, question ${esc(r.qid)}</span></div>${guardian ? '' : `<div class="row"><button class="btn link" data-delrep="${r.id}">Remove</button></div>`}</li>`; }).join('')}</ul>`;
  }
  function renderSettings() {
    const lock = guardian ? ' disabled' : '', theme = (() => { try { return localStorage.getItem('sz-theme') || 'auto'; } catch (e) { return 'auto'; } })();
    app.innerHTML = `<div class="pagehead"><div><h1>Settings</h1><p>Changes save as you make them.</p></div></div><div class="settings">
      <section class="card"><h2>Account and sync</h2><div id="syncbox">${syncBox()}</div></section>
      <section class="card"><h2>Exam dates and school marks</h2><p class="small mute">The daily plan, week plan, revision dates and score estimate all use these. School marks count as full until you know them. Light days and the finish date are under <button class="btn link" data-view-go="weeks">Week plan</button>.</p>
        <div class="dates">${bySoon().map(s => `<fieldset><legend>${esc(s.name)}</legend><label>Exam date<input type="date" data-exd="${s.id}" value="${esc(examDate(s) || '')}"${lock}></label><label>${s.id === 'math' ? 'Internal' : 'Practical'} marks, out of ${100 - s.total}<input type="number" class="inmk" data-sub="${s.id}" min="0" max="${100 - s.total}" step="1" inputmode="numeric" value="${internalOf(s)}"${lock}></label></fieldset>`).join('')}</div></section>
      <section class="card"><h2>Practice</h2>
        <p><label class="chk"><input type="checkbox" id="set-g"${S.guided ? ' checked' : ''}${lock}> In numericals, ask for the formula first</label></p>
        <h3>How practice adapts</h3><div id="adaptset">${adaptSettings()}</div></section>
      <section class="card"><h2>Appearance</h2><label class="fld inline">Theme<select id="theme"><option value="auto">Match this device</option><option value="light">Light</option><option value="dark">Dark</option></select></label><p class="small mute">Saved on this device only.</p></section>
      ${TUTOR ? `<section class="card"><h2>AI tutor</h2><div id="tutorset">${tutorSettings()}</div></section>` : ''}
      <section class="card"><h2>Backup</h2><p class="small mute">A backup file is a second safety net and works without an account. Restoring one adds to your history and never replaces it.</p>
        <div class="row"><button class="btn" id="exp">Save a backup file</button><label class="btn${guardian ? ' off' : ''}" for="imp">Restore a backup file</label><input type="file" id="imp" accept="application/json,.json" hidden${lock}><button class="btn" id="csv">Download answers (CSV)</button></div></section>
      <section class="card"><h2>Reported questions</h2>${reportList()}</section>
      <section class="card" id="privacy"><h2>Privacy</h2><p>Your progress is saved on this device. If you sign in with Google, a copy is stored in our private Google Firebase database in Mumbai, and Google handles the sign-in in the United States. Your approved family guardians can see your progress but cannot change it. If you use the AI tutor, your question and the exercise go to Anthropic, which deletes them within 30 days in most cases. GitHub, which hosts the site, logs visitors’ IP addresses. There are no ads and no tracking. To have your data deleted, ask the family member who set up the site.</p>
        <button class="btn link" data-view-go="about">About this site and its sources</button></section></div>`;
    bindSync(); bindTutorSettings(); bindAdapt();
    app.querySelectorAll('[data-view-go]').forEach(b => b.addEventListener('click', () => nav(b.dataset.viewGo)));
    $('#csv').addEventListener('click', exportCSV); $('#exp').addEventListener('click', exportFile); $('#imp').addEventListener('change', importFile);
    app.querySelectorAll('[data-exd]').forEach(i => i.addEventListener('change', () => { const s = SUBJECTS[i.dataset.exd]; S.profile[s.examKey] = i.value; S.profile.u = Date.now(); save(); toast(i.value ? `${s.name}: ${fmtLong(Date.parse(i.value + 'T12:00:00'))}` : `${s.name}: no exam date`); }));
    app.querySelectorAll('.inmk').forEach(i => i.addEventListener('change', () => { const sub = SUBJECTS[i.dataset.sub], max = 100 - sub.total; S.profile.internal = Object.assign({}, S.profile.internal, { [sub.id]: Math.max(0, Math.min(max, Math.round(+i.value || 0))) }); S.profile.u = Date.now(); i.value = internalOf(sub); save(); toast(`Saved: ${sub.name} ${internalOf(sub)} of ${max}`); }));
    $('#set-g').addEventListener('change', e => { S.guided = e.target.checked; save(); });
    $('#theme').value = theme;
    $('#theme').addEventListener('change', e => { try { localStorage.setItem('sz-theme', e.target.value); } catch (x) {} applyTheme(); themeButton(); });
    app.querySelectorAll('[data-delrep]').forEach(b => b.addEventListener('click', () => { const r = (S.reports || []).find(x => x.id === b.dataset.delrep); if (r) { r.del = true; r.u = Date.now(); save(); const y = window.scrollY; render(); window.scrollTo(0, y); } }));
  }

  /* ---------- about: what is official, what is ours, what is an estimate ---------- */
  function renderAbout() {
    const nT = BANK.filter(q => !q.pyq).length, nP = PAPERS.length, ys = PAPERS.map(p => p.year);
    app.innerHTML = `<div class="pagehead"><div><h1>About and sources</h1><p>What this site is, where its questions come from, and how far to trust its numbers.</p></div></div><div class="about">
      <section class="card"><h2>What this is</h2><p>${BRAND} is an independent, free study site made by a family for one student. It is not affiliated with or endorsed by CBSE or NCERT. It adds to school lessons and the NCERT books; it does not replace either.</p></section>
      <section class="card"><h2>What is official</h2><ul>
        <li><b>Syllabus, unit marks and paper pattern:</b> the CBSE 2026-27 curriculum and sample papers. <a href="https://cbseacademic.nic.in/curriculum_2027.html" target="_blank" rel="noopener">CBSE Academic</a></li>
        <li><b>Exam dates:</b> the CBSE date sheet for 2027. Check your admit card and school notices for changes.</li>
        <li><b>Past papers:</b> ${nP} CBSE papers from ${Math.min(...ys)} to ${Math.max(...ys)}, with marking schemes. See the original <a href="${SZPAPERS_LINKS.qp}" target="_blank" rel="noopener">question papers</a> and <a href="${SZPAPERS_LINKS.ms}" target="_blank" rel="noopener">marking schemes</a>.</li>
        <li><b>Textbooks:</b> links go to the free PDFs on NCERT's own site.</li></ul></section>
      <section class="card"><h2>What is ours</h2><ul>
        <li><b>Practice questions:</b> ${nT} question types written for this site, most with new numbers each time.</li>
        <li><b>Past paper wording:</b> questions are reworded for practice, and some stay close to the original. Value points are in our own words, based on the CBSE marking scheme. Where the printed paper or its key had an error, the question says so.</li>
        <li><b>How it was made:</b> notes, questions and reference sheets were written with the help of AI tools (Claude and ChatGPT) and checked against the syllabus, NCERT and marking schemes. Answers to practice numericals are calculated by the program, not typed in, and Maths answers are checked with computer algebra. A subject teacher has not reviewed all of it yet. If something here and your NCERT book disagree, follow the book and use the report link under the question.</li></ul></section>
      <section class="card"><h2>What is an estimate</h2><ul>
        <li><b>Board score estimate:</b> worked out from your answers here. It is a guide for planning, not a prediction from CBSE.</li>
        <li><b>Practice marks:</b> on-screen marks copy the CBSE step-marking method. Written answers are marked by you, so ask a teacher to mark a few as a check.</li>
        <li><b>Week plan:</b> our order for the chapters and papers, worked out from marks and your answers. Your school's plan comes first where the two differ.</li>
        <li><b>"Board: High" labels:</b> our reading of unit marks and of what recent papers keep asking.</li>
        <li><b>Marks per chapter:</b> CBSE gives marks per unit. The split between chapters of a unit is ours.</li></ul></section>
      <section class="card"><h2>Copyright and thanks</h2><p>Copyright in the original papers and marking schemes belongs to the Central Board of Secondary Education (CBSE), <a href="https://www.cbse.gov.in" target="_blank" rel="noopener">www.cbse.gov.in</a>. NCERT books belong to NCERT. The site uses KaTeX (MIT licence), Firebase (Apache 2.0) and the IBM Plex typefaces, renamed after subsetting (SIL Open Font Licence).</p></section>
      <section class="card"><h2>If things feel heavy</h2><p>Board year is hard, and marks are one part of life. If you feel low or overwhelmed, talk to someone you trust. You can also call Tele-MANAS on <a href="tel:14416">14416</a>. It is free, open day and night, in many Indian languages.</p></section></div>`;
  }

  /* ---------- adaptive settings (guardians edit, the student sees them) ---------- */
  const WEAK_TEXT = { off: 'Off: every topic comes up at its normal rate', normal: 'Normal: missed topics come up about 1.7 times as often', strong: 'Strong: missed topics come up about 2.6 times as often, and more of each session goes to weak spots' };
  function adaptSettings() {
    const when = ADAPT.at ? ' Last changed ' + new Date(ADAPT.at).toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric' }) + '.' : '';
    const how = `<p class="small mute">Topics with recent mistakes, or mastery under 60, come up more often. A topic answered correctly without hints ${ADAPT.ease} times in a row, with mastery of 70 or more, comes up less. Question types work the same way: a type with 50% or less right over the last 12 tries comes up more; one with 90% or more over at least 8 tries comes up less. This applies to practice sessions and Board mocks.</p>`;
    if (guardian) return `<p class="small">Set by guardians for the student's account.${when}</p>${how}
      <div class="row"><label>Focus on mistakes <select id="ad-weak">${['off', 'normal', 'strong'].map(k => `<option value="${k}"${ADAPT.weak === k ? ' selected' : ''}>${k[0].toUpperCase() + k.slice(1)}</option>`).join('')}</select></label>
      <label>Ease off after <select id="ad-ease">${[2, 3, 4, 5].map(n => `<option value="${n}"${ADAPT.ease === n ? ' selected' : ''}>${n} right in a row</option>`).join('')}</select></label>
      <button class="btn primary" id="ad-save">Save for the student</button></div>
      <p class="small mute" id="ad-note">${esc(WEAK_TEXT[ADAPT.weak] || '')}</p>`;
    return `<p class="small"><b>${esc((WEAK_TEXT[ADAPT.weak] || '').split(':')[0])}</b> · ease off after ${ADAPT.ease} right in a row. <span class="mute">Set by a guardian.${when}</span></p>${how}`;
  }
  function setAdapt(o) {
    const n = Object.assign({ weak: 'normal', ease: 3 }, o || {});
    if (!WEAK_TEXT[n.weak]) n.weak = 'normal';
    n.ease = Math.min(5, Math.max(2, n.ease | 0 || 3));
    if (n.plan) n.plan = Object.assign(cleanPlan(n.plan), { u: +n.plan.u || 0 });
    const newPlan = JSON.stringify(n.plan) !== JSON.stringify(ADAPT.plan), changed = JSON.stringify(n) !== JSON.stringify(ADAPT);
    ADAPT = n; try { localStorage.setItem(ADAPT_KEY, JSON.stringify(ADAPT)); } catch (e) {}
    if (changed && $('#adaptset') && !document.activeElement.closest('#adaptset')) { $('#adaptset').innerHTML = adaptSettings(); bindAdapt(); }
    if (newPlan && S.profile.name && (view === 'home' || view === 'weeks') && !(document.activeElement && document.activeElement.closest('#wk-form'))) render();
  }
  function bindAdapt() {
    const b = $('#ad-save'); if (!b) return;
    $('#ad-weak').addEventListener('change', e => { $('#ad-note').textContent = WEAK_TEXT[e.target.value]; });
    b.addEventListener('click', async () => {
      const o = { weak: $('#ad-weak').value, ease: +$('#ad-ease').value, plan: ADAPT.plan };
      b.disabled = true;
      const ok = SYNC && SYNC.saveAdapt ? await SYNC.saveAdapt(o) : false;
      b.disabled = false;
      if (ok) { setAdapt(Object.assign(o, { at: Date.now() })); toast('Saved. It applies on the student\'s next sync.'); }
      else toast('Could not save. Check the connection and try again.');
    });
  }

  /* ---------- study record: every attempt with its time, for later analysis ---------- */
  const msOf = a => Math.min(Math.max(+a.ms || 0, 0), 10 * 60000);
  const hm = ms => { const m = Math.round(ms / 60000); return m >= 60 ? Math.floor(m / 60) + ' h ' + (m % 60) + ' min' : m + ' min'; };
  function studyRecord() {
    const rows = Object.values(SUBJECTS).map(sub => {
      const at = S.attempts.filter(a => subOf(a.ch).id === sub.id && !isExtra(a));
      const t = at.reduce((x, a) => x + msOf(a), 0), ok = at.filter(a => a.correct).length, own = at.filter(a => SZ.independent(a)).length;
      return `<tr><th scope="row">${esc(sub.name)}</th><td>${at.length}</td><td>${at.length ? Math.round(100 * ok / at.length) + '%' : '–'}</td><td>${at.length ? Math.round(100 * own / at.length) + '%' : '–'}</td><td>${hm(t)}</td><td>${at.length ? Math.round(t / at.length / 1000) + ' s' : '–'}</td></tr>`;
    }).join('');
    return `<section class="card"><div class="scroll"><table><thead><tr><th>Subject</th><th>Questions</th><th>Right</th><th>Right without help</th><th>Time</th><th>Per question</th></tr></thead><tbody>${rows}</tbody></table></div>
      <p class="small mute">Every answer is saved with its time, tries, hints and marks. Download the full log as a spreadsheet to look closer.</p><button class="btn" id="csv">Download answers (CSV)</button></section>`;
  }
  function exportCSV() {
    const head = ['time', 'subject', 'chapter', 'chapter_name', 'topic', 'skill', 'question_id', 'difficulty', 'board_relevance', 'mode', 'correct', 'partial', 'tries', 'hints', 'solution_viewed', 'seconds', 'marks_got', 'marks_max', 'error', 'guess', 'low_confidence'];
    const cell = v => { v = v == null ? '' : String(v); return /[",\n]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v; };
    const lines = [head.join(',')];
    for (const a of S.attempts.slice().sort((x, y) => x.t - y.t)) {
      const q = BYID[a.qid] || {}, sub = subOf(a.ch);
      lines.push([new Date(a.t).toISOString(), sub.name, chNo(a.ch), CHAPTERS[a.ch] || '', q.topic || (a.leaf || '').split(':')[1] || '', a.skill, a.qid, a.diff, q.ch ? relOf(q) : '', a.mode || '', a.correct ? 1 : 0, a.partial != null ? a.partial : '', a.tries || 1, a.hints || 0, a.solutionViewed ? 1 : 0, Math.round(msOf(a) / 1000), a.got != null ? a.got : '', a.mk || '', a.error || '', a.guess ? 1 : 0, a.lowConfidence ? 1 : 0].map(cell).join(','));
    }
    const url = URL.createObjectURL(new Blob(['\ufeff' + lines.join('\n')], { type: 'text/csv' }));
    const el = document.createElement('a'); el.href = url; el.download = 'board-ready-12-answers-' + new Date().toISOString().slice(0, 10) + '.csv'; el.click();
    setTimeout(() => URL.revokeObjectURL(url), 2000);
    toast('Study record downloaded: ' + S.attempts.length + ' answers');
  }

  /* ---------- AI tutor ---------- */
  const TUTOR = window.SZTutor || null;
  const monthKey = () => new Date().toISOString().slice(0, 7);
  const deviceId = () => { let d = localStorage.getItem('stationzero.device'); if (!d) { d = Math.random().toString(36).slice(2, 10); localStorage.setItem('stationzero.device', d); } return d; };
  if (TUTOR) {
    TUTOR.spent = () => Object.values((S.tutor || {})[monthKey()] || {}).reduce((a, b) => a + b, 0);
    TUTOR.addSpend = usd => { S.tutor = S.tutor || {}; const m = S.tutor[monthKey()] = S.tutor[monthKey()] || {}; m[deviceId()] = +((m[deviceId()] || 0) + usd).toFixed(5); save(); };
  }
  const plain = h => { const d = document.createElement('div'); d.innerHTML = String(h || ''); return d.textContent.replace(/\s+/g, ' ').trim(); };
  const tutorText = t => esc(t).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/\n/g, '<br>');
  function tutorBox(intro) {
    if (!TUTOR || !TUTOR.hasKey()) return '';
    return `<section class="tutor"><h3>AI tutor</h3><p class="small mute">${esc(intro || 'Explains in different words. It does not mark your answers.')}</p>
      <div id="t-log" aria-live="polite"></div>
      <div class="row" id="t-quick"></div>
      <form id="t-form" class="row"><input type="text" id="t-in" maxlength="500" placeholder="Ask a doubt about this" aria-label="Ask the tutor a doubt"><button class="btn" type="submit">Ask</button></form>
      <p class="small mute">This is an AI, and it can be wrong. Check anything surprising against your NCERT book. Feeling low or overwhelmed? Call Tele-MANAS on <a href="tel:14416">14416</a>, free, any time.</p></section>`;
  }
  /* Shown on the device at once when a message sounds like distress, whatever the tutor answers */
  const careCard = () => `<div class="care" role="alert"><p><b>You do not have to handle this alone.</b> Please talk to someone you trust today: a parent, a teacher, a friend. You can also call <b>Tele-MANAS on <a href="tel:14416">14416</a></b>. It is free, open day and night, in many Indian languages. If you are in danger right now, call <a href="tel:112"><b>112</b></a>.</p></div>`;
  /* context(): text describing what the student is looking at. quick: label of a one-tap first question, or ''. */
  function bindTutor(context, quick, sub) {
    const form = $('#t-form'); if (!form) return;
    const log = $('#t-log'), msgs = [];
    const send = async text => {
      if (form.dataset.busy) return; form.dataset.busy = '1';
      $('#t-quick').innerHTML = '';
      const care = TUTOR.distress && TUTOR.distress(text);
      log.insertAdjacentHTML('beforeend', `<p class="t-me">${esc(text)}</p>${care ? careCard() : ''}<p class="t-ai mute" id="t-wait">Thinking…</p>`);
      msgs.push({ role: 'user', content: msgs.length ? text : context() + '\n\nStudent: ' + text });
      try { const reply = await TUTOR.ask(msgs, sub); msgs.push({ role: 'assistant', content: reply }); const w = $('#t-wait'); if (w) { w.id = ''; w.className = 't-ai'; w.innerHTML = tutorText(reply); } }
      catch (e) { msgs.pop(); const w = $('#t-wait'); if (w) { w.id = ''; w.className = 't-ai t-err'; w.textContent = e.message; } }
      delete form.dataset.busy;
    };
    if (quick) { $('#t-quick').innerHTML = `<button class="btn primary" type="button" id="t-q">${esc(quick)}</button>`; $('#t-q').addEventListener('click', () => send(quick + ', in different words from the solution above.')); }
    form.addEventListener('submit', e => { e.preventDefault(); const t = $('#t-in').value.trim(); if (!t) return; $('#t-in').value = ''; send(t); });
  }
  function tutorSettings() {
    if (!TUTOR) return '';
    return `${TUTOR.hasKey() ? `<p class="small">The tutor is on for this device. <span class="mute">Used today: ${TUTOR.usedToday()} of ${TUTOR.limit} questions. This month: $${TUTOR.spent().toFixed(2)} of the $${TUTOR.budget} budget, counted across your signed-in devices.</span></p>${TUTOR.fromCloud() ? '<p class="small mute">Set up through your Google sign-in by the account owner.</p>' : '<div class="row"><button class="btn" id="t-off">Remove the key from this device</button></div>'}`
        : `<p class="small mute">Optional, set up by a parent or guardian. Add a Claude API key to switch on "Explain my mistake" and the doubt box. The key is stored in this browser only: it is not in the backup file and not in the app's code. If the account owner has set the tutor up for your Google account, just sign in above and it switches on by itself.</p>
      <form id="t-key" class="row"><input type="password" id="t-k" autocomplete="off" placeholder="Claude API key" aria-label="Claude API key"><button class="btn" type="submit">Switch on</button></form>`}`;
  }
  function bindTutorSettings() {
    const redo = () => { $('#tutorset').innerHTML = tutorSettings(); bindTutorSettings(); };
    if ($('#t-key')) $('#t-key').addEventListener('submit', e => { e.preventDefault(); if (!$('#t-k').value.trim()) return; TUTOR.setKey($('#t-k').value); toast('AI tutor switched on for this device'); redo(); });
    if ($('#t-off')) $('#t-off').addEventListener('click', () => { TUTOR.setKey(''); toast('Key removed from this device'); redo(); });
  }

  /* ---------- account and sync ---------- */
  const SYNC_TEXT = { off: 'Not signed in', syncing: 'Syncing…', synced: 'Synced', offline: 'Offline. Saved on this device, will sync when back online', error: 'Sync did not finish. Saved on this device, will retry' };
  const guardianOut = () => SYNC.signOut().then(() => location.reload());
  function trialEnter() { try { localStorage.setItem(TRIAL_FLAG, '1'); } catch (e) {} location.reload(); }
  function trialExit() { try { localStorage.removeItem(TRIAL_FLAG); } catch (e) {} location.reload(); }
  function trialReset() { if (!confirm('Clear the trial history on this device and start again?')) return; try { localStorage.removeItem('stationzero.trial'); } catch (e) {} location.reload(); }
  function syncBox() {
    if (guardian) return `<p class="small">Signed in as <b>${esc(SYNC.user ? SYNC.user.email || '' : '')}</b> <span class="mute">· guardian, read-only</span></p>
      <p class="small mute">You are looking at the student's saved progress. Nothing you do here changes it.</p>
      <div class="row"><button class="btn" id="g-sync">Refresh</button><button class="btn" id="g-try">Try it as a student</button><button class="btn" id="g-out">Sign out</button></div>
      <p class="small mute">"Try it as a student" opens a sandbox on this device: answer questions, sit mocks and see the feedback, without touching the student's history.</p>`;
    if (TRIAL) return `<p class="small"><b>Trial mode.</b> Sign-in and sync are off. Answers stay on this device in a separate trial history.</p>
      <div class="row"><button class="btn" id="g-treset">Start over</button><button class="btn primary" id="g-texit">Exit trial</button></div>`;
    if (!SYNC || !SYNC.ready) return '<p class="small mute">Sign-in is not available in this copy of the app. Progress is saved on this device; use the backup file below.</p>';
    if (!SYNC.user) return `<p class="small mute">Sign in with Google so progress is saved to your account as well as this device. It then follows you between devices, and survives a lost or reset one.</p>
      <div class="row"><button class="btn primary" id="g-in">Sign in with Google</button></div>`;
    const last = SYNC.lastSync();
    return `<p class="small">Signed in as <b>${esc(SYNC.user.email || '')}</b></p>
      <p class="small mute">${esc(SYNC_TEXT[SYNC.status] || '')}${last ? ' · last synced ' + new Date(last).toLocaleString('en-GB', { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' }) : ''}</p>
      <div class="row"><button class="btn" id="g-sync">Sync now</button><button class="btn" id="g-out">Sign out</button></div>`;
  }
  function bindSync() {
    const on = (id, fn) => { const b = $(id); if (b) b.addEventListener('click', fn); };
    on('#g-try', trialEnter); on('#g-texit', trialExit); on('#g-treset', trialReset); on('#g-in', () => SYNC.signIn()); on('#g-sync', () => SYNC.syncNow()); on('#g-out', () => guardian ? guardianOut() : SYNC.signOut());
  }
  function syncChip() {
    const c = $('#sync-chip'); if (!c) return;
    if (!SYNC || !SYNC.ready) { c.hidden = true; return; }
    c.hidden = false; c.dataset.s = SYNC.user ? SYNC.status : 'off';
    c.textContent = SYNC.user ? ({ syncing: 'Syncing', synced: 'Synced', guardian: 'Guardian', offline: 'Offline', error: 'Not synced' })[SYNC.status] || 'Signed in' : 'Sign in';
    c.title = SYNC.user ? SYNC_TEXT[SYNC.status] || '' : 'Sign in with Google to keep progress safe';
  }
  if (SYNC) {
    SYNC.init({
      getState: () => S, saveLocal: persist, srsUpdate: srsFor, examMs, toast,
      onGuardian: (state, at) => { const first = !guardian; guardian = true; guardianAt = at; S = Object.assign(blank(), state || {}); if (first || view === 'setup') { view = 'progress'; push(true); } LEAVES = allLeaves(); session = null; render(); },
      setAdapt,
      setTutorKey: k => { if (TUTOR && TUTOR.setCloudKey(k)) { if (TUTOR.hasKey()) toast('AI tutor is ready on this device'); if ($('#tutorset')) { $('#tutorset').innerHTML = tutorSettings(); bindTutorSettings(); } } },
      onStatus: () => {
        syncChip();
        const box = $('#syncbox'); if (box) { box.innerHTML = syncBox(); bindSync(); }
        /* On the welcome page change only the button: a full redraw would wipe a name that is being typed */
        const g0 = $('#g-in0');
        if (g0 && !S.profile.name && !guardian) g0.textContent = SYNC.user ? 'Restoring your progress…' : 'Sign in with Google';
        else if (g0 || (view === 'home' && $('#g-in1') && SYNC.user)) render();
      },
      /* New history arrived from another device: refresh the screen, unless a question is on screen or a form is being filled in */
      onMerged: n => { toast(`Synced ${n} attempts from your other device`); if (view !== 'play' && !(view !== 'setup' && app.contains(document.activeElement) && document.activeElement.matches('input:not([type=checkbox]):not([type=radio]), textarea, select'))) render(); }
    });
    $('#sync-chip').addEventListener('click', () => { if (SYNC.user) nav('settings'); else SYNC.signIn(); });
    syncChip();
  }

  function exportFile() {
    const blob = new Blob([JSON.stringify(S)], { type: 'application/json' });
    const name = `board-ready-12-${(S.profile.name || 'backup').replace(/\W+/g, '-').toLowerCase()}-${new Date().toISOString().slice(0, 10)}.json`;
    const file = new File([blob], name, { type: 'application/json' });
    if (navigator.canShare && navigator.canShare({ files: [file] })) { navigator.share({ files: [file], title: BRAND + ' backup' }).catch(() => {}); return; }
    const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name; document.body.appendChild(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 4000);
    toast('Backup saved');
  }
  function importFile(e) {
    const f = e.target.files[0]; if (!f) return;
    f.text().then(txt => {
      const B = JSON.parse(txt); if (!B || !Array.isArray(B.attempts)) throw new Error('bad');
      const added = SYNC ? SYNC.merge(S, B, srsFor, examMs()) : 0;
      save(); toast(`Imported ${added} new attempts`); nav('home', true);
    }).catch(() => toast('That file is not a ' + BRAND + ' backup'));
  }

  /* Open on the address in the bar, if it names a screen */
  { const r0 = readPath(); if (r0 && S.profile.name) applyPath(r0); }
  /* Offline support */
  if ('serviceWorker' in navigator && location.protocol === 'https:') navigator.serviceWorker.register('sw.js').catch(() => {});
  render(); push(true);
}
