// 500 people opened one after another, each chart checked: no card on a card, no line through a card, no button on anything; the line of every child ends on the child and starts between (or under) the parents
import { createRequire } from 'module';
const { chromium } = createRequire('/opt/node22/lib/node_modules/')('playwright');
const [part, parts, lang, all] = process.argv.slice(2);
const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 664 } });
await ctx.addInitScript(() => localStorage.setItem('shetachim-unlock', '986b5e71d314e3a0d9da59fce7ac736348e92877b5304330f35c76a50da04edf'));
const page = await ctx.newPage(); page.on('pageerror', (e) => console.log('ERROR', e.message));
await page.goto(`http://127.0.0.1:8765/web/family.html?lang=${lang}`); await page.waitForSelector('html[data-ready]', { timeout: 8000 });
const r = await page.evaluate(([part, parts, all]) => {
  const T = window.__tree, P = T.P, bad = [], t0 = performance.now(); let n = 0, seed = 11 + +part; const rnd = () => (seed = (seed * 48271) % 2147483647) / 2147483647;
  while (performance.now() - t0 < 15000 && n < 300) {
    const i = Math.floor(rnd() * P.length); if (!P[i].n[0]) continue; if (all && !T.KIDS[i].length) continue; n++;
    let c; try { T.openAt(i, { all: !!all }); c = T.chart(); } catch (e) { bad.push([i, P[i].n[0], e.message]); continue; }
    const I = c.cards, no = (w, ...a) => bad.push([P[i].n[0], w, ...a]);
    if (!I.some((x) => x.i === i)) no('not on the chart');
    const S = [...I].sort((a, b) => a.x - b.x); for (let a = 0; a < S.length; a++) for (let z = a + 1; z < S.length && S[z].x < S[a].x + S[a].w - 1; z++) if (S[a].y < S[z].y + S[z].h - 1 && S[z].y < S[a].y + S[a].h - 1) no('cards', P[S[a].i].n[0], P[S[z].i].n[0]);
    for (const l of c.links) for (let k = 1; k < l.pts.length; k++) { const [p, q] = [l.pts[k - 1], l.pts[k]], x0 = Math.min(p[0], q[0]), x1 = Math.max(p[0], q[0]), y0 = Math.min(p[1], q[1]), y1 = Math.max(p[1], q[1]); for (const u of I) if (x0 < u.x + u.w - 1 && x1 > u.x + 1 && y0 < u.y + u.h - 1 && y1 > u.y + 1) no('line through', P[u.i].n[0]); }
    for (const p of c.pills) { for (const u of I) if (p.x - 40 < u.x + u.w && p.x + 40 > u.x && p.y - 12 < u.y + u.h && p.y + 12 > u.y) no('button on', P[u.i].n[0]); for (const q of c.pills) if (q !== p && Math.abs(q.x - p.x) < 84 && Math.abs(q.y - p.y) < 24) no('two buttons', p.key, q.key); }
    for (const l of c.links) if (l.k) { const e = l.pts[l.pts.length - 1], s = l.pts[0], k = I.find((x) => x.n === l.k && x.i === l.k.i), ps = I.filter((x) => x.n === l.u), a = Math.min(...ps.map((x) => x.x)), z = Math.max(...ps.map((x) => x.x + x.w)); if (Math.abs(e[0] - k.x - k.w / 2) > 1 || Math.abs(e[1] - k.y) > 1) no('line misses the child', P[k.i].n[0]); if (s[0] < a || s[0] > z) no('line not from the parents', P[k.i].n[0]); if (!(P[l.k.i].p || []).includes(l.u.i)) no('not a child', P[k.i].n[0]); }
    const clip = [...document.querySelectorAll('.p .in')].filter((e) => e.scrollHeight > e.clientHeight + 1 || e.scrollWidth > e.clientWidth + 1).length; if (clip) no('text cut', clip);
  }
  return [n, bad.length, bad.slice(0, 12)];
}, [part, parts, all]);
console.log(lang, all || 'family', JSON.stringify(r)); await b.close();
