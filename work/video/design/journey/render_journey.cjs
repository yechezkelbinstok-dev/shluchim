// Render journey.html (CLIP=us1930) to video: N workers, each a share of the frames piped into ffmpeg; then joined.
// node render_journey.cjs OUT.mp4 [workers]
const { chromium } = require('playwright'); const { spawn, execFileSync } = require('child_process'); const fs = require('fs');
const OUT = process.argv[2] || 'out/' + (process.env.CLIP || 'us1930') + '.mp4', NW = +(process.argv[3] || 4), FPS = 60;
async function worker(i, T) {
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.log('err', i, e.message));
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + (process.env.CLIP || 'us1930')); await p.waitForFunction(() => window.READY, null, { timeout: 180000 });
  const N = Math.ceil(T * FPS), a = Math.floor(N * i / NW), z = Math.floor(N * (i + 1) / NW);
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-x264-params', 'keyint=600:min-keyint=600:scenecut=0', '-pix_fmt', 'yuv420p', `out/part${i}.mp4`]);
  for (let f = a; f < z; f++) {
    const url = await p.evaluate(t => { window.draw(t); return document.getElementById('c').toDataURL('image/jpeg', 0.93); }, f / FPS);
    const buf = Buffer.from(url.slice(url.indexOf(',') + 1), 'base64');
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if ((f - a) % 250 === 0) console.log(`worker ${i}: ${f - a}/${z - a}`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close();
}
(async () => {
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage();
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + (process.env.CLIP || 'us1930')); await p.waitForFunction(() => window.READY, null, { timeout: 180000 }); const T = await p.evaluate(() => window.T); await b.close();
  console.log('length', T.toFixed(1), 's,', Math.ceil(T * FPS), 'frames');
  const t0 = Date.now(); await Promise.all([...Array(NW).keys()].map(i => worker(i, T)));
  fs.writeFileSync('out/parts.txt', [...Array(NW).keys()].map(i => `file 'part${i}.mp4'`).join('\n'));
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'out/parts.txt', '-c', 'copy', '-movflags', '+faststart', OUT]);
  console.log('done', OUT, ((Date.now() - t0) / 1000).toFixed(0), 's');
})();
