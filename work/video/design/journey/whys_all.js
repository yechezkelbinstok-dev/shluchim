// CLIP=x node whys_all.js : for every country-like name the page holds (map and planned), its stretches near the picture,
// kept or not and why, as JSON (out/whys_CLIP.json): what nameplan2.py takes back to drop the stretches the page will not show
const { chromium } = require('playwright'); const fs = require('fs'); const CLIP = process.env.CLIP;
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 180000 });
  const R = await p.evaluate(() => LAB.filter(L => L.kind === 'country' || L.kind === 'region').map(L => ({ t: L.text, x: L.x, y: L.y, w: L.whys || [] })));
  fs.writeFileSync('out/whys_' + CLIP + '.json', JSON.stringify(R)); await b.close(); })();
