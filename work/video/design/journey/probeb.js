// what a name runs into at given times, in the frame-by-frame layout: CLIP=il1929 node probeb.js 'Cairo' 15.4 83.5
const { chromium } = require('playwright'); const CLIP = process.env.CLIP || 'il1929';
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 120000 });
  const [nm, ...ts] = process.argv.slice(2);
  console.log(await p.evaluate(([nm, ts]) => { const L = LAB.find(q => q.text === nm); if (!L) return 'none';
    return ts.map(t => { const f = Math.round(+t * FPS), [cx, cy, s, rot = 0] = C.frames.cam[f], co = Math.cos(rot) * s, si = Math.sin(rot) * s, ox = SW / 2 - (co * cx - si * cy), oy = SH / 2 - (si * cx + co * cy);
      const P = A => [co * A.x - si * A.y + ox, si * A.x + co * A.y + oy], [x, y] = P(L);
      const hit = LAB.filter(A => A !== L && A.vt[f]).filter(A => { const [ax, ay] = P(A), b = L.b, c = A.b, p = PAD + 10;
        return x + b[0] < ax + c[2] + p && x + b[2] > ax + c[0] - p && y + b[1] < ay + c[3] + p && y + b[3] > ay + c[1] - p; }).map(A => `${A.text}(${A.kind} p${A.prio} r${A.rank})`);
      return `t=${t} z=${s.toFixed(2)} on=${L.vt[f]} at ${x.toFixed(0)},${y.toFixed(0)} zmin=${L.zmin} rank=${L.rank}: ${hit.join(', ')}`; }).join('\n'); }, [nm, ts]));
  await b.close(); })();
