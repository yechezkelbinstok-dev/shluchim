// every date string the corner shows, in order, with how long it stays (the owner, Dec 15: "Why does the day before it
// suddenly just appear for a second?", "flashing to chof aleph kislev for some reason then just to kislev"). Exactly what
// is drawn: year alone or full date (full_dates), month only (month_only), the Hebrew day turning at sunset (heb_sunset).
// Lines under MIN seconds (default 1.0) are marked FLASH.
//   CLIP=alter_rebbe node datecheck.js         (writes out/datecheck_CLIP.txt)
const { chromium } = require('playwright'); const fs = require('fs');
const CLIP = process.env.CLIP || 'alter_rebbe', MIN = +(process.env.MIN || 1.0);
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.log('err:', e.message));
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 180000 });
  const R = await p.evaluate(() => { const NF = C.frames.date.length, out = [];
    for (let f = 0; f < NF; f++) { const d = C.frames.date[f], shown = C.stop_date ? Math.min(d, Date.parse(C.stop_date + 'Z')) : d, fa = dateFa(f);
      const k = DS ? DS[f][0] + ' / ' + DS[f][1] : fa > 0 ? dateHe(hebMs(f, shown), shown) + ' / ' + dateEn(shown) : (YH[f] || '') + ' / ' + new Date(shown).getUTCFullYear();
      if (!out.length || out[out.length - 1].k !== k) out.push({ k, f0: f, f1: f, iso: new Date(shown).toISOString().slice(0, 16) }); else out[out.length - 1].f1 = f; }
    return out; });
  const L = R.map(r => { const s = (r.f1 - r.f0 + 1) / 60; return `${(r.f0 / 60).toFixed(2).padStart(7)} s ${s.toFixed(2).padStart(6)} s  ${r.k}   [${r.iso}]${s < MIN ? '   <-- FLASH' : ''}`; });
  fs.writeFileSync(`out/datecheck_${CLIP}.txt`, L.join('\n') + '\n'); console.log(L.join('\n')); await b.close(); })();
