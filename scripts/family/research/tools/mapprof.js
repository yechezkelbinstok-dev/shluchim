const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const errs = []; const jobs = JSON.parse(process.argv[2]);
  for (const j of jobs) { const c = await b.newContext({ viewport: { width: j.w || 1280, height: j.h || 900 }, hasTouch: !!j.touch, isMobile: !!j.touch });
    await c.addInitScript(() => { try { localStorage.setItem('shetachim-unlock', '986b5e71d314e3a0d9da59fce7ac736348e92877b5304330f35c76a50da04edf'); } catch (e) {} });
    const p = await c.newPage(); p.on('pageerror', (e) => errs.push(e.message)); await p.goto('http://localhost:8123/index.html?lang=' + (j.he ? 'he' : 'en')); await p.waitForTimeout(6000);
    await p.fill('input[type=search]', j.q); await p.waitForTimeout(700); await p.keyboard.press('Enter'); await p.waitForTimeout(1500);
    if (j.click) { await p.evaluate((s) => { const e = [...document.querySelectorAll(s)].filter((x) => x.offsetParent)[0]; e && e.click(); }, j.click); await p.waitForTimeout(1800); }
    if (j.txt) console.log(j.q, '|', await p.evaluate((s) => { const e = document.querySelector(s); return e ? e.innerText.replace(/\s+/g, ' ').slice(0, 700) : 'none'; }, j.txt));
    await p.screenshot({ path: '/tmp/claude-0/s/483723518809/scratchpad/shots/' + j.out }); await c.close(); }
  console.log(errs); await b.close(); })();
