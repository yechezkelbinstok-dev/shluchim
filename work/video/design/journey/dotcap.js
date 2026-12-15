// stops' dots drawn inside the caption's box (stretches): CLIP=azr node dotcap.js
const { chromium } = require('playwright'); const CLIP = process.env.CLIP;
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 180000 });
  console.log(await p.evaluate(() => { const NF = C.frames.cam.length, runs = new Map(), out = [];
    for (let f = 0; f < NF; f += 6) { const c = capBoxAt(f); if (!c) continue; const bx = c.box;
      for (const o of labelsAt(f)) { if (!(o.da > 0.3) || (o.L.kind !== 'place' && o.L.kind !== 'mark')) continue;
        if (o.x > bx[0] && o.x < bx[2] && o.y > bx[1] - 4 && o.y < bx[3] + 4) { const k = o.L.text, r = runs.get(k) || []; const l = r[r.length - 1];
          if (l && f - l[1] <= 12) l[1] = f; else r.push([f, f, Math.round(o.x), Math.round(o.y)]); runs.set(k, r); } } }
    for (const [k, r] of runs) for (const [a, e, x, y] of r) out.push(`${k}: ${(a / 60).toFixed(1)}-${(e / 60).toFixed(1)} s at ${x},${y}`);
    return out.join('\n') || 'none'; }));
  await b.close(); })();
