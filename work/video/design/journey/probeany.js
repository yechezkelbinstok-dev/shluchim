// names that fade in or out while any part of them is on the picture (half hidden at the edge counts: the owner, Dec 14):
// CLIP=rr1930 node probeany.js [t0 t1]
const { chromium } = require('playwright'); const CLIP = process.env.CLIP || 'rr1930'; const [T0, T1] = process.argv.slice(2).map(Number);
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 120000 });
  console.log(await p.evaluate(([T0, T1]) => { const out = [], NF = C.frames.cam.length, a = T0 ? Math.round(T0 * 60) : 1, z = T1 ? Math.min(NF, Math.round(T1 * 60)) : NF;
    for (const L of LAB) { if (!L.af) continue;
      for (let f = Math.max(1, a); f < z; f++) { const d = L.af[f] - L.af[f - 1]; if (Math.abs(d) < 1e-4) continue;
        const [cx, cy, s, rot = 0] = C.frames.cam[f], co = Math.cos(rot) * s, si = Math.sin(rot) * s, lx = L.xf ? L.xf[f] : L.x, ly = L.yf ? L.yf[f] : L.y;
        const x = co * (lx - cx) - si * (ly - cy) + 960, y = si * (lx - cx) + co * (ly - cy) + 540, kz = typeof kzOf === 'function' ? kzOf(L, s) : 1, bx = L.b.map(v => v * kz);
        if (typeof kzA === 'function' && kzA(L, kz) < 0.02) continue;   // (a name shrunk to a speck with the map is not drawn)
        if (x + bx[2] > 0 && x + bx[0] < 1920 && y + bx[3] > 0 && y + bx[1] < 1080) {
          const whole = x + bx[0] > 0 && x + bx[2] < 1920 && y + bx[1] > 0 && y + bx[3] < 1080;
          out.push(`${(f / 60).toFixed(2)}s ${L.text} (${L.kind}) ${d < 0 ? 'out' : 'in'} ${whole ? 'whole' : 'part'} x ${x.toFixed(0)} y ${y.toFixed(0)}`); f += 40; } } }
    return out.sort((p, q) => parseFloat(p) - parseFloat(q)).join('\n') || 'none'; }, [T0, T1]));
  await b.close(); })();
