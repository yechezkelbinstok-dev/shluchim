const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const errs = []; const names = JSON.parse(process.argv[2]);
  const c = await b.newContext({ viewport: { width: 1280, height: 900 } });
  await c.addInitScript(() => { try { localStorage.setItem('shetachim-unlock', '986b5e71d314e3a0d9da59fce7ac736348e92877b5304330f35c76a50da04edf'); } catch (e) {} });
  const p = await c.newPage(); p.on('pageerror', (e) => errs.push(e.message)); await p.goto('http://localhost:8123/index.html?lang=en'); await p.waitForTimeout(6000);
  const sel = process.argv[3] || 'input[type=search]';
  for (const n of names) { try { await p.fill(sel, n); await p.waitForTimeout(700); const h = await p.evaluate(() => [...document.querySelectorAll('[role=option], .hit, .sr-item, #results > *')].slice(0, 3).map((x) => x.textContent.trim().slice(0, 60)));
    await p.keyboard.press('Enter'); await p.waitForTimeout(1300);
    const r = await p.evaluate(() => { const e = [...document.querySelectorAll('.cc-lead, .cc-disputed, .cc-headrow')].filter((x) => x.offsetParent); return e.slice(0, 2).map((x) => [x.textContent.trim().replace(/\s+/g, ' ').slice(0, 80), [...x.querySelectorAll('.cc-who')].map((y) => y.dataset.pid)]); });
    console.log(n, '|', JSON.stringify(r)); await p.screenshot({ path: '/tmp/claude-0/s/483723518809/scratchpad/shots/map-' + n.replace(/\W/g, '') + '.png' }); await p.keyboard.press('Escape'); await p.waitForTimeout(300); } catch (e) { console.log(n, 'ERR', e.message.slice(0, 120)); } }
  console.log(errs); await b.close(); })();
