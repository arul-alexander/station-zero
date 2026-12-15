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
  const pc = blank(); pc.profile.name = 'Augustus';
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
  ok(b.profile.name === 'Augustus' && a.profile.name === 'Augustus', 'a new device picks up the profile');
  const t1 = blank(), t2 = blank(); t1.tutor = { '2026-12': { pc: 1.25 } }; t2.tutor = { '2026-12': { pc: 0.75, phone: 2 }, '2026-11': { phone: 4 } };
  X.merge(t1, t2, SZ.srsUpdate, exam); X.merge(t1, t2, SZ.srsUpdate, exam);
  ok(t1.tutor['2026-12'].pc === 1.25 && t1.tutor['2026-12'].phone === 2 && t1.tutor['2026-11'].phone === 4, 'tutor spend merges per device without double counting');
  const again = X.merge(a, ph, SZ.srsUpdate, exam);
  ok(again === 0 && a.attempts.length === 5, 'merging twice changes nothing');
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
