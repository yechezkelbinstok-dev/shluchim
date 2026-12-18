// CLIP=c NAMES='RUSSIAN EMPIRE,PRUSSIA' node namescan.js : where each such name is drawn (a>0.5, on the picture), and the stretches journey.html held it off (cut off)
const { chromium } = require('playwright');
const CLIP = process.env.CLIP, NAMES = (process.env.NAMES || '').split(',');
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.log('err:', e.message));
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 180000 });
  const R = await p.evaluate((NAMES) => { const NF = C.frames.cam.length, out = [];
    for (const L of LAB) if (NAMES.includes(L.text)) out.push({ t: L.text, kind: L.kind, x: L.x, y: L.y, cuts: L.cuts || [], runs: [] });
    const runs = new Map();
    for (let f = 0; f < NF; f += 3) { const vis = labelsAt(f);
      for (const v of vis) { if (!NAMES.includes(v.L.text) || v.a < 0.5) continue; const bx = v.bx; if (!(bx[2] > 0 && bx[0] < SW && bx[3] > 0 && bx[1] < SH)) continue;
        const k = LAB.indexOf(v.L); const r = runs.get(k); const whole = bx[0] >= 0 && bx[2] <= SW && bx[1] >= 0 && bx[3] <= SH;
        if (r && f - r.fl <= 6) { r.fl = f; if (!whole) r.part++; } else { if (r) out.find(o => o.t === v.L.text && o.x === v.L.x && o.y === v.L.y).runs.push(r); runs.set(k, { ff: f, fl: f, bx: bx.map(Math.round), part: whole ? 0 : 1 }); } } }
    for (const [k, r] of runs) { const L = LAB[k]; out.find(o => o.t === L.text && o.x === L.x && o.y === L.y).runs.push(r); }
    return out; }, NAMES);
  for (const o of R) { console.log(`${o.t} (${o.kind}) at ${Math.round(o.x)},${Math.round(o.y)}`);
    for (const c of o.cuts) console.log('   held off', c.slice(0, 4).join(' '), 'at', c.slice(4, 6).join(','), c.slice(6).map(v => typeof v === 'number' ? Math.round(v) : v).join(' '));
    for (const r of o.runs) console.log(`   drawn ${(r.ff / 60).toFixed(1)}-${(r.fl / 60).toFixed(1)}s box ${r.bx.join(',')}${r.part ? ' (part off the picture ' + r.part + ' samples)' : ''}`); }
  await b.close(); })();
