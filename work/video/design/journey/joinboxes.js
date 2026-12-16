// the names drawn on a clip's first frame, each with the spot it stands for (its dot, or a country's point) and the box of its
// letters on the picture, for morph_join.py: there each name glides whole with its spot, so its letters are not bent apart from
// the same name on the other map (Pskov, Memel and Dvinsk stood doubled halfway through the blend at the Riga join, Dec 16)
//   CLIP=rr1930 node joinboxes.js [FRAME]            (writes out/CLIP_joinboxes.json)
const { chromium } = require('playwright'); const fs = require('fs');
const CLIP = process.env.CLIP, F = Number(process.argv[2] || 0);
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.log('err:', e.message));
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 120000 });
  const r = await p.evaluate(f => labelsAt(f).filter(o => o.a > 0.01).map(o => ({ text: o.L.text, x: o.x, y: o.y, a: o.a, bx: o.bx })), F);
  fs.writeFileSync(`out/${CLIP}_joinboxes.json`, JSON.stringify(r)); console.log(r.map(o => `${o.text} ${o.x.toFixed(1)},${o.y.toFixed(1)} a${o.a.toFixed(2)} [${o.bx.map(v => v.toFixed(0))}]`).join('\n'));
  await b.close(); })();
