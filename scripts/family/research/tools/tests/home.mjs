import { createRequire } from 'module'; const { chromium, devices } = createRequire('/opt/node22/lib/node_modules/')('playwright');
const b = await chromium.launch(), K = '986b5e71d314e3a0d9da59fce7ac736348e92877b5304330f35c76a50da04edf';
const go = async (tag, opt, lang) => { const c = await b.newContext(opt); await c.addInitScript(([k, l]) => { localStorage.setItem('shetachim-unlock', k); localStorage.setItem('shetachim-lang', l); }, [K, lang]); const p = await c.newPage(); p.on('pageerror', (e) => console.log(tag, 'ERR', e.message));
  await p.goto('http://127.0.0.1:8765/web/family.html'); await p.waitForSelector('html[data-ready] .p.me'); await p.waitForTimeout(700); await p.screenshot({ path: `shots/home_${tag}.png` });
  console.log(tag, 'plain:', (await p.locator('.p.me').innerText()).replace(/\n/g, ' '), '|', new URL(p.url()).search);
  await p.goto('http://127.0.0.1:8765/web/family.html?p=' + encodeURIComponent('117640|Berel Shemtov')); await p.waitForSelector('html[data-ready] .p.me'); console.log(tag, 'asked for:', (await p.locator('.p.me').innerText()).replace(/\n/g, ' '));
  await p.goBack(); await p.waitForSelector('html[data-ready] .p.me'); console.log(tag, 'back:', (await p.locator('.p.me').innerText()).replace(/\n/g, ' ')); await c.close(); };
await Promise.all([go('ph_en', { ...devices['Pixel 7'] }, 'en'), go('ph_he', { ...devices['Pixel 7'] }, 'he'), go('pc_en', { viewport: { width: 1360, height: 850 } }, 'en')]); await b.close();
