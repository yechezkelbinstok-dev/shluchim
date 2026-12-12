// every name (and stop dot) whose drawn strength drops or rises while its whole box is inside the picture, for any reason
// (its timeline, the date, the caption): CLIP=ru1915 node probefade.js
const { chromium } = require('playwright'); const CLIP = process.env.CLIP || 'ru1915';
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 120000 });
  console.log(await p.evaluate(() => { const out = [], NF = C.frames.cam.length, prev = new Map(), last = new Map();
    for (let f = 0; f < NF; f++) { draw(f / 60); const now = new Map();
      for (const { L, x, y, ta, za } of VIS) { const a = ta * za, b = L.b, inside = x + b[0] > 0 && x + b[2] < 1920 && y + b[1] > 0 && y + b[3] < 1080; now.set(L, [a, inside, x, y]); }
      for (const L of new Set([...prev.keys(), ...now.keys()])) { const [a0, i0] = prev.get(L) || [0, true], [a1, i1, x, y] = now.get(L) || [0, i0, 0, 0];
        if (Math.abs(a1 - a0) > 0.004 && i0 && i1 && (last.get(L) ?? -99) < f - 40) { out.push(`${(f / 60).toFixed(2)} s  ${L.text} (${L.kind}) ${a1 < a0 ? 'out' : 'in'}  x ${x.toFixed(0)} y ${y.toFixed(0)}`); last.set(L, f); } }
      prev.clear(); for (const [k, v] of now) prev.set(k, v); }
    return out.join('\n') || 'none'; }));
  await b.close(); })();
