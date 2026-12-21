const { chromium } = require('playwright'); const CLIP = process.env.CLIP;
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 120000 });
  console.log(await p.evaluate((re) => LAB.filter(L => new RegExp(re).test(L.text)).map(L => JSON.stringify({ t: L.text, cuts: L.cuts, cfade: L.cfade, carried: L.carried })).join('\n'), process.argv[2]));
  await b.close(); })();
