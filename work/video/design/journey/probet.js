// who hides a name at given clip times: CLIP=il1929 node probet.js 'Meron' 42.5 43 43.5 44
const { chromium } = require('playwright'); const CLIP = process.env.CLIP || 'il1929';
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 120000 });
  const [nm, ...ts] = process.argv.slice(2);
  console.log(await p.evaluate(([nm, ts]) => { const L = LAB.find(q => q.text === nm); if (!L) return 'none'; const out = [];
    const order = LAB.slice().sort((a, b) => a.prio - b.prio || a.rank - b.rank || b.w - a.w);
    for (const t of ts) { const z = +t > 0 ? C.frames.cam[Math.round(+t * FPS)][2] : Math.exp(LZ0 + (LZ1 - LZ0) * (-t) / (ZG - 1)), gi = Math.round(zgf(z));
      let who = []; for (const A of order) { if (A === L) break; if (!A.v[gi]) continue; const rr = (L.rot + A.rot) / 2, c = Math.cos(rr), s_ = Math.sin(rr), dx = L.x - A.x, dy = L.y - A.y, sx = (c * dx - s_ * dy) * z, sy = (s_ * dx + c * dy) * z;
        if (sx + L.b[0] < A.b[2] + PAD && sx + L.b[2] > A.b[0] - PAD && sy + L.b[1] < A.b[3] + PAD && sy + L.b[3] > A.b[1] - PAD) who.push(A.text + '(' + A.kind + ')'); }
      out.push(`t=${t} z=${z.toFixed(2)} gi=${gi} v=${L.v[gi]} a=${alphaAt(L, z).toFixed(2)} af=${+t > 0 ? L.af[Math.round(+t * FPS)].toFixed(2) : "-"} blocked by: ${who.join(', ')}`); }
    return JSON.stringify({ side: L.sd, zt: L.zt }) + '\n' + out.join('\n'); }, [nm, ts]));
  await b.close(); })();
