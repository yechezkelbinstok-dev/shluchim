// every name and dot as it is actually drawn, frame by frame: journey.html labelsAt(f) is the same code draw() draws from, so
// nothing the picture does is left out (the old checks read the label plan, missed the fades by the date and caption, and said
// "none" while Rome, Naples, Brindisi, Athens and Yugoslavia came and went on the picture: the owner, Dec 14).
// Lists every stretch where a name or a dot is drawn more or less strongly from one frame to the next while any part of it is
// on the picture (fading in or out, popping), with what made it change, and the names whose size changes on the picture.
//   CLIP=rr1930 node drawcheck.js [t0 t1]          (writes the full list to out/drawcheck_CLIP.txt)
const { chromium } = require('playwright'); const fs = require('fs');
const CLIP = process.env.CLIP || 'rr1930'; const [T0, T1] = process.argv.slice(2).map(Number);
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.log('err:', e.message));
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 120000 });
  const R = await p.evaluate(([T0, T1]) => {
    const NF = C.frames.cam.length, f0 = T0 ? Math.round(T0 * 60) : 0, f1 = T1 ? Math.min(NF, Math.round(T1 * 60)) : NF, EPS = 0.003;
    const onBox = b => b && b[2] > 0 && b[0] < SW && b[3] > 0 && b[1] < SH, whole = b => b[0] >= 0 && b[2] <= SW && b[1] >= 0 && b[3] <= SH;
    const onDot = v => v && v.x > -6 && v.x < SW + 6 && v.y > -6 && v.y < SH + 6;
    const parts = ['ta', 'za', 'ua', 'ka'], why = { ta: 'its date', za: 'plan', ua: 'date/caption', ka: 'size' };
    const ev = [], open = new Map(), grow = new Map(); let prev = new Map();
    const close = (k) => { const e = open.get(k); if (e) { ev.push(e); open.delete(k); } };
    for (let f = f0; f < f1; f++) {
      const cur = new Map(); for (const v of labelsAt(f)) cur.set(v.L, v);
      for (const L of new Set([...prev.keys(), ...cur.keys()])) { const a = cur.get(L), q = prev.get(L);
        for (const what of ['name', 'dot']) { const k = L.text + '|' + L.kind + '|' + what + '|' + LAB.indexOf(L);
          const A = a ? (what === 'name' ? a.a : a.da) : 0, Q = q ? (what === 'name' ? q.a : q.da) : 0;
          const on = what === 'name' ? (onBox(a && a.bx) || onBox(q && q.bx)) : (onDot(a) || onDot(q));
          if (f > f0 && on && Math.abs(A - Q) > EPS) {
            const c = what === 'name' ? parts.filter(n => Math.abs((a ? a[n] : 0) - (q ? q[n] : 0)) > 0.001).map(n => why[n]) : [];
            const v = a || q, e = open.get(k);
            if (e && f - e.fl <= 3) { e.fl = f; e.a1 = A; for (const x of c) e.c.add(x); e.part ||= !(what === 'name' ? whole(v.bx) : true); }
            else { close(k); open.set(k, { t: L.text.replace('\n', ' '), kind: L.kind, what, ff: f, fl: f, a0: Q, a1: A, c: new Set(c), x: Math.round(v.x), y: Math.round(v.y), part: what === 'name' ? !whole(v.bx) : false }); } }
          else if (open.has(k) && f - open.get(k).fl > 3) close(k); }
        // a name changing size while it is drawn on the picture
        if (a && q && a.a > 0.02 && onBox(a.bx) && Math.abs(a.kz - q.kz) > 0.0005) { const k = L.text; const g_ = grow.get(k) || { n: 0, lo: 9, hi: 0 };
          g_.n++; g_.lo = Math.min(g_.lo, a.kz); g_.hi = Math.max(g_.hi, a.kz); grow.set(k, g_); } }
      prev = cur; }
    for (const k of [...open.keys()]) close(k);
    return { ev: ev.map(e => ({ ...e, c: [...e.c] })).sort((p, q) => p.ff - q.ff), grow: [...grow.entries()].map(([t, g_]) => ({ t, s: g_.n / 60, lo: g_.lo, hi: g_.hi })).sort((p, q) => q.s - p.s) };
  }, [T0, T1]);
  const line = e => `${(e.ff / 60).toFixed(2)}-${(e.fl / 60).toFixed(2)}s  ${e.t} (${e.kind}) ${e.what} ${e.a0.toFixed(2)}->${e.a1.toFixed(2)} ${e.what === 'name' ? (e.part ? 'half on' : 'on') : ''} [${e.c.join(', ')}] at ${e.x},${e.y}`;
  const names = R.ev.filter(e => e.what === 'name'), dots = R.ev.filter(e => e.what === 'dot');
  const full = [`${CLIP}: ${names.length} name fades/pops on the picture, ${dots.length} dot fades/pops`, ...R.ev.map(line), '', 'names changing size on the picture (seconds, smallest, largest):',
    ...R.grow.map(g_ => `${g_.t}: ${g_.s.toFixed(1)} s, ${g_.lo.toFixed(2)}-${g_.hi.toFixed(2)}`)];
  fs.writeFileSync(`out/drawcheck_${CLIP}.txt`, full.join('\n') + '\n');
  const by = {}; for (const e of names) for (const c of e.c.length ? e.c : ['?']) by[c] = (by[c] || 0) + 1;
  console.log(full[0]); console.log('names, by cause: ' + (Object.entries(by).map(([k, v]) => `${k} ${v}`).join(', ') || 'none'));
  console.log(`names changing size on the picture: ${R.grow.length}` + (R.grow.length ? ` (most: ${R.grow.slice(0, 5).map(g_ => `${g_.t} ${g_.s.toFixed(1)} s`).join(', ')})` : ''));
  await b.close(); })();
