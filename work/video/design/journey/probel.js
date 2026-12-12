// every name entry matching a pattern: CLIP=il1929 node probel.js 'Rech|Lod'
const { chromium } = require('playwright'); const CLIP = process.env.CLIP || 'il1929';
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 120000 });
  console.log(await p.evaluate((re) => LAB.filter(L => new RegExp(re).test(L.text)).map(L => { const r = []; let f = 0, N = L.vt.length;
    while (f < N) { if (!L.vt[f]) { f++; continue; } let e = f; while (e < N && L.vt[e]) e++; r.push(`${(f / FPS).toFixed(1)}-${(e / FPS).toFixed(1)}`); f = e; }
    return `${JSON.stringify(L.text)} kind=${L.kind} prio=${L.prio} rank=${L.rank} f0=${L.f0 === undefined ? '-' : (L.f0 / FPS).toFixed(1)} zmin=${L.zmin} xy=${L.x.toFixed(1)},${L.y.toFixed(1)} shows ${r.join(' ')}`; }).join('\n'), process.argv[2]));
  await b.close(); })();
