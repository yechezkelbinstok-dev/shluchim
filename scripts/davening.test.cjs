// The davening clock (davening/), in a real browser with a pretend time of day: node --test scripts/davening.test.cjs
// SHOTS=/some/folder saves pictures.
const test = require('node:test'), assert = require('node:assert/strict');
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const root = path.join(__dirname, '..'), HASH = fs.readFileSync(path.join(root, 'web/lock.js'), 'utf8').match(/HASH = '(\w+)'/)[1], types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.png': 'image/png' };
const NAMES = ['Sample Tes', 'Sample Alef', 'Other Gimmel', 'Sample Beis'];
let title = 'Davening Clock';
const serve = () => http.createServer((q, r) => {
  let f = path.join(root, q.url.split('?')[0]);
  if (f.endsWith('/')) f += 'index.html';
  if (!fs.existsSync(f)) { r.statusCode = 404; return r.end(); }
  r.setHeader('content-type', types[path.extname(f)]); r.end(f.endsWith('.html') ? fs.readFileSync(f, 'utf8').replace(/const NAMES = .*/, `const NAMES = ${JSON.stringify(NAMES)};`).replace('<title>Davening Clock', '<title>' + title) : fs.readFileSync(f));
}).listen(0);
const HALF = ['ברכות השחר', 'קרבנות', 'רבי ישמעאל', 'קדיש דרבנן', 'הודו', 'מזמור שיר', 'ברוך שאמר', 'מזמור לתודה', 'יהי כבוד', 'אשרי', "הללוי-ה א'", "הללוי-ה ב'", "הללוי-ה ג'", "הללוי-ה ד'", "הללוי-ה ה'", "ברוך ה'",
  'ויברך דוד', 'אז ישיר', 'ישתבח', 'חצי קדיש', 'ברכו', 'יוצר אור', 'אהבת עולם', 'שמע', 'אמת ויציב', 'תהלות לא-ל', 'שמונה עשרה', 'חזרת הש"ץ'];
const PARTS = [...HALF, 'תחנון', 'והוא רחום', 'שומר ישראל', 'חצי קדיש', 'קריאת התורה', 'חצי קדיש', 'אשרי', 'למנצח', 'ובא לציון', 'קדיש שלם', 'יהללו', 'תפלה לדוד', 'בית יעקב', 'שיר של יום', 'קדיש יתום', 'אין כאלקינו', 'קדיש דרבנן', 'עלינו', 'קדיש יתום', 'אל תירא'];
const MINYAN = /קדיש|ברכו$|חזרת|קריאת|יהללו/;

async function open(t, options = {}) {
  const server = serve(), browser = await chromium.launch();
  t.after(async () => { await browser.close(); server.close(); });
  const context = await browser.newContext({ viewport: { width: 412, height: 840 }, deviceScaleFactor: 2, serviceWorkers: options.offline ? 'allow' : 'block' });
  if (options.times) await context.addInitScript(x => { if (!localStorage.getItem('chazan-davenings')) localStorage.setItem('chazan-davenings', x); }, JSON.stringify(options.times));
  if (!options.locked) await context.addInitScript(h => localStorage.setItem('shetachim-unlock', h), HASH);
  const page = await context.newPage(), errors = [];
  page.setDefaultTimeout(5000);
  page.on('pageerror', e => errors.push(e.message)); page.on('dialog', d => { errors.push(d.message()); d.dismiss(); });
  if (!options.offline) await page.clock.install({ time: new Date(`${options.day || '2026-12-29'}T07:30:00`) });
  const url = `http://localhost:${server.address().port}/davening/`;
  await page.goto(url);
  if (!options.offline) await page.clock.pauseAt(new Date(`${options.day || '2026-12-29'}T07:31:00`));
  assert.equal(await page.getAttribute('[data-mode=yachid]', 'aria-pressed'), 'true', 'it opens for a yachid'); assert.equal(await page.textContent('#total'), options.day ? 'Takes 42:45' : options.offline ? await page.textContent('#total') : 'Takes 39:20');
  if (!options.offline && !options.locked) await page.click('[data-mode=minyan]');
  const see = async () => [await page.innerText('#name'), await page.innerText('#left')];
  const pass = async s => { await page.clock.runFor(s * 1000); };
  const row = name => page.locator('#edit tbody tr').nth(PARTS.indexOf(name));
  const set = async (name, digits) => { await row(name).locator('.time input').click(); await page.keyboard.type(digits); await page.keyboard.press('Enter'); };
  const shot = async n => { if (process.env.SHOTS) await page.screenshot({ path: `${process.env.SHOTS}/davening-${n}.png` }); };
  const names = () => page.locator('#list li:not([hidden]) .part span:first-child').allInnerTexts();
  const off = async () => (await page.locator('#list li:not([hidden]) .part.skip').allInnerTexts()).map(x => x.replace(/\s+/g, ' '));
  const time = async name => { const [m, s] = (await row(name).locator('.time input').inputValue()).split(':'); return m * 60 + +s; };
  const total = () => page.inputValue('#sum input');
  const setTotal = async v => { await page.click('#sum input'); await page.keyboard.type(v); await page.keyboard.press('Enter'); };
  const tap = name => page.locator('#list li').nth(PARTS.indexOf(name)).locator('button').click();
  return { server, context, page, errors, url, see, pass, row, set, shot, names, off, time, total, setTotal, tap };
}

