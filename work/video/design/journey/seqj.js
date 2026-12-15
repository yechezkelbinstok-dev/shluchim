// a run of frames from a journey clip: CLIP=x OUT=dir node seqj.js t0 t1 [fps]
const { chromium } = require('playwright'); const CLIP = process.env.CLIP, OUT = process.env.OUT;
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.log('err:', e.message));
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 120000 });
  const [t0, t1, fps = 60] = process.argv.slice(2).map(Number); let n = +(process.env.N0 || 0);
  for (let f = Math.round(t0 * 60); f <= Math.round(t1 * 60); f += 60 / fps) { await p.evaluate(t => window.draw(t), f / 60);
    await p.locator('#c').screenshot({ path: `${OUT}/f${String(n++).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 90 }); }
  console.log('frames', n); await b.close(); })();
