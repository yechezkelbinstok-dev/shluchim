const { chromium } = require('playwright');
(async () => {
  const [a, b, fps, only] = [+process.argv[2], +process.argv[3], +(process.argv[4] || 25), process.argv[5]];
  const br = await chromium.launch(); const p = await br.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + process.cwd() + '/film.html'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  const total = await p.evaluate(() => window.TOTAL); const N = Math.round(total * fps);
  require('fs').mkdirSync('frames', { recursive: true });
  if (only) { for (const t of only.split(',').map(Number)) { await p.evaluate(t => window.draw(t), t); await p.locator('#c').screenshot({ path: `still_${t}.png` }); } console.log('total', total); await br.close(); return; }
  for (let i = Math.max(0, a); i < Math.min(N, b); i++) { await p.evaluate(t => window.draw(t), i / fps); await p.locator('#c').screenshot({ path: `frames/f${String(i).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 93 }); }
  await br.close();
})();
