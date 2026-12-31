// tree → article → another article → back → back; map profile → article; footnote, picture, contents
import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/node_modules/')('playwright');
const b = await chromium.launch(), B = 'http://127.0.0.1:8765/web/'; const out = [];
const c = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1, hasTouch: true, isMobile: true, ignoreHTTPSErrors: true });
await c.addInitScript(() => localStorage.setItem('shetachim-unlock', '986b5e71d314e3a0d9da59fce7ac736348e92877b5304330f35c76a50da04edf'));
const p = await c.newPage(); p.on('pageerror', (e) => console.log('ERR', e.message)); const say = async (t) => console.log(t, '|', await p.title(), '|', decodeURIComponent(p.url()).slice(26, 120), '| y', await p.evaluate(() => Math.round(scrollY)));
await p.goto(B + 'family.html?p=' + encodeURIComponent('~שמעון לזרוב (טקסס)')); await p.waitForSelector('#who .nm, #who h1'); await p.waitForTimeout(600); await say('tree');
if (!(await p.isVisible('#prof a.doc'))) { await p.tap('#who button.tx'); await p.waitForTimeout(600); } await p.locator('#prof a.doc').scrollIntoViewIfNeeded(); await p.tap('#prof a.doc'); await p.waitForSelector('article p'); await p.waitForTimeout(800); await say('article');
const sup = p.locator('article sup a').first(); await sup.scrollIntoViewIfNeeded(); await p.waitForTimeout(300); await sup.tap(); await p.waitForTimeout(400); console.log('note:', (await p.textContent('#note')).slice(0, 90)); await p.screenshot({ path: 'shots/fl-note.png' });
await p.touchscreen.tap(100, 120); await p.waitForTimeout(200); console.log('note closed', await p.isHidden('#note'));
await p.tap('#tocb'); await p.waitForTimeout(200); await p.screenshot({ path: 'shots/fl-toc.png' }); await p.locator('#parts a').nth(2).tap(); await p.waitForTimeout(900); await say('contents → 3rd');
const im = p.locator('article figure img').first(); await im.scrollIntoViewIfNeeded(); await p.waitForTimeout(600); await im.tap(); await p.waitForTimeout(500); console.log('picture open', await p.isVisible('#big')); await p.screenshot({ path: 'shots/fl-big.png' }); await p.touchscreen.tap(200, 400); await p.waitForTimeout(200);
const ln = p.locator('article a[href^="?a="]').nth(1); console.log('to', await ln.textContent()); await ln.scrollIntoViewIfNeeded(); await p.waitForTimeout(200); await say('before'); await ln.tap(); await p.waitForTimeout(900); await say('second article');
await p.tap('#back'); await p.waitForTimeout(700); await say('back'); await p.tap('#back'); await p.waitForTimeout(1200); await say('back');
await p.goto(B + '?who=' + encodeURIComponent('117640|Berel Shemtov')); await p.waitForSelector('#profile .pf-tree', { timeout: 20000 }); await p.locator('#profile .pf-tree').last().scrollIntoViewIfNeeded(); await p.waitForTimeout(700); await p.screenshot({ path: 'shots/fl-map.png' }); await p.locator('#profile .pf-tree').last().tap(); await p.waitForSelector('article p'); await say('map → article'); await p.tap('#back'); await p.waitForTimeout(1500); await say('back on the map');
await b.close();
