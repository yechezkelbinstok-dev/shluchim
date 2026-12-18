// CLIP=c node dumpdraw.js : every 10th frame, the boxes of the names drawn, the date's and the caption's boxes (out/draw_CLIP.json)
const { chromium } = require('playwright'); const fs = require('fs');
const CLIP = process.env.CLIP, STEP = +(process.env.STEP || 10);
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.log('err:', e.message));
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 180000 });
  const R = await p.evaluate((STEP) => { const NF = C.frames.cam.length, out = [];
    for (let f = 0; f < NF; f += STEP) { const c = capBoxAt(f);
      out.push({ f, d: dateBoxAt(f), c: c && c.a > 0.05 ? c.box : null, n: labelsAt(f).filter(v => v.a > 0.3).map(v => [v.L.text, v.L.kind, ...v.bx.map(Math.round)]) }); }
    return out; }, STEP);
  fs.writeFileSync(`out/draw_${CLIP}.json`, JSON.stringify(R)); console.log('frames', R.length); await b.close(); })();
