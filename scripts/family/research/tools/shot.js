// node shot.js OUT "query" [w h] [he] [dark] [click selectors ; separated]
const { chromium } = require('playwright');
(async () => {
  const jobs = JSON.parse(process.argv[2]);
  const b = await chromium.launch(); const errs = [];
  await Promise.all(jobs.map(async (j) => {
    const c = await b.newContext({ viewport: { width: j.w || 1280, height: j.h || 800 }, deviceScaleFactor: j.s || 1, hasTouch: !!j.touch, isMobile: !!j.touch, colorScheme: j.dark ? 'dark' : 'light' });
    await c.addInitScript(() => { try { localStorage.setItem('shetachim-unlock', '986b5e71d314e3a0d9da59fce7ac736348e92877b5304330f35c76a50da04edf'); } catch (e) {} });
    await c.route('https://chabadpedia.co.il/**', async (r) => { const f = require('path').join('/tmp/claude-0/s/483723518809/scratchpad/shots', 'c' + require('crypto').createHash('md5').update(r.request().url()).digest('hex')); if (!require('fs').existsSync(f)) await new Promise((k) => require('child_process').execFile('curl', ['-sf', '-m', '12', '-o', f, r.request().url()], k)); if (require('fs').existsSync(f)) r.fulfill({ path: f, contentType: 'image/jpeg' }); else r.fulfill({ status: 404 }); });
    const p = await c.newPage(); p.on('pageerror', (e) => errs.push([j.out, e.message])); p.on('console', (m) => m.type() === 'error' && !/ERR_|Failed to load/.test(m.text()) && errs.push([j.out, m.text()]));
    if (j.pre) await c.addInitScript(j.pre);
    await p.goto(`http://localhost:8123/family.html?${j.he ? 'lang=he&' : 'lang=en&'}${j.q || ''}`); try { await p.waitForSelector('html[data-ready]', { timeout: 9000, state: 'attached' }); } catch (e) { console.log('NOT READY', j.out, errs); return; }
    await p.waitForTimeout(700);
    for (const x of j.do || []) { if (x.click) await p.click(x.click, { timeout: 5000 }); if (x.eval) console.log(j.out, JSON.stringify(await p.evaluate(x.eval))); if (x.back) await p.goBack(); if (x.scroll) await p.evaluate((y) => { document.querySelector('#prof').scrollTop = y; }, x.scroll); await p.waitForTimeout(x.ms || 550); if (x.shot) await p.screenshot({ path: x.shot }); }
    if (j.out) await p.screenshot({ path: j.out });
    await c.close();
  }));
  await b.close(); if (errs.length) console.log('ERRORS', errs);
})();
