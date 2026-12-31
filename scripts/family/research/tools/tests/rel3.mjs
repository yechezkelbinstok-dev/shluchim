// the choice of ways between two people: nearest, by blood, any other; the address, Back, and how long it takes on a slow phone
import { createRequire } from 'module'; const { chromium } = createRequire('/')('playwright');
const [lang = 'en', w = '390', h = '844', slow = '1', ...prs] = process.argv.slice(2);
const b = await chromium.launch(), c = await b.newContext({ viewport: { width: +w, height: +h }, deviceScaleFactor: 1, hasTouch: +w < 760, isMobile: +w < 760 }), p = await c.newPage(); const bad = [];
p.on('pageerror', (e) => bad.push('ERR ' + e.message)); p.on('console', (m) => m.type() === 'error' && bad.push('console ' + m.text()));
await c.addInitScript((l) => { localStorage.setItem('shetachim-unlock', '986b5e71d314e3a0d9da59fce7ac736348e92877b5304330f35c76a50da04edf'); localStorage.setItem('shetachim-lang', l); }, lang);
p.setDefaultTimeout(8000); const U = 'http://127.0.0.1:8765/web/family.html';
await p.goto(U + (lang === 'he' ? '?lang=he' : '')); await p.waitForSelector('html[data-ready]', { timeout: 30000 }).catch(() => {});
if (+slow > 1) { const s = await c.newCDPSession(p); await s.send('Emulation.setCPUThrottlingRate', { rate: +slow }); }
const who = () => p.evaluate(() => ({ h: document.querySelector('#who h1')?.textContent, sub: document.querySelector('#who .sub')?.textContent?.slice(0, 120), on: [...document.querySelectorAll('.seg button')].map((x) => x.textContent + (x.getAttribute('aria-pressed') === 'true' ? '*' : '') + (x.classList.contains('off') ? '-' : '')).join('/'), q: decodeURIComponent(location.search), cards: __tree.chart().cards.length }));
const pairs = prs.length ? prs.map((x) => x.split('>')) : [['Yosef Levin', 'Yehuda Krinsky'], ['Levi Matusof', 'Mendel Matusof'], ['Yechezkel Binstok', 'Berel Shemtov']];
for (const [x, y] of pairs) {
  await p.evaluate(([x, y]) => { const f = (n) => __tree.P.findIndex((q) => q.n[0] === n); const a = f(x), b = f(y); __tree.openAt(a, {}); __tree.relate(a, b); }, [x, y]);
  console.log(`== ${x} > ${y}`, JSON.stringify(await who()));
  await p.screenshot({ path: `rr/rel_${lang}_${w}_1.png` });
  await p.click('.seg [data-by="blood"]'); await p.waitForTimeout(150); console.log(' blood', JSON.stringify(await who()));
  const t = Date.now(); await p.click('.seg [data-by="all"]'); await p.waitForSelector('.wy', { timeout: 20000 }); console.log(' list in', Date.now() - t, 'ms');
  const rows = await p.$$eval('.wy', (l) => l.map((x) => x.innerText.replace(/\n/g, ' | ').slice(0, 260))); rows.forEach((r) => console.log('   ', r));
  await p.waitForTimeout(250); await p.screenshot({ path: `rr/rel_${lang}_${w}_2.png` });
  const sc = await p.evaluate(() => { const s = document.querySelector('.sheet'); return [s.scrollHeight, s.clientHeight, s.scrollWidth - s.clientWidth]; }); console.log(' sheet', sc.join(' '));
  if (rows.length > 1) { await p.click(`.wy >> nth=${Math.min(2, rows.length - 1)}`); await p.waitForTimeout(400); console.log(' picked', JSON.stringify(await who())); await p.screenshot({ path: `rr/rel_${lang}_${w}_3.png` });
    const q = await who(); await p.reload(); await p.waitForSelector('html[data-ready]'); const r = await who(); console.log(' reload', r.h === q.h && r.on === q.on ? 'same' : 'DIFFERENT ' + JSON.stringify(r));
    await p.click('.seg [data-by=""]'); await p.waitForTimeout(200); console.log(' nearest', (await who()).on); await p.goBack(); await p.waitForTimeout(400); const z = await who(); console.log(' back', z.h === q.h ? 'same' : 'DIFFERENT ' + JSON.stringify(z)); }
  else await p.keyboard.press('Escape');
}
console.log(bad.length ? bad.join('\n') : 'no errors'); await b.close();
