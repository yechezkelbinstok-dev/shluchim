// the join: each name of the clip before's last picture, here at frame 0 and after the carry fade; and any other name on frame 0
const { chromium } = require('playwright');
const CLIP = process.env.CLIP;
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.log('err:', e.message));
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 180000 });
  const R = await p.evaluate(() => { const f1 = Math.round((C.carry.hold + C.carry.fade + 0.2) * FPS), out = [];
    const onp = o => o.bx[2] > 0 && o.bx[0] < SW && o.bx[3] > 0 && o.bx[1] < SH;
    const A0 = new Map(labelsAt(0).filter(o => onp(o) && o.a > 0.02).map(o => [o.L.text, o])), A1 = new Map(labelsAt(f1).filter(o => o.a > 0.02).map(o => [o.L.text, o]));
    for (const n of C.carry.names) { const L = LAB.find(L => L.text === n), o = A0.get(n), q = A1.get(n);
      out.push(`${n}: f0 ${o ? o.a.toFixed(2) + ' at ' + Math.round(o.x) + ',' + Math.round(o.y) : 'NOT DRAWN'}; after ${q ? q.a.toFixed(2) : '-'}${L && L.carried ? ' (' + L.carried + ')' : ''}${L ? '' : ' (no label)'}`); }
    for (const [n, o] of A0) if (!C.carry.names.includes(n)) out.push(`EXTRA on frame 0: ${n} ${o.a.toFixed(2)} at ${Math.round(o.x)},${Math.round(o.y)}`);
    return out; });
  console.log(R.join('\n')); await b.close(); })();
