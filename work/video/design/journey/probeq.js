// a name's showings over the clip (seconds), from the frame-by-frame layout: CLIP=il1929 node probeq.js 'Meron' 'Lod'
const { chromium } = require('playwright'); const CLIP = process.env.CLIP || 'il1929';
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 120000 });
  console.log(await p.evaluate((names) => names.map(nm => { const L = LAB.find(q => q.text === nm); if (!L) return nm + ': none'; const r = []; let f = 0, N = L.vt.length;
    while (f < N) { if (!L.vt[f]) { f++; continue; } let e = f; while (e < N && L.vt[e]) e++; r.push(`${(f / FPS).toFixed(1)}-${(e / FPS).toFixed(1)}`); f = e; }
    return `${nm} (f0 ${L.f0 === undefined ? '-' : (L.f0 / FPS).toFixed(1)}): ` + r.join(' '); }).join('\n'), process.argv.slice(2)));
  await b.close(); })();
