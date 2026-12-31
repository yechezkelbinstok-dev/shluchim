import { createRequire } from 'module'; const { chromium } = createRequire('/opt/node22/lib/node_modules/')('playwright');
import fs from 'fs'; const P = JSON.parse(fs.readFileSync('/home/user/shluchim/web/data/family.json')).p, id = (n) => P.findIndex((p) => p.n[0] === n);
const b = await chromium.launch();
for (const lang of ['en', 'he']) {
  const c = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1, hasTouch: true });
  await c.addInitScript((l) => { localStorage.setItem('shetachim-unlock', '986b5e71d314e3a0d9da59fce7ac736348e92877b5304330f35c76a50da04edf'); localStorage.setItem('shetachim-lang', l); }, lang);
  const p = await c.newPage(); p.on('pageerror', (e) => console.log('ERR', e.message));
  for (const [x, y] of [['Masha Arshinov', 'Mirel Deitsch'], ['Zalman Yehuda Arshinov', 'Yosef Yitzchok Deitsch'], ['Esther Arshinov', 'Nechemia Deitsch'], ['Yechezkel Binstok', 'Berel Shemtov'], ['Yisroel Binstok', 'Sholom Yeshaya Deitsch']]) {
    if (id(x) < 0 || id(y) < 0) { console.log('none', x, y); continue; }
    await p.goto(`http://127.0.0.1:8765/web/family.html?lang=${lang}`); await p.waitForSelector('#who .nm, #who h1'); await p.click('[data-rel]'); await p.waitForSelector('.ask');
    const ins = p.locator('.ask input'), k = lang === 'he' ? 1 : 0;
    for (const [i, n] of [[0, x], [1, y]]) { const q = P[id(n)].n[k]; await ins.nth(i).fill(q); await p.locator('.ask + .hits button').first().tap(); await p.waitForTimeout(250); }
    await p.waitForTimeout(500); console.log(lang, x, '>', y, ':', (await p.locator('#who').innerText()).replace(/\n+/g, ' / ').slice(0, 400)); await p.screenshot({ path: `shots/link-${lang}-${x.split(' ')[0]}.png` });
  }
  await c.close();
}
await b.close();
