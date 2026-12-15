// a place's dot on the picture and the date, every quarter second: CLIP=mit node probexy.js Rogatchov 44 56
const { chromium } = require('playwright'); const CLIP = process.env.CLIP || 'mit';
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 120000 });
  console.log(await p.evaluate(([name, t0, t1]) => { const L = LAB.find(l => l.text === name); const out = [];
    for (let f = Math.round(t0 * 60); f < Math.round(t1 * 60); f += 15) { const M = camMW(f); const x = M[0] * L.x + M[2] * L.y + M[4], y = M[1] * L.x + M[3] * L.y + M[5];
      out.push(`${(f / 60).toFixed(2)} ${new Date(C.frames.date[f]).toISOString().slice(0, 13)} x=${x.toFixed(0)} y=${y.toFixed(0)}`); }
    return out.join('\n'); }, [process.argv[2], +process.argv[3], +process.argv[4]]));
  await b.close(); })();
