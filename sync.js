/* Board Ready 12 cloud sync.
   Progress always lives on the device first (localStorage). When the student signs in with Google,
   the same progress is merged with a private copy in Firestore, so nothing is lost if a device breaks.
   The database rules allow one approved account only. The values in CONFIG identify the Firebase
   project and are public by design; they grant no access on their own. */
(function (root) {
  const CONFIG = {
    apiKey: 'AIzaSyD5IvTIvddAaGqumlFF9vcOh04O8ch1C84',
    authDomain: 'station-zero-c4c3a.firebaseapp.com',
    projectId: 'station-zero-c4c3a',
    appId: '1:51547158732:web:f1957cd42a48702e276a69'
  };
  const DOCS = 'https://firestore.googleapis.com/v1/projects/' + CONFIG.projectId + '/databases/(default)/documents/users/';
  const CONFIG_DOC = 'https://firestore.googleapis.com/v1/projects/' + CONFIG.projectId + '/databases/(default)/documents/config/tutor';
  const ADAPT_DOC = CONFIG_DOC.replace(/tutor$/, 'adaptive');
  const DIRTY = 'stationzero.dirty', LAST = 'stationzero.lastSync';

  /* ---------- merge (pure; also used by backup import and by the tests) ---------- */
  /* Folds state B into state S without losing anything from either. Returns how many attempts were new. */
  function merge(S, B, srsUpdate, examMs) {
    if (!B || !Array.isArray(B.attempts)) throw new Error('bad state');
    const ids = new Set(S.attempts.map(a => a.id)); let added = 0;
    for (const a of B.attempts) if (a && a.id && !ids.has(a.id)) { S.attempts.push(a); ids.add(a.id); added++; }
    if (added) {
      S.attempts.sort((a, b) => a.t - b.t);
      /* Rebuild spaced repetition state by replaying the merged log */
      S.srs = {}; for (const a of S.attempts) S.srs[a.leaf] = srsUpdate(S.srs[a.leaf], a, a.t, examMs);
    }
    S.mistakes = S.mistakes || {};
    for (const [k, m] of Object.entries(B.mistakes || {})) {
      const cur = S.mistakes[k];
      if (!cur || m.t > cur.t || (m.t === cur.t && (m.wins || 0) > (cur.wins || 0))) S.mistakes[k] = m;
    }
    const byT = (mine, theirs) => (mine || []).concat((theirs || []).filter(s => !(mine || []).some(x => x.t === s.t))).sort((a, b) => a.t - b.t);
    S.sessions = byT(S.sessions, B.sessions);
    S.tests = byT(S.tests, B.tests);
    /* Tutor spend: per month, per device. Each device only ever raises its own figure, so the larger value is the newer one. */
    for (const [mo, devs] of Object.entries(B.tutor || {})) { S.tutor = S.tutor || {}; const mine = S.tutor[mo] = S.tutor[mo] || {}; for (const [d, usd] of Object.entries(devs || {})) if (!(mine[d] >= usd)) mine[d] = usd; }
    for (const [k, v] of Object.entries(B.ai || {})) { S.ai = S.ai || {}; if (v && (!S.ai[k] || v.t > S.ai[k].t)) S.ai[k] = v; }
    /* Reported questions and paper scores typed in by hand: one entry per id, the newer copy wins (a deleted entry keeps its id) */
    const byId = (mine, theirs) => { const m = {}; for (const x of (mine || []).concat(theirs || [])) if (x && x.id && (!m[x.id] || (x.u || x.t || 0) > (m[x.id].u || m[x.id].t || 0))) m[x.id] = x; return Object.values(m).sort((a, b) => a.t - b.t); };
    if (B.reports || S.reports) S.reports = byId(S.reports, B.reports);
    if (B.papers || S.papers) S.papers = byId(S.papers, B.papers);
    /* Exam dates and internal marks: the profile saved last wins, so a change on one device reaches the others */
    if (B.profile && (!S.profile || !S.profile.name || (B.profile.name && (B.profile.u || 0) > (S.profile.u || 0)))) S.profile = B.profile;
    return added;
  }

  /* ---------- encoding: gzip + base64 keeps years of practice far below the 1 MiB document limit ---------- */
  const b64 = bytes => { let s = ''; for (let i = 0; i < bytes.length; i += 0x8000) s += String.fromCharCode.apply(null, bytes.subarray(i, i + 0x8000)); return btoa(s); };
  const unb64 = str => Uint8Array.from(atob(str), c => c.charCodeAt(0));
  async function pipe(bytes, stream) { return new Uint8Array(await new Response(new Blob([bytes]).stream().pipeThrough(stream)).arrayBuffer()); }
  async function encode(state) {
    const json = JSON.stringify(state);
    if (typeof CompressionStream === 'undefined') return { enc: { stringValue: 'json' }, data: { stringValue: json } };
    return { enc: { stringValue: 'gz' }, data: { bytesValue: b64(await pipe(new TextEncoder().encode(json), new CompressionStream('gzip'))) } };
  }
  async function decode(fields) {
    if (!fields || !fields.data) return null;
    if (fields.enc && fields.enc.stringValue === 'gz') return JSON.parse(new TextDecoder().decode(await pipe(unb64(fields.data.bytesValue), new DecompressionStream('gzip'))));
    return JSON.parse(fields.data.stringValue);
  }

  /* ---------- sync engine ---------- */
  const X = { merge, encode, decode, user: null, status: 'off', ready: false, error: '', guardian: false };
  let H = null, auth = null, busy = false, again = false, timer = null, lastTry = 0;

  const setStatus = (s, err) => { X.status = s; X.error = err || ''; if (H && H.onStatus) H.onStatus(); };
  X.lastSync = () => +(localStorage.getItem(LAST) || 0);
  X.markDirty = () => { if (X.guardian) return; try { localStorage.setItem(DIRTY, '1'); } catch (e) {} if (X.user) { clearTimeout(timer); timer = setTimeout(X.syncNow, 4000); } };

  async function call(url, opts, token) {
    return fetch(url, Object.assign({}, opts, { headers: { Authorization: 'Bearer ' + token, 'Content-Type': 'application/json' } }));
  }

  /* Guardian accounts (set in the database rules) may read the student's progress but never write it.
     Returns true when this account is a guardian; the app then shows a read-only view. */
  async function guardianLoad(token) {
    const res = await call(DOCS.slice(0, -1) + '?pageSize=10', { method: 'GET' }, token);
    if (!res.ok) return false;
    const docs = ((await res.json()).documents || []).filter(d => d.fields && d.fields.data);
    docs.sort((a, b) => (b.updateTime || '').localeCompare(a.updateTime || ''));
    X.guardian = true;
    H.onGuardian(docs.length ? await decode(docs[0].fields) : null, docs.length ? Date.parse(docs[0].updateTime) : 0);
    return true;
  }

  /* Pull, merge, then push only if this device has something the cloud copy does not. */
  async function once() {
    const token = await X.user.getIdToken(), url = DOCS + X.user.uid;
    if (X.guardian) { await guardianLoad(token); return 0; }
    const res = await call(url, { method: 'GET' }, token);
    if (res.status === 403) { if (H.onGuardian && await guardianLoad(token)) return 0; const e = new Error('denied'); e.denied = true; throw e; }
    if (!res.ok && res.status !== 404) throw new Error('read ' + res.status);
    /* A guardian may read every progress document, so their own (missing) document answers 404, not 403.
       Only a guardian can list the collection: check that before treating this as a new student device. */
    if (res.status === 404 && H.onGuardian && await guardianLoad(token)) return 0;
    const doc = res.status === 404 ? null : await res.json();
    const remote = doc ? await decode(doc.fields) : null;
    const S = H.getState();
    let added = 0;
    if (remote) { added = merge(S, remote, H.srsUpdate, H.examMs()); H.saveLocal(); }
    const dirty = localStorage.getItem(DIRTY) === '1';
    if (!remote || dirty) {
      const f = await encode(S);
      f.v = { integerValue: '1' }; f.n = { integerValue: String(S.attempts.length) }; f.updated = { timestampValue: new Date().toISOString() };
      /* The precondition makes two devices saving at the same moment retry instead of overwriting each other */
      const pre = doc ? '?currentDocument.updateTime=' + encodeURIComponent(doc.updateTime) : '?currentDocument.exists=false';
      const put = await call(url + pre, { method: 'PATCH', body: JSON.stringify({ fields: f }) }, token);
      if (put.status === 400 || put.status === 409 || put.status === 412) { const e = new Error('conflict'); e.conflict = true; throw e; }
      if (put.status === 403) { const e = new Error('denied'); e.denied = true; throw e; }
      if (!put.ok) throw new Error('write ' + put.status);
    }
    localStorage.removeItem(DIRTY);
    localStorage.setItem(LAST, String(Date.now()));
    return added;
  }

  /* The account owner keeps the tutor key in a database document that only the approved student account can read.
     After sign-in the app collects it, so the key never has to be sent to the student or typed on their devices.
     Clearing the document switches the tutor off on the next sync. Failures here never affect progress sync. */
  async function fetchTutorKey() {
    if (!H.setTutorKey) return;
    try {
      const res = await call(CONFIG_DOC, { method: 'GET' }, await X.user.getIdToken());
      if (res.status === 404) return H.setTutorKey('');
      if (!res.ok) return;
      const f = (await res.json()).fields || {};
      H.setTutorKey(f.key && typeof f.key.stringValue === 'string' ? f.key.stringValue.trim() : '');
    } catch (e) {}
  }

  /* Guardians set how strongly practice adapts to mistakes, and may change the week plan. The settings live in config/adaptive:
     the student and guardians may read it, only guardians may write it. Failures never affect progress sync. */
  async function fetchAdapt() {
    if (!H.setAdapt) return;
    try {
      const res = await call(ADAPT_DOC, { method: 'GET' }, await X.user.getIdToken());
      if (!res.ok) return;
      const f = (await res.json()).fields || {};
      const o = {};
      if (f.weak && typeof f.weak.stringValue === 'string') o.weak = f.weak.stringValue;
      if (f.ease && f.ease.integerValue != null) o.ease = +f.ease.integerValue;
      if (f.at && f.at.timestampValue) o.at = Date.parse(f.at.timestampValue);
      if (f.plan && f.plan.stringValue) { try { o.plan = JSON.parse(f.plan.stringValue); } catch (e) {} }
      H.setAdapt(o);
    } catch (e) {}
  }

  X.saveAdapt = async function (o) {
    if (!X.user || !X.guardian) return false;
    const fields = { weak: { stringValue: String(o.weak) }, ease: { integerValue: String(o.ease | 0) }, at: { timestampValue: new Date().toISOString() } };
    if (o.plan) fields.plan = { stringValue: JSON.stringify(o.plan) };
    try {
      const res = await call(ADAPT_DOC, { method: 'PATCH', body: JSON.stringify({ fields }) }, await X.user.getIdToken());
      return res.ok;
    } catch (e) { return false; }
  };

  X.syncNow = async function () {
    if (!X.user || !H) return;
    if (busy) { again = true; return; }
    busy = true; lastTry = Date.now(); setStatus('syncing');
    try {
      let added;
      try { added = await once(); } catch (e) { if (!e.conflict) throw e; added = await once(); }
      if (!X.guardian) await fetchTutorKey();
      await fetchAdapt();
      setStatus(X.guardian ? 'guardian' : 'synced');
      if (added && H.onMerged) H.onMerged(added);
    } catch (e) {
      if (e.denied) { H.toast(((X.user && X.user.email) || 'This Google account') + ' is not approved for Board Ready 12. Reload the page once and try again, or pick another account.'); await X.signOut(); setStatus('off', 'denied'); }
      else setStatus(navigator.onLine === false ? 'offline' : 'error', e.message);
    } finally {
      busy = false;
      if (again) { again = false; X.syncNow(); }
    }
  };

  X.signIn = async function () {
    if (!auth) return H && H.toast('Sign-in is not available right now. Check the connection and reload.');
    const p = new root.firebase.auth.GoogleAuthProvider(); p.setCustomParameters({ prompt: 'select_account' });
    try { await auth.signInWithPopup(p); }
    catch (e) {
      if (e && (e.code === 'auth/popup-blocked' || e.code === 'auth/operation-not-supported-in-this-environment')) return auth.signInWithRedirect(p);
      if (e && (e.code === 'auth/popup-closed-by-user' || e.code === 'auth/cancelled-popup-request')) return;
      H.toast('Sign-in did not complete (' + ((e && e.code) || 'unknown error') + '). Try again. On a phone, open the page in Chrome or Safari itself, not inside another app.');
    }
  };
  X.signOut = async function () { if (auth) await auth.signOut(); };

  X.init = function (hooks) {
    H = hooks;
    try {
      if (!root.firebase || !root.firebase.auth) return;
      root.firebase.initializeApp(CONFIG);
      auth = root.firebase.auth();
      X.ready = true;
      auth.onAuthStateChanged(u => {
        X.user = u || null;
        if (u) X.syncNow(); else setStatus('off', X.error);
      });
      root.addEventListener('online', () => X.syncNow());
      document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible' && Date.now() - lastTry > 60000) X.syncNow(); });
    } catch (e) { X.ready = false; }
  };

  if (typeof module !== 'undefined' && module.exports) module.exports = X; else root.SZSync = X;
})(typeof window !== 'undefined' ? window : globalThis);
