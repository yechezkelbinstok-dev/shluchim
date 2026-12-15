// every name and dot as it is actually drawn, frame by frame: journey.html labelsAt(f) is the same code draw() draws from, so
// nothing the picture does is left out (the old checks read the label plan, missed the fades by the date and caption, and said
// "none" while Rome, Naples, Brindisi, Athens and Yugoslavia came and went on the picture: the owner, Dec 14).
// Lists
//  - every stretch where a name or a dot is drawn more or less strongly from one frame to the next while any part of it is on the
//    picture (fading in or out, popping), with what made it change. A name under the date's or the caption's text is on the
//    picture (drawn beneath it)
//  - names whose size changes on the picture
//  - names left standing cut off by the edge of the picture, or under the date's or the caption's text (the map still or
//    drifting under 1.3 px a frame, for more than half a second)
//  - names the route runs through (the drawn route, up to where he is, crossing the name's letters), for more than half a second
//  - his stops not named while he is there (each stay, and each station as he passes it)
//   CLIP=rr1930 node drawcheck.js [t0 t1]          (writes the full list to out/drawcheck_CLIP.txt)
const { chromium } = require('playwright'); const fs = require('fs');
const CLIP = process.env.CLIP || 'rr1930'; const [T0, T1] = process.argv.slice(2).map(Number);
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.log('err:', e.message));
  await p.goto('file://' + process.cwd() + '/journey.html?clip=' + CLIP); await p.waitForFunction(() => window.READY, null, { timeout: 180000 });
  const R = await p.evaluate(([T0, T1]) => {
    const NF = C.frames.cam.length, f0 = T0 ? Math.round(T0 * 60) : 0, f1 = T1 ? Math.min(NF, Math.round(T1 * 60)) : NF, EPS = 0.003;
    const cardAt = f => { const c = capBoxAt(f); return c && c.a > 0.05 ? c.box : null; };
    const meets = (b, c) => !!c && b[0] < c[2] && b[2] > c[0] && b[1] < c[3] && b[3] > c[1];
    const onBoxF = (b, cb) => b && b[2] > 0 && b[0] < SW && b[3] > 0 && b[1] < SH;
    let DC = null; const whole = (b, cb) => b[0] >= 0 && b[2] <= SW && b[1] >= 0 && b[3] <= SH && !meets(b, DC) && !meets(b, cb);
    const onDotF = (v, cb) => !!v && v.x > -6 && v.x < SW + 6 && v.y > -6 && v.y < SH + 6;
    const parts = ['ta', 'za', 'ua', 'ka'], why = { ta: 'its date', za: 'plan', ua: 'date/caption', ka: 'size' };
    const ev = [], open = new Map(), grow = new Map(); let prev = new Map(), prevCB = null;
    const cutRun = new Map(), cuts = [], hitRun = new Map(), hits = [], txtRun = new Map(), txts = [];
    const close = (k) => { const e = open.get(k); if (e) { ev.push(e); open.delete(k); } };
    // (a run of frames: joined across gaps of up to gap frames; kept if 30 frames or longer)
    const run = (M, out, k, f, gap, info) => { const r = M.get(k); if (r && f - r.fl <= gap) r.fl = f; else { if (r && r.fl - r.ff >= 30) out.push(r); M.set(k, { ...info, ff: f, fl: f }); } };
    // the route as drawn at frame f: the path up to where he is, on the picture
    const segsAt = (f, M) => { const d = C.frames.dist[f], P = C.path, D = C.pathd, out = []; let px_ = null;
      for (let i = 0; i < P.length && D[i] <= d + 1e-6; i++) { const x = M[0] * P[i][0] + M[2] * P[i][1] + M[4], y = M[1] * P[i][0] + M[3] * P[i][1] + M[5];
        if (px_ && rfA(legOfSeg(i - 1), f) >= 0.5 && !(Math.max(px_[0], x) < 0 || Math.min(px_[0], x) > SW || Math.max(px_[1], y) < 0 || Math.min(px_[1], y) > SH)) out.push([px_[0], px_[1], x, y]); px_ = [x, y]; }
      return out; };
    const segBox = (s, b) => {                    // does the segment cross the box (shrunk by 3 px)?
      const x0 = b[0] + 3, y0 = b[1] + 3, x1 = b[2] - 3, y1 = b[3] - 3; if (x0 >= x1 || y0 >= y1) return false;
      if (Math.max(s[0], s[2]) < x0 || Math.min(s[0], s[2]) > x1 || Math.max(s[1], s[3]) < y0 || Math.min(s[1], s[3]) > y1) return false;
      let t0 = 0, t1 = 1; const dx = s[2] - s[0], dy = s[3] - s[1];
      for (const [p_, q_] of [[-dx, s[0] - x0], [dx, x1 - s[0]], [-dy, s[1] - y0], [dy, y1 - s[1]]]) {
        if (p_ === 0) { if (q_ < 0) return false; } else { const r = q_ / p_; if (p_ < 0) { if (r > t1) return false; if (r > t0) t0 = r; } else { if (r < t0) return false; if (r < t1) t1 = r; } } }
      return true; };
    // the box of a name's letters alone (a stop's own dot is where the route meets it)
    const letters = v => { const L = v.L; if (L.al === 'center') return v.bx; const st = sty(L), sd = L.sd, kz = v.kz, w = L.w, a_ = 0.74 * st.size, d_ = 0.26 * st.size;
      const b0 = sd[2] === 'left' ? [sd[0], sd[1] - a_, sd[0] + w, sd[1] + d_] : sd[2] === 'center' ? [sd[0] - w / 2, sd[1] - a_, sd[0] + w / 2, sd[1] + d_] : [sd[0] - w, sd[1] - a_, sd[0], sd[1] + d_];
      return [v.x + b0[0] * kz, v.y + b0[1] * kz, v.x + b0[2] * kz, v.y + b0[3] * kz]; };
    for (let f = f0; f < f1; f++) {
      DC = dateBoxAt(f); const CB = cardAt(f), cur = new Map(), vis = labelsAt(f); for (const v of vis) cur.set(v.L, v);
      for (const L of new Set([...prev.keys(), ...cur.keys()])) { const a = cur.get(L), q = prev.get(L);
        for (const what of ['name', 'dot']) { const k = L.text + '|' + L.kind + '|' + what + '|' + LAB.indexOf(L);
          const A = a ? (what === 'name' ? a.a : a.da) : 0, Q = q ? (what === 'name' ? q.a : q.da) : 0;
          const on = what === 'name' ? (onBoxF(a && a.bx, CB) || onBoxF(q && q.bx, prevCB)) : (onDotF(a, CB) || onDotF(q, prevCB));
          if (f > f0 && on && Math.abs(A - Q) > EPS) {
            const c = what === 'name' ? parts.filter(n => Math.abs((a ? a[n] : 0) - (q ? q[n] : 0)) > 0.001).map(n => why[n]) : [];
            const v = a || q, e = open.get(k);
            if (e && f - e.fl <= 3) { e.fl = f; e.a1 = A; for (const x of c) e.c.add(x); e.part ||= !(what === 'name' ? whole(v.bx, CB) : true); }
            else { close(k); open.set(k, { t: L.text.replace('\n', ' '), kind: L.kind, what, ff: f, fl: f, a0: Q, a1: A, c: new Set(c), x: Math.round(v.x), y: Math.round(v.y), part: what === 'name' ? !whole(v.bx, CB) : false }); } }
          else if (open.has(k) && f - open.get(k).fl > 3) close(k); }
        // a name changing size while it is drawn on the picture
        if (a && q && a.a > 0.02 && onBoxF(a.bx, CB) && Math.abs(a.kz - q.kz) > 0.0005) { const k = L.text; const g_ = grow.get(k) || { n: 0, lo: 9, hi: 0 };
          g_.n++; g_.lo = Math.min(g_.lo, a.kz); g_.hi = Math.max(g_.hi, a.kz); grow.set(k, g_); }
        // left standing cut off at an edge of the picture, or under the date or the caption, the map not moving under it
        // (more than 2 px of its box on the picture, as journey.html's own rule: the box holds the space round the letters, and a
        // name 2 px in shows none of them; UNITED KINGDOM at the left edge in pl1939, Ottawa at the top in rr1930, stills checked)
        if (a && q && a.a > 0.3 && onBoxF(a.bx, CB) && a.bx[2] > 2 && a.bx[0] < SW - 2 && a.bx[3] > 2 && a.bx[1] < SH - 2 && !whole(a.bx, CB) && Math.abs(a.x - q.x) + Math.abs(a.y - q.y) < 1.3)
          run(cutRun, cuts, L.text + '|' + LAB.indexOf(L), f, 2, { t: L.text.replace('\n', ' '), kind: L.kind, x: Math.round(a.x), y: Math.round(a.y) }); }
      // the route through a name's letters (every 3rd frame)
      if (f % 3 === 0) { const M = camMW(f), S = segsAt(f, M);
        for (const v of vis) { if (v.a < 0.3 || !onBoxF(v.bx, CB)) continue;
          if (S.some(s => segBox(s, letters(v)))) run(hitRun, hits, v.L.text + '|' + LAB.indexOf(v.L), f, 6, { t: v.L.text.replace('\n', ' '), kind: v.L.kind, x: Math.round(v.x), y: Math.round(v.y) }); }
        // the route behind the date's or the caption's text (the box round the text)
        if (S.some(s => segBox(s, DC))) run(txtRun, txts, 'date', f, 6, { t: 'the date' });
        if (CB && S.some(s => segBox(s, CB))) run(txtRun, txts, 'caption', f, 6, { t: 'the caption' }); }
      prev = cur; prevCB = CB; }
    for (const k of [...open.keys()]) close(k);
    for (const [M, out] of [[cutRun, cuts], [hitRun, hits], [txtRun, txts]]) for (const r of M.values()) if (r.fl - r.ff >= 30) out.push(r);
    // his stops not named while he is there
    const unnamed = [];
    for (const L of LAB) { if ((L.kind !== 'place' && L.kind !== 'mark') || (L.q && L.q.noname)) continue;
      for (const d of (L.kind === 'place' ? L.q.visits : [L.q.d])) { const fr = []; let be = Infinity, bf = -1;
        for (let f = f0; f < f1; f++) { const e = Math.abs(C.frames.dist[f] - d); if (e < 0.05) fr.push(f); if (e < be) { be = e; bf = f; } }
        if (!fr.length && bf >= 0 && be < 3) for (let f = Math.max(f0, bf - 20); f < Math.min(f1, bf + 20); f++) fr.push(f);
        if (L.win) fr.splice(0, fr.length, ...fr.filter(f => f >= L.win[0] && f < L.win[1]));   // (a name for one side of its stop: its own time)
        if (!fr.length) continue; let n = 0;
        for (const f of fr) { DC = dateBoxAt(f); const v = labelsAt(f).find(u => u.L === L), CB = cardAt(f); if (v && v.a > 0.9 && onBoxF(v.bx, CB) && whole(v.bx, CB)) n++; }
        if (n < fr.length * 0.9) unnamed.push({ t: L.text, kind: L.kind, ff: fr[0], fl: fr[fr.length - 1], share: n / fr.length, why: L.why, zmin: L.zmin }); } }
    return { ev: ev.map(e => ({ ...e, c: [...e.c] })).sort((p, q) => p.ff - q.ff), grow: [...grow.entries()].map(([t, g_]) => ({ t, s: g_.n / 60, lo: g_.lo, hi: g_.hi })).sort((p, q) => q.s - p.s),
      cuts: cuts.sort((p, q) => p.ff - q.ff), hits: hits.sort((p, q) => p.ff - q.ff), txts: txts.sort((p, q) => p.ff - q.ff), unnamed };
  }, [T0, T1]);
  const tt = (a, b_) => `${(a / 60).toFixed(2)}-${(b_ / 60).toFixed(2)}s`;
  const line = e => `${tt(e.ff, e.fl)}  ${e.t} (${e.kind}) ${e.what} ${e.a0.toFixed(2)}->${e.a1.toFixed(2)} ${e.what === 'name' ? (e.part ? 'half on' : 'on') : ''} [${e.c.join(', ')}] at ${e.x},${e.y}`;
  const names = R.ev.filter(e => e.what === 'name'), dots = R.ev.filter(e => e.what === 'dot');
  const full = [`${CLIP}: ${names.length} name fades/pops on the picture, ${dots.length} dot fades/pops`, ...R.ev.map(line), '',
    'names changing size on the picture (seconds, smallest, largest):', ...R.grow.map(g_ => `${g_.t}: ${g_.s.toFixed(1)} s, ${g_.lo.toFixed(2)}-${g_.hi.toFixed(2)}`), '',
    `names left cut off at an edge, the map still (${R.cuts.length}):`, ...R.cuts.map(e => `${tt(e.ff, e.fl)}  ${e.t} (${e.kind}) at ${e.x},${e.y}`), '',
    `names the route runs through (${R.hits.length}):`, ...R.hits.map(e => `${tt(e.ff, e.fl)}  ${e.t} (${e.kind}) at ${e.x},${e.y}`), '',
    `the route behind the date's or the caption's text (${R.txts.length}):`, ...R.txts.map(e => `${tt(e.ff, e.fl)}  ${e.t}`), '',
    `stops not named while he is there (${R.unnamed.length}):`, ...R.unnamed.map(e => `${tt(e.ff, e.fl)}  ${e.t} (${e.kind}) named ${(e.share * 100).toFixed(0)}% of the time, from zoom ${e.zmin.toFixed(1)}${e.why ? ' (' + e.why.join(' ') + ')' : ''}`)];
  fs.writeFileSync(`out/drawcheck_${CLIP}.txt`, full.join('\n') + '\n');
  const by = {}; for (const e of names) for (const c of e.c.length ? e.c : ['?']) by[c] = (by[c] || 0) + 1;
  console.log(full[0]); console.log('names, by cause: ' + (Object.entries(by).map(([k, v]) => `${k} ${v}`).join(', ') || 'none'));
  console.log(`names changing size on the picture: ${R.grow.length}` + (R.grow.length ? ` (most: ${R.grow.slice(0, 5).map(g_ => `${g_.t} ${g_.s.toFixed(1)} s`).join(', ')})` : ''));
  console.log(`cut off at an edge: ${R.cuts.length}; route through a name: ${R.hits.length}; route behind the date or caption: ${R.txts.length}; stops not named while he is there: ${R.unnamed.length}`);
  await b.close(); })();
