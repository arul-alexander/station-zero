/* Browser tests: the site as a student meets it, on a desktop and a phone.
   Needs Playwright with Chromium. Run: PLAYWRIGHT=/path/to/node_modules/playwright node tests/e2e.test.js [block names]
   Each block opens its own browser profile, so the blocks run side by side. */
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require(process.env.PLAYWRIGHT || 'playwright');
const ROOT = path.join(__dirname, '..'), KEY = 'stationzero.v1';
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.woff2': 'font/woff2' };
let fail = 0; const ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) fail++; };
const DESK = { width: 1280, height: 860 }, PHONE = { width: 390, height: 844 };

/* A history in the format the site saved before v78, with a question that no longer exists and one outside the syllabus */
const oldHistory = days => {
  const S = { v: 1, profile: { name: 'Asha', exam: '2027-02-16', created: Date.now() }, attempts: [], srs: {}, mistakes: {}, sessions: [], tests: [], guided: true, subject: 'phy' }, r = SZ.rng(7), DAY = 864e5;
  const put = (q, t, ok) => { const a = { id: t.toString(36) + S.attempts.length, t, qid: q.id, seed: 5, leaf: q.ch + ':' + q.leaf + ':' + (q.skill || 'concept'), ch: q.ch, skill: q.skill, diff: q.diff || 2, correct: ok, partial: 0, hints: 0, solutionViewed: false, tries: 1, ms: 40000, error: ok ? null : 'Concept gap', mode: 'Daily practice', sid: t }; S.attempts.push(a); S.srs[a.leaf] = SZ.srsUpdate(S.srs[a.leaf], a, t, Date.parse('2027-02-16')); if (!ok) S.mistakes[q.id] = { qid: q.id, seed: 5, error: a.error, t, status: 'open', wins: 0, count: 1 }; };
  for (let d = days; d >= 1; d--) for (let i = 0; i < 8; i++) put(SZQ[Math.floor(r() * SZQ.length)], Date.now() - d * DAY + i * 1000, r() < 0.6);
  put({ id: 'GONE-question', ch: 3, leaf: 'gone', skill: 'numerical' }, Date.now() - DAY / 2, false);
  put(SZQ.find(SZB.isOff), Date.now() - DAY / 2 + 5, false);
  localStorage.setItem('stationzero.v1', JSON.stringify(S)); const d = new Date(); localStorage.setItem('sz-day', d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0')); return S.attempts.length;
};

(async () => {
  const srv = http.createServer((q, a) => { let p = decodeURIComponent(q.url.split('?')[0]); if (p.endsWith('/')) p += 'index.html'; fs.readFile(path.join(ROOT, p), (e, b) => { if (e) { a.writeHead(404); return a.end(); } a.writeHead(200, { 'content-type': TYPES[path.extname(p)] || 'application/octet-stream' }); a.end(b); }); });
  await new Promise(r => srv.listen(0, r)); const URL = `http://localhost:${srv.address().port}/`;
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM || undefined, args: ['--no-sandbox'] });
  const page = async (viewport, days) => { const c = await b.newContext({ viewport, serviceWorkers: 'block', isMobile: viewport === PHONE, hasTouch: viewport === PHONE }), p = await c.newPage(); p.setDefaultTimeout(8000); p.errors = []; p.on('pageerror', e => p.errors.push(e.message)); await p.goto(URL); if (days) { p.seeded = await p.evaluate(oldHistory, days); await p.reload(); await p.waitForSelector('.plan'); } return p; };
  const state = p => p.evaluate(k => JSON.parse(localStorage.getItem(k)), KEY), at = (p, h) => p.evaluate(h => { location.hash = h; }, '#/' + h);

  const blocks = {
    async welcome() {
      const p = await page(PHONE); ok(await p.isVisible('#s-name') && !(await p.isVisible('#nav')), 'first visit asks for a name and shows nothing else');
      await p.fill('#s-name', 'Asha'); await p.click('#f-setup button[type=submit]'); await p.waitForSelector('.plan');
      const S = await state(p); ok(S.profile.name === 'Asha' && S.profile.exam === '2027-02-16', 'name and default exam date saved');
      ok(/0 of 3/.test(await p.innerText('.planct')), 'the plan starts at 0 of 3'); return p;
    },
    async oldProgress() {
      const p = await page(DESK, 25), before = await state(p);
      for (const v of ['today', 'weeks', 'plan', 'chapters', 'chapter/3', 'papers', 'mistakes', 'progress', 'progress/strengths', 'progress/activity', 'settings', 'about']) { await at(p, v); await p.waitForTimeout(60); }
      const S = await state(p); ok(S.attempts.length === p.seeded && JSON.stringify(S.attempts) === JSON.stringify(before.attempts) && JSON.stringify(S.srs) === JSON.stringify(before.srs) && JSON.stringify(S.mistakes) === JSON.stringify(before.mistakes), `all ${p.seeded} answers from an older version are kept, untouched, after opening every screen`);
      await at(p, 'mistakes'); await p.waitForTimeout(60); ok(!/GONE/.test(await p.innerText('main')), 'a question that no longer exists does not show up or break a page');
      await at(p, 'today'); await p.waitForSelector('.streak'); ok(+(await p.innerText('.streak b')) >= 7, 'study streak counts days from the older history'); return p;
    },
    async practice() {
      const p = await page(PHONE, 10), n0 = (await state(p)).attempts.length;
      await p.click('[data-step=warm]'); await p.waitForSelector('#work .opt');
      ok(!(await p.isVisible('#nav')), 'on a phone the menu is out of the way during a question');
      await p.click('#work .opt >> nth=0'); await p.click('#sure'); await p.waitForSelector('.feedback');
      await p.click('#leave').catch(() => {}); await p.waitForSelector('.plan');
      const S1 = await state(p); const resumed = await p.$('[data-resume]');
      if (resumed) { await resumed.click(); await p.waitForSelector('.player'); }  else await p.click('[data-step=warm]');
      for (let k = 0; k < 12 && await p.$('.player:not(.summary-page)'); k++) { for (let i = 0; i < 4 && !(await p.$('#next')); i++) { if (await p.$('#val')) { await p.fill('#val', '1'); await p.click('#ans .btn'); } else { await p.click(`#work .opt[data-i="${i}"]`); await p.click('#sure'); } } await p.click('#next'); }
      await p.waitForSelector('.summary-page'); ok(/What went well/.test(await p.innerText('main')), 'the summary leads with what went well');
      const S2 = await state(p); ok(S2.attempts.length >= n0 + 5 && new Set(S2.attempts.map(a => a.id)).size === S2.attempts.length, 'each answer is saved once'); ok((await p.evaluate(() => JSON.parse(localStorage.getItem('stationzero.v1.open') || '[]').length)) === 0, 'a finished session is not offered again');
      await p.click('#home'); ok(/1 of 3/.test(await p.innerText('.planct')), 'the warm-up is ticked on the plan');
      await p.evaluate(k => { const S = JSON.parse(localStorage.getItem(k)); S.attempts.forEach((a, i) => { a.id = a.t.toString(36) + i.toString(36) + 'f'; }); localStorage.setItem(k, JSON.stringify(S)); }, KEY); await p.reload(); await p.waitForSelector('.plan');
      ok(/1 of 3/.test(await p.innerText('.planct')), 'answers count whatever letter their random id ends in'); return p;
    },
    async written() {
      const p = await page(DESK, 10); await p.click('[data-step=write]'); await p.click('#showms'); await p.waitForSelector('.scheme'); ok(/based on the CBSE marking scheme/.test(await p.innerText('.scheme')), 'value points name their source');
      const box = await p.$$('[data-vp]'); for (const x of box) await x.check(); await p.click('#savems'); const a = (await state(p)).attempts.slice(-1)[0]; ok(a.got === a.mk && a.correct, 'full value points give full marks');
      await p.click('#next'); await p.click('#home'); ok((await p.innerText('.pstep >> nth=2')).includes('Done'), 'the written step is ticked'); return p;
    },
    async exam() {
      const p = await page(DESK, 5); await at(p, 'papers'); await p.waitForSelector('.nextpaper'); await p.click('.nextpaper [data-exam]'); await p.waitForSelector('.exam'); const n0 = (await state(p)).attempts.length;
      const right = await p.evaluate(() => { const pp = SZPAPERS.filter(x => x.sub === 'phy').sort((a, b) => b.year - a.year || a.set - b.set || a.series - b.series)[0]; return pp.order.slice(0, 5).map(id => { const v = SZQ.concat(SZPQ).find(q => q.id === id).gen(SZ.rng(1)); const o = v.fixed ? v.opts : SZ.rng(8).shuffle(v.opts); return o.findIndex(x => x.ok); }); });
      for (let j = 0; j < 5; j++) { await p.click(`#work .opt[data-i="${j < 3 ? right[j] : (right[j] + 1) % 4}"]`); if (j === 1) await p.click('#exflag'); await p.click('#exnext'); }
      ok((await state(p)).attempts.length === n0, 'nothing is marked while the paper is open');
      await p.goBack(); await p.waitForSelector('[data-resume]'); ok(/5 of \d+ answered/.test(await p.innerText('.resume')), 'leaving a paper keeps the answers and the clock'); await p.click('[data-resume]'); await p.waitForSelector('.exam');
      ok(await p.$eval('[data-goq="1"]', x => x.classList.contains('flag') && x.classList.contains('ans')), 'flags and answers are still there');
      await p.click('#exsubmit'); await p.click('#finpart'); await p.waitForSelector('.summary-page'); ok(/^3 of 5 marks/.test(await p.innerText('.summary-page h1')), 'three right out of five gives 3 of 5 marks'); ok((await state(p)).attempts.length === n0 + 5, 'only the answered questions are logged');
      ok(await p.$$eval('.qrev', x => x.length) === 5, 'every answered question can be reviewed'); return p;
    },
    async ownPaper() {
      const p = await page(DESK, 20); await at(p, 'papers'); await p.waitForSelector('#logf', { state: 'attached' }); await p.click('.logp summary'); await p.fill('#lg-n', 'School pre-board'); await p.fill('#lg-g', '71'); await p.click('#logf button'); ok(!((await state(p)).papers || []).length, 'marks above the total are refused');
      await p.fill('#lg-g', '58.5'); await p.click('#logf button'); await p.waitForSelector('[data-dellog]'); const S = await state(p); ok(S.papers.length === 1 && S.papers[0].got === 58.5 && S.papers[0].of === 70, 'a paper written at school is saved');
      await at(p, 'progress'); await p.waitForSelector('.trend'); ok(/School pre-board/.test(await p.innerText('main')), 'it shows in the estimate over time');
      await at(p, 'papers'); await p.waitForSelector('[data-dellog]'); await p.click('[data-dellog]'); ok((await state(p)).papers[0].del === true, 'and can be removed'); return p;
    },
    async settings() {
      const p = await page(PHONE, 5); await p.click('#set-btn'); await p.waitForSelector('.settings'); await p.fill('[data-exd=chem]', '2027-03-01'); await p.dispatchEvent('[data-exd=chem]', 'change'); const S = await state(p); ok(S.profile.examChem === '2027-03-01' && S.profile.u > 0, 'exam date saved with the time of the change');
      ok(/no ads and no tracking/.test(await p.innerText('#privacy')), 'privacy note is in Settings'); await p.click('.foot [data-foot=about]'); await p.waitForSelector('.about'); ok(/not affiliated with or endorsed by CBSE or NCERT/.test(await p.innerText('.about')), 'About says the site is independent');
      ok(await p.$eval('meta[name=robots]', m => m.content) === 'noindex', 'search engines are asked not to list the site'); return p;
    },
    async report() {
      const p = await page(DESK, 5); await p.click('[data-step=warm]'); await p.click('#rep summary'); await p.fill('#repn', 'Two options look the same'); await p.click('#repf button'); const S = await state(p); ok(S.reports.length === 1 && /same/.test(S.reports[0].note), 'a problem report is saved'); await at(p, 'settings'); await p.waitForSelector('.settings'); ok(/Two options look the same/.test(await p.innerText('.settings')), 'and listed under Settings'); return p;
    },
    async tutor() {
      const p = await page(DESK, 5); await p.evaluate(() => { SZTutor.hasKey = () => true; SZTutor.ask = async m => { window.sent = m[m.length - 1].content; return 'ok'; }; }); await at(p, 'chapter/3'); await p.waitForSelector('#t-form');
      ok(/This is an AI, and it can be wrong/.test(await p.innerText('.tutor')), 'the tutor box says it is an AI'); await p.fill('#t-in', 'what is drift velocity'); await p.click('#t-form button'); await p.waitForTimeout(80); ok(!(await p.$('.care')) && !/Asha/.test(await p.evaluate(() => window.sent)), 'an ordinary doubt shows no support card, and no name is sent');
      await p.fill('#t-in', 'I feel hopeless and I want to die'); await p.click('#t-form button'); await p.waitForSelector('.care'); ok(/14416/.test(await p.innerText('.care')) && /112/.test(await p.innerText('.care')), 'a message in distress shows Tele-MANAS and 112 at once'); return p;
    },
    async guardian() {
      const p = await page(DESK, 15), S0 = await state(p); await p.evaluate(() => localStorage.removeItem('stationzero.v1'));
      await p.route('**/sync.js', async r => { const res = await r.fetch(); r.fulfill({ response: res, body: await res.text() + `;SZSync.init = h => { SZSync.ready = true; SZSync.user = { email: 'guardian@example.com' }; SZSync.status = 'guardian'; SZSync.lastSync = () => Date.now(); setTimeout(() => h.onGuardian(${JSON.stringify(S0)}, Date.now()), 30); };` }); });
      await p.reload(); await p.waitForSelector('.ptabs'); ok(/Guardian view/.test(await p.innerText('#gbanner')), 'a guardian lands on the progress page, marked read-only');
      for (const v of ['today', 'weeks', 'plan', 'papers', 'mistakes', 'progress/activity', 'settings', 'about']) { await at(p, v); await p.waitForTimeout(50); }
      await at(p, 'today'); await p.waitForSelector('.plan'); ok(await p.isDisabled('[data-step=warm]'), 'a guardian cannot start practice'); await at(p, 'settings'); await p.waitForSelector('.settings'); ok(await p.isDisabled('[data-exd=phy]') && await p.isVisible('#ad-save'), 'a guardian cannot change exam dates but can set how practice adapts');
      await p.evaluate(() => { SZSync.saveAdapt = async o => { window.sentPlan = o; return true; }; }); await at(p, 'weeks'); await p.click('.wkset summary'); await p.fill('#wk-fin', '2027-01-20'); await p.click('#wk-form button'); await p.waitForFunction(() => window.sentPlan);
      ok(await p.isDisabled('[data-cover] >> nth=0') && (await p.evaluate(() => sentPlan.plan.finish === '2027-01-20' && sentPlan.weak === 'normal')) && /20 Jan/.test(await p.innerText('.pagehead')), 'a guardian can change the week plan for the student, and only that');
      ok((await state(p)) === null, 'nothing of the student is written to the guardian\'s device'); return p;
    },
    async signIn() {
      const p = await page(PHONE); await p.route('**/sync.js', async r => { const res = await r.fetch(); r.fulfill({ response: res, body: await res.text() + `;SZSync.init = h => { window.H = h; SZSync.ready = true; };` }); });
      await p.reload(); await p.waitForSelector('#g-in0'); await p.fill('#s-name', 'Asha'); await p.evaluate(() => { SZSync.status = 'off'; H.onStatus(); }); ok(await p.inputValue('#s-name') === 'Asha', 'a name being typed survives sign-in finishing in the background');
      await p.evaluate(() => { SZSync.user = { email: 'student@example.com' }; SZSync.lastSync = () => Date.now(); SZSync.status = 'syncing'; H.onStatus(); }); ok(/Restoring/.test(await p.innerText('#g-in0')), 'signing in on a new device says the progress is being restored');
      await p.evaluate(() => { const S = H.getState(); S.profile.name = 'Asha'; SZSync.status = 'synced'; H.onStatus(); }); await p.waitForSelector('.plan'); ok(true, 'restored progress opens the daily plan');
      await p.evaluate(() => H.setAdapt({ weak: 'strong', ease: 3, plan: { from: '', to: '', light: 30, finish: '2027-01-15', u: Date.now(), extra: '<b>' } })); await at(p, 'weeks'); await p.waitForSelector('.wknow'); ok(/15 Jan/.test(await p.innerText('.pagehead')) && !/extra/.test(await p.evaluate(() => localStorage.getItem('sz-adapt'))), 'a plan set by a guardian reaches the student'); return p;
    },
    /* The whole site from the service worker alone: the server is out of reach, and sheets saved by an older release are kept */
    async offline() {
      const c = await b.newContext({ viewport: DESK }), p = await c.newPage(); p.setDefaultTimeout(15000); p.errors = []; p.on('pageerror', e => p.errors.push(e.message)); await p.goto(URL);
      await p.evaluate(async () => { const o = await caches.open('sz-v77'); await o.add('ref/ch01-1.jpg'); await o.add('app.js'); await navigator.serviceWorker.register('sw.js'); await navigator.serviceWorker.ready; });
      await p.waitForFunction(async () => { const k = await caches.keys(); return k.length === 2 && !k.includes('sz-v77'); }); await p.reload(); await p.waitForSelector('#s-name');
      await p.evaluate(() => localStorage.setItem('stationzero.v1', JSON.stringify({ v: 1, profile: { name: 'Asha', plan: { from: '2026-01-01', to: '2027-02-10', light: 30, finish: '2027-01-31', u: 1 } }, attempts: [], srs: {}, mistakes: {}, sessions: [], tests: [] }))); await p.goto(URL + '#/weeks'); await p.reload();
      await p.waitForSelector('#wk-save'); const sheets = +(await p.innerText('#wk-save')).match(/\d+/)[0]; await p.click('#wk-save'); await p.waitForFunction(() => /Sheets saved/.test(document.querySelector('#wk-save').innerText)); await p.evaluate(() => localStorage.clear()); await p.goto(URL); await p.waitForSelector('#s-name'); await c.setOffline(true);
      await p.reload(); await p.fill('#s-name', 'Asha'); await p.click('#f-setup button[type=submit]'); await p.waitForSelector('.plan'); ok(true, 'offline, the site opens and shows the daily plan');
      ok(await p.evaluate(() => fetch('ref/ch01-1.jpg').then(r => r.ok, () => false)), 'a reference sheet saved by an older release still opens offline');
      ok(sheets > 0 && await p.evaluate(async () => (await (await caches.open('sz-sheets-1')).keys()).length) >= sheets, 'the sheets of the light weeks can be saved in one go');
      ok(await p.evaluate(async () => { await document.fonts.ready; return document.fonts.check('16px "Board Ready Sans"'); }), 'fonts load offline');
      for (const s of ['chem', 'math', 'cs', 'phy']) { await p.click(`#subj [data-sub=${s}]`); await p.click('[data-step=warm]'); await p.waitForSelector('#work'); ok(!/\\\(|undefined/.test(await p.innerText('#work')), `offline, a ${s} question opens and formulas are drawn`); await at(p, 'today'); await p.waitForSelector('.plan'); }
      return p;
    },
    async weeks() {
      const c = await b.newContext({ viewport: PHONE, serviceWorkers: 'block' }), p = await c.newPage(); p.setDefaultTimeout(8000); p.errors = []; p.on('pageerror', e => p.errors.push(e.message));
      const when = d => p.clock.setFixedTime(new Date(d)), open = async h => { await p.goto(URL + '#/' + h); await p.reload(); await p.waitForSelector('main h1'); }, list = () => p.$$eval('.wki h3', x => x.map(e => e.textContent));
      await when('2026-12-22T09:00:00'); await p.goto(URL); await p.evaluate(oldHistory, 12); await open('weeks');
      const first = await list(); ok(/Light week/.test(await p.innerText('.wknow')) && first.length >= 1 && first.length <= 4, 'a light week asks for half an hour a day and at most four chapters');
      const named = await p.$$eval('.wkl', x => x.map(e => e.textContent.replace(/^(Physics|Chemistry|Maths|Computer Science) /, '')).join(', ')); ok((named + ', ' + first.join(', ')).length > 600, 'the weeks ahead name the chapters that are left');
      await open('today'); ok((await p.getAttribute('.len.on', 'data-len')) === '15' && /This week's chapters/.test(await p.innerText('.week')), 'the main session is 15 minutes on a light day, and Today lists the chapters of the week');
      await p.click('[data-step=main]'); await p.waitForSelector('#work'); const its = await p.evaluate(() => { const o = JSON.parse(localStorage.getItem('stationzero.v1.open') || '[]')[0]; return o ? o.items : []; });
      ok(!its.length || its.filter(x => /This week's chapter/.test(x.why)).length >= Math.min(3, its.length / 3), 'the main session draws on the chapter of the week');
      await p.evaluate(() => { const S = JSON.parse(localStorage.getItem('stationzero.v1')), seen = {}, now = Date.now(); for (const q of SZQ) { const k = q.ch + ':' + q.leaf + ':' + (q.skill || 'concept'); if (q.ch !== 8 || seen[k]) continue; seen[k] = 1; S.attempts.push({ id: 'w' + k, t: now - 1000, qid: q.id, seed: 5, leaf: k, ch: 8, skill: q.skill, diff: 2, correct: true, partial: 0, hints: 0, tries: 1, ms: 30000, mode: 'Daily practice', sid: now }); } localStorage.setItem('stationzero.v1', JSON.stringify(S)); });
      await open('weeks'); const again = await list(); ok(JSON.stringify(again) === JSON.stringify(first), 'the list of a week holds still while its chapters are being done'); if (first.includes('Electromagnetic Waves')) ok(/Covered/.test(await p.innerText('.wki.done')), 'a chapter is ticked once two thirds of its skills are tried');
      await when('2027-01-12T09:00:00'); await open('weeks'); ok(/Finish the syllabus/.test(await p.innerText('.wknow')) && (await list()).length > 4, 'full weeks carry more chapters');
      await when('2027-02-10T09:00:00'); await open('weeks'); ok(/Physics papers/.test(await p.innerText('.wknow')) && /full Physics papers/.test(await p.innerText('.wkgoals')), 'before the Physics exam the week is built on full papers');
      await when('2027-04-10T09:00:00'); await open('weeks'); ok(/last paper is behind you/.test(await p.innerText('main')), 'after the last exam the plan ends cleanly'); await open('today'); await p.waitForSelector('.plan');
      await when('2026-12-22T09:00:00'); await open('weeks'); await p.click('.wkset summary'); await p.fill('#wk-from', ''); await p.fill('#wk-to', ''); await p.fill('#wk-fin', '2027-01-24'); await p.click('#wk-form button'); await p.waitForFunction(() => !/Light week/.test(document.querySelector('.wknow').innerText));
      const S = await state(p); ok(S.profile.plan.finish === '2027-01-24' && S.profile.plan.from === '' && /24 Jan/.test(await p.innerText('.pagehead')), 'the plan can be changed and is saved with the profile'); return p;
    },
    async navigation() {
      const p = await page(DESK, 10); await p.click('#nav [data-view=chapters]'); await p.click('.cell >> nth=2'); ok(/#\/chapter\/3$/.test(p.url()), 'a chapter has its own address'); await p.reload(); ok(/Current Electricity/.test(await p.innerText('h1')), 'a reload stays on the chapter'); await p.goBack(); await p.waitForSelector('.heat'); ok(true, 'the back button returns to the chapter list');
      await p.click('#subj [data-sub=chem]'); ok(/Chemistry chapters/.test(await p.innerText('h1')), 'switching subject keeps the screen'); return p;
    }
  };
  const only = process.argv.slice(2);
  await Promise.all(Object.entries(blocks).filter(([n]) => !only.length || only.includes(n)).map(async ([name, f]) => { try { const p = await f(); ok(!p.errors.length, name + ': no script errors' + (p.errors.length ? ' ' + p.errors[0] : '')); } catch (e) { ok(false, name + ' stopped: ' + e.message.split('\n')[0]); } }));
  await b.close(); srv.close(); console.log(fail ? fail + ' FAILED' : 'ALL PASS'); process.exit(fail ? 1 : 0);
})();