test('runs through the parts, waits where it is told to, and finishes', async t => {
  const { page, errors, see, pass, row, set, shot, names, tap } = await open(t);
  assert.deepEqual(await names(), PARTS); assert.equal(await page.innerText('#total'), 'Takes 50:00');
  assert.deepEqual(await see(), ['ברכות השחר', '2:40']); assert.equal(await page.innerText('#go'), 'Start'); await shot('start');
  await pass(30); assert.deepEqual(await see(), ['ברכות השחר', '2:40'], 'nothing runs before Start');

  // Times: typed, with the buttons, held down, skipped, and stopping after.
  await page.click('#change');
  await set('ברכות השחר', '100'); await row('קרבנות').locator('[data-by="5"]').click(); await row('קרבנות').locator('[data-by="-5"]').click({ clickCount: 3 });
  assert.equal(await row('קרבנות').locator('.time input').inputValue(), '0:30');
  await row('רבי ישמעאל').locator('input[type=checkbox]').check(); await set('רבי ישמעאל', '90');
  assert.equal(await row('רבי ישמעאל').locator('.time input').inputValue(), '1:30');
  await set('קדיש דרבנן', '0'); await shot('edit');
  await row('ישתבח').scrollIntoViewIfNeeded(); const plus = await row('ישתבח').locator('[data-by="5"]').boundingBox();
  await page.mouse.move(plus.x + 20, plus.y + 20); await page.mouse.down(); await pass(1); await page.mouse.up();
  const held = await row('ישתבח').locator('.time input').inputValue(); assert.ok(held >= '0:45' && held < '1:10', held);
  await page.click('#change');
  assert.match(await page.locator('#list li').nth(2).innerText(), /1:30, then stop/); assert.match(await page.locator('#list li').nth(3).innerText(), /skipped/);

  await page.click('#go'); await pass(10); assert.deepEqual(await see(), ['ברכות השחר', '0:50']); assert.equal(await page.innerText('#next'), 'הבא: קרבנות'); await shot('running');
  await pass(50); assert.deepEqual(await see(), ['קרבנות', '0:30'], 'the next part starts by itself');
  await pass(10); await page.click('#go'); await pass(100); assert.deepEqual(await see(), ['קרבנות', '0:20'], 'paused'); assert.equal(await page.isVisible('#over'), true); await shot('paused');
  await page.click('#go'); await pass(20); assert.deepEqual(await see(), ['רבי ישמעאל', '1:30']);
  await pass(80); assert.equal(await page.getAttribute('#now', 'class'), 'last'); await shot('last');
  await pass(22); assert.deepEqual(await see(), ['רבי ישמעאל', '+0:12'], 'it waits here'); assert.equal(await page.innerText('#go'), 'Start next'); await shot('waiting');
  await page.click('#go'); assert.deepEqual(await see(), ['הודו', '2:05'], 'the skipped part is passed over');
  // Closing the page, or a locked phone, never loses the place: it has moved on when it comes back.
  await pass(5); await page.reload(); assert.deepEqual(await see(), ['הודו', '2:00']);
  await page.clock.fastForward(130 * 1000); await pass(1); assert.deepEqual(await see(), ['מזמור שיר', '0:54']);
  // Next, back, and pressing a part.
  await page.click('#skip'); assert.deepEqual(await see(), ['ברוך שאמר', '0:25']);
  await page.click('#back'); assert.deepEqual(await see(), ['מזמור שיר', '1:05']);
  await tap('שמונה עשרה'); assert.deepEqual(await see(), ['שמונה עשרה', '7:00']); await pass(419); assert.deepEqual(await see(), ['שמונה עשרה', '0:01']);
  await pass(1); assert.deepEqual(await see(), ['חזרת הש"ץ', '6:00']); await pass(360); assert.equal((await see())[0], 'תחנון'); await pass(100); assert.equal((await see())[0], 'שומר ישראל', 'והוא רחום is not said on Tuesday');
  await tap('אל תירא'); await pass(11); assert.equal((await see())[0], 'סיום'); assert.equal(await page.innerText('#go'), 'Start again'); await shot('done');
  await pass(60); await page.reload(); assert.equal((await see())[0], 'סיום');
  await page.click('#go'); assert.deepEqual(await see(), ['ברכות השחר', '1:00'], 'the changed times are kept');
  // Left running until the next day: a fresh start.
  await page.click('#go'); await page.clock.fastForward(20 * 3600e3); await page.reload(); assert.deepEqual(await see(), ['ברכות השחר', '1:00']); assert.equal(await page.innerText('#go'), 'Start');
  assert.deepEqual(errors, []);
});

