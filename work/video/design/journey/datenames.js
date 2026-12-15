// every name or dot under the date's text (its box from dateBoxAt), while the name is showing (the twin of capnames.js, for the date)
//   CLIP=alter_rebbe node datenames.js
const { chromium } = require('playwright');
const CLIP = process.env.CLIP, MIN = +(process.env.MIN || 0.2);
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 180000 });
  const R = await p.evaluate(MIN => { const NF = C.frames.cam.length, runs = new Map(), out = [], ST = 3;
    for (let f = 0; f < NF; f += ST) { const db = dateBoxAt(f); if (!db) continue;
      const hit = a => a[0] < db[2] && a[2] > db[0] && a[1] < db[3] && a[3] > db[1];
      for (const o of labelsAt(f)) { const k = [];
        if (o.a > 0.3 && hit(o.bx)) k.push('name');
        if (o.da > 0.3 && hit([o.x - 6, o.y - 6, o.x + 6, o.y + 6])) k.push('dot');
        if (!k.length) continue; const key = o.L.kind + ' ' + o.L.text.replace('\n', ' ') + ' (' + k.join('+') + ')', r = runs.get(key) || [], l = r[r.length - 1];
        if (l && f - l[1] <= ST * 4) l[1] = f; else r.push([f, f]); runs.set(key, r); } }
    for (const [k, r] of runs) for (const [a, e] of r) if ((e - a + ST) / 60 >= MIN) out.push([a, `${(a / 60).toFixed(1).padStart(6)}-${(e / 60).toFixed(1).padEnd(6)} s ${((e - a + ST) / 60).toFixed(1).padStart(4)} s  ${k}`]);
    return [JSON.stringify(dateBoxAt(600)), ...out.sort((x, y) => x[0] - y[0]).map(x => x[1])]; }, MIN);
  console.log(R.join('\n')); await b.close(); })();
