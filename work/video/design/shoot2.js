const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  for (const n of process.argv.slice(2)) { await p.goto('file://' + process.cwd() + '/design2.html?f=' + n); await p.waitForFunction(() => window.DONE, null, { timeout: 60000 }); await p.locator('#c').screenshot({ path: `out/${n}_v2.png` }); console.log('shot', n); }
  await b.close(); })();
