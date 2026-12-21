/* Maths typesetting. Question and note text carries LaTeX between \( \) (inline) and \[ \] (display).
   KaTeX (vendor/katex, MIT licence) is loaded only when such text first appears on screen, then every
   change to the page is typeset as it happens. MathML goes along for screen readers. Works offline: the service worker caches the files. */
(function () {
  let state = 0; const waiting = [];
  const has = el => /\\\(|\\\[/.test(el.textContent || '');
  function load(done) {
    if (state === 2) return done();
    waiting.push(done); if (state === 1) return; state = 1;
    const css = document.createElement('link'); css.rel = 'stylesheet'; css.href = 'vendor/katex/katex.min.css'; document.head.appendChild(css);
    const add = (src, next) => { const s = document.createElement('script'); s.src = src; s.onload = next; s.onerror = () => { state = 0; }; document.head.appendChild(s); };
    add('vendor/katex/katex.min.js', () => add('vendor/katex/auto-render.min.js', () => { state = 2; waiting.splice(0).forEach(f => f()); }));
  }
  const OPTS = { delimiters: [{ left: '\\[', right: '\\]', display: true }, { left: '\\(', right: '\\)', display: false }], throwOnError: false, output: 'htmlAndMathml', ignoredClasses: ['nomath'] };
  let queued = false;
  function typeset() {
    queued = false;
    if (!has(document.body)) return;
    load(() => { obs.disconnect(); try { window.renderMathInElement(document.body, OPTS); } finally { obs.observe(document.body, { childList: true, subtree: true, characterData: true }); } });
  }
  const obs = new MutationObserver(() => { if (!queued) { queued = true; requestAnimationFrame(typeset); } });
  const start = () => { obs.observe(document.body, { childList: true, subtree: true, characterData: true }); typeset(); };
  if (document.body) start(); else document.addEventListener('DOMContentLoaded', start);
  /* Formula in words, for controls whose content a screen reader reads as one label (an option holding a formula) */
  function say(n) {
    if (n.nodeType === 3) return n.data.trim();
    const t = (n.tagName || '').toLowerCase(), k = [...n.childNodes].filter(x => x.nodeType === 3 || !/^(annotation)$/i.test(x.tagName || '')), one = i => k[i] ? say(k[i]) : '';
    if (n.classList && n.classList.contains('katex-html')) return '';
    if (t === 'mfrac') return `${one(0)} over ${one(1)}`;
    if (t === 'msup') return `${one(0)} to the power ${one(1)}`;
    if (t === 'msub') return `${one(0)} sub ${one(1)}`;
    if (t === 'msubsup') return `${one(0)} from ${one(1)} to ${one(2)}`;
    if (t === 'msqrt') return 'square root of ' + k.map(say).join(' ');
    if (t === 'mroot') return `root ${one(1)} of ${one(0)}`;
    if (t === 'mtr') return k.map(say).join(', ') + ';';
    return k.map(say).filter(Boolean).join(' ');
  }
  window.SZTeX = { typeset, say, ready: () => state === 2 };
})();
