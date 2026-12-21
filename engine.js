/* Board Ready 12 revision engine: mastery scoring, spaced repetition, session composer.
   Plain JS, no dependencies. Works in the browser (window.SZ) and in Node (module.exports). */
(function (root) {
  'use strict';

  const CFG = {
    halfLifeDays: 14,
    evidenceK: 3,
    prior: 0.30,
    hint: [1.0, 0.8, 0.6],          // hints used 0,1,2+ ; solution viewed -> solutionFactor
    solutionFactor: 0.3,
    attempt: [1.0, 0.6, 0.3],       // first, second, third+
    guessFactor: 0.5,
    diffWeight: [0, 0.6, 0.8, 1.0, 1.2, 1.4],
    noveltyFactor: 1.25,
    delayFactor: 1.3,
    delayGapDays: 3,
    secureMin: 80,
    secureCap: 79,
    gateIndependent: 3,
    repeatErrorCap: 60,
    ceilBase: 40, ceilStep: 15,
    ladderDays: [10 / 1440, 1, 3, 7, 14, 30, 60],
    easeMin: 0.7, easeMax: 1.3,
    mix: { weak: 0.35, review: 0.25, fresh: 0.20, mixed: 0.10, stretch: 0.10 }
  };

  const DAY = 86400000;
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

  function attemptX(a) {
    const c = a.correct ? 1 : (a.partial || 0);
    const h = a.solutionViewed ? CFG.solutionFactor : CFG.hint[Math.min(a.hints || 0, 2)];
    const at = CFG.attempt[Math.min((a.tries || 1) - 1, 2)];
    const g = a.guess ? CFG.guessFactor : 1;
    return c * h * at * g;
  }

  function independent(a) { return a.correct && !a.hints && !a.solutionViewed && (a.tries || 1) === 1; }

  /* attempts: array for one leaf, oldest first. Each: {t (ms), correct, partial, hints, solutionViewed,
     tries, guess, diff (1-5), novel, qid, error}. now in ms. */
  function mastery(attempts, now, prior) {
    const M0 = prior == null ? CFG.prior : prior;
    if (!attempts.length) return { m: Math.round(M0 * 100), band: band(M0 * 100), n: 0, why: 'No attempts yet' };
    let sw = 0, swx = 0, lastSuccess = null, indep = 0, delayed = false, novel = false, maxLevel = 0;
    const qids = new Set();
    for (const a of attempts) {
      const ageDays = Math.max(0, (now - a.t) / DAY);
      let r = 1;
      if (a.correct && lastSuccess != null && (a.t - lastSuccess) / DAY >= CFG.delayGapDays) { r = CFG.delayFactor; delayed = true; }
      const u = a.novel ? CFG.noveltyFactor : 1;
      const w = CFG.diffWeight[a.diff || 3] * Math.pow(0.5, ageDays / CFG.halfLifeDays) * u * r;
      const x = attemptX(a);
      sw += w; swx += w * x;
      if (a.correct) {
        lastSuccess = a.t;
        if (!a.solutionViewed) maxLevel = Math.max(maxLevel, a.diff || 3);
        if (independent(a)) { indep++; if (a.novel) novel = true; }
      }
      qids.add(a.qid || Math.random());
    }
    const P = sw ? swx / sw : 0;
    const n = qids.size;
    const E = 1 - Math.exp(-n / CFG.evidenceK);
    let m = 100 * (E * P + (1 - E) * M0);
    const raw = m;
    const why = [];
    const ceil = CFG.ceilBase + CFG.ceilStep * maxLevel;
    if (m > ceil) { m = ceil; why.push('hardest level solved is ' + maxLevel); }
    const gates = indep >= CFG.gateIndependent && delayed && novel;
    if (m >= CFG.secureMin && !gates) {
      m = CFG.secureCap;
      if (indep < CFG.gateIndependent) why.push(indep + ' of ' + CFG.gateIndependent + ' solo solves needed');
      if (!delayed) why.push('no recall after a gap yet');
      if (!novel) why.push('no unfamiliar problem yet');
    }
    const last5 = attempts.slice(-5).filter(a => !a.correct && a.error).map(a => a.error);
    const rep = last5.find((e, i) => last5.indexOf(e) !== i);
    if (rep && m > CFG.repeatErrorCap) { m = CFG.repeatErrorCap; why.push('same mistake repeated: ' + rep); }
    if (!why.length) why.push(indep + (indep === 1 ? ' solo solve, ' : ' solo solves, ') + (delayed ? 'recalled after a gap' : 'no gap recall yet'));
    return { m: Math.round(m), raw: Math.round(raw), P, E, n, indep, delayed, novel, maxLevel, band: band(m), why: why.join('; ') };
  }

  function band(m) { return m >= 80 ? 'Secure' : m >= 60 ? 'Developing' : m >= 40 ? 'Emerging' : 'Gap'; }

  /* Spaced repetition state per leaf: {step, ease, due} */
  function srsUpdate(s, a, now, examDate) {
    s = Object.assign({ step: 0, ease: 1.0, due: now }, s || {});
    const overdue = now > s.due + DAY;
    if (!a.correct) { s.step = Math.max(0, s.step - 2); s.ease = clamp(s.ease - 0.10, CFG.easeMin, CFG.easeMax); }
    else if (independent(a) && !a.lowConfidence) {
      s.step = Math.min(CFG.ladderDays.length - 1, s.step + 1);
      s.ease = clamp(s.ease + (overdue ? 0.10 : 0.05), CFG.easeMin, CFG.easeMax);
    }
    let days = CFG.ladderDays[s.step] * (s.step === 0 ? 1 : s.ease);
    if (examDate) {
      const toExam = (examDate - now) / DAY;
      if (toExam > 0) days = Math.min(days, Math.max(CFG.ladderDays[0], toExam / 3));
    }
    s.due = now + days * DAY;
    return s;
  }

  /* Error diagnosis for numerical answers. expected, given: numbers; formulaOk: bool|null */
  function diagnose(q, given, ans) {
    if (q.formulaPicked === false) return { error: q.formulaRecallWeak ? 'Formula forgotten' : 'Wrong formula chosen', conf: 'Likely' };
    if (ans.unitWrong) return { error: 'Unit error', conf: 'Likely' };
    const e = ans.expected, g = given;
    if (!isFinite(g)) return { error: null, conf: 'None' };
    if (e !== 0 && g !== 0) {
      if (Math.abs(g + e) <= Math.abs(e) * ans.tol) return { error: 'Sign convention', conf: 'Likely' };
      const ratio = Math.abs(g / e), lg = Math.log10(ratio);
      if (Math.abs(lg - Math.round(lg)) < 0.01 && Math.round(lg) !== 0) return { error: 'Powers of 10 or unit prefix', conf: 'Likely' };
      if (Math.abs(ratio - 2) < 0.02 || Math.abs(ratio - 0.5) < 0.01 || Math.abs(ratio - 4) < 0.04 || Math.abs(ratio - 0.25) < 0.005) return { error: 'Factor slip (square, half or double)', conf: 'Possible' };
    }
    return { error: 'Calculation error', conf: 'Possible' };
  }

  /* Parse a number typed by a student: 2.5e-3, 2.5x10^-3, 2.5*10^-3, 2.5 × 10^-3, 2.5×10-3, 2.5×10⁻³, 100, 3/4.
     A bare whole number is always read as written: 100 is one hundred. Only 10^3, 10-3 and 10⁻³ mean a power of ten. */
  const SUPS = { '⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9', '⁻': '-', '⁺': '+' };
  function parseNum(s) {
    if (s == null) return NaN;
    s = String(s).trim().replace(/[⁻⁺⁰¹²³⁴-⁹]+/g, m => '^' + [...m].map(c => SUPS[c]).join('')).replace(/\s+/g, '').replace(/[×xX*]/g, '*').replace(/[−–]/g, '-').replace(/,/g, '');
    if (/^[+-]?(\d+\.?\d*|\.\d+)(e[+-]?\d+)?$/i.test(s)) return parseFloat(s);
    let m = s.match(/^([+-]?\d*\.?\d+)\*(10+)$/);
    if (m) return parseFloat(m[1]) * parseFloat(m[2]);
    m = s.match(/^([+-]?\d*\.?\d+)\*10\^?\(?([+-]?\d+)\)?$/);
    if (m) return parseFloat(m[1]) * Math.pow(10, parseInt(m[2], 10));
    m = s.match(/^([+-]?)10(?:\^\(?([+-]?\d+)\)?|([+-]\d+))$/);
    if (m) return (m[1] === '-' ? -1 : 1) * Math.pow(10, parseInt(m[2] || m[3], 10));
    /* Fractions for Maths answers: 3/4, -5/2, 1.5/3 */
    m = s.match(/^([+-]?(?:\d+\.?\d*|\.\d+))\/([+-]?(?:\d+\.?\d*|\.\d+))$/);
    if (m && parseFloat(m[2]) !== 0) return parseFloat(m[1]) / parseFloat(m[2]);
    return NaN;
  }

  function close(g, e, tol) {
    if (!isFinite(g)) return false;
    if (e === 0) return Math.abs(g) < 1e-12;
    return Math.abs(g - e) <= Math.abs(e) * tol;
  }

  /* Seeded RNG (mulberry32) so a variant can be regenerated from its seed */
  function rng(seed) {
    let a = seed >>> 0;
    const f = () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
    f.pick = arr => arr[Math.floor(f() * arr.length)];
    f.int = (lo, hi) => lo + Math.floor(f() * (hi - lo + 1));
    f.step = (lo, hi, st) => +(lo + st * Math.floor(f() * (Math.round((hi - lo) / st) + 1))).toFixed(6);
    f.shuffle = arr => { const b = arr.slice(); for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(f() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; } return b; };
    return f;
  }

  /* Review priority, 0..1 */
  function priority(leaf, now) {
    const O = leaf.srs ? clamp((now - leaf.srs.due) / Math.max(DAY, (leaf.srs.due - (leaf.lastT || leaf.srs.due)) || DAY), 0, 1) : 0;
    const M = leaf.m / 100;
    const Q = leaf.centrality || 0;
    const X = leaf.examWeight || 0;
    const R = leaf.recurrence || 0;
    return 0.35 * O + 0.25 * (1 - M) + 0.15 * Q + 0.15 * X + 0.10 * R;
  }

  /* Session mix, shifted by rules in the design doc */
  function sessionMix(overdueShare, daysToExam) {
    const m = Object.assign({}, CFG.mix);
    if (overdueShare > 0.40) { const d = 0.45 - m.review; m.review = 0.45; m.fresh = Math.max(0, m.fresh - d); }
    if (daysToExam != null && daysToExam <= 21) { const d = m.fresh - 0.05; m.fresh = 0.05; m.mixed += d; }
    return m;
  }

  function fmt(x, sig) {
    sig = sig || 3;
    if (x === 0) return '0';
    x = +x.toPrecision(12); /* drop floating point noise, so 1124.9999999999998 shows as 1130, not 1120 */
    const ax = Math.abs(x);
    if (ax >= 1e-3 && ax < 1e5) return String(+x.toPrecision(sig));
    const e = Math.floor(Math.log10(ax));
    const mant = +(x / Math.pow(10, e)).toPrecision(sig);
    return mant + ' × 10^' + e;
  }

  const api = { CFG, mastery, band, srsUpdate, diagnose, parseNum, close, rng, priority, sessionMix, attemptX, independent, fmt, DAY };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.SZ = api;
})(typeof window !== 'undefined' ? window : this);
