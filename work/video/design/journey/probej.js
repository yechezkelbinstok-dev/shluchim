// what the name layout decided for given names: CLIP=il1929 node probej.js 'Bnei Brak' 29
const { chromium } = require('playwright'); const CLIP = process.env.CLIP || 'il1929';
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 120000 });
  const [nm, z] = process.argv.slice(2);
  console.log(await p.evaluate(([nm, z]) => { const L = LAB.find(q => q.text === nm); if (!L) return 'none';
    const near = LAB.filter(A => A !== L && Math.hypot(A.x - L.x, A.y - L.y) * z < 300).map(A => `${A.text}(${A.kind},p${A.prio},r${A.rank}) a=${alphaAt(A, +z).toFixed(2)} side=${A.sd ? A.sd[2] + A.sd[0] + ',' + A.sd[1] : 'c'}`);
    return JSON.stringify({ side: L.sd, zt: L.zt, rank: L.rank, alpha: alphaAt(L, +z), b: L.b }) + '\n' + near.join('\n'); }, [nm, z]));
  await b.close(); })();
