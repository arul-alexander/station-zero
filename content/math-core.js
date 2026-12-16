/* Maths (CBSE 041, 2026-27). Chapters use numbers 301 to 313. Runtime helpers for the generated files
   math-1.js (301 to 304), math-2.js (305 to 309) and math-3.js (310 to 313). Text carries LaTeX between \( \),
   typeset by mathtex.js. Every variant was built and checked with SymPy by tools/mathgen/build.py. */
(function (root) {
  const Q = root.SZQ = root.SZQ || [], R = root.SZR = root.SZR || {};
  /* Fractions and integrals at full size inside questions and options */
  const D = s => String(s).replace(/\\\(/g, '\\(\\displaystyle ');
  const topic = (ch, leaf) => (R[ch + ':' + leaf] || {}).title || leaf;
  /* Assertion and reason: option (d) in the Maths board paper is "A is false, but R is true" */
  const AR = ['Both A and R are true, and R is the correct explanation of A', 'Both A and R are true, but R is not the correct explanation of A', 'A is true, but R is false', 'A is false, but R is true'];
  const ARMC = ['Takes the reason as the explanation without checking the link', 'Misses that the reason explains the assertion', 'Judges one of the two statements wrongly', 'Judges one of the two statements wrongly'];
  root.SZMATH = {
    note(ch, leaf, title, idea, f, trap, hook) { R[ch + ':' + leaf] = { title, idea, f, trap, hook }; },
    /* vars: [question, right, wrong, wrong, wrong, solution, hint?] */
    mcq(id, ch, leaf, skill, diff, mc, hint, vars) {
      Q.push({ id, ch, topic: topic(ch, leaf), leaf, skill, diff, gen: r => { const v = r.pick(vars);
        return { text: D(v[0]), opts: [{ t: D(v[1]), ok: true }, { t: D(v[2]), mc }, { t: D(v[3]), mc }, { t: D(v[4]), mc }], hints: [v[6] || hint], sol: D(v[5]) }; } });
    },
    /* vars: [question, answer as a number, exact answer to show, solution]. Typed answers accept fractions such as 3/4. */
    num(id, ch, leaf, skill, diff, fopts, hint, vars) {
      Q.push({ id, ch, topic: topic(ch, leaf), leaf, skill, diff, gen: r => { const v = r.pick(vars);
        return { text: D(v[0]), ans: v[1], show: D(v[2]), unit: 'none', units: ['none'], tol: 0.002, fopts, hints: [hint], sol: D(v[3]) }; } });
    },
    ar(id, ch, leaf, A, Rs, ans, why) {
      const right = 'abcd'.indexOf(ans);
      const v = { fixed: true, text: `<b>Assertion (A):</b> ${A}<br><b>Reason (R):</b> ${Rs}<br><span class="small mute">Choose the correct option.</span>`,
        opts: AR.map((t, i) => i === right ? { t: `(${'abcd'[i]}) ${t}`, ok: true } : { t: `(${'abcd'[i]}) ${t}`, mc: ARMC[i] }),
        hints: ['Decide first whether each statement is true on its own. Only then ask whether R is the reason for A.'], sol: `Answer (${ans}). ${why}` };
      Q.push({ id, ch, topic: topic(ch, leaf), leaf, skill: 'assertion', diff: 2, ar: true, gen: () => v });
    }
  };
})(typeof window !== 'undefined' ? window : globalThis);
