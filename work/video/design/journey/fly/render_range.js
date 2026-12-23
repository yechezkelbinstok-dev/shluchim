// render_journey.js for a range of a clip's frames (FA..FB), on a render machine: NW workers, each a share of the range
// piped into ffmpeg with the same settings as render_journey.js; the parts joined into OUT.
//   CLIP=x FA=0 FB=1000 node render_range.js OUT.mp4 NW      (run in the design folder)
const { chromium } = require('playwright'); const { spawn, execFileSync } = require('child_process'); const fs = require('fs');
const OUT = process.argv[2], NW = +(process.argv[3] || 4), FPS = 60, CLIP = process.env.CLIP, FA = +process.env.FA, FB = +process.env.FB;
const PD = '/tmp/parts_' + FA; fs.mkdirSync(PD, { recursive: true });
async function worker(i) {
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.log('err', i, e.message));
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 300000 });
  const n = FB - FA, a = FA + Math.floor(n * i / NW), z = FA + Math.floor(n * (i + 1) / NW);
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-x264-params', 'keyint=600:min-keyint=600:scenecut=0', '-pix_fmt', 'yuv420p', `${PD}/part${i}.mp4`], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let f = a; f < z; f++) {
    const url = await p.evaluate(t => { window.draw(t); return document.getElementById('c').toDataURL('image/jpeg', 0.93); }, f / FPS);
    const buf = Buffer.from(url.slice(url.indexOf(',') + 1), 'base64');
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if ((f - a) % 250 === 0) console.log(`worker ${i}: ${f - a}/${z - a}`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close();
}
(async () => {
  const t0 = Date.now(); await Promise.all([...Array(NW).keys()].map(i => worker(i)));
  fs.writeFileSync(PD + '/parts.txt', [...Array(NW).keys()].map(i => `file '${PD}/part${i}.mp4'`).join('\n'));
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', PD + '/parts.txt', '-c', 'copy', OUT]);
  console.log('done', OUT, ((Date.now() - t0) / 1000).toFixed(0), 's');
})();
