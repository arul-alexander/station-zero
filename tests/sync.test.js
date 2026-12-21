/* Sync tests: merge never loses data, and the cloud encoding round-trips. Run: node tests/sync.test.js */
const path = require('path');
const SZ = require(path.join(__dirname, '..', 'engine.js'));
const X = require(path.join(__dirname, '..', 'sync.js'));
let fail = 0; const ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) fail++; };
const DAY = 864e5, t0 = Date.parse('2026-12-01T10:00:00Z');
const att = (id, d, correct, leaf) => ({ id, t: t0 + d * DAY, qid: 'q' + leaf, leaf, ch: 1, skill: 'numerical', diff: 2, correct, hints: 0, tries: 1 });
const blank = () => ({ v: 1, profile: { name: '', exam: '2027-02-16' }, attempts: [], srs: {}, mistakes: {}, sessions: [], tests: [], guided: true });
const exam = Date.parse('2027-02-16T10:30:00+05:30');
const replay = S => { S.srs = {}; for (const a of S.attempts) S.srs[a.leaf] = SZ.srsUpdate(S.srs[a.leaf], a, a.t, exam); };

(async () => {
  /* PC and phone practised separately */
  const pc = blank(); pc.profile.name = 'Student';
  pc.attempts = [att('a1', 0, true, '1:x:n'), att('a2', 1, false, '1:y:n'), att('a3', 4, true, '1:x:n')]; replay(pc);
  pc.mistakes = { qy: { qid: 'qy', t: t0 + DAY, status: 'open', wins: 0, count: 1 } };
  pc.sessions = [{ t: t0, title: 'Daily mission', n: 2 }]; pc.tests = [{ t: t0 + 4 * DAY, title: 'Ch 1 test', score: 80, n: 10 }];
  const ph = blank();
  ph.attempts = [att('a2', 1, false, '1:y:n'), att('b1', 2, true, '1:y:n'), att('b2', 3, true, '1:y:n')]; replay(ph);
  ph.mistakes = { qy: { qid: 'qy', t: t0 + DAY, status: 'closed', wins: 2, count: 1 } };
  ph.sessions = [{ t: t0 + 2 * DAY, title: 'Mistake notebook', n: 2 }];

  const a = JSON.parse(JSON.stringify(pc)), b = JSON.parse(JSON.stringify(ph));
  const addedA = X.merge(a, ph, SZ.srsUpdate, exam), addedB = X.merge(b, pc, SZ.srsUpdate, exam);
  ok(addedA === 2 && addedB === 2, 'each side gains exactly the attempts it was missing');
  ok(a.attempts.length === 5 && a.attempts.map(x => x.id).join() === 'a1,a2,b1,b2,a3', 'merged log is the union, in time order');
  ok(JSON.stringify(a.attempts) === JSON.stringify(b.attempts) && JSON.stringify(a.srs) === JSON.stringify(b.srs), 'both devices end with the same history and review schedule');
  ok(a.mistakes.qy.status === 'closed' && b.mistakes.qy.status === 'closed', 'a mistake closed on one device stays closed after merge');
  ok(a.sessions.length === 2 && a.tests.length === 1 && b.tests.length === 1, 'sessions and test scores are merged');
  ok(b.profile.name === 'Student' && a.profile.name === 'Student', 'a new device picks up the profile');
  const t1 = blank(), t2 = blank(); t1.tutor = { '2026-12': { pc: 1.25 } }; t2.tutor = { '2026-12': { pc: 0.75, phone: 2 }, '2026-11': { phone: 4 } };
  X.merge(t1, t2, SZ.srsUpdate, exam); X.merge(t1, t2, SZ.srsUpdate, exam);
  ok(t1.tutor['2026-12'].pc === 1.25 && t1.tutor['2026-12'].phone === 2 && t1.tutor['2026-11'].phone === 4, 'tutor spend merges per device without double counting');
  const again = X.merge(a, ph, SZ.srsUpdate, exam);
  ok(again === 0 && a.attempts.length === 5, 'merging twice changes nothing');
  /* Reports, hand-entered papers and settings: newest edit wins, a removal is not undone by an older copy */
  const r1 = blank(), r2 = blank(); r1.profile.name = r2.profile.name = 'Student';
  r1.reports = [{ id: 'r1', t: 10, why: 'x' }, { id: 'r2', t: 20, u: 40, del: true }]; r2.reports = [{ id: 'r2', t: 20, why: 'y' }, { id: 'r3', t: 30 }];
  r1.papers = [{ id: 'p1', t: 5, u: 5, got: 40, of: 70 }]; r2.papers = [{ id: 'p1', t: 5, u: 9, got: 42, of: 70, del: true }];
  r1.profile.exam = '2027-02-16'; r1.profile.u = 100; r2.profile.exam = '2027-02-20'; r2.profile.u = 200;
  const s1 = JSON.parse(JSON.stringify(r1)), s2 = JSON.parse(JSON.stringify(r2)); X.merge(s1, r2, SZ.srsUpdate, exam); X.merge(s2, r1, SZ.srsUpdate, exam);
  ok(s1.reports.length === 3 && s2.reports.length === 3 && [s1, s2].every(x => x.reports.find(r => r.id === 'r2').del), 'reports are joined and a removed one stays removed');
  ok([s1, s2].every(x => x.papers.length === 1 && x.papers[0].del && x.papers[0].got === 42), 'the newest version of a hand-entered paper wins on both devices');
  ok(s1.profile.exam === '2027-02-20' && s2.profile.exam === '2027-02-20', 'the latest exam date wins on both devices');
  const old = blank(); old.attempts = [att('z1', 0, true, '1:x:n')]; const fresh = JSON.parse(JSON.stringify(r1)); X.merge(fresh, old, SZ.srsUpdate, exam);
  ok(fresh.attempts.length === 1 && fresh.reports.length === 2 && fresh.profile.name === 'Student', 'a copy saved by an older version merges without loss');
  let threw = false; try { X.merge(a, { nope: 1 }, SZ.srsUpdate, exam); } catch (e) { threw = true; }
  ok(threw && a.attempts.length === 5, 'a corrupt cloud copy is rejected and local data is untouched');

  /* A long history stays far below the 1 MiB Firestore document limit */
  const big = blank(); for (let i = 0; i < 20000; i++) big.attempts.push(Object.assign(att(i.toString(36) + 'xk3', i / 200, i % 3 > 0, (1 + i % 14) + ':leaf' + (i % 80) + ':numerical'), { seed: i * 7919, ms: 30000 + i, error: i % 5 ? null : 'Power of ten slip', mode: 'Daily mission' }));
  const f = await X.encode(big);
  const bytes = f.data.bytesValue ? f.data.bytesValue.length * 0.75 : f.data.stringValue.length;
  ok(f.enc.stringValue === 'gz' && bytes < 700000, `20,000 attempts encode to ${(bytes / 1024).toFixed(0)} KB (limit 1024 KB)`);
  const back = await X.decode(f);
  ok(JSON.stringify(back) === JSON.stringify(big), 'encode then decode returns the identical state');
  console.log(fail ? fail + ' FAILED' : 'ALL PASS'); process.exit(fail ? 1 : 0);
})();
