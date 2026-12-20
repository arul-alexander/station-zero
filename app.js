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
      /* ref/chem-NN.jpg from Arul's Chemistry cheat sheet PDF: two pages per chapter, in chapter order */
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
          'Page 2, box 2: x − y ≥ 0 means y ≤ x, so the feasible region is below the line y = x (between it and the x-axis), not above it. Z min = 0 at O still holds.']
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
  const MIS = () => Object.values(S.mistakes).filter(m => BYID[m.qid] && inSub(BYID[m.qid].ch));
  const daysToExam = () => { const e = examMs(); return e ? Math.ceil((e - Date.now()) / DAY) : null; };

  function toast(msg) { const t = $('#toast'); t.textContent = msg; t.classList.add('show'); clearTimeout(t._h); t._h = setTimeout(() => t.classList.remove('show'), 2600); }

  /* ---------- learning state ---------- */
  const leafKey = q => q.ch + ':' + q.leaf + ':' + (q.skill || 'concept');
  function leafAttempts(key) { return S.attempts.filter(a => a.leaf === key); }
  function leafState(key) {
    const at = leafAttempts(key);
    const m = SZ.mastery(at, Date.now());
    return Object.assign(m, { key, seen: at.length > 0, srs: S.srs[key], last: at.length ? at[at.length - 1].t : null });
  }
  function allLeaves() {
    const map = {};
    for (const q of SZQ) { if (!inSub(q.ch)) continue; const k = leafKey(q); (map[k] = map[k] || { key: k, ch: q.ch, leaf: q.leaf, skill: q.skill, topic: q.topic, qs: [] }).qs.push(q); }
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
  let AIDX = null, AIDXn = -1;
  function attIndex() {
    if (AIDXn === S.attempts.length && AIDX) return AIDX;
    AIDX = { leaf: {}, type: {} }; AIDXn = S.attempts.length;
    for (const a of S.attempts) { if (a.skill === 'selection') continue; (AIDX.leaf[a.leaf] = AIDX.leaf[a.leaf] || []).push(a); (AIDX.type[subOf(a.ch).id + ':' + a.skill] = AIDX.type[subOf(a.ch).id + ':' + a.skill] || []).push(a); }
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
    let pool = SZQ.filter(q => inSub(q.ch)).filter(q => !opts.ch || q.ch === opts.ch).filter(q => !opts.kind || (opts.kind === 'num' ? q.gen(SZ.rng(1)).ans !== undefined : q.gen(SZ.rng(1)).out !== undefined));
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

    let c = 0; for (const q of byPr(due)) { if (c >= quota('review')) break; if (take(q, `Revision due: last seen ${ago(st(q).last)}.`, 'review')) c++; }
    c = 0; for (const q of byPr(pool.filter(q => st(q).seen && st(q).m < 60))) { if (c >= quota('weak')) break; if (take(q, `Weak spot: mastery ${st(q).m} (${st(q).band}). ${st(q).why}.`, 'weak')) c++; }
    const fresh = pool.filter(q => !st(q).seen).sort((a, b) => (MARKS[b.ch] - MARKS[a.ch]) || (a.ch - b.ch) || (a.diff - b.diff));
    c = 0; const chSeen = {};
    for (const q of fresh) { if (c >= quota('fresh')) break; if ((chSeen[q.ch] = (chSeen[q.ch] || 0) + 1) > 2) continue; if (take(q, 'New topic. Chapters with more board marks come first.', 'fresh')) c++; }
    c = 0; for (const q of SZ.rng(now).shuffle(pool.filter(q => st(q).seen && st(q).m >= 40))) { if (c >= quota('mixed')) break; if (take(q, 'Mixed practice: no chapter hint. Pick the right principle yourself.', 'mixed')) c++; }
    c = 0; for (const q of pool.filter(q => (q.diff >= 3 || q.novel) && (!st(q).seen || st(q).m >= 60))) { if (c >= quota('stretch')) break; if (take(q, 'Stretch: a harder or unfamiliar problem to test real mastery.', 'stretch')) c++; }
    /* Fill the rest: new content first, then lowest mastery */
    for (const q of fresh) take(q, 'New topic.', 'fresh');
    for (const q of pool.slice().sort((a, b) => st(a).m / adaptW(a) - st(b).m / adaptW(b))) take(q, `Practice: mastery ${st(q).m}.`, 'weak');
    return SZ.rng(now ^ 99).shuffle(items).map((it, i) => Object.assign(it, { mixed: it.bucket === 'mixed' || opts.mixed }));
  }
  function recurrence(key) { const at = leafAttempts(key).slice(-10).filter(a => !a.correct && a.error); if (!at.length) return 0; const c = {}; at.forEach(a => c[a.error] = (c[a.error] || 0) + 1); return Math.min(1, (Math.max(...Object.values(c)) - 1) / 3); }

  /* ---------- concept reviews ---------- */
  /* ---------- board exam focus ---------- */
  const BOARD = window.SZB || { rel: {}, focus: {}, label: { H: 'High', M: 'Medium', L: 'Low' } };
  const relOf = q => BOARD.rel[q.ch + ':' + q.leaf] || 'M';
  const pyqTag = q => q.pyq ? `<span class="tag pyq" title="Asked in this CBSE board paper. Reworded in our own words.">${esc(q.pyq.paper)} · ${esc(q.pyq.q)}</span>` : '';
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
  function focusCard(ch) {
    const f = BOARD.focus[ch]; if (!f) return '';
    const high = [...new Map(SZQ.filter(q => q.ch === ch && !q.ar && relOf(q) === 'H').map(q => [q.topic, q])).keys()];
    return `<div class="card focus"><h2>Exam focus</h2>
      <p><b>Marks.</b> ${esc(f.marks)}</p>
      <p><b>How it is asked.</b> ${esc(f.asked)}</p>
      <p><b>Be able to.</b></p><ul>${f.must.map(x => `<li>${esc(x)}</li>`).join('')}</ul>
      <p><b>Where marks are lost.</b> ${esc(f.lose)}</p>
      ${high.length ? `<p class="small"><span class="tag b-H">Board: High</span> ${high.map(esc).join(' · ')}</p>` : ''}</div>`;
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
    return out.map(q => ({ id: q.id, seed: (Math.random() * 1e9) | 0, why: 'Board mock: no hints, one attempt.', bucket: 'mock' }));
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
    const row = p => `<tr><td>${paperLabel(p)}<br><span class="small mute">${p.order.length} questions, ${p.marks} marks${p.marks < SUB.total ? ' (questions on topics no longer in the syllabus, or that need a printed figure, are left out)' : ''}</span></td><td>${lastResult(paperTitle(p))}</td><td><button class="btn ${mockHistory(paperTitle(p)).length ? '' : 'primary'}" data-past="${p.key}">${mockHistory(paperTitle(p)).length ? 'Retake' : 'Start'}</button></td></tr>`;
    return years.map((y, k) => { const ps = all.filter(p => p.year === y).sort((a, b) => (a.series - b.series) || (a.set - b.set) || a.key.localeCompare(b.key)), done = ps.filter(p => mockHistory(paperTitle(p)).length).length;
      return `<details class="card pastyear" ${k === 0 ? 'open' : ''}><summary><b>${y}</b> <span class="small mute">${ps.length} paper${ps.length > 1 ? 's' : ''}${ps.length > 1 ? ' from ' + new Set(ps.map(p => p.series)).size + ' regional series' : ''}${done ? `, ${done} sat` : ''}</span></summary>
        <div class="scroll"><table class="mock past"><thead><tr><th>Paper</th><th>Last result</th><th></th></tr></thead><tbody>${ps.map(row).join('')}</tbody></table></div></details>`; }).join('');
  }
  const paperTitle = p => 'Past paper: ' + p.paper;
  function buildPastPaper(p) { return p.order.map(id => { const q = BYID[id]; return { id, seed: 1, sec: q.pyq.sec, marks: q.pyq.marks, why: 'Question ' + q.pyq.q.replace(/^Q/, '') }; }); }
  function chapterPyq(ch) { return SZQ.concat(SZPQ).filter(q => q.pyq && q.ch === ch); }
  function buildPyqPractice(ch, n) {
    const r = SZ.rng(Date.now() % 1e9), seen = new Set(S.attempts.map(a => a.qid));
    const all = chapterPyq(ch), fresh = r.shuffle(all.filter(q => !seen.has(q.id))), old = r.shuffle(all.filter(q => seen.has(q.id))).sort((a, b) => adaptW(b) - adaptW(a));
    return fresh.concat(old).slice(0, n).map(q => ({ id: q.id, seed: 1, why: q.pyq.paper + ' · ' + q.pyq.q + ' · ' + q.pyq.marks + ' mark' + (q.pyq.marks > 1 ? 's' : '') }));
  }
  function pyqCard(ch) {
    const qs = chapterPyq(ch); if (!qs.length) return '';
    const years = {}; qs.forEach(q => { years[q.pyq.year] = (years[q.pyq.year] || 0) + 1; });
    return `<div class="card pyqcard"><h3 style="margin-top:0">Asked in past board papers</h3>
      <p class="small">${qs.length} question${qs.length > 1 ? 's' : ''} from this chapter: ${Object.keys(years).sort().reverse().map(y => `<span class="tag pyq">${y} × ${years[y]}</span>`).join(' ')}</p>
      <p class="small mute">Reworded in our own words, with the paper and question number so you can check the original. Written answers are self-marked against CBSE's value points.</p>
      <button class="btn primary" id="pyqgo">Practise past paper questions</button></div>`;
  }

  function buildMock(ch) { return pickMock(SZQ.filter(q => q.ch === ch), 10); }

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
    const pool = SZQ.filter(q => chs.includes(q.ch)), used = new Set(), items = [];
    for (const { sec, marks, n } of paperPlan(chs).secs) {
      /* Section D in Physics and Chemistry is case based: whole case studies, four one mark parts each */
      if (sec === (SUB.caseSec || 'D') && SUB.id !== 'cs') { const cs = buildCases(chs, n, used, sec); if (cs.length) { items.push(...cs); continue; } }
      const cand = sec === 'A' ? pool.filter(oneMark) : pool.filter(q => !q.ar && !q.case);
      const fit = sec === 'A' ? (q => q.ar ? 1.6 : 1) : (q => SEC_FIT[sec](q) * (kindOf(q) === 'mcq' ? 0.3 : 1));
      for (const q of draw(cand, n, fit, used)) items.push({ id: q.id, seed: (Math.random() * 1e9) | 0, why: 'no hints, one attempt', bucket: 'mock', sec, marks });
    }
    return items;
  }
  /* Case studies: n whole cases from the chosen chapters, parts in order */
  const casesFor = chs => (window.SZCASE || []).filter(c => chs.includes(c.ch));
  function buildCases(chs, n, used, sec) {
    const pool = SZ.rng(Date.now()).shuffle(casesFor(chs).slice()), seen = new Set(S.attempts.filter(a => /-case\d+-/.test(a.qid || '')).map(a => a.qid.replace(/-\d+$/, '')));
    pool.sort((a, b) => (seen.has(a.id) ? 1 : 0) - (seen.has(b.id) ? 1 : 0));
    const pick = pool.slice(0, n), roman = ['i', 'ii', 'iii', 'iv', 'v'];
    return pick.flatMap((c, k) => c.ids.map((id, j) => { if (used) used.add(id); return { id, seed: 1, why: `case study ${k + 1} of ${pick.length}, part (${roman[j]})`, bucket: 'mock', sec: sec || SUB.caseSec || 'D', marks: 1 }; }));
  }
  /* Chemistry reactions drill: 15 quick name-reaction and reagent questions, least recently seen first */
  function buildRx(chs) {
    let pool = SZQ.filter(q => q.rx && chs.includes(q.ch)); if (pool.length < 5) pool = SZQ.filter(q => q.rx && subOf(q.ch) === SUB);
    const last = {}; for (const a of S.attempts) if (a.qid) last[a.qid] = Math.max(last[a.qid] || 0, a.t || 0);
    const R = SZ.rng(Date.now());
    return R.shuffle(pool).sort((a, b) => (last[a.id] || 0) - (last[b.id] || 0)).slice(0, 15).map(q => ({ id: q.id, seed: (Math.random() * 1e9) | 0, why: 'reactions drill: one attempt', bucket: 'mock', sec: 'A', marks: 1 }));
  }
  function buildOneMark(chs) {
    const pool = SZQ.filter(q => chs.includes(q.ch) && oneMark(q));
    return SZ.rng(Date.now()).shuffle(draw(pool, 20, q => q.ar ? 1.6 : 1, new Set())).map(q => ({ id: q.id, seed: (Math.random() * 1e9) | 0, why: 'no hints, one attempt', bucket: 'mock', sec: 'A', marks: 1 }));
  }
  function mockHistory(title) {
    const runs = {};
    for (const a of S.attempts) if (a.mode === title && a.sid && a.skill !== 'selection') (runs[a.sid] = runs[a.sid] || []).push(a);
    return Object.entries(runs).map(([sid, at]) => { const mk = at.some(a => a.mk); return { t: +sid, n: mk ? at.reduce((p, a) => p + (a.mk || 0), 0) : at.length, ok: mk ? at.reduce((p, a) => p + (a.got != null ? a.got : a.correct ? a.mk || 0 : 0), 0) : at.filter(a => a.correct).length, unit: mk ? ' marks' : '', q: at.length }; }).filter(x => x.q >= 3).sort((a, b) => a.t - b.t);
  }
  function lastResult(title) {
    const h = mockHistory(title), last = h[h.length - 1], best = h.reduce((m, x) => Math.max(m, x.ok / x.n), 0);
    return last ? `<b>${last.ok}/${last.n}${last.unit}</b><br><span class="small mute">${new Date(last.t).toLocaleDateString([], { day: 'numeric', month: 'short' })}${h.length > 1 ? ' · best ' + Math.round(best * 100) + '% in ' + h.length + ' attempts' : ''}</span>` : '<span class="mute">Not taken</span>';
  }
  function renderMock() {
    const chs = selChs(), plan = paperPlan(chs), all = chs.length === CHS().length;
    const ones = SZQ.filter(q => chs.includes(q.ch) && oneMark(q)).length;
    const row = (title, name, sub, ch) => `<tr><td>${name}<br><span class="small mute">${sub}</span></td><td>${lastResult(title)}</td><td><button class="btn ${mockHistory(title).length ? '' : 'primary'}" data-mock="${ch}">${mockHistory(title).length ? 'Retake' : 'Start'}</button></td></tr>`;
    app.innerHTML = `<div class="pagehead"><div><span class="eyebrow">${SUB.name}</span><h1>Mocks and past papers</h1>
      <p>Exam conditions: no hints and one attempt per question. Start with a real past paper, then use the focused mocks on weak areas.</p></div></div>
      ${papersFor(SUB).length ? `<h2 style="margin-top:8px">Past board papers</h2>
      <p class="small mute">Real CBSE papers in their original order, one choice taken from each internal choice. Each year CBSE sets a different paper for each group of regions (a series), in three sets that share most questions; a question that repeats across sets is the same question here, so progress on it counts once. Every question is reworded in our own words; check the originals on the <a href="${SZPAPERS_LINKS.qp}" target="_blank" rel="noopener">CBSE question paper page</a> and the <a href="${SZPAPERS_LINKS.ms}" target="_blank" rel="noopener">marking schemes</a>. Objective questions are marked on screen; written answers you mark yourself against the CBSE value points.</p>
      ${pastPaperList()}` : ''}
      <h2>Practice papers</h2>
      <div class="card"><h2 style="margin-top:0">Choose chapters</h2>
        <p class="small mute">Used by the board pattern paper and the one mark mock. Keep all chapters for a full subject mock, or pick the ones you have revised.</p>
        <div class="chips">${CHS().map(ch => `<button class="chip ${chs.includes(ch) ? 'on' : ''}" data-sel="${ch}" title="${esc(CHAPTERS[ch])}">Ch ${chNo(ch)} <span class="small">${esc(CHAPTERS[ch])}</span></button>`).join('')}</div>
        <p class="row"><button class="btn" id="selall">All chapters</button><button class="btn" id="selnone">Clear</button><span class="small mute">${chs.length} of ${CHS().length} chapters selected</span></p></div>
      <div class="grid two" style="margin-top:16px">
        <div class="card"><h2 style="margin-top:0">Board pattern paper</h2>
          <p>${all ? 'Full subject' : chs.length + ' chapter' + (chs.length === 1 ? '' : 's')}: <b>${plan.q} questions, ${plan.marks} marks</b>, in the board's sections.</p>
          <table class="secs"><tbody>${plan.secs.map(x => `<tr><td>Section ${x.sec}</td><td>${x.n} × ${x.marks} mark${x.marks > 1 ? 's' : ''}</td></tr>`).join('')}</tbody></table>
          <p class="small mute">The board paper is ${SUB.paperQ} questions for ${SUB.total} marks in 3 hours. Chapters get questions in proportion to their board marks.</p>
          <p>Last result: ${lastResult(PAPER())}</p>
          <button class="btn primary" id="paper" ${chs.length ? '' : 'disabled'}>Start paper</button></div>
        <div class="card"><h2 style="margin-top:0">One mark mock</h2>
          <p><b>${Math.min(20, ones)} one mark questions</b>, the Section A type: multiple choice, assertion and reason${SUB.id === 'cs' ? ', and short outputs' : ''}.</p>
          <p class="small mute">Section A carries ${SUB.pattern[0][2]} of the ${SUB.total} marks. Aim for under a minute per question.</p>
          <p>Last result: ${lastResult(ONEMARK())}</p>
          <button class="btn primary" id="onemark" ${ones >= 5 ? '' : 'disabled'}>Start one mark mock</button></div>
        <div class="card"><h2 style="margin-top:0">Case studies</h2>
          <p><b>2 case studies, 4 parts each</b>, the Section ${SUB.caseSec || 'D'} type: read a short passage, then answer questions on it.</p>
          <p class="small mute">${casesFor(chs).length} case studies in the chosen chapters. Read the passage once, carefully, before the first part.</p>
          <p>Last result: ${lastResult(CASEMOCK())}</p>
          <button class="btn primary" id="casemock" ${casesFor(chs).length ? '' : 'disabled'}>Start case studies</button></div>
        ${SZQ.some(q => q.rx && subOf(q.ch) === SUB) ? `<div class="card" id="rxcard"><h2 style="margin-top:0">Reactions drill</h2>
          <p><b>15 quick questions</b> on name reactions, reagents and conversions: name the product, the reagent or the reaction.</p>
          <p class="small mute">${SZQ.filter(q => q.rx && chs.includes(q.ch)).length || SZQ.filter(q => q.rx && subOf(q.ch) === SUB).length} reactions from NCERT in the chosen chapters. Name reactions and conversions come up in every board paper. The reactions you have seen least come first.</p>
          <p>Last result: ${lastResult(RXDRILL())}</p>
          <button class="btn primary" id="rxdrill">Start reactions drill</button></div>` : ''}
      </div>
      <h2>Chapter mocks</h2>
      <p class="small mute">Ten questions from one chapter, weighted to the topics the board asks most.</p>
      <div class="scroll"><table class="mock"><thead><tr><th>Mock</th><th>Last result</th><th></th></tr></thead><tbody>
      ${CHS().map(ch => { const n = new Set(SZQ.filter(q => q.ch === ch && relOf(q) === 'H').map(q => q.leaf)).size; return row(mockTitle(ch), `Ch ${chNo(ch)}: ${esc(CHAPTERS[ch])}`, `${n} high relevance topic${n === 1 ? '' : 's'}`, ch); }).join('')}
      </tbody></table></div>
      <p class="small mute">The Board: High, Medium and Low labels are estimates from the syllabus unit marks and the question patterns that recur in recent board and sample papers. Marks here are for objective questions answered on screen. They are not a predicted board mark, because the board paper also has written derivations, diagrams and programs that are marked by an examiner.</p>
      <details class="card marking"><summary><b>How answers are marked</b> <span class="small mute">the CBSE marking scheme method</span></summary>
        <p class="small">${BRAND} follows the general instructions printed in CBSE's official marking schemes (<a href="https://www.cbse.gov.in/cbsenew/marking-scheme.html" target="_blank" rel="noopener">cbse.gov.in marking schemes</a>):</p>
        <ul class="small"><li>Marks go to value points, in half marks. A correct method in your own words earns the same marks as the model answer.</li>
        <li>A numerical answer with the right value but a missing or wrong unit loses half a mark, not the whole question.</li>
        <li>In a multi-mark numerical, the correct formula earns half a mark even when the final value is wrong.</li>
        <li>In an ordering question, each step in the right place earns its share, rounded down to the half mark.</li>
        <li>A wrong option in a one mark question scores zero. An error is penalised only once.</li></ul>
        <p class="small mute">Written answers in the past papers are self-marked: after writing on paper, tick each value point you covered. The marking points panel on a question shows what earns the marks before you answer.</p></details>`;
    const set = mockSel[SUB.id];
    app.querySelectorAll('[data-sel]').forEach(b => b.addEventListener('click', () => { const ch = +b.dataset.sel; if (set.has(ch)) set.delete(ch); else set.add(ch); renderMock(); }));
    $('#selall').addEventListener('click', () => { CHS().forEach(ch => set.add(ch)); renderMock(); });
    $('#selnone').addEventListener('click', () => { set.clear(); renderMock(); });
    $('#paper').addEventListener('click', () => startSession(buildPaper(selChs()), PAPER(), { test: true, mock: true, paper: true }));
    $('#onemark').addEventListener('click', () => startSession(buildOneMark(selChs()), ONEMARK(), { test: true, mock: true, paper: true }));
    $('#casemock').addEventListener('click', () => startSession(buildCases(selChs(), 2), CASEMOCK(), { test: true, mock: true, paper: true }));
    if ($('#rxdrill')) $('#rxdrill').addEventListener('click', () => startSession(buildRx(selChs()), RXDRILL(), { test: true, mock: true }));
    app.querySelectorAll('[data-past]').forEach(b => b.addEventListener('click', () => { const p = PAPERS.find(x => x.key === b.dataset.past); startSession(buildPastPaper(p), paperTitle(p), { test: true, mock: true, paper: true }); }));
    app.querySelectorAll('[data-mock]').forEach(b => b.addEventListener('click', () => { const ch = +b.dataset.mock; startSession(buildMock(ch), mockTitle(ch), { test: true, mock: true }); }));
  }

  function reviewCard(q, open) {
    const r = (window.SZR || {})[q.ch + ':' + q.leaf]; if (!r) return '';
    return `<details class="review" ${open ? 'open' : ''}><summary>Review: ${esc(r.title)} ${relTag(q)}</summary>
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
    return keys;
  }
  function buildTest(ch) {
    const keys = weakLeafKeys(ch);
    const r = SZ.rng(Date.now());
    let pool = r.shuffle(SZQ.filter(q => q.ch === ch && keys.has(q.ch + ':' + q.leaf)));
    /* Top up with other questions from the chapter so a test is never tiny */
    if (pool.length < 8) pool = pool.concat(r.shuffle(SZQ.filter(q => q.ch === ch && !pool.includes(q))).slice(0, 8 - pool.length));
    return pool.slice(0, 10).map(q => ({ id: q.id, seed: (Math.random() * 1e9) | 0, why: 'Test question: no hints, one attempt.', bucket: 'test' }));
  }
  function testChapters() { return CHS().map(ch => ({ ch, n: weakLeafKeys(ch).size })).filter(x => x.n > 0).sort((a, b) => b.n - a.n); }

  /* Spaced revision is packed towards the exam of the subject each attempt belongs to */
  const srsFor = (s, a, now) => SZ.srsUpdate(s, a, now, examFor(subOf(a.ch || 1)));

  /* ---------- views ---------- */
  let view = 'home', session = null;
  function setSubject(id) {
    if (!SUBJECTS[id] || SUB.id === id) return;
    SUB = SUBJECTS[id]; S.subject = id; LEAVES = allLeaves(); refCh = 0; persist();
    nav(view === 'play' || view === 'setup' ? 'home' : view);
  }
  document.querySelectorAll('#subj button').forEach(b => b.addEventListener('click', () => setSubject(b.dataset.sub)));
  function nav(v) { view = v; session = v === 'play' ? session : null; render(); window.scrollTo(0, 0); }
  /* Tap a diagram to open it large; on a phone it can be panned and pinch zoomed */
  document.addEventListener('click', e => {
    const z = document.querySelector('.figzoom'); if (z) { z.remove(); return; }
    const f = e.target.closest && e.target.closest('figure.fig:not(.xfig)'); if (!f || e.target.closest('a,button')) return;
    const d = document.createElement('div'); d.className = 'figzoom'; d.setAttribute('role', 'dialog');
    const fc = f.querySelector('figcaption'); d.innerHTML = `<p class="small">Tap anywhere to close</p>${f.querySelector('svg').outerHTML}${fc ? `<p>${fc.innerHTML}</p>` : ''}`;
    document.body.appendChild(d);
  });
  document.querySelectorAll('nav button').forEach(b => b.addEventListener('click', () => { refCh = 0; nav(b.dataset.view); }));
  $('#go-home').addEventListener('click', () => nav('home'));

  function render() {
    const gb = $('#gbanner');
    if (gb && TRIAL) { gb.hidden = false; gb.classList.add('trial'); gb.innerHTML = 'Trial mode: practise freely. Nothing here reaches the student\'s progress or the guardian view. <button class="btn" id="tr-reset">Start over</button> <button class="btn" id="tr-exit">Exit trial</button>'; $('#tr-exit').onclick = trialExit; $('#tr-reset').onclick = trialReset; }
    else if (gb) { gb.hidden = !guardian; if (guardian) { gb.innerHTML = ''; gb.append(document.createTextNode( S.profile.name ? `Guardian view: ${S.profile.name}'s progress, read-only.${guardianAt ? ' Last saved by ' + S.profile.name + ' on ' + new Date(guardianAt).toLocaleString([], { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' }) + '.' : ''}` : 'Guardian view: no progress has been saved to the cloud yet. It appears here after the student signs in and practises.')); const t = document.createElement('button'); t.className = 'btn'; t.id = 'tr-go'; t.textContent = 'Try it as a student'; t.onclick = trialEnter; gb.append(' ', t); } }
    if (guardian && !S.profile.name) { app.innerHTML = '<div class="card" style="max-width:620px;margin:20px auto"><h1>Nothing to show yet</h1><p class="mute">Progress appears here once the student has signed in to ' + BRAND + ' with their Google account and answered a few questions.</p><div class="row"><button class="btn" id="g-ref0">Check again</button><button class="btn" id="g-try0">Try it as a student</button><button class="btn" id="g-out0">Sign out</button></div></div>'; $('#g-ref0').addEventListener('click', () => SYNC.syncNow()); $('#g-out0').addEventListener('click', guardianOut); $('#g-try0').addEventListener('click', trialEnter); return; }
    document.body.dataset.sub = SUB.id;
    const phone = matchMedia('(max-width:700px)').matches, grp = { reference: 'chapters', notebook: 'mock' };
    document.querySelectorAll('#nav button').forEach(b => b.classList.toggle('on', b.dataset.view === view || (phone && grp[view] === b.dataset.view)));
    const open = MIS().filter(m => m.status !== 'closed').length;
    document.querySelectorAll('#subj button').forEach(b => { const on = b.dataset.sub === SUB.id; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false'); });
    { const sn = $('#subj-now'); if (sn) sn.innerHTML = `<small>Studying</small><b>${SUB.name}</b>`; }
    $('#nb-count').textContent = open || '';
    if (!S.profile.name && view !== 'setup') return renderSetup();
    ({ home: renderHome, blueprint: renderBlueprint, chapters: renderChapters, notebook: renderNotebook, progress: renderProgress, reference: renderReference, mock: renderMock, play: renderPlay, setup: renderSetup })[view]();
    subTabs();
  }
  /* On a phone the side menu becomes five tabs; Reference and Mistakes are reached through these section tabs */
  const TABS = { chapters: [['chapters', 'Chapters'], ['reference', 'Reference sheets']], reference: 'chapters', mock: [['mock', 'Mocks and papers'], ['notebook', 'Mistakes']], notebook: 'mock' };
  function subTabs() {
    const g = typeof TABS[view] === 'string' ? TABS[view] : view; const tabs = TABS[g];
    if (!Array.isArray(tabs) || (view === 'reference' && refCh)) return;
    const n = MIS().filter(m => m.status !== 'closed').length;
    app.insertAdjacentHTML('afterbegin', `<div class="subtabs" role="tablist">${tabs.map(([v, t]) => `<button role="tab" data-tab="${v}" class="${v === view ? 'on' : ''}" aria-selected="${v === view}">${t}${v === 'notebook' && n ? ` (${n})` : ''}</button>`).join('')}</div>`);
    app.querySelectorAll('[data-tab]').forEach(b => b.addEventListener('click', () => { refCh = 0; nav(b.dataset.tab); }));
  }

  function renderSetup() {
    app.innerHTML = `<div class="card" style="max-width:620px;margin:20px auto">
      <h1>Board exam prep, one focused session a day</h1>
      <p class="mute">Short daily practice sessions that find your weak spots, bring back topics before you forget them, and track every mistake until you beat it. Progress is saved on this device, and in your Google account once you sign in.</p>
      <form id="f-setup" class="step">
        <label>Your name<br><input type="text" id="s-name" required maxlength="30" autocomplete="given-name" value="${esc(S.profile.name)}"></label><br><br>
        <label>Physics board exam date<br><input type="date" id="s-exam" value="${esc(S.profile.exam)}"></label>
        <p class="small mute">Default is the CBSE Class 12 Physics paper on 16 Feb 2027. Revision gets packed more tightly as the date gets closer.</p>
        <div class="row"><button class="btn primary" type="submit">Start</button>
        <label class="btn" for="imp0">Restore a backup</label><input type="file" id="imp0" accept="application/json,.json" hidden></div>
        ${SYNC && SYNC.ready ? `<p class="small mute" style="margin-top:14px">Used ${BRAND} before? Sign in to bring your progress back.</p><button class="btn" type="button" id="g-in0">${SYNC.user ? 'Restoring your progress…' : 'Sign in with Google'}</button>` : ''}
      </form></div>`;
    if ($('#g-in0')) $('#g-in0').addEventListener('click', () => SYNC.signIn());
    $('#f-setup').addEventListener('submit', e => { e.preventDefault(); S.profile.name = $('#s-name').value.trim() || 'Engineer'; S.profile.exam = $('#s-exam').value; save(); nav('home'); });
    $('#imp0').addEventListener('change', importFile);
  }

  function renderHome() {
    const d = daysToExam();
    const now = Date.now();
    const dueN = LEAVES.filter(l => { const s = S.srs[l.key]; return s && s.due <= now; }).length;
    const weak = LEAVES.map(l => Object.assign(leafState(l.key), { l })).filter(s => s.seen).sort((a, b) => a.m - b.m).slice(0, 3);
    const todayN = AT().filter(a => new Date(a.t).toDateString() === new Date().toDateString()).length;
    const week = AT().filter(a => now - a.t < 7 * DAY);
    const days = new Set(week.map(a => new Date(a.t).toDateString())).size;
    app.innerHTML = `
      <section class="hero">
        <div class="mission">
          <p class="mute small">${d != null && d > 0 ? d + ' days to the ' + SUB.name + ' paper' : 'Exam date not set'}</p>
          <h1>Good to see you, ${esc(S.profile.name)}</h1>
          <p>${dueN ? dueN + ' topics are due for revision. ' : ''}${weak.length ? 'Your weakest area right now is ' + esc(weak[0].l.topic) + ' (Ch ' + chNo(weak[0].l.ch) + ').' : 'Start with a short session so the app can learn what you know.'}</p>
          <div class="lengths" role="group" aria-label="Session length">
            ${[5, 15, 30, 60].map(m => `<button class="btn ${m === 30 ? 'sel' : ''}" data-len="${m}">${m} min</button>`).join('')}
          </div>
          <button class="btn coral" id="start">Start today's practice</button>
          <p class="small mute" style="margin-top:10px">5 min is revision only. 60 min adds harder mixed problems.</p>
        </div>
        <div class="card">
          <h3>This week</h3>
          <div class="stats">
            <div><div class="stat">${days}/4</div><div class="small mute">practice days (target 4)</div></div>
            <div><div class="stat">${todayN}</div><div class="small mute">questions today</div></div>
            <div><div class="stat">${week.length ? Math.round(100 * week.filter(a => a.correct && !a.hints).length / week.length) : 0}%</div><div class="small mute">solved without hints</div></div>
          </div>
          <h3 style="margin-top:16px">Focus next</h3>
          ${weak.length ? weak.map(w => `<p class="small"><span class="tag t-${w.band}">${w.m}</span> ${esc(w.l.topic)} <span class="mute">· ${esc(w.l.skill)}</span></p>`).join('') : '<p class="small mute">Nothing yet. Your first session will fill this in.</p>'}
        </div>
      </section>
      <div class="grid two engage">${challengeCard()}${ratingCard(SUB)}</div>
      <div class="engage">${estimateCard(SUB)}</div>
      ${SYNC && SYNC.ready && !SYNC.user && S.attempts.length ? `<div class="card syncnudge"><p><b>Keep your progress safe.</b> <span class="mute">Sign in with Google once and your practice history follows you to any device.</span></p><button class="btn primary" id="g-in1">Sign in with Google</button></div>` : ''}
      <h2>Exam countdown</h2>${trackerCards()}${examCalendar()}
      <h2>Chapter map</h2>
      <p class="mute small">Each division is a chapter. It lights up as your mastery grows, not as you rack up questions.</p>
      ${heatmap()}
      <h2>Other ways to practise</h2>
      <div class="grid">
        <div class="card"><h3>${SUB.arena.title}</h3><p class="small mute">${SUB.arena.text}</p><button class="btn" data-mode="formula">Play 15 min</button></div>
        <div class="card"><h3>Mixed Challenge</h3><p class="small mute">Questions from any chapter, with no chapter label. Builds exam-style recognition.</p><button class="btn" data-mode="mixed">Play 15 min</button></div>
        <div class="card"><h3>Mistake Notebook</h3><p class="small mute">Beat each past mistake twice with a new version to close it.</p><button class="btn" data-mode="notebook">Open</button></div>
      </div>`;
    let len = 30;
    app.querySelectorAll('[data-len]').forEach(b => b.addEventListener('click', () => { len = +b.dataset.len; app.querySelectorAll('[data-len]').forEach(x => x.classList.toggle('sel', x === b)); }));
    $('#start').addEventListener('click', () => startSession(compose(len), 'Daily practice'));
    bindChallenge();
    if ($('#g-in1')) $('#g-in1').addEventListener('click', () => SYNC.signIn());
    app.querySelectorAll('[data-mode]').forEach(b => b.addEventListener('click', () => {
      const m = b.dataset.mode;
      if (m === 'notebook') return nav('notebook');
      if (m === 'formula') startSession(compose(15, { kind: SUB.arena.kind }), SUB.arena.title);
      if (m === 'mixed') startSession(compose(15, { mixed: true }).map(i => Object.assign(i, { mixed: true })), 'Mixed Challenge');
    }));
    bindHeat();
  }

  /* ---------- board score estimate (out of 100) ----------
     Theory: each chapter's board marks times how well its topics are known. The range is honest about coverage:
     the low end counts untried topics as zero, the high end assumes they go as well as the tried ones. Recent
     papers and mocks with marks (last 45 days) pull both ends towards the paper score. Internal: practical or
     internal assessment marks, full marks unless set in Settings. Goals: 95 for PCM, 90 for CS (Arul). */
  const GOAL = { phy: 95, chem: 95, math: 95, cs: 90 };
  const internalOf = sub => { const v = ((S.profile || {}).internal || {})[sub.id], max = 100 - sub.total; return v != null && v !== '' && !isNaN(v) ? Math.max(0, Math.min(max, +v)) : max; };
  /* Leaves of a subject with their attempts, built once per screen and reused for every date of the trend */
  function leafIndex(sub) {
    const leaves = {}; for (const q of SZQ) if (subOf(q.ch) === sub) { const k = leafKey(q); leaves[k] = leaves[k] || { key: k, ch: q.ch, at: [] }; }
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
    const mk = recent.reduce((p, a) => p + a.mk, 0), pr = mk ? recent.reduce((p, a) => p + a.got, 0) / mk : 0, w = Math.min(0.6, mk / (2 * T));
    if (mk) { const se = 2 * Math.sqrt(Math.max(pr * (1 - pr), 0.02) / recent.length) * T * w; lo = (1 - w) * lo + w * pr * T - se; hi = (1 - w) * hi + w * pr * T + se; }
    lo = Math.max(inn, Math.round(lo + inn)); hi = Math.min(100, Math.round(hi + inn));
    const goal = GOAL[sub.id] || 90, n = ls.length ? S.attempts.filter(a => a.t <= t && subOf(a.ch) === sub && !a.id.endsWith('f')).length : 0;
    return { sub, lo, hi, mid: Math.round((lo + hi) / 2), goal, inn, innMax: 100 - T, T, coverage: ls.length ? Math.round(100 * seenAll.length / ls.length) : 0, papers: new Set(recent.map(a => a.sid)).size, paperPct: mk ? Math.round(100 * pr) : null, needT: goal - inn, n };
  }
  /* Mocks and papers with marks, one entry per sitting: board equivalent = share of marks x theory + internal */
  function mockSittings(sub) {
    const by = {};
    for (const a of S.attempts) { if (subOf(a.ch) !== sub || !a.mk || a.got == null || !/^(Past paper|Board pattern paper|One mark mock|Case study)/.test(a.mode || '')) continue; const s = by[a.sid] = by[a.sid] || { sid: a.sid, title: a.mode, t: a.t, mk: 0, got: 0, n: 0 }; s.mk += a.mk; s.got += a.got; s.n++; s.t = Math.max(s.t, a.t); }
    return Object.values(by).filter(s => s.mk >= 10).sort((a, b) => a.t - b.t).map(s => Object.assign(s, { eq: Math.round(s.got / s.mk * sub.total + internalOf(sub)) }));
  }
  function estimateTrend(sub) {
    const idx = leafIndex(sub), days = [...new Set(S.attempts.filter(a => subOf(a.ch) === sub).map(a => dayKey(a.t)))].sort().slice(-60);
    const col = SUBCOL[sub.id], goal = GOAL[sub.id] || 90, mocks = mockSittings(sub);
    if (days.length < 2) return `<div class="card"><h3>Estimate over time: ${esc(sub.name)}</h3><p class="small mute">The trend appears after practice on two different days. Each mock or past paper adds a dot and narrows the range.</p></div>`;
    const noon = t => new Date(dayKey(t) + 'T12:00:00').getTime();
    const pts = days.map(d => { const t = Math.min(Date.now(), new Date(d + 'T23:59:59').getTime()); return Object.assign(boardEstimate(sub, t, idx), { t, xt: noon(t) }); });
    const W = 720, H = 250, L = 34, R = 12, Tp = 12, B = 28, t0 = pts[0].xt - DAY / 2, t1 = pts[pts.length - 1].xt + DAY / 2;
    const x = t => L + (W - L - R) * (t - t0) / Math.max(1, t1 - t0), y = v => Tp + (H - Tp - B) * (1 - v / 100);
    const band = pts.map(p => `${x(p.xt).toFixed(1)},${y(p.hi).toFixed(1)}`).concat(pts.slice().reverse().map(p => `${x(p.xt).toFixed(1)},${y(p.lo).toFixed(1)}`)).join(' ');
    const line = pts.map(p => `${x(p.xt).toFixed(1)},${y(p.mid).toFixed(1)}`).join(' ');
    const fmt = t => new Date(t).toLocaleDateString([], { day: 'numeric', month: 'short' });
    const grid = [0, 25, 50, 75, 100].map(v => `<line x1="${L}" x2="${W - R}" y1="${y(v)}" y2="${y(v)}" class="tg"/><text x="${L - 6}" y="${y(v) + 4}" text-anchor="end" class="tl">${v}</text>`).join('');
    const xl = [pts[0].xt, pts[Math.floor(pts.length / 2)].xt, pts[pts.length - 1].xt].map((t, i) => `<text x="${x(t)}" y="${H - 8}" text-anchor="${['start', 'middle', 'end'][i]}" class="tl">${fmt(t)}</text>`).join('');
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
    const E = boardEstimate(sub), col = SUBCOL[sub.id], gap = E.goal - E.mid;
    const bar = `<div class="est-bar" style="--c:${col}"><i class="band" style="left:${E.lo}%;width:${Math.max(1, E.hi - E.lo)}%"></i><i class="mid" style="left:${E.mid}%"></i><i class="goal" style="left:${E.goal}%"><span>Goal ${E.goal}</span></i></div>`;
    if (!E.n) return `<div class="card est" style="--c:${col}"><h3>${esc(sub.name)}</h3><div class="est-big mute">–</div><div class="est-bar"><i class="goal" style="left:${E.goal}%"><span>Goal ${E.goal}</span></i></div><p class="small mute">Practise a few ${esc(sub.name)} topics to get an estimate. Goal ${E.goal}/100.</p></div>`;
    return `<div class="card est" style="--c:${col}"><h3>${esc(sub.name)}${compact ? '' : ': board score estimate'}</h3>
      <div class="row" style="align-items:baseline;gap:8px"><span class="est-big">${E.lo === E.hi ? E.mid : E.lo + '–' + E.hi}</span><span class="mute">/ 100</span><span class="lvl" style="margin-left:auto">${gap <= 0 ? 'On goal' : '+' + gap + ' to goal'}</span></div>
      ${bar}
      <p class="small mute">Theory ${Math.max(0, E.lo - E.inn)}–${E.hi - E.inn} of ${E.T}, internal ${E.inn} of ${E.innMax}. For ${E.goal} you need <b>${E.needT} of ${E.T}</b> in theory (${Math.round(100 * E.needT / E.T)}% of the paper).</p>
      ${compact ? '' : `<p class="small mute">Based on ${E.coverage}% of topics tried${E.papers ? `, and ${E.papers} paper${E.papers > 1 ? 's' : ''} or mock${E.papers > 1 ? 's' : ''} in the last 45 days (${E.paperPct}% of marks)` : ''}. The range narrows as more topics are tried.</p>`}</div>`;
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
      if (subOf(a.ch) !== sub || a.id.endsWith('f') || a.skill === 'selection') continue;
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
      <div class="row" style="align-items:flex-end;gap:12px"><div class="rbig">${R.r}</div><div><span class="lvl">${lvlTag(L.name)}</span><div class="small ${R.newWeek ? 'mute' : R.delta >= 0 ? 'up' : 'down'}">${R.newWeek ? 'first week: rating settling' : (R.delta >= 0 ? '▲ +' : '▼ ') + R.delta + ' this week'}</div></div></div>
      ${small ? '' : spark(R.log, col)}
      <div class="pbar-track" style="margin-top:8px"><i style="width:${pct}%;background:${col}"></i></div>
      <p class="small mute" style="margin-top:4px">${L.next ? `${L.next[0] - R.r} points to <b>${L.next[1]}</b>` : 'Top level reached'} · best ${R.best}</p></div>`;
  }
  /* Daily challenge: five one-mark questions from high relevance topics, weakest first, chosen fresh each day */
  const DC = 'Daily challenge', DC_N = 5;
  const dayKey = t => { const d = new Date(t); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };
  function dcItems(sub) {
    const key = dayKey(Date.now()); let h = 2166136261; for (const c of key + sub.id) h = Math.imul(h ^ c.charCodeAt(0), 16777619);
    const rnd = SZ.rng(h >>> 0);
    const ok = q => subOf(q.ch) === sub && relOf(q) === 'H' && !q.written && q.skill !== 'case' && q.skill !== 'selection';
    const byLeaf = {}; for (const q of SZQ) if (ok(q)) (byLeaf[leafKey(q)] = byLeaf[leafKey(q)] || []).push(q);
    const leaves = Object.keys(byLeaf).map(k => { const s = leafState(k); return { k, w: (s.seen ? s.m : 40) + rnd() * 45 }; }).sort((a, b) => a.w - b.w).slice(0, DC_N);
    return leaves.map(l => { const qs = byLeaf[l.k], q = qs[Math.floor(rnd() * qs.length)]; return { id: q.id, seed: (rnd() * 1e9) | 0, why: 'Daily challenge: a high relevance topic', bucket: 'challenge' }; });
  }
  function dcDays() {
    const per = {};
    for (const a of S.attempts) { if (a.mode !== DC || a.id.endsWith('f')) continue; const k = dayKey(a.t) + '|' + subOf(a.ch).id; (per[k] = per[k] || { q: new Set(), ok: 0 }).q.add(a.qid); if (a.correct && !a.hints) per[k].ok++; }
    const days = new Set(), subs = {};
    for (const [k, v] of Object.entries(per)) if (v.q.size >= DC_N) { const [d, s] = k.split('|'); days.add(d); subs[k] = Math.min(DC_N, v.ok); }
    return { days, subs };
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
    const { days, subs } = dcDays(), today = dayKey(Date.now()), cur = streakFrom(days, today);
    let best = 0; for (const d of days) best = Math.max(best, streakFrom(days, d).n);
    const mon = weekOf(today), week = [...Array(7)].map((_, i) => addDays(mon, i));
    return { days, subs, today, n: cur.n, frozen: cur.frozen, best: Math.max(best, cur.n), week, weekDone: week.filter(d => days.has(d)).length, freezeLeft: !cur.frozen.some(d => weekOf(d) === mon) };
  }
  function challengeCard() {
    const I = streakInfo(), doneHere = I.subs[I.today + '|' + SUB.id];
    const dots = I.week.map((d, i) => `<i class="${I.days.has(d) ? 'on' : I.frozen.includes(d) ? 'fz' : d === I.today ? 'now' : d < I.today && S.attempts.length && d >= dayKey(S.attempts[0].t) ? 'miss' : ''}" title="${esc(new Date(d + 'T12:00:00').toLocaleDateString([], { weekday: 'long', day: 'numeric', month: 'short' }))}${I.days.has(d) ? ': done' : I.frozen.includes(d) ? ': freeze used' : ''}">${'MTWTFSS'[i]}</i>`).join('');
    return `<div class="card dcard"><h3>Daily challenge</h3>
      <div class="row" style="gap:14px;align-items:center"><div class="flame${I.n ? '' : ' off'}"><b>${I.n}</b><span>day${I.n === 1 ? '' : 's'}</span></div>
      <div><p class="small" style="margin:0"><b>${I.n ? 'Streak: ' + I.n + ' day' + (I.n === 1 ? '' : 's') : 'No streak yet'}</b>${I.best > I.n ? ` <span class="mute">· best ${I.best}</span>` : ''}</p>
      <p class="small mute" style="margin:0">${I.freezeLeft ? 'One freeze left this week: a missed day will not break the streak.' : 'Freeze used this week.'}</p></div></div>
      <div class="wdots">${dots}</div><p class="small mute" style="margin:2px 0 10px">${I.weekDone} of 5 this week</p>
      ${doneHere != null ? `<p class="small"><b>Done for today in ${esc(SUB.name)}:</b> ${doneHere} of ${DC_N} clean. ${I.days.has(I.today) ? 'Come back tomorrow for a new set.' : ''}</p>` : `<p class="small mute">${DC_N} one mark questions on high relevance ${esc(SUB.name)} topics, weakest first. About 5 minutes.</p>`}
      <button class="btn ${doneHere != null ? '' : 'primary'}" id="dc-go"${guardian ? ' disabled' : ''}>${doneHere != null ? 'Play again' : 'Start today\'s challenge'}</button></div>`;
  }
  function badges() {
    const out = [], A = S.attempts.filter(a => !a.id.endsWith('f'));
    const I = streakInfo();
    for (const [n, name] of [[3, '3 day streak'], [7, '7 day streak'], [14, '14 day streak'], [30, '30 day streak']]) out.push({ name, got: I.best >= n, how: `Keep a daily challenge streak for ${n} days` });
    for (const [n, name] of [[100, '100 answers'], [500, '500 answers'], [1000, '1000 answers']]) out.push({ name, got: A.length >= n, how: `Answer ${n} questions` });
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
    const b = badges(), got = b.filter(x => x.got), next = b.filter(x => !x.got).slice(0, 4);
    return `<div class="card"><h3>Badges <span class="small mute">· ${got.length} earned</span></h3>
      <div class="badges">${got.map(x => `<span class="badge on" style="--c:${x.col || '#b7791f'}">★ ${esc(x.name)}</span>`).join('') || '<span class="small mute">None yet. The first one is three days of daily challenges in a row.</span>'}</div>
      ${next.length ? `<p class="small mute" style="margin:10px 0 4px">Next to earn</p><div class="badges">${next.map(x => `<span class="badge" title="${esc(x.how)}">☆ ${esc(x.name)}</span>`).join('')}</div>` : ''}</div>`;
  }
  function bindChallenge() { const b = $('#dc-go'); if (b) b.addEventListener('click', () => startSession(dcItems(SUB), DC)); }
  function heatmap() {
    return `<div class="heat">${CHS().map(ch => { const c = chapterMastery(ch), n = CHAPTERS[ch];
      return `<button class="cell b-${c.band}" data-ch="${ch}"><b>Ch ${chNo(ch)}</b><span>${esc(n)}</span><i>${c.m == null ? 'New' : c.band === 'Started' ? c.seen + '/' + c.total + ' tried' : c.m}</i></button>`; }).join('')}</div>`;
  }
  function bindHeat() { app.querySelectorAll('[data-ch]').forEach(b => b.addEventListener('click', () => { view = 'chapters'; renderChapter(+b.dataset.ch); })); }

  /* ---------- Exam plan: the paper's shape, where the marks are, and what to do first ---------- */
  const SEC_COL = ['#4f7cf0', '#7a5af0', '#0b8a6b', '#e3a52d', '#e0605e'];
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
    const d = daysToExam(), chs = CHS(), total = SUB.total, minPerMark = 165 / SUB.total;
    const ex = examMs(), exTxt = ex ? new Date(ex).toLocaleDateString([], { weekday: 'short', day: 'numeric', month: 'short', year: 'numeric' }) : 'date not set';
    const secs = SUB.pattern.map(([sec, mk, n], i) => ({ sec, mk, n, tot: mk * n, col: SEC_COL[i], type: (SEC_TYPE[SUB.id] || [])[i] || '' }));
    const nQ = secs.reduce((a, x) => a + x.n, 0);
    const mk = ch => MARKS[ch] || 0, fmt = m => Math.abs(m - Math.round(m)) < 0.05 ? String(Math.round(m)) : '~' + Math.round(m);
    const high = ch => new Set(SZQ.filter(q => q.ch === ch && relOf(q) === 'H').map(q => q.leaf)).size;
    const units = SUB.areas.map(([name, list]) => ({ name, list, m: list.reduce((a, ch) => a + mk(ch), 0) })).sort((a, b) => b.m - a.m);
    const maxCh = Math.max(...chs.map(mk));
    const chRow = ch => { const c = chapterMastery(ch), w = 100 * mk(ch) / maxCh;
      return `<button class="bp-ch" data-ch="${ch}" title="Open chapter ${chNo(ch)}"><span class="nm">Ch ${chNo(ch)} · ${esc(CHAPTERS[ch])} ${high(ch) ? `<span class="tag b-H">${high(ch)} high</span>` : ''}</span><span class="tr"><i style="width:${w.toFixed(1)}%;background:${BAND_COL[c.band]}"></i></span><span class="mk">${fmt(mk(ch))}</span></button>`; };
    /* Where to start: board marks weighted by how much is still to gain */
    const pri = chs.map(ch => { const c = chapterMastery(ch); return { ch, c, score: mk(ch) * (1 - (c.m == null ? 0 : c.m) / 100) }; }).sort((a, b) => b.score - a.score).slice(0, 4);
    const pp = papersFor(SUB), ppQ = SZQ.concat(SZPQ).filter(q => q.pyq && chs.includes(q.ch)).length;
    app.innerHTML = `<div class="pagehead"><div><span class="eyebrow">${SUB.name} · board exam plan</span><h1>Where the ${total} marks are</h1>
      <p>The shape of the paper, the marks in each unit, and the chapters worth the most time right now.</p></div></div>
      <div class="bp-top">
        <div class="card"><div class="tracker">${ring(d == null ? 0 : Math.max(0, 100 - d / 1.8), d == null ? '–' : String(Math.max(d, 0)), 'days to go', 'var(--accent)')}
          <div class="tracker-body"><h3>${SUB.name} theory paper</h3><p class="small mute">${esc(exTxt)}. Change the date under Progress, Settings.</p></div></div>
          <div class="bp-facts"><div><b>${total}</b><span>theory marks</span></div><div><b>3 h</b><span>plus 15 min reading</span></div><div><b>${nQ}</b><span>questions in 5 sections</span></div><div><b>${100 - total}</b><span>${SUB.id === 'math' ? 'internal assessment marks (school)' : 'practical marks (school)'}</span></div></div></div>
        <div class="card"><h2>The paper at a glance</h2>
          <div class="bp-stack" role="img" aria-label="Marks by section">${secs.map(x => `<div style="flex:${x.tot};background:${x.col}">${x.sec}<small>${x.tot}</small></div>`).join('')}</div>
          <div class="scroll"><table class="bp-secs"><thead><tr><th>Section</th><th>Questions</th><th>Marks</th><th class="t">Time</th><th>What it asks</th></tr></thead><tbody>
          ${secs.map(x => `<tr><td><span class="sw" style="background:${x.col}"></span><b>${x.sec}</b></td><td>${x.n} × ${x.mk}</td><td><b>${x.tot}</b></td><td class="mute t">~${Math.round(x.tot * minPerMark)} min</td><td class="small">${esc(x.type)}</td></tr>`).join('')}
          </tbody></table></div><p class="small mute">Time is a guide that leaves about 15 minutes at the end to check. Internal choices are offered in some questions of sections B to E.</p></div>
      </div>
      <h2>Marks by unit</h2>
      <div class="card"><div class="bp-units">${units.map(u => `<div class="bp-unit"><h3>${esc(u.name)} <span>${fmt(u.m)} marks</span></h3>${u.list.slice().sort((a, b) => mk(b) - mk(a)).map(chRow).join('')}</div>`).join('')}</div>
        <p class="small mute" style="margin-top:12px">Bar length is the chapter's share of the board marks (CBSE 2026-27 unit weightage${SUB.id === 'phy' ? ', split evenly across the chapters of each unit' : ''}). Colour is your current mastery: <span class="key" style="background:${BAND_COL.Secure}"></span>secure <span class="key" style="background:${BAND_COL.Developing}"></span>developing <span class="key" style="background:${BAND_COL.Emerging}"></span>emerging <span class="key" style="background:${BAND_COL.Gap}"></span>gap <span class="key" style="background:${BAND_COL.New}"></span>not started. Tap a chapter to open it.</p></div>
      <h2>Start here</h2>
      <p class="small mute" style="margin-top:-6px">The four chapters with the most marks still to gain: board marks weighted by what you have not yet secured.</p>
      <div class="bp-pri">${pri.map(({ ch, c }) => { const f = BOARD.focus[ch] || {};
        return `<div class="card"><h3><span>Ch ${chNo(ch)}: ${esc(CHAPTERS[ch])}</span><span class="small mute">${fmt(mk(ch))} marks · ${c.m == null ? 'not started' : 'mastery ' + c.m}</span></h3>
          ${f.must ? `<ul class="small">${f.must.slice(0, 3).map(x => `<li>${esc(x)}</li>`).join('')}</ul>` : ''}
          ${f.lose ? `<p class="small"><b>Where marks are lost:</b> ${esc(f.lose)}</p>` : ''}
          <div class="row"><button class="btn primary" data-prac="${ch}">Practise 15 min</button><button class="btn" data-open="${ch}">Open chapter</button></div></div>`; }).join('')}</div>
      <h2>How marks are awarded</h2>
      <div class="bp-rules">${(RULES[SUB.id] || []).map(([h, t]) => `<div><b>${esc(h)}</b><span class="mute">${esc(t)}</span></div>`).join('')}</div>
      <div class="card" style="margin-top:16px"><div class="row" style="justify-content:space-between"><div><h3>Past board papers</h3><p class="small mute" style="margin:0">${pp.length ? `${pp.length} papers, ${ppQ} questions, ${esc(pp.map(p => p.year).sort()[0])} to ${esc(pp.map(p => p.year).sort().slice(-1)[0])}. Sit one in exam order, or practise them chapter by chapter.` : 'Past papers for this subject are being added.'}</p></div>
        <button class="btn primary" id="bp-papers">Mocks and past papers</button></div></div>`;
    app.querySelectorAll('[data-ch],[data-open]').forEach(b => b.addEventListener('click', () => { view = 'chapters'; renderChapter(+(b.dataset.ch || b.dataset.open)); window.scrollTo(0, 0); }));
    app.querySelectorAll('[data-prac]').forEach(b => b.addEventListener('click', () => { const ch = +b.dataset.prac; startSession(compose(15, { ch }), 'Ch ' + chNo(ch) + ' practice'); }));
    $('#bp-papers').addEventListener('click', () => nav('mock'));
  }

  function renderChapters() {
    app.innerHTML = `<h1>Chapters</h1><p class="mute">Open any chapter, in any order. Colour shows mastery: red gap, amber emerging, blue developing, green secure.</p>${heatmap()}`;
    bindHeat();
  }

  function exploreCards(ch) {
    const xs = (window.SZX || {})[ch] || []; if (!xs.length) return '';
    return `<h2>Explore</h2><p class="mute small">Move the sliders and watch the physics change. Open one to start.</p>` + xs.map((x, i) => `<details class="card explore" data-x="${ch}:${i}"><summary><b>${esc(x.title)}</b> <span class="mute small">${esc(x.desc)}</span></summary><div class="xbody"></div></details>`).join('');
  }
  function renderChapter(ch) {
    document.querySelectorAll('nav button').forEach(b => b.classList.toggle('on', b.dataset.view === 'chapters'));
    const leaves = LEAVES.filter(l => l.ch === ch).map(l => Object.assign(leafState(l.key), { l }));
    const c = chapterMastery(ch);
    app.innerHTML = `<p><button class="btn" id="back">← All chapters</button></p>
      <h1>Ch ${chNo(ch)}: ${esc(CHAPTERS[ch])}</h1>
      <p class="mute">${c.m == null ? 'Not started.' : `Mastery ${c.m} (${c.band}). ${c.seen} of ${c.total} skills tried.`} ${SZQ.filter(q => q.ch === ch).length} question types, ${SUB.fresh}.</p>
      <div class="row"><button class="btn primary" data-n="15">Practise 15 min</button><button class="btn" data-n="5">Quick 5 min</button><button class="btn coral" id="ctest">${weakLeafKeys(ch).size ? 'Test my weak spots' : 'Chapter test'}</button><button class="btn coral" id="cmock">Board mock</button><button class="btn" id="csheet">${SUB.sheets ? 'Cheat sheet' : 'Quick notes'}</button></div>
      <p class="small mute">The test has up to 10 questions with no hints and one attempt each${weakLeafKeys(ch).size ? ', built from the ' + weakLeafKeys(ch).size + ' topics you have slipped on' : ''}.</p>
      ${ncertLinks(ch)}
      ${focusCard(ch)}
      ${pyqCard(ch)}
      ${exploreCards(ch)}
      <h2>Skills</h2>
      <div class="scroll"><table><thead><tr><th>Topic</th><th>Board</th><th>Skill</th><th>Mastery</th><th>Why</th></tr></thead><tbody>
      ${leaves.slice().sort((a, b) => REL_ORDER[relOf(a.l)] - REL_ORDER[relOf(b.l)]).map(s => `<tr><td>${esc(s.l.topic)}</td><td><span class="tag b-${relOf(s.l)}">${BOARD.label[relOf(s.l)]}</span></td><td>${esc(s.l.skill)}</td><td>${s.seen ? `<span class="tag t-${s.band}">${s.m}</span>` : '<span class="mute">New</span>'}</td><td class="small mute">${s.seen ? esc(s.why) : ''}</td></tr>`).join('')}
      </tbody></table></div>
      ${tutorBox('Ask any doubt from this chapter.')}
      <h2>Review</h2>
      <p class="mute small">Short notes for every topic in this chapter. Topics you have slipped on are marked.</p>
      ${[...new Map(SZQ.filter(q => q.ch === ch).map(q => [q.leaf, q])).values()].map(q => reviewCard(q).replace('<summary>Review: ', '<summary>' + (weakLeafKeys(ch).has(q.ch + ':' + q.leaf) ? '<span class="tag t-Gap">revise</span> ' : ''))).join('')}`;
    if ($('#pyqgo')) $('#pyqgo').addEventListener('click', () => startSession(buildPyqPractice(ch, 8), 'Past paper questions: Ch ' + chNo(ch)));
    $('#ctest').addEventListener('click', () => startSession(buildTest(ch), 'Ch ' + chNo(ch) + ' test', { test: true }));
    $('#back').addEventListener('click', () => nav('chapters'));
    $('#cmock').addEventListener('click', () => startSession(buildMock(ch), mockTitle(ch), { test: true, mock: true }));
    $('#csheet').addEventListener('click', () => { refCh = ch; nav('reference'); });
    app.querySelectorAll('details.explore').forEach(d => d.addEventListener('toggle', () => { if (!d.open || d._m) return; d._m = 1; const [c, i] = d.dataset.x.split(':'); window.SZX[c][+i].mount(d.querySelector('.xbody')); }));
    bindTutor(() => `Subject: ${SUB.name}. The student is on the chapter page for Chapter ${chNo(ch)}: ${CHAPTERS[ch]}, and has a doubt from this chapter.`, '', SUB.id);
    app.querySelectorAll('[data-n]').forEach(b => b.addEventListener('click', () => startSession(compose(+b.dataset.n, { ch }), 'Ch ' + chNo(ch) + ' practice')));
  }

  /* ---------- reference: two-page cheat sheet per chapter ---------- */
  let refCh = 0;
  const allSheets = () => [...new Set(CHS().flatMap(ch => SUB.pages(ch)))];
  const leafNotes = ch => [...new Map(SZQ.filter(q => q.ch === ch).map(q => [q.leaf, q])).values()].map(q => reviewCard(q, true)).join('');
  function renderReference() {
    if (!SUB.sheets) return renderNotes();
    if (!refCh) {
      app.innerHTML = `<h1>Reference</h1>
        <p class="mute">Cheat sheets for every chapter of ${SUB.name}: key points, examples, exam points, common traps and memory tips. Use them for a quick look before practice or the night before a test.</p>
        <div class="grid">${CHS().map(ch => `<button class="card refcard" data-ref="${ch}"><span class="mute small">Chapter ${chNo(ch)}</span><br><b>${esc(CHAPTERS[ch])}</b></button>`).join('')}</div>
        <div class="card" style="margin-top:16px"><p class="small mute">A sheet is kept for offline use once you have opened it. To have all ${allSheets().length} pages ready without internet (about ${Math.round(allSheets().length * 0.55)} MB), save them now while you are online.</p>
        <button class="btn" id="refall">Save all sheets for offline use</button> <span class="small mute" id="refprog"></span></div>${ncertBooks()}`;
      app.querySelectorAll('[data-ref]').forEach(b => b.addEventListener('click', () => { refCh = +b.dataset.ref; render(); window.scrollTo(0, 0); }));
      $('#refall').addEventListener('click', async e => {
        e.target.disabled = true; let ok = 0, n = 0; const all = allSheets(), T = all.length;
        for (const src of all) { try { const r = await fetch(src); if (r.ok) { await r.blob(); ok++; } } catch (x) {} n++; if ($('#refprog')) $('#refprog').textContent = `${n} of ${T}`; }
        if ($('#refprog')) $('#refprog').textContent = ok === T ? `All ${T} pages saved.` : `${ok} of ${T} saved. Check the connection and try again.`;
        e.target.disabled = false;
      });
      return;
    }
    const ch = refCh, list = CHS(), at = list.indexOf(ch), pages = SUB.pages(ch), P = pages.length;
    app.innerHTML = `<p class="row"><button class="btn" id="refback">← All sheets</button>${at > 0 ? `<button class="btn" data-go="${list[at - 1]}">← Ch ${chNo(list[at - 1])}</button>` : ''}${at < list.length - 1 ? `<button class="btn" data-go="${list[at + 1]}">Ch ${chNo(list[at + 1])} →</button>` : ''}<button class="btn primary" id="refprac">Practise this chapter</button></p>
      <h1>Ch ${chNo(ch)}: ${esc(CHAPTERS[ch])}</h1>
      ${ncertLinks(ch)}
      ${(SUB.sheetFix || {})[ch] ? `<div class="card fix"><h3>Corrections to this sheet</h3><p class="small mute">Where the sheet differs from the NCERT textbook, go by NCERT:</p><ul>${SUB.sheetFix[ch].map(x => `<li>${x}</li>`).join('')}</ul></div>` : ''}
      ${SUB.id === 'phy' && [5, 6, 9, 10, 11, 13].includes(ch) ? '<p class="small mute">Boxes greyed out with a red SKIP tag are not in the 2026-27 CBSE syllabus. Skip them for the board exam.</p>' : ''}
      ${pages.map((src, i) => `<figure class="sheet"><a href="${src}" target="_blank" rel="noopener"><img src="${src}" width="${SUB.pageW}" height="${SUB.pageH}" loading="${i === 0 ? 'eager' : 'lazy'}" alt="Chapter ${chNo(ch)} ${esc(CHAPTERS[ch])} cheat sheet, page ${i + 1} of ${P}"></a><figcaption class="small mute">Page ${i + 1} of ${P}. Tap the sheet to open it full size and zoom.</figcaption></figure>`).join('')}
      ${SUB.notes && leafNotes(ch) ? `<h2>Quick notes</h2>${leafNotes(ch)}` : ''}`;
    app.querySelectorAll('.sheet img').forEach(im => im.addEventListener('error', () => { im.closest('figure').innerHTML = '<p class="card small mute">This page is not saved on this device yet. Open it once while online.</p>'; }));
    $('#refback').addEventListener('click', () => { refCh = 0; render(); window.scrollTo(0, 0); });
    $('#refprac').addEventListener('click', () => { view = 'chapters'; renderChapter(ch); window.scrollTo(0, 0); });
    app.querySelectorAll('[data-go]').forEach(b => b.addEventListener('click', () => { refCh = +b.dataset.go; render(); window.scrollTo(0, 0); }));
  }

  /* Subjects without picture sheets show the topic notes of each chapter instead */
  function renderNotes() {
    const notes = ch => [...new Map(SZQ.filter(q => q.ch === ch).map(q => [q.leaf, q])).values()].map(q => reviewCard(q, true)).join('');
    if (!refCh) {
      app.innerHTML = `<h1>Reference</h1>
        <p class="mute">Quick notes for every chapter of ${SUB.name}: the idea, the syntax to remember, the common trap. Use them for a fast look before practice or the night before a test.</p>
        <div class="grid">${CHS().map(ch => `<button class="card refcard" data-ref="${ch}"><span class="mute small">Chapter ${chNo(ch)}</span><br><b>${esc(CHAPTERS[ch])}</b></button>`).join('')}</div>${ncertBooks()}`;
      app.querySelectorAll('[data-ref]').forEach(b => b.addEventListener('click', () => { refCh = +b.dataset.ref; render(); window.scrollTo(0, 0); }));
      return;
    }
    const ch = refCh;
    app.innerHTML = `<p class="row"><button class="btn" id="refback">← All chapters</button><button class="btn primary" id="refprac">Practise this chapter</button></p>
      <h1>Ch ${chNo(ch)}: ${esc(CHAPTERS[ch])}</h1>${ncertLinks(ch)}${notes(ch) || '<p class="mute">Notes for this chapter are on the way.</p>'}`;
    $('#refback').addEventListener('click', () => { refCh = 0; render(); window.scrollTo(0, 0); });
    $('#refprac').addEventListener('click', () => { view = 'chapters'; renderChapter(ch); window.scrollTo(0, 0); });
  }

  /* ---------- session player ---------- */
  function startSession(items, title, opts) {
    if (guardian) return toast('This is the read-only guardian view. Practice is switched off here.');
    if (!items.length) return toast('No questions available for this choice yet.');
    session = { title, items, i: 0, results: [], start: Date.now(), m0: {}, test: !!(opts && opts.test), mock: !!(opts && opts.mock), paper: !!(opts && opts.paper) };
    items.forEach(it => { const k = leafKey(BYID[it.id]); session.m0[k] = leafState(k).m; });
    view = 'play'; render(); window.scrollTo(0, 0);
  }

  function renderPlay() {
    if (!session) return nav('home');
    if (session.i >= session.items.length) return renderSummary();
    const it = session.items[session.i], q = BYID[it.id], v = q.gen(SZ.rng(it.seed));
    const type = q.type === 'order' ? 'order' : v.opts ? 'mcq' : v.scheme ? 'self' : v.out !== undefined ? 'text' : 'num';
    const st = { q, it, v, type, hints: 0, tries: 0, sol: false, t0: Date.now(), formulaOk: null, done: false };
    const prog = session.items.map((x, j) => `<i class="${j < session.i ? (session.results[j] && session.results[j].correct ? 'done' : 'miss') : j === session.i ? 'now' : ''}"></i>`).join('');
    app.innerHTML = `<div class="player">
      <div class="row" style="justify-content:space-between"><b>${esc(session.title)}</b><span class="small mute">${session.i + 1} of ${session.items.length}</span></div>
      <div class="progress">${prog}</div>
      <p class="why">${it.sec ? `<b>Section ${it.sec}</b> · ${it.marks} mark${it.marks > 1 ? 's' : ''} · ${esc(it.why)}` : it.mixed ? 'Mixed practice: chapter hidden.' : 'Ch ' + chNo(q.ch) + ' · ' + esc(q.topic) + ' · ' + esc(it.why)} ${relTag(q)} ${pyqTag(q)}</p>
      <div class="qtext">${v.text}</div>
      ${session.test ? '' : `<details class="mpoints" id="mp"><summary>What earns the marks</summary><div class="mbody" id="mpb"></div></details>`}
      <div id="work"></div>
      <div id="hints"></div>
      <div id="fb"></div>
      <div class="row" id="ctl"></div></div>`;
    bindPoints(st);
    if (type === 'num') playNum(st); else if (type === 'mcq') playMcq(st); else if (type === 'self') playSelf(st); else if (type === 'text') playText(st); else playOrder(st);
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
    const v = st.v, ctl = $('#ctl');
    if (session.test) return;
    const b = document.createElement('button'); b.className = 'btn'; b.textContent = 'Hint';
    b.addEventListener('click', () => {
      if (st.done) return;
      if (st.hints < (v.hints || []).length) { const h = document.createElement('div'); h.className = 'hint'; h.innerHTML = v.hints[st.hints]; $('#hints').appendChild(h); st.hints++; }
      else { st.sol = true; const h = document.createElement('div'); h.className = 'hint'; h.innerHTML = '<b>Solution.</b> ' + v.sol; $('#hints').appendChild(h); b.disabled = true; }
      if (st.hints >= (v.hints || []).length) b.textContent = 'Show solution';
      onHint && onHint();
    });
    ctl.appendChild(b);
  }

  function playMcq(st) {
    const opts = st.v.fixed ? st.v.opts : SZ.rng(st.it.seed + 7).shuffle(st.v.opts);
    const w = $('#work'); let pick = null;
    w.innerHTML = `<div class="opts">${opts.map((o, i) => `<button class="opt" data-i="${i}">${o.t}</button>`).join('')}</div>`;
    w.querySelectorAll('.opt').forEach(b => b.addEventListener('click', () => { if (st.done) return; pick = +b.dataset.i; w.querySelectorAll('.opt').forEach(x => x.classList.toggle('sel', x === b)); sure.disabled = guess.disabled = false; }));
    const ctl = $('#ctl');
    ctl.innerHTML = `<button class="btn primary" id="sure" disabled>Check: I'm sure</button><button class="btn" id="guess" disabled>Check: not sure</button>`;
    const sure = $('#sure'), guess = $('#guess');
    hintButton(st);
    const check = low => {
      st.tries++;
      const o = opts[pick], ok = !!o.ok;
      if (!ok && st.tries === 1 && !st.sol && !session.test) {
        w.querySelectorAll('.opt')[pick].classList.add('wrong');
        feedback(false, `Not quite. <b>Likely gap:</b> ${esc(o.mc || 'concept')}.` + nudge(st), true);
        st.firstError = o.mc; return;
      }
      w.querySelectorAll('.opt').forEach((x, i) => { if (opts[i].ok) x.classList.add('right'); else if (i === pick) x.classList.add('wrong'); });
      finish(st, { correct: ok, lowConfidence: low, error: ok ? null : (o.mc || st.firstError), guess: ok && low && (Date.now() - st.t0) < 4000 });
    };
    sure.addEventListener('click', () => check(false));
    guess.addEventListener('click', () => check(true));
  }

  function playNum(st) {
    const v = st.v, w = $('#work');
    const fopts = SZ.rng(st.it.seed + 3).shuffle(v.fopts.map((t, i) => ({ t, ok: i === 0 })));
    const guided = S.guided;
    const units = SZ.rng(st.it.seed + 5).shuffle(v.units);
    const noUnit = v.unit === 'none', exact = subOf(st.q.ch).id === 'math';
    w.innerHTML = `
      ${guided ? `<div class="step" id="s1"><h3>Step 1 · Pick the ${exact ? 'method' : 'formula'}</h3><div class="opts">${fopts.map((o, i) => `<button class="opt" data-f="${i}">${o.t}</button>`).join('')}</div></div>` : ''}
      <div class="step" id="s2" ${guided ? 'hidden' : ''}><h3>${guided ? 'Step 2 · ' : ''}${exact ? 'Work it out' : noUnit ? 'Solve' : 'Solve and give the unit'}</h3>
        <form class="answer" id="ans"><input id="val" inputmode="decimal" autocomplete="off" placeholder="${exact ? 'e.g. 3/4, -2 or 0.375' : 'e.g. 2.5e-3 or 2.5x10^-3'}" aria-label="Your answer">
        ${noUnit ? '' : `<select id="unit" aria-label="Unit"><option value="">Unit</option>${units.map(u => `<option>${esc(u)}</option>`).join('')}</select>`}
        <button class="btn primary" type="submit">Check</button></form>
        <p class="kbd">${exact ? 'Type the exact value: a whole number, a fraction such as 3/4, or a decimal to at least 3 places.' : 'Type powers of ten as e, for example 3.2e-19. Answers within about 2% are accepted.'}</p></div>
      <p class="small"><label><input type="checkbox" id="guided" ${guided ? 'checked' : ''}> Guided steps</label></p>`;
    $('#guided').addEventListener('change', e => { S.guided = e.target.checked; save(); });
    hintButton(st);
    if (guided) w.querySelectorAll('[data-f]').forEach(b => b.addEventListener('click', () => {
      if (st.formulaOk !== null) return;
      const o = fopts[+b.dataset.f]; st.formulaOk = o.ok;
      w.querySelectorAll('[data-f]').forEach((x, i) => { if (fopts[i].ok) x.classList.add('right'); else if (x === b) x.classList.add('wrong'); });
      if (!o.ok) feedback(false, 'That formula does not fit. The correct one is marked in green. Use it for step 2.', true);
      $('#s2').hidden = false; $('#val').focus();
    }));
    $('#ans').addEventListener('submit', e => {
      e.preventDefault(); if (st.done) return;
      const g = SZ.parseNum($('#val').value);
      if (!isFinite(g)) return toast('Enter a number, for example 0.025 or 2.5e-2');
      const u = noUnit ? 'none' : $('#unit').value;
      if (!u) return toast('Choose a unit');
      st.tries++;
      const valOk = SZ.close(g, v.ans, v.tol || 0.02), unitOk = u === v.unit;
      if (valOk && unitOk) return finish(st, { correct: true, partial: 1 });
      const d = !valOk ? SZ.diagnose({ formulaPicked: st.formulaOk === false ? false : undefined }, g, { expected: v.ans, tol: v.tol || 0.02 }) : { error: 'Unit error', conf: 'Likely' };
      st.lastError = d.error;
      if (st.tries === 1 && !st.sol && !session.test) {
        const msg = valOk ? 'The number is right but the unit is not.' : `Not quite. ${d.conf === 'Likely' ? '<b>Likely cause:</b> ' : '<b>Possible cause:</b> '}${esc(d.error)}.`;
        return feedback(false, msg + nudge(st), true);
      }
      finish(st, { correct: false, partial: (st.formulaOk ? 0.3 : 0) + (unitOk ? 0.2 : 0), error: d.error, given: g, valOk, unitOk });
    });
  }

  /* Typed answer: the output of a program, a query result or a short line of code. Checked by fixed rules. */
  const normOut = s => String(s).replace(/\r/g, '').replace(/"/g, "'").split('\n').map(l => l.trim().replace(/\s+/g, ' ').replace(/\s*([,:()\[\]{}=<>])\s*/g, '$1')).join('\n').replace(/^\n+|\n+$/g, '');
  function playText(st) {
    const v = st.v, w = $('#work'), multi = String(v.out).includes('\n');
    w.innerHTML = `<form class="answer textans" id="ans">${multi ? `<textarea id="val" rows="${Math.min(8, String(v.out).split('\n').length + 1)}" spellcheck="false" autocapitalize="off" autocomplete="off" aria-label="Your answer"></textarea>` : '<input id="val" spellcheck="false" autocapitalize="off" autocomplete="off" aria-label="Your answer">'}
      <button class="btn primary" type="submit">Check</button></form>
      <p class="kbd">${esc(v.note || (multi ? 'Type the output exactly, one line of output per line.' : 'Type the answer exactly as it would appear.'))} Extra spaces are ignored${v.ci ? ', and so are capital letters' : ', capital letters count'}.</p>`;
    hintButton(st);
    const want = [v.out].concat(v.alts || []).map(normOut);
    $('#ans').addEventListener('submit', e => {
      e.preventDefault(); if (st.done) return;
      const g = normOut($('#val').value);
      if (!g) return toast('Type your answer first');
      st.tries++;
      const low = x => x.toLowerCase();
      if (want.includes(g) || (v.ci && want.map(low).includes(low(g)))) return finish(st, { correct: true, partial: 1 });
      const trap = (v.traps || []).find(t => normOut(t.o) === g || (v.ci && low(normOut(t.o)) === low(g)));
      const error = trap ? trap.mc : want.map(low).includes(low(g)) ? 'Capital and small letters' : want.some(x => x.replace(/\s/g, '') === g.replace(/\s/g, '')) ? 'Spaces or line breaks in the output' : (v.err || 'Tracing slip');
      st.lastError = error;
      if (st.tries === 1 && !st.sol && !session.test) return feedback(false, `Not quite. <b>${trap ? 'Likely gap' : 'Possible cause'}:</b> ${esc(error)}.` + nudge(st), true);
      finish(st, { correct: false, error, given: g });
    });
  }

  /* Written board answer, self-marked the CBSE way: write it on paper, then tick the value points it contains.
     Marks are the sum of the ticked points, in half marks, exactly as an examiner adds them up. */
  function playSelf(st) {
    const v = st.v, w = $('#work'), M = st.q.pyq.marks, mins = Math.round(M * 180 / subOf(st.q.ch).total * 0.9) || 1;
    w.innerHTML = `<p class="small">Write your answer on paper as you would in the exam, with formula, working, diagram and unit. Allow about ${mins} minute${mins > 1 ? 's' : ''}. Then open the marking scheme and tick each value point your answer has.</p>`;
    $('#ctl').innerHTML = '<button class="btn primary" id="showms">I have written it: show the marking scheme</button>';
    $('#showms').addEventListener('click', () => {
      st.sol = false;
      w.innerHTML = `<div class="scheme"><p><b>CBSE value points</b> <span class="small mute">Tick only what your answer clearly has. A correct alternative method earns the same marks.</span></p>
        ${v.scheme.map((p, i) => `<label class="vp"><input type="checkbox" data-vp="${i}"> <span>${p[0]}</span> <b class="mk">${p[1]}</b></label>`).join('')}
        <p class="small">Your marks: <b id="vpgot">0</b> of ${M}</p></div>
        <details class="card"><summary><b>Model answer</b></summary><div class="model">${v.sol}</div></details>`;
      const total = () => v.scheme.reduce((a, p, i) => a + (w.querySelector(`[data-vp="${i}"]`).checked ? p[1] : 0), 0);
      w.querySelectorAll('[data-vp]').forEach(c => c.addEventListener('change', () => { $('#vpgot').textContent = total(); }));
      $('#ctl').innerHTML = '<button class="btn primary" id="savems">Save my marks</button>';
      $('#savems').addEventListener('click', () => {
        if (st.done) return;
        const got = Math.min(M, Math.floor(total() * 2 + 1e-9) / 2);
        st.tries = 1;
        finish(st, { correct: got >= M, partial: M ? got / M : 0, selfGot: got, error: got >= M ? null : got === 0 ? 'Written answer: no value points' : 'Written answer: missed value points' });
      });
    });
  }

  function playOrder(st) {
    const v = st.v, w = $('#work');
    const shuffled = SZ.rng(st.it.seed + 11).shuffle(v.steps.map((t, i) => ({ t, i })));
    let chosen = [];
    const draw = () => {
      w.innerHTML = `<p class="small mute">Tap the steps in the right order. Tap a placed step to remove it.</p>
        <div class="chosen">${chosen.map((s, j) => `<button class="opt" data-c="${j}">${s.t}</button>`).join('')}</div>
        <div class="orderlist">${shuffled.filter(s => !chosen.includes(s)).map(s => `<button class="opt" data-s="${s.i}">${s.t}</button>`).join('')}</div>`;
      w.querySelectorAll('[data-s]').forEach(b => b.addEventListener('click', () => { if (st.done) return; chosen.push(shuffled.find(s => s.i === +b.dataset.s)); draw(); }));
      w.querySelectorAll('[data-c]').forEach(b => b.addEventListener('click', () => { if (st.done) return; chosen.splice(+b.dataset.c, 1); draw(); }));
      chk.disabled = chosen.length !== v.steps.length;
    };
    $('#ctl').innerHTML = '<button class="btn primary" id="chk" disabled>Check order</button>';
    const chk = $('#chk');
    hintButton(st);
    draw();
    chk.addEventListener('click', () => {
      st.tries++;
      const right = chosen.filter((s, j) => s.i === j).length, ok = right === v.steps.length;
      if (!ok && st.tries === 1 && !st.sol && !session.test) {
        const firstWrong = chosen.findIndex((s, j) => s.i !== j);
        return feedback(false, `${right} of ${v.steps.length} steps are in place. Step ${firstWrong + 1} is the first one out of order.` + nudge(st), true);
      }
      w.querySelectorAll('.chosen .opt').forEach((b, j) => b.classList.add(chosen[j].i === j ? 'right' : 'wrong'));
      finish(st, { correct: ok, partial: right / v.steps.length, error: ok ? null : 'Derivation step order' });
    });
  }

  function feedback(ok, html, temp) {
    const f = $('#fb'); f.innerHTML = `<div class="feedback ${ok ? 'ok' : 'no'}">${html}</div>`;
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
  function nudge(st) { if (session.test || st.sol) return ''; const b = [...document.querySelectorAll('#ctl .btn')].find(x => x.textContent === 'Hint'); if (b && st.hints < (st.v.hints || []).length) { b.click(); return ' Read the hint below and try once more.'; } return ' Try once more.'; }

  function finish(st, res) {
    st.done = true;
    const q = st.q, key = leafKey(q), now = Date.now();
    const prevAll = leafAttempts(key);
    const seenQ = prevAll.some(a => a.qid === q.id);
    const a = { id: now.toString(36) + Math.random().toString(36).slice(2, 7), t: now, qid: q.id, seed: st.it.seed, leaf: key, ch: q.ch, skill: q.skill, diff: q.diff,
      correct: !!res.correct, partial: res.partial || 0, hints: st.hints, solutionViewed: st.sol, tries: st.tries, ms: now - st.t0,
      error: res.error || null, guess: !!res.guess, lowConfidence: !!res.lowConfidence, novel: !!q.novel && !seenQ, seen: seenQ, mode: session.title, sid: session.start, mk: st.it.marks || (q.written ? q.pyq.marks : undefined), got: valuePoints(st, res, st.it.marks || (q.written ? q.pyq.marks : undefined)), formulaOk: st.formulaOk };
    S.attempts.push(a);
    /* Formula selection is its own skill */
    if (st.formulaOk !== null) S.attempts.push(Object.assign({}, a, { id: a.id + 'f', leaf: q.ch + ':' + q.leaf + ':selection', skill: 'selection', correct: st.formulaOk, partial: 0, tries: 1, hints: 0, solutionViewed: false, error: st.formulaOk ? null : 'Wrong formula chosen', diff: Math.max(1, q.diff - 1) }));
    const exam = examFor(subOf(q.ch));
    S.srs[key] = SZ.srsUpdate(S.srs[key], a, now, exam);
    if (st.formulaOk !== null) { const fk = q.ch + ':' + q.leaf + ':selection'; S.srs[fk] = SZ.srsUpdate(S.srs[fk], { correct: st.formulaOk }, now, exam); }
    /* Mistake notebook */
    const mk = S.mistakes[q.id];
    if (!a.correct || a.solutionViewed) {
      S.mistakes[q.id] = { qid: q.id, seed: st.it.seed, error: a.error, t: now, status: 'open', wins: 0, count: (mk ? mk.count : 0) + 1 };
      /* Same-session retry with different numbers, a few items later */
      if (!session.retried) session.retried = {};
      if (!session.test && !session.retried[q.id] && session.items.length - session.i > 1) { session.retried[q.id] = 1; session.items.splice(Math.min(session.items.length, session.i + 3), 0, { id: q.id, seed: (Math.random() * 1e9) | 0, why: 'Retry with new numbers after a miss earlier in this session.', bucket: 'retry' }); }
    } else if (mk && mk.status !== 'closed' && SZ.independent(a)) {
      mk.wins++; if (mk.wins >= 2) { mk.status = 'closed'; toast('Mistake beaten twice. Closed in your notebook.'); } else mk.status = 'beaten once';
    }
    save();
    session.results[session.i] = a;
    const ms = leafState(key), d = ms.m - (session.m0[key] != null ? session.m0[key] : ms.m);
    session.m0[key] = ms.m;
    const v = st.v;
    if (st.type === 'self') {
      feedback(a.got >= a.mk, `<b>You marked yourself ${a.got} of ${a.mk}.</b> ${a.got >= a.mk ? 'Full marks.' : 'The value points you missed are the ones to practise: they are in your mistake notebook.'}
        <p class="small mute">Self-marked against the CBSE value points for ${esc(q.pyq.paper)}, ${esc(q.pyq.q)}.</p>
        <p class="small"><span class="delta">${esc(q.topic)}: ${ms.m} (${ms.band})${d ? ` ${d > 0 ? '+' : ''}${d}` : ''}</span></p>
        ${a.got >= a.mk ? '' : reviewCard(q, true)}`);
      $('#ctl').innerHTML = `<button class="btn primary" id="next">${session.i + 1 < session.items.length ? 'Next' : 'Finish'}</button>`;
      $('#next').addEventListener('click', () => { session.i++; renderPlay(); window.scrollTo(0, 0); });
      return;
    }
    feedback(a.correct, `${a.correct ? (a.hints || a.tries > 1 ? '<b>Correct.</b> Solving it without help next time will count for more.' : '<b>Correct, on your own.</b>') : '<b>Not this time.</b> ' + (a.error ? 'Likely gap: ' + esc(a.error) + '. ' : '') + 'It is in your mistake notebook and will come back in a new version.'}
      ${a.correct ? '' : `<div class="answer-box"><b>Correct answer:</b> ${answerText(st)}</div><p style="margin:8px 0 0"><b>Explanation.</b></p>`}
      ${a.mk ? `<p class="small mute">Marks as the board would award them: <b>${a.got} of ${a.mk}</b>${!a.correct && a.got ? ' (value points for the parts you got right)' : ''}.</p>` : ''}
      <p style="margin-top:8px">${v.sol}</p>
      <p class="small"><span class="delta">${esc(q.topic)} · ${esc(q.skill)}: ${ms.m} (${ms.band})${d ? ` ${d > 0 ? '+' : ''}${d}` : ''}</span><br><span class="mute">${esc(ms.why)}. Next review ${nextReview(S.srs[key])}.</span></p>
      ${a.correct && !a.hints ? '' : reviewCard(q, !a.correct)}
      ${tutorBox()}`);
    bindTutor(() => `Subject: ${subOf(q.ch).name}. Chapter ${chNo(q.ch)}: ${CHAPTERS[q.ch]}. Topic: ${q.topic}.
Question shown to the student: ${plain(v.text)}
The app's worked solution: ${plain(v.sol)}
Result: ${a.correct ? 'answered correctly' + (a.hints || a.tries > 1 ? ' but needed help' : '') : 'answered incorrectly'}.${a.error ? ' The app thinks the likely gap is: ' + a.error + '.' : ''}`, a.correct ? '' : 'Explain my mistake', subOf(q.ch).id);
    $('#ctl').innerHTML = `<button class="btn primary" id="next">${session.i + 1 < session.items.length ? 'Next' : 'Finish'}</button>`;
    $('#next').addEventListener('click', () => { session.i++; renderPlay(); window.scrollTo(0, 0); });
    $('#next').focus();
  }
  function nextReview(s) { if (!s) return 'soon'; const d = (s.due - Date.now()) / DAY; return d < 0.05 ? 'later in this session' : d < 1.5 ? 'tomorrow' : 'in ' + Math.round(d) + ' days'; }

  /* ---------- after any session of 10+ questions: strengths pentagons, facts and one nudge ---------- */
  const scoreOf = a => a.mk && a.got != null ? Math.max(0, Math.min(1, a.got / a.mk)) : a.correct ? 1 : Math.min(1, a.partial || 0);
  function sessionInsights(r, start, title) {
    if (r.length < 10) return { html: '', bind: () => {} };
    const sub = subOf(r[0].ch), col = SUBCOL[sub.id];
    const pct = xs => xs.length ? Math.round(100 * xs.reduce((p, a) => p + scoreOf(a), 0) / xs.length) : 0;
    const qn = k => k + (k === 1 ? ' question' : ' questions');
    const areas = sub.areas.map(([name, chs]) => { const xs = r.filter(a => chs.includes(a.ch)); return { name, v: pct(xs), has: xs.length > 0, sub: xs.length ? qn(xs.length) : 'none this time', cnt: xs.length, raw: name }; });
    const types = sub.types.map(([name, skills]) => { const xs = r.filter(a => skills.includes(a.skill)); return { name, v: pct(xs), has: xs.length > 0, sub: xs.length ? qn(xs.length) : 'none this time', cnt: xs.length, raw: name }; });
    /* Facts */
    const facts = [];
    const right = r.filter(a => a.correct && a.ms > 0).sort((a, b) => a.ms - b.ms);
    if (right.length) { const f = right[0], q = BYID[f.qid]; facts.push(['⚡', `Fastest right answer: <b>${Math.max(1, Math.round(f.ms / 1000))} s</b> on ${esc(q.topic)}.`]); }
    let run = 0, best = 0; for (const a of r) { run = a.correct ? run + 1 : 0; best = Math.max(best, run); }
    if (best >= 3) facts.push(['🔥', `Longest run: <b>${best} right in a row</b>.`]);
    const before = S.attempts.filter(a => subOf(a.ch) === sub && a.t < start && !a.id.endsWith('f'));
    const now = pct(r);
    if (before.length >= 20) { const was = pct(before), d = now - was; facts.push([d >= 0 ? '📈' : '📉', `${now}% this session against your ${sub.name} average of ${was}%${d > 0 ? `: <b>${d} points better</b>` : d < 0 ? `: ${-d} points below, so this set was harder for you` : ''}.`]); }
    const log = ratingLog(sub), pre = log.filter(x => x.t < start), r0 = pre.length ? pre[pre.length - 1].r : 1000, r1 = log.length ? log[log.length - 1].r : 1000;
    if (log.length >= RATING_MIN) { const d = Math.round(r1 - r0), L0 = levelOf(r0), L1 = levelOf(r1); facts.push(['♟', `Rating ${d >= 0 ? '+' + d : d} to <b>${Math.round(r1)}</b>${L1.i > L0.i ? `: new practice level, <b>${L1.name}</b>!` : L1.next ? ` (${L1.next[0] - Math.round(r1)} to ${L1.next[1]})` : ''}.`]); }
    const solo = r.filter(a => a.correct && !a.hints && !a.solutionViewed && a.tries <= 1).length;
    if (solo) facts.push(['🎯', `<b>${solo}</b> solved first time with no hints.`]);
    const marks = r.reduce((p, a) => p + (a.mk || 0), 0), secs = r.reduce((p, a) => p + (a.ms || 0), 0) / 1000;
    if (marks) { const pace = 180 * 60 / sub.total * marks; facts.push(['⏱', `Board pace for ${marks} marks is about ${Math.round(pace / 60)} min; you took ${Math.max(1, Math.round(secs / 60))} min${secs < pace ? ', <b>inside the board pace</b>' : ''}.`]); }
    const mkSum = r.reduce((p, a) => p + (a.mk && a.got != null ? a.mk : 0), 0);
    if (mkSum >= 10) { const gotSum = r.reduce((p, a) => p + (a.mk && a.got != null ? a.got : 0), 0), eq = Math.round(gotSum / mkSum * sub.total + internalOf(sub)), g = GOAL[sub.id] || 90; facts.unshift(['🎓', `At this level the board paper works out to about <b>${eq} / 100</b> with internal marks${eq >= g ? `: <b>on your goal of ${g}</b>` : `; the goal is ${g}, so <b>${g - eq} more</b>`}.`]); }
    const prevSame = S.sessions.filter(x => x.title === title && x.t < start && x.n >= 10);
    if (prevSame.length) { const bestPrev = Math.max(...prevSame.map(x => Math.round(100 * x.ok / x.n))); const cur = Math.round(100 * r.filter(a => a.correct).length / r.length); facts.push(['🏅', cur > bestPrev ? `<b>Personal best</b> for ${esc(title)}: ${cur}% (was ${bestPrev}%).` : `Your best on ${esc(title)} is ${bestPrev}%; this time ${cur}%.`]); }
    /* Nudge: the weakest area actually tested, its weakest chapter, and a target one step above today */
    const tested = areas.filter(x => x.cnt >= 2).sort((a, b) => a.v - b.v), weak = tested[0];
    const chs = weak ? sub.areas.find(x => x[0] === weak.raw)[1] : [];
    const chScore = ch => pct(r.filter(a => a.ch === ch));
    const wch = chs.filter(ch => r.some(a => a.ch === ch)).sort((a, b) => chScore(a) - chScore(b))[0];
    const ok = r.filter(a => a.correct).length, target = Math.min(r.length, ok + Math.max(1, Math.round(r.length * 0.1)));
    const strong = areas.filter(x => x.cnt >= 2).sort((a, b) => b.v - a.v)[0];
    const html = `<h2>Your session at a glance</h2>
      <div class="grid two"><div class="card"><h3>By area</h3>${radar(areas, col)}</div><div class="card"><h3>By type of question</h3>${radar(types, '#ef8a2b')}</div></div>
      <p class="small mute">Share of marks earned in this session, from 0 to 100%, with the number of questions behind each figure. A figure from one or two questions is a hint, not a pattern. The shape is drawn only when every area or type had questions; otherwise the figures are shown as bars.</p>
      ${facts.length ? `<div class="card facts"><h3>Highlights</h3>${facts.map(([i, t]) => `<p><span class="fi">${i}</span><span>${t}</span></p>`).join('')}</div>` : ''}
      <div class="card nudge" style="--c:${col}"><h3>Go further next time</h3>
        <p>${strong && weak && strong.raw !== weak.raw ? `Strongest today: <b>${esc(strong.raw)}</b> (${strong.v}%). ` : ''}${weak ? `Biggest gain available: <b>${esc(weak.raw)}</b> at ${weak.v}%.` : ''} Next target: <b>${target} of ${r.length}</b>${target > ok ? `, ${target - ok} more than today` : ''}.</p>
        ${wch ? `<button class="btn primary" id="nudge-go">Practise Ch ${chNo(wch)}: ${esc(CHAPTERS[wch])} (15 min)</button>` : ''}</div>`;
    return { html, bind: () => { const b = $('#nudge-go'); if (b) b.addEventListener('click', () => { if (subOf(wch) !== SUB) setSubject(subOf(wch).id); startSession(compose(15, { ch: wch }), 'Ch ' + chNo(wch) + ' practice'); }); } };
  }
  function renderSummary() {
    const r = session.results.filter(Boolean), ok = r.filter(a => a.correct).length, solo = r.filter(a => SZ.independent(a)).length;
    const mins = Math.max(1, Math.round((Date.now() - session.start) / 60000));
    S.sessions.push({ t: session.start, title: session.title, n: r.length, ok, solo, mins }); save();
    const errs = {}; r.filter(a => a.error).forEach(a => errs[a.error] = (errs[a.error] || 0) + 1);
    const missed = [...new Map(r.filter(a => !a.correct).map(a => [BYID[a.qid].ch + ':' + BYID[a.qid].leaf, BYID[a.qid]])).values()];
    const isTest = session.test, isMock = session.mock, score = r.length ? Math.round(100 * ok / r.length) : 0;
    const items = session.items, mkOf = j => (items[j] && items[j].marks) || 0;
    const gotOf = (a, j) => a ? (a.got != null ? a.got : a.correct ? mkOf(j) : 0) : 0; const got = session.results.reduce((p, a, j) => p + gotOf(a, j), 0), outOf = session.results.reduce((p, a, j) => p + (a ? mkOf(j) : 0), 0);
    const bySec = session.paper ? [...new Set(items.map(x => x.sec))].map(sec => { const idx = items.map((x, j) => x.sec === sec && session.results[j] ? j : -1).filter(j => j >= 0); return idx.length ? `<tr><td>Section ${sec}</td><td>${idx.filter(j => session.results[j].correct).length} of ${idx.length} right</td><td>${idx.reduce((p, j) => p + gotOf(session.results[j], j), 0)} / ${idx.reduce((p, j) => p + mkOf(j), 0)} marks</td></tr>` : ''; }).join('') : '';
    const byRel = ['H', 'M', 'L'].map(k => { const x = r.filter(a => relOf(BYID[a.qid]) === k); return x.length ? `<div class="card"><div class="stat">${x.filter(a => a.correct).length}/${x.length}</div><div class="small mute">${BOARD.label[k]} relevance</div></div>` : ''; }).join('');
    if (isTest) { S.tests = S.tests || []; S.tests.push({ t: session.start, title: session.title, score, n: r.length }); save(); }
    const ins = sessionInsights(r, session.start, session.title);
    app.innerHTML = `<div class="player"><h1>${session.paper ? esc(/^Past paper/.test(session.title) ? session.title.replace('Past paper: ', '') : session.title.split(':')[0]) + ': ' + got + ' of ' + outOf + ' marks' : isMock ? 'Board mock result: ' + ok + ' of ' + r.length : isTest ? 'Test result: ' + score + '%' : 'Session complete'}</h1>
      ${bySec ? `<table class="secs"><tbody>${bySec}</tbody></table>` : ''}
      ${isMock ? `<div class="stats">${byRel}</div><p class="small mute">Fix the misses on High relevance topics first. ${/^Past paper/.test(session.title) ? 'Written answers are self-marked against the CBSE value points. This is practice, not a predicted board mark.' : 'These are marks for objective questions answered on screen, not a predicted board mark.'}</p>` : ''}
      ${isTest ? `<p class="mute">${score >= 80 ? 'Strong result. These topics will now be spaced further apart.' : score >= 50 ? 'Getting there. Read the reviews below, then retake the test tomorrow.' : 'These topics need another pass. Read the reviews below before you retry.'}</p>` : ''}
      <div class="stats"><div class="card"><div class="stat">${ok}/${r.length}</div><div class="small mute">correct</div></div>
      <div class="card"><div class="stat">${solo}</div><div class="small mute">solved on your own</div></div>
      <div class="card"><div class="stat">${mins}</div><div class="small mute">minutes</div></div></div>
      ${ins.html}
      ${Object.keys(errs).length ? `<h2>What tripped you up</h2>${Object.entries(errs).sort((a, b) => b[1] - a[1]).map(([e, n]) => `<p>${esc(e)} <span class="mute">× ${n}</span></p>`).join('')}<p class="small mute">These come back with new numbers in the next few days.</p>` : '<p>No mistakes this round. Harder and mixed problems will show up next time.</p>'}
      ${missed.length ? `<h2>Review before you move on</h2>${missed.map(q => reviewCard(q)).join('')}` : ''}
      <div class="row" style="margin-top:16px"><button class="btn primary" id="home">Back to Today</button><button class="btn" id="nb">Mistake notebook</button></div></div>`;
    session = null;
    $('#home').addEventListener('click', () => nav('home'));
    $('#nb').addEventListener('click', () => nav('notebook'));
    ins.bind();
  }

  /* ---------- notebook ---------- */
  function renderNotebook() {
    const list = MIS().sort((a, b) => (a.status === 'closed') - (b.status === 'closed') || b.t - a.t);
    const open = list.filter(m => m.status !== 'closed');
    app.innerHTML = `<h1>Mistake notebook</h1>
      <p class="mute">Every miss lands here. Solve the same type twice on your own, with new numbers, to close it.</p>
      <div class="row"><button class="btn primary" id="retry" ${open.length ? '' : 'disabled'}>Retry all open (${open.length})</button></div>
      ${testChapters().length ? `<h2>Tests built from your mistakes</h2><p class="mute small">One test per chapter where you have slipped. No hints, one attempt per question, score at the end.</p>
      <div class="grid">${testChapters().map(x => `<div class="card"><h3>Ch ${chNo(x.ch)}: ${esc(CHAPTERS[x.ch])}</h3><p class="small mute">${x.n} weak topic${x.n > 1 ? 's' : ''}</p><button class="btn coral" data-test="${x.ch}">Take the test</button></div>`).join('')}</div><h2>All mistakes</h2>` : ''}
      <div class="scroll" style="margin-top:14px"><table><thead><tr><th>Question type</th><th>Likely gap</th><th>Status</th><th></th></tr></thead><tbody>
      ${list.map(m => { const q = BYID[m.qid]; if (!q) return ''; return `<tr><td>Ch ${chNo(q.ch)} · ${esc(q.topic)}<br><span class="small mute">${esc(q.skill)}, missed ${m.count}×</span></td><td>${esc(m.error || 'Needed the solution')}</td><td>${esc(m.status)}</td><td>${m.status !== 'closed' ? `<button class="btn" data-q="${esc(m.qid)}">Retry</button>` : ''}</td></tr>`; }).join('') || '<tr><td colspan="4" class="mute">No mistakes yet.</td></tr>'}
      </tbody></table></div>`;
    $('#retry').addEventListener('click', () => startSession(open.map(m => ({ id: m.qid, seed: (Math.random() * 1e9) | 0, why: 'Mistake notebook retry with new numbers.', bucket: 'notebook' })), 'Mistake notebook'));
    app.querySelectorAll('[data-test]').forEach(b => b.addEventListener('click', () => startSession(buildTest(+b.dataset.test), 'Ch ' + chNo(+b.dataset.test) + ' test', { test: true })));
    app.querySelectorAll('[data-q]').forEach(b => b.addEventListener('click', () => startSession([{ id: b.dataset.q, seed: (Math.random() * 1e9) | 0, why: 'Mistake notebook retry with new numbers.', bucket: 'notebook' }], 'Mistake notebook')));
  }

  /* ---------- progress & parent view ---------- */
  /* ---------- progress dashboard: exam tracker, radar charts, bars, summaries ---------- */
  const BAND_COL = { Secure: '#26a066', Developing: '#4f7cf0', Emerging: '#e3a52d', Gap: '#e0605e', New: '#d0d8e5', Started: '#97a3b8' };
  const subChs = sub => sub.chapters.map((n, i) => sub.base + i + 1);
  function subjectStats(sub) {
    const map = {}; for (const q of SZQ) if (subOf(q.ch) === sub) { const k = leafKey(q); map[k] = map[k] || { key: k, ch: q.ch, q }; }
    const leaves = Object.values(map).map(l => Object.assign(leafState(l.key), l));
    const seen = leaves.filter(l => l.seen), secure = seen.filter(l => l.m >= 80);
    const high = leaves.filter(l => relOf(l.q) === 'H'), highSecure = high.filter(l => l.seen && l.m >= 80);
    const score = ls => ls.length ? Math.round(ls.reduce((p, l) => p + (l.seen ? l.m : 0), 0) / ls.length) : 0;
    const A = S.attempts.filter(a => subOf(a.ch) === sub && !a.id.endsWith('f'));
    const areas = sub.areas.map(([name, chs]) => { const ls = leaves.filter(l => chs.includes(l.ch)); const tried = ls.filter(l => l.seen).length; return { name, v: score(ls), has: true, sub: tried + '/' + ls.length + ' topics', note: tried + ' of ' + ls.length + ' topics tried' }; });
    const types = sub.types.map(([name, skills]) => { const at = A.filter(a => skills.includes(a.skill)); return { name, v: at.length >= 3 ? Math.round(100 * at.filter(a => a.correct).length / at.length) : 0, n: at.length, has: at.length >= 3, sub: at.length >= 3 ? at.length + ' answers' : at.length ? 'only ' + at.length + ' so far' : 'none yet', note: at.length >= 3 ? at.length + ' answers' : 'not enough answers yet' }; });
    const chapters = subChs(sub).map(ch => { const ls = leaves.filter(l => l.ch === ch); return { ch, v: score(ls), seen: ls.filter(l => l.seen).length, total: ls.length }; });
    const ex = examFor(sub), days = ex ? Math.ceil((ex - Date.now()) / DAY) : null;
    return { sub, leaves, seen: seen.length, secure: secure.length, total: leaves.length, high: high.length, highSecure: highSecure.length, mastery: score(leaves), areas, types, chapters, A, days };
  }
  function ring(pct, big, small, col) {
    const r = 46, c = 2 * Math.PI * r, p = Math.max(0, Math.min(100, pct));
    return `<svg class="ring" viewBox="0 0 120 120" role="img" aria-label="${esc(big + ' ' + small)}"><circle cx="60" cy="60" r="${r}" fill="none" stroke="#e9edf4" stroke-width="10"/>
      <circle cx="60" cy="60" r="${r}" fill="none" stroke="${col}" stroke-width="10" stroke-linecap="round" stroke-dasharray="${(c * p / 100).toFixed(1)} ${c.toFixed(1)}" transform="rotate(-90 60 60)"/>
      <text x="60" y="60" text-anchor="middle" font-size="30" font-weight="800" fill="#16203a">${esc(big)}</text><text x="60" y="80" text-anchor="middle" font-size="11" fill="#5d6880">${esc(small)}</text></svg>`;
  }
  const pbar = (label, n, total, col) => `<div class="pbar"><div class="pbar-top"><span>${label}</span><span><b>${n}</b> of ${total}</span></div><div class="pbar-track"><i style="width:${total ? Math.round(100 * n / total) : 0}%;background:${col}"></i></div></div>`;
  function trackerCards() {
    /* All four papers, earliest exam first */
    const subs = Object.values(SUBJECTS).sort((a, b) => (examFor(a) || 9e15) - (examFor(b) || 9e15));
    return `<div class="grid four">${subs.map(sub => { const st = subjectStats(sub); const d = st.days;
      /* The ring fills as the exam approaches, over a 120 day run-in; ring and tried bar use the subject's colour */
      const col = d == null ? '#d0d8e5' : SUBCOL[sub.id];
      return `<div class="card tracker${sub === SUB ? ' cur' : ''}"><div>${ring(d == null ? 0 : 100 - Math.min(100, Math.max(0, d) / 120 * 100), d == null ? '–' : d < 0 ? 'Done' : String(d), d == null ? 'no date' : d < 0 ? '' : d === 1 ? 'day to go' : 'days to go', col)}</div>
        <div class="tracker-body"><h3>${sub.name}</h3><p class="small mute">${examDate(sub) ? 'Paper on ' + new Date(examDate(sub) + 'T00:00:00').toLocaleDateString([], { weekday: 'short', day: 'numeric', month: 'short', year: 'numeric' }) : 'Exam date not set'}</p>
        ${pbar('Topics tried', st.seen, st.total, SUBCOL[sub.id])}${pbar('Topics secure', st.secure, st.total, '#26a066')}${pbar('High relevance topics secure', st.highSecure, st.high, '#ef8a2b')}</div></div>`; }).join('')}</div>`;
  }
  /* Exam calendar: one small month grid per month from today to the last paper. Exam days carry the subject colour,
     past days fade, today is ringed. Above it, a bar splits the run-in into the gaps between papers. */
  const SUBCOL = { phy: '#2f5bea', chem: '#0b8a6b', cs: '#6d3fd8', math: '#c2410c' };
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
      months.push(`<div class="cal"><h4>${m.toLocaleDateString([], { month: 'long', year: 'numeric' })}</h4><div class="calg">${cells}</div></div>`);
    }
    const legend = ahead.map(e => `<span class="calkey" style="--c:${SUBCOL[e.sub.id]}"><i></i>${e.sub.name} · ${new Date(e.d + 'T00:00:00').toLocaleDateString([], { weekday: 'short', day: 'numeric', month: 'short' })} · <b>${dayN(e.d)}</b> days</span>`).join('');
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
        <span class="cbar-val"><b>${c.v}</b> <span class="small mute">${c.seen}/${c.total}</span></span></button>`; }).join('')}</div>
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
    out.push(`<b>This week.</b> ${f.week.length ? `Practised on ${f.days} day${f.days === 1 ? '' : 's'} (target 4), ${f.week.length} questions, ${f.weekPct}% correct.` : 'No practice in the last 7 days.'}`);
    if (f.strong.length) out.push(`<b>Strengths.</b> Strongest area: ${esc(f.areasSorted[0].name)} (${f.areasSorted[0].v}). Best topics: ${f.strong.map(l => esc(t(l)) + ' ' + l.m).join(', ')}.`);
    out.push(`<b>Weak areas.</b> Lowest area: ${esc(f.areasSorted[f.areasSorted.length - 1].name)} (${f.areasSorted[f.areasSorted.length - 1].v}).${f.weak.length ? ' Lowest topics tried: ' + f.weak.map(l => esc(t(l)) + ' ' + l.m).join(', ') + '.' : ''}${f.untouched.length ? ' Not started: ' + esc(f.untouched.slice(0, 5).join(', ')) + (f.untouched.length > 5 ? ' and ' + (f.untouched.length - 5) + ' more' : '') + '.' : ''}`);
    if (f.mockList.length) out.push(`<b>Mocks.</b> ${esc(f.mockList.join(', '))}.`);
    out.push(`<b>Next steps.</b> ${f.weakHigh.length ? 'Fix these high relevance topics first: ' + f.weakHigh.map(l => esc(t(l))).join(', ') + '. ' : ''}${f.untouched.length ? 'Start ' + esc(f.untouched[0]) + '. ' : ''}${f.days < 4 ? 'Reach 4 practice days this week.' : 'Keep the 4 day rhythm and take a chapter mock.'}`);
    return out.map(x => `<p>${x}</p>`).join('');
  }
  function aiPrompt(st) {
    const f = summaryFacts(st), t = l => l.q.topic + ' (Ch ' + chNo(l.ch) + ', board relevance ' + BOARD.label[relOf(l.q)] + ') mastery ' + l.m;
    return `Student: ${S.profile.name || 'the student'}. Subject: ${st.sub.name}, CBSE Class 12. Days to the board paper: ${st.days == null ? 'not set' : st.days}.
Topics tried: ${st.seen} of ${st.total}. Topics secure (mastery 80 or more): ${st.secure}. High relevance topics secure: ${st.highSecure} of ${st.high}.
Answers so far: ${st.A.length}, ${f.allPct}% correct. Last 7 days: ${f.week.length} answers on ${f.days} days, ${f.weekPct}% correct. Target is 4 practice days a week.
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
    return `<div class="card summary"><h3>AI summary ${ai ? `<span class="small mute">· written ${new Date(ai.t).toLocaleDateString([], { day: 'numeric', month: 'short' })} from ${ai.n} answers</span>` : ''}</h3>
      ${ai ? `<p>${tutorText(ai.text)}</p>` : `<p class="mute small">${guardian ? 'Not written yet. It appears here after the student opens the Progress page on a device where the AI tutor is on.' : can ? (st.A.length >= 10 ? 'Not written yet.' : 'Available after 10 answers in this subject.') : 'Needs the AI tutor to be on for this device (see Settings below).'}</p>`}
      ${can && st.A.length >= 10 ? `<p class="row"><button class="btn" id="ai-go">${ai ? 'Update AI summary' : 'Write AI summary'}</button><span class="small mute" id="ai-status"></span></p>` : '<span id="ai-status"></span>'}
      <p class="small mute">Written by the AI tutor from the figures on this page only. It refreshes about once a week and counts as one tutor question.</p></div>`;
  }
  function dashboard() {
    const st = subjectStats(SUB), col = { phy: '#2f5bea', chem: '#0b8a6b', cs: '#6d3fd8', math: '#c2410c' }[SUB.id];
    return `<h2>Exam countdown</h2>${trackerCards()}${examCalendar()}
      <h2>Board score estimate</h2>
      <div class="grid four">${Object.values(SUBJECTS).sort((a, b) => (examFor(a) || 9e15) - (examFor(b) || 9e15)).map(sub => estimateCard(sub, true)).join('')}</div>
      <p class="small mute">An estimate, not a promise. Theory comes from how well each chapter's topics are known, weighted by the chapter's board marks, pulled towards recent paper and mock scores. The low end counts untried topics as zero; the high end assumes they go as well as the tried ones. Internal marks (practicals, or internal assessment in Maths) count as full marks unless changed in Settings below. Written answers count as self-marked against the CBSE value points.</p>
      <div style="margin-top:16px">${estimateTrend(SUB)}</div>
      <h2>Practice rating, streak and badges</h2>
      <div class="grid four">${Object.values(SUBJECTS).sort((a, b) => (examFor(a) || 9e15) - (examFor(b) || 9e15)).map(sub => ratingCard(sub, true)).join('')}</div>
      <div class="grid two" style="margin-top:16px">${challengeCard()}${badgeShelf()}</div>
      <p class="small mute">The rating works like a chess rating: each answer is a game against the question. A clean solve of a hard question raises it most; a wrong answer to an easy one lowers it most. Practice levels: ${LEVELS.map(l => l[1] + (l[0] ? ' from ' + l[0] : ' below ' + LEVELS[1][0])).join(', ')}. The levels describe practice against the app's questions, not readiness for the board exam; see the board score estimate for that.</p>
      <h2>Strengths and weak areas: ${SUB.name}</h2>
      <div class="grid two"><div class="card"><h3>By area of the syllabus</h3>${radar(st.areas, col, '')}<p class="small mute">Mastery score from 0 to 100 across every topic in the area, with how many topics have been tried. Untried topics count as zero, so the shape grows as the syllabus is covered.</p></div>
        <div class="card"><h3>By type of question</h3>${radar(st.types, '#ef8a2b')}<p class="small mute">Share of correct answers for each type of question, from 0 to 100%. A type needs 3 answers before it counts; until every type has 3, the figures are shown as bars.</p></div></div>
      <h2>Summary</h2>
      <div class="grid two"><div class="card summary"><h3>Progress so far</h3>${autoSummary(st)}</div>${aiSummaryCard(st)}</div>
      <h2>Chapter progress</h2><div class="card">${chapterBars(st)}</div>
      <h2>Last 14 days</h2><div class="card">${activityChart(st.A)}</div>`;
  }
  function bindDashboard() {
    app.querySelectorAll('.cbar').forEach(b => b.addEventListener('click', () => { view = 'chapters'; renderChapter(+b.dataset.ch); window.scrollTo(0, 0); }));
    const go = $('#ai-go'); if (go) go.addEventListener('click', () => makeAiSummary(SUB));
    /* Weekly refresh for the guardian view: only with a key, online, and enough new answers to say something new */
    const st = subjectStats(SUB), ai = (S.ai || {})[SUB.id];
    if (!guardian && TUTOR && TUTOR.hasKey() && navigator.onLine !== false && st.A.length >= 20 && (!ai || (Date.now() - ai.t > 7 * DAY && st.A.length - ai.n >= 15))) makeAiSummary(SUB, true);
  }

  function renderProgress() {
    const A = AT().filter(a => !a.id.endsWith('f')), now = Date.now();
    const pct = arr => arr.length ? Math.round(100 * arr.filter(a => a.correct).length / arr.length) + '%' : '–';
    const bySkill = {}; A.forEach(a => (bySkill[a.skill] = bySkill[a.skill] || []).push(a));
    const errs = {}; A.filter(a => a.error).forEach(a => errs[a.error] = (errs[a.error] || 0) + 1);
    /* Retention: first attempt on a leaf made 7+ / 30+ days after its previous success */
    const ret = gap => { const out = []; const last = {}; for (const a of A) { if (last[a.leaf] && (a.t - last[a.leaf]) >= gap * DAY) out.push(a); if (a.correct) last[a.leaf] = a.t; } return out; };
    const r7 = ret(7), r30 = ret(30);
    const week = A.filter(a => now - a.t < 7 * DAY);
    const mins = Math.round(week.reduce((s, a) => s + Math.min(a.ms || 0, 10 * 60000), 0) / 60000);
    const leaves = LEAVES.map(l => Object.assign(leafState(l.key), { l })).filter(s => s.seen);
    const strong = leaves.slice().sort((a, b) => b.m - a.m).slice(0, 3), weakest = leaves.slice().sort((a, b) => a.m - b.m).slice(0, 3);
    const due = LEAVES.filter(l => S.srs[l.key] && S.srs[l.key].due < now + 3 * DAY).length;
    const solo = A.length ? Math.round(100 * A.filter(SZ.independent).length / A.length) : 0;
    const hintDep = A.length ? Math.round(100 * A.filter(a => a.hints || a.solutionViewed).length / A.length) : 0;
    const report = `${BRAND} weekly report for ${S.profile.name}, ${SUB.name}, ${new Date().toDateString()}
Practice this week: ${new Set(week.map(a => new Date(a.t).toDateString())).size} days, ${mins} minutes, ${week.length} questions (${pct(week)} correct).
Solved without help: ${solo}%. Hint dependency: ${hintDep}%.
Retention after 7 days: ${pct(r7)} (${r7.length} checks). After 30 days: ${pct(r30)} (${r30.length} checks).
Strongest: ${strong.map(s => s.l.topic + ' (' + s.l.skill + ') ' + s.m).join(', ') || 'none yet'}.
Weakest: ${weakest.map(s => s.l.topic + ' (' + s.l.skill + ') ' + s.m).join(', ') || 'none yet'}.
Most frequent mistake: ${Object.entries(errs).sort((a, b) => b[1] - a[1]).slice(0, 1).map(e => e[0] + ' (' + e[1] + ')').join('') || 'none yet'}.
Revisions due in the next 3 days: ${due}.
Actions: 1) Practise on 4+ days this week. 2) Focus on ${weakest[0] ? weakest[0].l.topic : 'any new chapter'}. 3) Clear the open mistakes in the notebook.
Mastery scores are practice indicators, not predicted board marks.`;
    app.innerHTML = `<h1>Progress: ${SUB.name}</h1>
      <p class="mute">Mastery uses solo solves, recall after a gap and unfamiliar problems. Lots of easy questions do not raise it. These are practice indicators, not predicted board marks.</p>
      ${dashboard()}
      <h2>Key figures</h2>
      <div class="stats">
        <div class="card"><div class="stat">${A.length}</div><div class="small mute">questions attempted</div></div>
        <div class="card"><div class="stat">${solo}%</div><div class="small mute">solved without help</div></div>
        <div class="card"><div class="stat">${hintDep}%</div><div class="small mute">needed a hint</div></div>
        <div class="card"><div class="stat">${pct(r7)}</div><div class="small mute">retention after 7 days</div></div>
        <div class="card"><div class="stat">${pct(r30)}</div><div class="small mute">retention after 30 days</div></div>
        <div class="card"><div class="stat">${mins}</div><div class="small mute">minutes this week</div></div>
      </div>
      <h2>Chapter heatmap</h2>${heatmap()}
      <h2>Accuracy by skill</h2>
      <div class="scroll"><table><thead><tr><th>Skill</th><th>Attempts</th><th>Correct</th></tr></thead><tbody>
      ${Object.entries(bySkill).map(([k, v]) => `<tr><td>${esc(k)}</td><td>${v.length}</td><td>${pct(v)}</td></tr>`).join('') || '<tr><td colspan="3" class="mute">No attempts yet.</td></tr>'}</tbody></table></div>
      <h2>Most frequent mistakes</h2>
      ${Object.entries(errs).sort((a, b) => b[1] - a[1]).slice(0, 6).map(([e, n]) => `<p>${esc(e)} <span class="mute">× ${n}</span></p>`).join('') || '<p class="mute">None yet.</p>'}
      <h2>Weekly report for parents</h2>
      <pre class="card small" style="white-space:pre-wrap">${esc(report)}</pre>
      <div class="row"><button class="btn" id="copy">Copy report</button></div>
      <h2>Adaptive practice</h2>
      <div class="card" id="adaptset">${adaptSettings()}</div>
      <h2>Study record</h2>
      ${studyRecord()}
      <h2>Settings and backup</h2>
      <div class="card">
        <h3>Account and sync</h3>
        <div id="syncbox">${syncBox()}</div>
        <div id="tutorset">${tutorSettings()}</div>
        <h3 style="margin-top:18px">Backup file</h3>
        <p class="small mute">A backup file is a second safety net and works without an account. Importing merges both histories without losing anything.</p>
        <div class="row"><button class="btn primary" id="exp">Export backup</button><label class="btn" for="imp">Import backup</label><input type="file" id="imp" accept="application/json,.json" hidden></div>
        <p style="margin-top:14px"><label>${SUB.name} exam date <input type="date" id="exam" value="${esc(examDate(SUB) || '')}"></label></p>
        <p style="margin-bottom:4px"><b>Practical and internal marks</b> <span class="small mute">· used by the board score estimate. Full marks unless you change them.</span></p>
        <div class="row inmks">${Object.values(SUBJECTS).map(sub => `<label class="small">${esc(sub.name)} ${sub.id === 'math' ? 'internal' : 'practical'} <input type="number" class="inmk" data-sub="${sub.id}" min="0" max="${100 - sub.total}" step="1" value="${internalOf(sub)}" style="width:76px"> / ${100 - sub.total}</label>`).join('')}</div>
        <p><label>Theme <select id="theme"><option value="auto">Match this device</option><option value="light">Light</option><option value="dark">Dark</option></select></label> <span class="small mute">Saved on this device.</span></p>
      </div>`;
    bindHeat(); bindDashboard(); bindChallenge();
    $('#copy').addEventListener('click', () => navigator.clipboard.writeText(report).then(() => toast('Report copied'), () => toast('Copy failed: select the text instead')));
    bindSync(); bindTutorSettings(); bindAdapt();
    $('#csv').addEventListener('click', exportCSV);
    $('#exp').addEventListener('click', exportFile);
    $('#imp').addEventListener('change', importFile);
    $('#exam').addEventListener('change', e => { S.profile[SUB.examKey] = e.target.value; save(); toast('Exam date saved'); });
    app.querySelectorAll('.inmk').forEach(i => i.addEventListener('change', e => { const sub = SUBJECTS[i.dataset.sub]; S.profile.internal = Object.assign({}, S.profile.internal, { [sub.id]: Math.max(0, Math.min(100 - sub.total, Math.round(+e.target.value || 0))) }); save(); toast(`Saved: ${sub.name} ${internalOf(sub)} of ${100 - sub.total}`); }));
    $('#theme').value = localStorage.getItem('sz-theme') || 'auto';
    $('#theme').addEventListener('change', e => { localStorage.setItem('sz-theme', e.target.value); applyTheme(); themeButton(); toast('Theme saved on this device'); });
  }

  /* ---------- adaptive settings (guardians edit, the student sees them) ---------- */
  const WEAK_TEXT = { off: 'Off: every topic comes up at its normal rate', normal: 'Normal: missed topics come up about 1.7 times as often', strong: 'Strong: missed topics come up about 2.6 times as often, and more of each session goes to weak spots' };
  function adaptSettings() {
    const when = ADAPT.at ? ' Last changed ' + new Date(ADAPT.at).toLocaleDateString([], { day: 'numeric', month: 'short', year: 'numeric' }) + '.' : '';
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
    const changed = JSON.stringify(n) !== JSON.stringify(ADAPT);
    ADAPT = n; try { localStorage.setItem(ADAPT_KEY, JSON.stringify(ADAPT)); } catch (e) {}
    if (changed && $('#adaptset') && !document.activeElement.closest('#adaptset')) { $('#adaptset').innerHTML = adaptSettings(); bindAdapt(); }
  }
  function bindAdapt() {
    const b = $('#ad-save'); if (!b) return;
    $('#ad-weak').addEventListener('change', e => { $('#ad-note').textContent = WEAK_TEXT[e.target.value]; });
    b.addEventListener('click', async () => {
      const o = { weak: $('#ad-weak').value, ease: +$('#ad-ease').value };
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
      const at = S.attempts.filter(a => subOf(a.ch).id === sub.id && a.skill !== 'selection');
      const t = at.reduce((x, a) => x + msOf(a), 0), ok = at.filter(a => a.correct).length, own = at.filter(a => SZ.independent(a)).length;
      return `<tr><td>${esc(sub.name)}</td><td>${at.length}</td><td>${at.length ? Math.round(100 * ok / at.length) + '%' : '-'}</td><td>${at.length ? Math.round(100 * own / at.length) + '%' : '-'}</td><td>${hm(t)}</td><td>${at.length ? Math.round(t / at.length / 1000) + ' s' : '-'}</td></tr>`;
    }).join('');
    return `<div class="card"><p class="small mute">Every answer is saved with the time taken, tries, hints used and marks, and syncs to the account. Download the full log as a spreadsheet to study strengths and weaknesses, now or after the boards.</p>
      <div class="scroll"><table><thead><tr><th>Subject</th><th>Questions</th><th>Right</th><th>Right on his own</th><th>Time</th><th>Per question</th></tr></thead><tbody>${rows}</tbody></table></div>
      <div class="row"><button class="btn" id="csv">Download study record (CSV)</button></div></div>`;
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
    const el = document.createElement('a'); el.href = url; el.download = 'station-zero-study-record-' + new Date().toISOString().slice(0, 10) + '.csv'; el.click();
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
    return `<div class="tutor"><p class="small"><b>AI tutor</b> <span class="mute">${esc(intro || 'Explains in different words. It does not mark your answers.')}</span></p>
      <div id="t-log" aria-live="polite"></div>
      <div class="row" id="t-quick"></div>
      <form id="t-form" class="row"><input type="text" id="t-in" maxlength="500" placeholder="Ask a doubt about this" aria-label="Ask the tutor a doubt"><button class="btn" type="submit">Ask</button></form></div>`;
  }
  /* context(): text describing what the student is looking at. quick: label of a one-tap first question, or ''. */
  function bindTutor(context, quick, sub) {
    const form = $('#t-form'); if (!form) return;
    const log = $('#t-log'), msgs = [];
    const send = async text => {
      if (form.dataset.busy) return; form.dataset.busy = '1';
      $('#t-quick').innerHTML = '';
      log.insertAdjacentHTML('beforeend', `<p class="t-me">${esc(text)}</p><p class="t-ai mute" id="t-wait">Thinking…</p>`);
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
    return `<h3 style="margin-top:18px">AI tutor</h3>
      ${TUTOR.hasKey() ? `<p class="small">The tutor is on for this device. <span class="mute">Used today: ${TUTOR.usedToday()} of ${TUTOR.limit} questions. This month: $${TUTOR.spent().toFixed(2)} of the $${TUTOR.budget} budget, counted across your signed-in devices.</span></p>${TUTOR.fromCloud() ? '<p class="small mute">Set up through your Google sign-in by the account owner.</p>' : '<div class="row"><button class="btn" id="t-off">Remove the key from this device</button></div>'}`
        : `<p class="small mute">Optional, set up by a parent or guardian. Paste a Claude API key to switch on "Explain my mistake" and the doubt box. The key is stored in this browser only: it is not in the backup file and not in the app's code. If the account owner has set the tutor up for your Google account, just sign in above and it switches on by itself.</p>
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
    if (!SYNC.user) return `<p class="small mute">Sign in with Google so progress is saved to your account as well as this device. It then follows you between the Windows PC and the iPhone, and survives a lost or reset device.</p>
      <div class="row"><button class="btn primary" id="g-in">Sign in with Google</button></div>`;
    const last = SYNC.lastSync();
    return `<p class="small">Signed in as <b>${esc(SYNC.user.email || '')}</b></p>
      <p class="small mute">${esc(SYNC_TEXT[SYNC.status] || '')}${last ? ' · last synced ' + new Date(last).toLocaleString([], { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' }) : ''}</p>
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
      onGuardian: (state, at) => { const first = !guardian; guardian = true; guardianAt = at; S = Object.assign(blank(), state || {}); if (first || view === 'setup') view = 'progress'; LEAVES = allLeaves(); session = null; render(); },
      setAdapt,
      setTutorKey: k => { if (TUTOR && TUTOR.setCloudKey(k)) { if (TUTOR.hasKey()) toast('AI tutor is ready on this device'); if ($('#tutorset')) { $('#tutorset').innerHTML = tutorSettings(); bindTutorSettings(); } } },
      onStatus: () => {
        syncChip();
        const box = $('#syncbox'); if (box) { box.innerHTML = syncBox(); bindSync(); }
        if ((view === 'home' && $('#g-in1') && SYNC.user) || $('#g-in0')) render();
      },
      /* New history arrived from another device: refresh the screen unless a question is on screen */
      onMerged: n => { toast(`Synced ${n} attempts from your other device`); if (view !== 'play') render(); }
    });
    $('#sync-chip').addEventListener('click', () => { if (SYNC.user) nav('progress'); else SYNC.signIn(); });
    syncChip();
  }

  function exportFile() {
    const blob = new Blob([JSON.stringify(S)], { type: 'application/json' });
    const name = `station-zero-${(S.profile.name || 'backup').replace(/\W+/g, '-').toLowerCase()}-${new Date().toISOString().slice(0, 10)}.json`;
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
      save(); toast(`Imported ${added} new attempts`); nav('home');
    }).catch(() => toast('That file is not a ' + BRAND + ' backup'));
  }

  /* Offline support */
  if ('serviceWorker' in navigator && location.protocol === 'https:') navigator.serviceWorker.register('sw.js').catch(() => {});
  render();
}
