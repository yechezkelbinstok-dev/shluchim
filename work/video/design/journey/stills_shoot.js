// stills of a built clip at the given seconds: node shoot.js WORKDIR CLIP OUTDIR t1 t2 ...
const { chromium } = require('playwright'); const [W, CLIP, OUT, ...TS] = process.argv.slice(2);
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.log('err:', e.message));
  await p.goto('file://' + W + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 180000 });
  console.log(CLIP, 'length', await p.evaluate(() => window.T));
  for (const t of TS) { await p.evaluate(t => window.draw(+t), t); await p.locator('#c').screenshot({ path: `${OUT}/new_${t}.jpg`, type: 'jpeg', quality: 85 }); }
  await b.close(); })();