test('a minyan and a yachid, and the days that differ', async t => {
  const { page, errors, see, pass, set, names, off, time, total, setTotal, tap, shot } = await open(t);
  assert.deepEqual(await off(), ['והוא רחום Mon & Thu', 'קריאת התורה Mon & Thu', 'חצי קדיש Mon & Thu', 'יהללו Mon & Thu']);
  await page.click('[data-mode=yachid]'); assert.deepEqual(await names(), PARTS.filter(n => !MINYAN.test(n))); assert.equal(await page.innerText('#total'), 'Takes 39:20'); await shot('yachid');
  // Each keeps its own times, and the choice is remembered.
  await page.click('#change'); await setTotal('30'); assert.equal(await total(), '30:00'); await set('שמע', '400'); await shot('yachid-edit');
  await page.click('[data-mode=minyan]'); assert.equal(await total(), '50:00'); assert.equal(await time('שמע'), 210);
  await page.click('[data-mode=yachid]'); assert.equal(await time('שמע'), 240); await page.click('#change'); await page.reload(); assert.equal((await names()).length, PARTS.filter(n => !MINYAN.test(n)).length);
  // Changing over in the middle keeps the place, or goes on to the next part that is said.
  await page.click('[data-mode=minyan]'); await page.click('#go'); await tap('שמע'); await pass(10); await page.click('[data-mode=yachid]'); assert.equal((await see())[0], 'שמע');
  await page.click('[data-mode=minyan]'); await tap('חזרת הש"ץ'); await pass(5); await page.click('[data-mode=yachid]'); assert.equal((await see())[0], 'תחנון'); assert.equal(await page.innerText('#go'), 'Next'); assert.equal(await page.innerText('#skip'), 'Pause');
  // No Tachanun is for today only, and leining can be pressed on any day.
  await page.click('[data-mode=minyan]'); await page.click('#change'); await page.check('#notach'); assert.equal(await total(), '46:25'); await page.click('#change');
  assert.deepEqual((await off()).filter(x => /no Tachanun/.test(x)).map(x => x.replace(' no Tachanun', '')), ['תחנון', 'והוא רחום', 'שומר ישראל', 'למנצח', 'תפלה לדוד']); await shot('notach');
  await tap('קריאת התורה'); assert.deepEqual(await see(), ['קריאת התורה', '5:50']); await pass(351); assert.equal((await see())[0], 'אשרי');
  await page.clock.fastForward(48 * 3600e3); await pass(1); assert.equal(await page.innerText('#go'), 'Start', 'left open for two days'); assert.deepEqual(await off(), [], 'Thursday, with Tachanun again'); assert.equal(await page.innerText('#total'), 'Takes 60:00');
  assert.deepEqual(errors, []);
});

