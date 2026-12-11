const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  await p.goto('file://' + process.cwd() + '/story_built.html'); await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(500);
  const fps = 30, only = process.argv[3]; const dur = await p.evaluate(() => window.TOTAL);
  const fs = require('fs'); fs.mkdirSync('frames', { recursive: true });
  const ts = only ? only.split(',').map(Number) : [...Array(Math.round(fps * (dur || 0))).keys()].map(i => i / fps);
  for (let i = 0; i < ts.length; i++) {
    await p.evaluate(t => window.draw(t), ts[i]);
    await p.locator('#c').screenshot({ path: only ? `still_${ts[i]}.png` : `frames/f${String(i).padStart(4, '0')}.png` });
  }
  await b.close();
})();
