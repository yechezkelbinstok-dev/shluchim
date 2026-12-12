// in-page difference between frame n-1 and n of a journey clip, and where it is (10x10 grid of counts): CLIP=us1930 node pairj.js 588 1494
const { chromium } = require('playwright'); const CLIP = process.env.CLIP || 'us1930';
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 120000 });
  for (const n of process.argv.slice(2).map(Number)) {
    const r = await p.evaluate(n => { const c = document.getElementById('c'), g = c.getContext('2d'); const get = f => { window.draw(f / 60); return g.getImageData(0, 0, 1920, 1080).data; };
      const a = get(n - 1), b = get(n); let s = 0, cnt = 0; const hist = {};
      for (let i = 0; i < a.length; i += 4) { const d = Math.abs(a[i] - b[i]) + Math.abs(a[i + 1] - b[i + 1]) + Math.abs(a[i + 2] - b[i + 2]); s += d; if (d > 30) { cnt++; const x = (i / 4) % 1920, y = Math.floor(i / 4 / 1920); const k = Math.floor(y / 108) * 10 + Math.floor(x / 192); hist[k] = (hist[k] || 0) + 1; } }
      return { mean: s / (a.length / 4) / 3, cnt, hist }; }, n);
    console.log(n, (n / 60).toFixed(2), r.mean.toFixed(3), r.cnt, JSON.stringify(r.hist)); }
  await b.close(); })();