test('a total is split between the parts', async t => {
  const { page, errors, total, setTotal, time, set, row, shot } = await open(t);
  const sum = async () => { let n = 0; for (const [i, x] of PARTS.entries()) { const [m, s] = (await page.locator('#edit tbody tr').nth(i).locator('.time input').inputValue()).split(':'); if (!(await page.locator('#edit tbody tr').nth(i).getAttribute('class'))) n += m * 60 + +s; } return n; };
  await page.click('#change');
  for (const [typed, seconds] of [['15', 900], ['100', 6000], ['3530', 2130], ['45:00', 2700], ['37', 2220], ['50', 3000]]) { await setTotal(typed); assert.equal(await sum(), seconds, typed); if (typed === '15') { assert.equal(await time('שמונה עשרה'), 125); assert.equal(await time('שמע'), 65); await shot('fifteen'); } }
  assert.equal(await time('שמונה עשרה'), 420); assert.equal(await time('ברכות השחר'), 160); assert.equal(await time('והוא רחום'), 205, 'back where it began');
  await page.click('#sum [data-by="-60"]'); assert.equal(await total(), '49:00'); assert.equal(await sum(), 2940); await page.click('#sum [data-by="60"]'); await page.click('#sum [data-by="60"]'); assert.equal(await total(), '51:00');
  // A part that was changed stays bigger next to the others, and a skipped one stays skipped.
  await setTotal('50'); await set('שמע', '700'); assert.equal(await total(), '53:30'); await set('קרבנות', '0'); await setTotal('25'); assert.equal(await sum(), 1500);
  assert.ok(Math.abs(await time('שמע') - 199) < 6, String(await time('שמע'))); assert.equal(await time('קרבנות'), 0);
  await setTotal('2'); assert.equal(await total(), '10:00'); assert.equal(await sum(), 600); await setTotal('999'); assert.equal(await total(), '180:00');
  await page.click('#change'); assert.equal(await page.innerText('#total'), 'Takes 180:00'); await page.reload(); assert.equal(await page.innerText('#total'), 'Takes 180:00');
  assert.deepEqual(errors, []);
});

test('fits every screen', async t => {
  const { page, shot, tap } = await open(t, { day: '2026-12-31' });
  await tap('מזמור לתודה'); await page.click('#go'); await page.clock.runFor(3000);
  for (const [w, h] of [[320, 560], [360, 640], [412, 840], [840, 412], [1280, 720]]) {
    await page.setViewportSize({ width: w, height: h });
    for (const editing of [false, true]) {
      if (editing) await page.click('#change');
      assert.equal(await page.evaluate(() => document.documentElement.scrollWidth > innerWidth || document.documentElement.scrollHeight > innerHeight + 1), false, `${w}x${h} ${editing}`);
      if (editing) assert.ok(await page.evaluate(() => { const e = document.querySelector('#edit'); return e.scrollWidth <= e.clientWidth && [...e.querySelectorAll('tbody td:last-child')].every(d => d.scrollWidth <= d.clientWidth); }), `the times at ${w}`);
      if (!editing) for (const id of ['#name', '#left']) assert.ok(await page.evaluate(q => { const r = document.createRange(); r.selectNodeContents(document.querySelector(q)); const a = r.getBoundingClientRect(), b = document.querySelector('#now').getBoundingClientRect(); return a.left >= b.left && a.right <= b.right && a.top >= b.top - 1 && a.bottom <= b.bottom + 1; }, id), `${id} at ${w}x${h}`);
      await shot(`${w}${editing ? '-edit' : ''}`);
      if (editing) await page.click('#change');
    }
  }
});

