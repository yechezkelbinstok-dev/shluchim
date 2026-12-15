// every caption against what the picture shows while it is up (the owner, Dec 15: "the captions do not align at all with the
// things": the Alter Rebbe sat in Liozna under "arrested ... and taken to Peterburg" and was only taken once it had gone, and
// Yud-Tes and Chof Kislev were shown at the wrong times of day). For each caption, while it is readable (over half strength):
//  - the Hebrew and English dates shown (as drawn: after sunset where the clip asks for it, held at 'stop_date')
//  - how much of it he spends moving, and on which legs
//  - whether he sets out within 3 s after it goes (a caption about a journey ending before the journey starts), or arrives
//    within 3 s before it comes up
//   CLIP=alter_rebbe node capcheck.js            (writes out/capcheck_CLIP.txt)
const { chromium } = require('playwright'); const fs = require('fs');
const CLIP = process.env.CLIP || 'alter_rebbe';
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.log('err:', e.message));
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 180000 });
  const R = await p.evaluate(() => {
    const NF = C.frames.cam.length, FPS = 60, D = C.frames.dist, out = [];
    const legAt = f => { const d = D[f]; for (let i = 0; i < C.legs.length; i++) { const L = C.legs[i]; if (d > L.d0 + 0.5 && d < L.d1 - 0.5) return i; } return -1; };
    const dates = f => { const d = C.frames.date[f], shown = C.stop_date ? Math.min(d, Date.parse(C.stop_date + 'Z')) : d;
      return DS ? DS[f].slice(0, 2) : [dateHe(hebMs(f, shown), shown), dateEn(shown)]; };
    for (const c of C.captions) {
      const f0 = Math.max(0, c.f0 + 15), f1 = Math.min(NF - 1, c.f1 - 15); if (f1 < f0) continue;
      const he = [], legs = new Set(); let mv = 0;
      for (let f = f0; f <= f1; f++) { const [h, e] = dates(f), k = h + ' / ' + e;
        if (!he.length || he[he.length - 1].k !== k) he.push({ k, t: f / FPS }); const l = legAt(f); if (l >= 0) { mv++; legs.add(l); } }
      let after = -1; for (let f = c.f1; f < Math.min(NF, c.f1 + 3 * FPS); f++) if (legAt(f) >= 0) { after = f; break; }
      let before = -1; for (let f = c.f0; f > Math.max(0, c.f0 - 3 * FPS); f--) if (legAt(f) >= 0) { before = f; break; }
      out.push({ text: c.text, t0: c.f0 / FPS, t1: c.f1 / FPS, he, mv: mv / (f1 - f0 + 1), legs: [...legs],
        after: after >= 0 && !mv ? [(after - c.f1) / FPS, legAt(after)] : null, before: before >= 0 && !mv ? (c.f0 - before) / FPS : null });
    }
    return out; });
  const L = R.map((r, i) => `${String(i).padStart(2)} ${r.t0.toFixed(1)}-${r.t1.toFixed(1)} s  moving ${Math.round(r.mv * 100)}%${r.legs.length ? ' legs ' + r.legs.join(',') : ''}`
    + (r.after ? `  | SETS OUT ${r.after[0].toFixed(1)} s AFTER IT GOES (leg ${r.after[1]})` : '') + (r.before !== null ? `  | arrived ${r.before.toFixed(1)} s before` : '')
    + '\n     ' + r.text.slice(0, 120) + '\n     ' + r.he.map(h => `${h.t.toFixed(1)}s ${h.k}`).join('  ->  '));
  fs.writeFileSync(`out/capcheck_${CLIP}.txt`, L.join('\n') + '\n'); console.log(L.join('\n')); await b.close(); })();
