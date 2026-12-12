// stills from a journey clip: CLIP=us1930 node shootj.cjs 1 8 12 ...
const { chromium } = require('playwright'); const CLIP = process.env.CLIP || 'us1930';
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.log('err:', e.message)); p.on('console', m => console.log('page:', m.text()));
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 120000 });
  console.log('length', await p.evaluate(() => window.T));
  for (const t of process.argv.slice(2)) { await p.evaluate(t => window.draw(+t), t); await p.locator('#c').screenshot({ path: `out/j_${CLIP}_${t}.jpg`, type: 'jpeg', quality: 85 }); }
  await b.close(); })();