test('works without internet once it was opened', async t => {
  const { page, context, errors, server, url, see } = await open(t, { offline: true });
  await page.evaluate(() => navigator.serviceWorker.ready); await page.waitForFunction(async () => (await (await caches.open('shluchim-davening')).keys()).length >= 5);
  // A newer page is opened the first time it is there.
  title = 'Newer Clock'; await page.reload(); assert.equal(await page.title(), 'Newer Clock'); title = 'Davening Clock'; await page.reload(); assert.equal(await page.title(), 'Davening Clock');
  await page.reload(); server.closeAllConnections(); server.close(); await context.setOffline(true);
  await page.goto(url + '?x'); assert.deepEqual(await see(), ['ברכות השחר', '2:40']);
  await page.click('#go'); await page.waitForFunction(() => document.querySelector('#left').textContent === '2:38');
  assert.deepEqual(errors, []);
});

test('is behind the password of the site', async t => {
  const { page } = await open(t, { locked: true });
  assert.equal(await page.isVisible('#site-lock input'), true); assert.equal(await page.isVisible('#name'), false);
});

/* ---------- the leaderboard ---------- */

const day = (d, h = 8) => new Date(`2026-12-${d}T0${h}:00:00`).getTime();
const YACHID = ['hodu', 'mizmorshir', 'boruch', 'sodah', 'yehi', 'ashrei', 'hal1', 'hal2', 'hal3', 'hal4', 'hal5', 'leolam', 'vayevarech', 'yashir', 'yishtabach', 'yotzer', 'ahavas', 'shema', 'emes', 'tehilos', 'shmone', 'ashrei2', 'uva', 'beis', 'shir', 'ein', 'aleinu'];
const row = (name, at, each, more = {}, way = 'yachid') => ({ name, at, way, parts: { ...Object.fromEntries(YACHID.map(p => [p, each])), ...more } });
const saved = page => page.evaluate(() => JSON.parse(localStorage.getItem('chazan-davenings') || '[]'));

