// node detail.mjs <ids.json> <out.json>: each record's detail from therebbesimpact.com's own page function (slowly)
import fs from 'node:fs';
import { createRequire } from 'node:module';
const require = createRequire('/opt/node22/lib/node_modules/');
const { chromium } = require('playwright');
const [idsFile, out] = process.argv.slice(2);
const ids = JSON.parse(fs.readFileSync(idsFile, 'utf8'));
const have = fs.existsSync(out) ? JSON.parse(fs.readFileSync(out, 'utf8')) : {};
const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
const page = await browser.newPage();
await page.goto('https://therebbesimpact.com/', { waitUntil: 'networkidle', timeout: 90000 });
const mod = await page.evaluate(() => [...document.querySelectorAll('link[rel=modulepreload],script[type=module]')].map((x) => x.href || x.src).find((u) => /data\.functions/.test(u)));
let n = 0;
for (const id of ids) {
  if (have[id]) continue;
  try {
    have[id] = await page.evaluate(async ([m, id]) => { const f = await import(m); const r = await f.o({ data: { id } }); return JSON.parse(JSON.stringify(r)); }, [mod, id]);
  } catch (e) { have[id] = { error: String(e).slice(0, 200) }; }
  if (++n % 25 === 0) { fs.writeFileSync(out, JSON.stringify(have)); console.log(n); }
  await page.waitForTimeout(250);
}
fs.writeFileSync(out, JSON.stringify(have));
await browser.close();
console.log('done', n);
