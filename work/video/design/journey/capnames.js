// every name or dot under a caption's text: each line's own box (not the whole width of the caption), while the caption is
// over half strength and the name or dot is showing (the owner's rule: names readable, nothing under the caption's text). The
// stops' check (dotcap.js) looked only at his stops' dots; this looks at every name on the map: towns, his stops, countries.
//   CLIP=alter_rebbe node capnames.js        (writes out/capnames_CLIP.txt; MIN=0.2 s by default)
const { chromium } = require('playwright'); const fs = require('fs');
const CLIP = process.env.CLIP, MIN = +(process.env.MIN || 0.2);
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 180000 });
  const R = await p.evaluate(MIN => { const NF = C.frames.cam.length, runs = new Map(), out = [], ST = 3;
    g.save(); g.font = `500 42px ${SANS}, ${HEB}`; const W = new Map(), wid = t => { if (!W.has(t)) W.set(t, g.measureText(t).width); return W.get(t); };
    for (let f = 0; f < NF; f += ST) { const c = capAt(f); if (!c || c.a < 0.5) continue; const n = c.lines.length;
      const LB = c.lines.map((t, i) => { const y = SH - 64 - (n - 1) * 56 + i * 56, w = wid(t); return [SW / 2 - w / 2 - 6, y - 36, SW / 2 + w / 2 + 6, y + 12]; });
      const hit = (a) => LB.some(l => a[0] < l[2] && a[2] > l[0] && a[1] < l[3] && a[3] > l[1]);
      for (const o of labelsAt(f)) { const k = [];
        if (o.a > 0.3 && hit(o.bx)) k.push('name');
        if (o.da > 0.3 && hit([o.x - 6, o.y - 6, o.x + 6, o.y + 6])) k.push('dot');
        if (!k.length) continue; const key = o.L.kind + ' ' + o.L.text.replace('\n', ' ') + ' (' + k.join('+') + ')', r = runs.get(key) || [], l = r[r.length - 1];
        if (l && f - l[1] <= ST * 4) l[1] = f; else r.push([f, f, c.c.text.slice(0, 40)]); runs.set(key, r); } }
    g.restore();
    for (const [k, r] of runs) for (const [a, e, t] of r) if ((e - a + ST) / 60 >= MIN) out.push([a, `${(a / 60).toFixed(1).padStart(6)}-${(e / 60).toFixed(1).padEnd(6)} s ${((e - a + ST) / 60).toFixed(1).padStart(4)} s  ${k}  under "${t}…"`]);
    return out.sort((x, y) => x[0] - y[0]).map(x => x[1]); }, MIN);
  fs.writeFileSync(`out/capnames_${CLIP}.txt`, R.join('\n') + '\n'); console.log(R.join('\n') || 'none'); await b.close(); })();
