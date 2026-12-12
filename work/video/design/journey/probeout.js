// names that fade out (or in) while fully inside the picture, and names passing under the date or caption: CLIP=ru1915 node probeout.js
const { chromium } = require('playwright'); const CLIP = process.env.CLIP || 'ru1915';
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 120000 });
  console.log(await p.evaluate(() => { const out = [], NF = C.frames.cam.length;
    for (const L of LAB) { if (!L.af) continue;
      for (let f = 1; f < NF; f++) { const d = L.af[f] - L.af[f - 1]; if (Math.abs(d) < 1e-4) continue;
        const [cx, cy, s, rot = 0] = C.frames.cam[f], co = Math.cos(rot) * s, si = Math.sin(rot) * s;
        const x = co * (L.x - cx) - si * (L.y - cy) + 960, y = si * (L.x - cx) + co * (L.y - cy) + 540, bx = L.b;
        if (x + bx[0] > 0 && x + bx[2] < 1920 && y + bx[1] > 0 && y + bx[3] < 1080) { out.push(`${L.text} (${L.kind}) ${d < 0 ? 'out' : 'in'} at ${(f / 60).toFixed(2)} s, x ${x.toFixed(0)} y ${y.toFixed(0)}`); f += 40; } } }
    // names drawn under the date or the caption (passing beneath them as the map slides), with how long
    const NF2 = C.frames.cam.length;
    for (const L of LAB) { if (!L.af) continue; let run = 0, f0 = 0;
      for (let f = 0; f <= NF2; f++) { let u = false;
        if (f < NF2 && L.af[f] > 0.01) { const [cx, cy, s, rot = 0] = C.frames.cam[f], co = Math.cos(rot) * s, si = Math.sin(rot) * s;
          const x = co * (L.x - cx) - si * (L.y - cy) + 960, y = si * (L.x - cx) + co * (L.y - cy) + 540, bk = [x + L.b[0], y + L.b[1], x + L.b[2], y + L.b[3]], c = capAt(f);
          u = bk[2] > 0 && bk[0] < 1920 && bk[3] > 0 && bk[1] < 1080 && (gap(bk, dateBoxAt(f)) < 6 || (c && gap(bk, c.box) < 6)); }
        if (u) { if (!run) f0 = f; run++; } else if (run) { out.push(`${L.text} (${L.kind}) passes under the date or caption ${(f0 / 60).toFixed(2)}-${(f / 60).toFixed(2)} s`); run = 0; } } }
    return out.join('\n') || 'none'; }));
  await b.close(); })();