const LIST = ['Sample Alef', 'Sample Beis', 'Other Gimmel', 'Sample Tes'];
test('a yachid is timed by pressing Next, and the name comes at the end', async t => {
  const { page, errors, see, pass, tap, shot } = await open(t), jump = s => page.clock.fastForward(s * 1000);
  assert.equal((fs.readFileSync(path.join(root, 'davening/index.html'), 'utf8').match(/const NAMES = (.*);/)[1].match(/'[^']+'/g)).length, 7);
  await page.click('#tops'); assert.equal(await page.locator('#board .who').count(), 4); assert.match(await page.innerText('.hint'), /At the end, tap your name/); await shot('board-empty'); await page.click('#tops');
  await page.click('[data-mode=yachid]'); assert.equal(await page.locator('select, [data-name]').count(), 0, 'no names before the end'); await shot('timed-start');
  await tap('הודו'); await page.click('#go'); assert.equal(await page.innerText('#go'), 'Next'); assert.equal(await page.innerText('#skip'), 'Pause');
  await jump(140); assert.deepEqual(await see(), ['הודו', '+0:15'], 'it waits'); await shot('timed-over');
  await page.click('#go'); await jump(30); await page.click('#skip'); await jump(500); assert.equal(await page.innerText('#go'), 'Continue'); await page.click('#go'); await jump(10);
  await page.click('#go'); assert.equal((await see())[0], 'ברוך שאמר'); await jump(5); await page.reload(); await jump(5);
  // Back carries on with the part where it was.
  await page.click('#back'); assert.deepEqual(await see(), ['מזמור שיר', '0:25']); await jump(3); await page.click('#go'); assert.deepEqual(await see(), ['ברוך שאמר', '0:15']); await jump(10);
  for (let i = 0; i < 40 && await page.innerText('#go') !== 'Finish'; i++) { await page.click('#go'); await jump(20); }
  await page.click('#go'); assert.deepEqual(await page.locator('[data-name]').allInnerTexts(), LIST, 'by last name'); assert.equal((await saved(page)).length, 0); assert.equal(await page.innerText('#next'), ''); await shot('timed-names'); await page.setViewportSize({ width: 1280, height: 720 }); await pass(1); await shot('names-computer'); assert.ok(await page.evaluate(() => { const l = document.querySelector('#list'); return l.scrollHeight <= l.clientHeight && l.scrollWidth <= l.clientWidth; }), 'all the names at once on a computer'); await page.setViewportSize({ width: 412, height: 840 });
  await page.reload(); await page.click('[data-name="Other Gimmel"]'); let all = await saved(page); assert.equal(all.length, 1);
  assert.equal(all[0].name, 'Other Gimmel'); assert.equal(all[0].way, 'yachid');
  assert.equal(all[0].parts.hodu, 140); assert.equal(all[0].parts.mizmorshir, 43, 'without the pause'); assert.equal(all[0].parts.boruch, 20); assert.equal(all[0].parts.brachos, undefined); assert.equal(all[0].parts.shmone, undefined, '20 seconds is not Shemoneh Esrei');
  assert.match(await page.innerText('#next'), /^Parts saved\. \d+ missing for the whole davening\.$/); assert.equal(await page.getAttribute('[data-name="Other Gimmel"]', 'aria-pressed'), 'true'); await shot('timed-done');
  // The wrong name: another one moves it, and the same one again takes it off.
  await page.click('[data-name="Sample Beis"]'); all = await saved(page); assert.deepEqual(all.map(x => x.name), ['Sample Beis']);
  await page.click('[data-name="Sample Beis"]'); assert.equal((await saved(page)).length, 0); assert.equal(await page.innerText('#next'), '');
  await page.click('[data-mode=minyan]'); await page.click('[data-name="Sample Beis"]'); await page.click('[data-mode=yachid]'); await page.reload(); all = await saved(page); assert.deepEqual(all.map(x => [x.name, x.way]), [['Sample Beis', 'yachid']]);
  await page.click('#tops'); assert.match(await page.innerText('[data-part=hodu]'), /2:20\s+Sample Beis/); assert.equal(await page.locator('.hint').count(), 0); await page.click('#tops');
  // The next one, on the same computer. Nothing is saved without a name, or when it is left in the middle.
  await page.click('#go'); assert.equal(await page.innerText('#go'), 'Next'); assert.equal(await page.locator('[data-name]').count(), 0);
  await jump(200); await page.click('#go'); await jump(5); await page.click('#skip'); await page.click('#over'); await page.click('#go'); await jump(200); await page.click('#go'); await jump(20 * 3600); await pass(1);
  assert.equal(await page.innerText('#go'), 'Start'); assert.equal((await saved(page)).length, 1);
  assert.deepEqual(errors, []);
});

test('moving on by itself, or not, is a choice for each', async t => {
  const { page, errors, see, pass, tap, shot } = await open(t); const column = () => page.locator('#edit tbody tr:first-child td:first-child').isVisible();
  await page.click('#change'); assert.equal(await page.isChecked('#auto'), true); assert.equal(await column(), true); await page.click('[data-mode=yachid]'); assert.equal(await page.isChecked('#auto'), false); assert.equal(await column(), false); await shot('edit-yachid');
  await page.check('#auto'); assert.equal(await column(), true); await page.click('#change'); await page.click('#go'); assert.equal(await page.innerText('#go'), 'Pause'); await pass(170); assert.equal((await see())[0], 'קרבנות');
  await tap('אל תירא'); await pass(12); assert.equal((await see())[0], 'סיום'); assert.equal(await page.locator('[data-name]').count(), 0, 'nothing was timed'); await page.reload(); await page.click('#change'); assert.equal(await page.isChecked('#auto'), true);
  await page.click('[data-mode=minyan]'); await page.uncheck('#auto'); await page.click('#change'); await page.click('#go'); await page.click('#go'); assert.equal(await page.innerText('#go'), 'Next');
  assert.deepEqual(errors, []);
});

test('a whole davening counts', async t => {
  const { page, errors, tap } = await open(t); await page.click('[data-mode=yachid]');
  await tap('הודו'); await page.click('#go'); let n = 0; while (await page.innerText('#go') !== 'Finish') { await page.clock.fastForward(90e3); await page.click('#go'); n++; } await page.clock.fastForward(90e3); await page.click('#go'); await page.click('[data-name="Sample Tes"]');
  const total = YACHID.length * 90, says = `${Math.floor(total / 60)}:${String(total % 60).padStart(2, '0')}`;
  assert.ok(n >= YACHID.length); assert.equal(await page.innerText('#next'), `Saved: הודו to עלינו in ${says}`); await page.click('#tops'); assert.match(await page.locator('#board .who').first().innerText(), new RegExp(`Sample Tes[^]*${says}`));
  assert.deepEqual(errors, []);
});

test('the boards: whole davening and each part, today, this week and all time', async t => {
  // 29 December 2026 is a Tuesday.
  const times = [row('Sample Alef', day(29, 6), 30), row('Sample Beis', day(27), 25, { shmone: 300 }), row('Other Gimmel', day(20), 20), row('Sample Alef', day(28), 40, { hodu: 10 }), row('Sample Beis', day(29, 5), 90, { aleinu: undefined }),
    row('Sample Tes', day(29), 9, {}, 'minyan'), row('Somebody Gone', day(29), 5)];
  const { page, errors, shot } = await open(t, { times });
  await page.click('[data-mode=yachid]'); await page.click('#tops');
  const board = async () => (await page.locator('#board ol').first().locator('.who').allInnerTexts()).map(x => x.replace(/\s+/g, ' ').trim());
  const part = async p => (await page.innerText(`[data-part=${p}]`)).replace(/\s+/g, ' ').trim();
  assert.equal(await page.getAttribute('[data-since=all]', 'aria-pressed'), 'true');
  assert.deepEqual(await board(), ['1 Other Gimmel Dec 20, first in 26 parts 9:00', '2 Sample Alef Dec 29, 2 times, average 15:30, first in 1 part 13:30', '3 Sample Beis Dec 27 15:50', 'Sample Tes –'], 'all time');
  assert.equal(await part('hodu'), '0:10 Sample Alef הודו'); await shot('board');
  await page.click('[data-since=week]'); assert.deepEqual((await board()).map(x => x.replace(/^(\d?) ?(\w+ \w+).*/, '$1 $2').trim()), ['1 Sample Alef', '2 Sample Beis', 'Other Gimmel', 'Sample Tes']); assert.equal(await part('shmone'), '0:30 Sample Alef שמונה עשרה');
  await page.click('[data-since=day]'); assert.deepEqual((await board()).map(x => x.slice(-5).trim()), ['13:30', 'eis –', 'mel –', 'Tes –']);
  await page.click('[data-since=all]'); await page.click('[data-part=shmone]'); assert.match(await page.innerText('#boards h2'), /שמונה עשרה/);
  assert.deepEqual((await board()).map(x => x.match(/^(\d?) ?(\w+ \w+)/).slice(1).join(' ').trim() + ' ' + x.split(' ').at(-1)), ['1 Other Gimmel 0:20', '2 Sample Alef 0:30', '3 Sample Beis 1:30', 'Sample Tes –']);
  await page.click('.back'); await page.click('[data-mode=minyan]'); assert.match((await board()).join(), /^Sample Alef –/, 'Sample Tes had no parts of a minyan, so not the whole davening'); assert.equal(await part('hodu'), '0:09 Sample Tes הודו');
  for (const [w, h] of [[320, 560], [412, 840], [840, 412], [1280, 720], [1920, 1000]]) {
    await page.setViewportSize({ width: w, height: h }); await shot('board-' + w);
    assert.equal(await page.evaluate(() => [document.documentElement, document.querySelector('#board')].some(e => e.scrollWidth > e.clientWidth)), false, `board at ${w}`);
    await page.click('#tops'); assert.equal(await page.evaluate(() => document.documentElement.scrollWidth > innerWidth || document.documentElement.scrollHeight > innerHeight + 1), false, `clock at ${w}`); await shot('named-' + w);
    assert.ok(await page.evaluate(() => { const [a, b] = ['total', 'ends'].map(i => document.getElementById(i).getBoundingClientRect()); return b.left - a.right > 6; }), `the line under the time at ${w}`); await page.click('#tops');
  }
  assert.deepEqual(errors, []);
});

test('the address of the first day leads here', async t => {
  const { page, url } = await open(t, { offline: true }); await page.goto(url.replace('/davening/', '/chazan/')); await page.waitForURL(url); await page.waitForSelector('#go:text("Start")');
});
