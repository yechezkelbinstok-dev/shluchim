import { createRequire } from 'module'; const { chromium, devices } = createRequire('/opt/node22/lib/node_modules/')('playwright');
import fs from 'fs'; const P = JSON.parse(fs.readFileSync('/home/user/shluchim/web/data/family.json')).p, b = await chromium.launch();
const at = (n, f) => P.findIndex((x) => x.n[0] === n && (!f || f(x)));
const who = [['zhurba', at('Mendel Zhurba')], ['chai', at('Chai Cohen')], ['elie', at('Eliyahu Cohen', (x) => x.b === 5701)], ['klotzker', at('Eliyahu Klotzker')], ['cohen', at('Mendy Cohen', (x) => x.p && P[x.p[0]]?.b === 5701)]];
const c = await b.newContext({ ...devices['Pixel 7'] }); await c.addInitScript(() => { localStorage.setItem('shetachim-unlock', '986b5e71d314e3a0d9da59fce7ac736348e92877b5304330f35c76a50da04edf'); localStorage.setItem('shetachim-lang', 'en'); });
const p = await c.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
for (const [k, i] of who) { await p.goto(`http://127.0.0.1:8765/web/family.html?p=${encodeURIComponent("#" + i)}`); await p.waitForSelector('#who .nm, #who h1'); await p.waitForTimeout(700); await p.screenshot({ path: `rr/${k}.png` }); console.log(k, i, (await p.locator('#who').innerText()).replace(/\n+/g, ' / ').slice(0, 300)); }
console.log('obm on page', /\bobm\b/i.test(await p.content()), errs.join(';')); await b.close();
