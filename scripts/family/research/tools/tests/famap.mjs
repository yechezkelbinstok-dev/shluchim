// the map with the family tree: ?who=, the brothers and sisters, the link to the tree
import { createRequire } from 'module';
const require = createRequire('/opt/node22/lib/node_modules/');
const { chromium } = require('playwright');
const HASH = '986b5e71d314e3a0d9da59fce7ac736348e92877b5304330f35c76a50da04edf';
const [lang, W, ...pids] = process.argv.slice(2);
const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
const ctx = await b.newContext({ viewport: { width: +W, height: 844 } });
await ctx.addInitScript((h) => localStorage.setItem('shetachim-unlock', h), HASH);
const page = await ctx.newPage(); page.setDefaultTimeout(20000);
page.on('pageerror', (e) => console.log('ERROR', e.message));
await page.goto(`http://127.0.0.1:8765/web/index.html?lang=${lang}&who=${encodeURIComponent(pids[0])}`);
await page.waitForSelector('#profile .pf-tree', { timeout: 20000 });
const text = () => page.$eval('#profile .pf-scroll', (x) => x.innerText.split('\n').filter(Boolean).join(' | ').slice(0, 1100));
console.log(lang, W, page.url(), '\n', await text());
await page.waitForTimeout(700); await page.screenshot({ path: `shots/famap-${lang}.png` });
if (lang === 'en') console.log(await page.evaluate(() => {
  const { FAM, PIDX, famOf, sibsOf } = window.__dbg.fam();
  const miss = Object.keys(FAM).filter((k) => !PIDX.byId.has(k)), byN = new Map(); for (const P of PIDX.persons) { const f = famOf(P); if (f) byN.set(f[0], P); }
  let more = 0, nofa = []; for (const P of PIDX.persons) { const f = famOf(P); if (!f) continue; if (!P.father && byN.has(f[1])) nofa.push(P.ls[0].pid + ' <- ' + byN.get(f[1]).ls[0].pid); }
  return { inTree: byN.size, unknownPids: miss.slice(0, 8), nMiss: miss.length, fatherOnMapUnlinked: nofa.length, nofa: nofa.slice(0, 12), withSibs: PIDX.persons.filter((P) => sibsOf(P).length).length };
}));
for (const id of pids.slice(1)) { await page.evaluate((x) => { const w = document.querySelector('#profile .pf-row[data-pid]'); w.dataset.pid = x; w.click(); }, id); await page.waitForTimeout(150); console.log('==', id, await text()); }
await page.click('#profile .pf-tree'); await page.waitForSelector('html[data-ready] .p.me'); console.log('tree:', page.url(), await page.$eval('.p.me', (x) => x.innerText.replace(/\n/g, ' ')));
await page.click('#prof a[href*="who="]'); await page.waitForSelector('#profile .pf-tree', { timeout: 20000 }); console.log('back on the map:', page.url());
await b.close();
