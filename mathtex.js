/* Maths typesetting. Question and note text carries LaTeX between \( \) (inline) and \[ \] (display).
   KaTeX (vendor/katex, MIT licence) is loaded only when such text first appears on screen, then every
   change to the page is typeset as it happens. Works offline: the service worker caches the files. */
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
  const OPTS = { delimiters: [{ left: '\\[', right: '\\]', display: true }, { left: '\\(', right: '\\)', display: false }], throwOnError: false, output: 'html', ignoredClasses: ['nomath'] };
  let queued = false;
  function typeset() {
    queued = false;
    if (!has(document.body)) return;
    load(() => { obs.disconnect(); try { window.renderMathInElement(document.body, OPTS); } finally { obs.observe(document.body, { childList: true, subtree: true, characterData: true }); } });
  }
  const obs = new MutationObserver(() => { if (!queued) { queued = true; requestAnimationFrame(typeset); } });
  const start = () => { obs.observe(document.body, { childList: true, subtree: true, characterData: true }); typeset(); };
  if (document.body) start(); else document.addEventListener('DOMContentLoaded', start);
  window.SZTeX = { typeset, ready: () => state === 2 };
})();
