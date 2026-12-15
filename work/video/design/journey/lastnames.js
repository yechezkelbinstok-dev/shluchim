// the names on the picture at a clip's last frame (drawn at all, some of their box on the picture), for the clip that goes on
// from it ('carry': journey.py reads out/CLIP_lastnames.json, and on its first frame names only these; and lastsides.json):
//   CLIP=alter_rebbe node lastnames.js
const { chromium } = require('playwright'); const fs = require('fs');
const CLIP = process.env.CLIP;
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.log('err:', e.message));
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 180000 });
  const R = await p.evaluate(() => { const f = C.frames.cam.length - 1;
    return labelsAt(f).filter(o => o.a > 0.02 && o.bx[2] > 0 && o.bx[0] < SW && o.bx[3] > 0 && o.bx[1] < SH).map(o => [o.L.text, o.L.si ?? -1]); });
  const names = [...new Set(R.map(r => r[0]))].sort(); fs.writeFileSync(`out/${CLIP}_lastnames.json`, JSON.stringify(names) + '\n');
  // (and the side each stop's or town's name stood on (an index into SIDE): out/CLIP_lastsides.json, for the same carry)
  const sides = Object.fromEntries(R.filter(r => r[1] >= 0).sort()); fs.writeFileSync(`out/${CLIP}_lastsides.json`, JSON.stringify(sides) + '\n');
  console.log(names.length + ' names: ' + names.join(', '));
  await b.close(); })();
