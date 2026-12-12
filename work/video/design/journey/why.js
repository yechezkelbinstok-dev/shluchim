// why a name is off the map at some moments: CLIP=il1929 node why.js "Tel Aviv" t0 t1 step
// prints, at each time, whether the name is shown, its zoom limits, whether it sits under the date or caption, and which shown names it hits
const { chromium } = require('playwright'); const CLIP = process.env.CLIP || 'ru1915'; const [NAME, t0, t1, st] = process.argv.slice(2);
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 120000 });
  console.log(await p.evaluate(([NAME, t0, t1, st]) => { const out = [], NF = C.frames.cam.length;
    const pos = (L, f) => { const [cx, cy, s, rot = 0] = C.frames.cam[f], co = Math.cos(rot) * s, si = Math.sin(rot) * s;
      return [co * (L.x - cx) - si * (L.y - cy) + 960, si * (L.x - cx) + co * (L.y - cy) + 540]; };
    for (const L of LAB.filter(L => L.text === NAME)) for (let t = +t0; t <= +t1 + 1e-9; t += +st) { const f = Math.min(NF - 1, Math.round(t * 60)), s = C.frames.cam[f][2];
      const [x, y] = pos(L, f), bk = [x + L.b[0], y + L.b[1], x + L.b[2], y + L.b[3]], c = capAt(f);
      const und = gap(bk, dateBoxAt(f)) < 6 ? 'date' : c && gap(bk, c.box) < 6 ? 'caption' : '';
      const hits = LAB.filter(A => A !== L && A.af && A.af[f] > 0.01).filter(A => { const [ax, ay] = pos(A, f), a = [ax + A.b[0], ay + A.b[1], ax + A.b[2], ay + A.b[3]]; return gap(bk, a) < 4; }).map(A => A.text);
      out.push(`${t.toFixed(1)} ${L.kind} a${L.af[f].toFixed(2)} z${s.toFixed(1)} [${L.zmin.toFixed(1)}-${L.zmax}] at ${x.toFixed(0)},${y.toFixed(0)} ${und} ${hits.join(', ')}`); }
    return out.join('\n'); }, [NAME, t0, t1, st]));
  await b.close(); })();
