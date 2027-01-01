/* About how old each one is, for the figure shown where there's no photo (owner, Jan 1: "if someone is really young, the profile picture
   ... looks younger, rather than everyone just having a beard", "there's one like a kid and there's one like a teenager also", "maybe you
   have one for different tiers of age, like younger, older also").
   A birth year where there is one; otherwise it's worked out from the family around: when the couple got engaged (w, a Jewish year), and the
   years of the parents, the brothers and sisters, the wife and the children. Only the figure goes by it: no guessed year is ever shown. */
(() => {
  const FIG = { man: ['boy', 'bochur', 'young', 'man', 'zeide'], woman: ['girl', 'teen', 'woman', 'mid', 'bubby'] };
  // each one's year and how far off it could be: what is known passes along the lines, from every side but the one it came from
  const guess = (P, now, skip) => {
    const A_ = [], B_ = [], D_ = [], V_ = [], fam = new Map(); let N = P.length;
    const tie = (a, b, d, v) => { A_.push(a, b); B_.push(b, a); D_.push(d, -d); V_.push(v, v); };
    // (the gaps are the tree's own, where both years are known: a father's children come around 32 years after him, a mother's around 28,
    // brothers and sisters within 5 or so of each other, the wife 3 after the husband, the engagement at 25)
    P.forEach((p, i) => {
      const [f, m] = p.p || [-1, -1];
      if (f >= 0 || m >= 0) {
        const k = f + ',' + m; if (!fam.has(k)) { fam.set(k, N); if (f >= 0) tie(f, N, 32, 20); if (m >= 0) tie(m, N, 28.5, 14); N++; }
        tie(fam.get(k), i, 0, 30);
      }
      for (const j of p.s || []) if (j > i && P[j]) tie(i, j, p.x ? -3 : 3, 20);
    });
    const W = new Float64Array(N), S = new Float64Array(N);   // (the weight, and the weight times the year)
    const say = (i, y, v) => { W[i] += 1 / v; S[i] += y / v; };
    for (const [k, n] of fam) { const w = Math.max(...k.split(',').map((i) => (P[i] && P[i].w) || 0)); if (w) say(n, w + Math.min(7, Math.max(1, (now - w) / 2)), 16); }
    P.forEach((p, i) => {
      if (p.b && !(skip && skip.has(i))) say(i, p.b, .04);
      else { if (p.w) say(i, p.w - (p.x ? 22 : 25), 9); if (p.d) say(i, p.d - 76, 225); }
    });
    const A = Int32Array.from(A_), B = Int32Array.from(B_), D = Float64Array.from(D_), V = Float64Array.from(V_), E = A.length, w = new Float64Array(E), s = new Float64Array(E), nw = new Float64Array(N), ns = new Float64Array(N);
    const pass = () => {
      for (let t = 0; t < 9; t++) {
        nw.set(W); ns.set(S); for (let e = 0; e < E; e++) { nw[B[e]] += w[e]; ns[B[e]] += s[e]; }
        for (let e = 0; e < E; e += 2) {   // (each tie carries both ways, neither hearing back what it said itself)
          const a = nw[A[e]] - w[e + 1], as = ns[A[e]] - s[e + 1], b = nw[B[e]] - w[e], bs = ns[B[e]] - s[e];
          if (a > 1e-6) { const v = 1 / a + V[e]; w[e] = 1 / v; s[e] = (as / a + D[e]) / v; } else w[e] = s[e] = 0;
          if (b > 1e-6) { const v = 1 / b + V[e]; w[e + 1] = 1 / v; s[e + 1] = (bs / b - D[e]) / v; } else w[e + 1] = s[e + 1] = 0;
        }
      }
      nw.set(W); ns.set(S); for (let e = 0; e < E; e++) { nw[B[e]] += w[e]; ns[B[e]] += s[e]; }
    };
    pass();
    // (one who has the name of a zeide or a bubby who passed away was born afterwards: so 97 of 100 on the tree whose years are known)
    let more = 0; const called = (i) => { const p = P[i], l = (p.n[1] || '').split(' '), k = p.k ? p.k[1] : 1; return l.slice(0, Math.max(1, l.length - k)).filter((x) => x.length > 1 && !x.startsWith('(')); };
    P.forEach((p, i) => {
      if ((p.b && !(skip && skip.has(i))) || !p.p || !nw[i] || ns[i] / nw[i] < now - 75) return;
      let l = p.p, at = 0, mine;
      for (let t = 0; t < 2; t++) {
        l = l.flatMap((q) => (P[q] && P[q].p) || []);
        for (const q of l) { const z = P[q]; if (z && z.d && !z.x === !p.x && z.d > now - 75 && z.d > at) { mine = mine || called(i); const his = called(q); if (his.length && his.every((x) => mine.includes(x))) at = z.d; } }
      }
      if (at && ns[i] / nw[i] < at + 2) { say(i, Math.min(at + 7, (at + now) / 2), 20); more++; }
    });
    if (more) pass();
    return { y: (i) => (nw[i] > 1e-6 ? ns[i] / nw[i] : null), off: (i) => (nw[i] > 1e-6 ? Math.sqrt(1 / nw[i]) : 99) };
  };
  // the figure: by his age now, or his age when he passed away
  const figure = (p, kids, y, off, now) => {
    const l = FIG[p.x ? 'woman' : 'man'], wed = !!(p.s && p.s.length) || kids > 0 || !!p.w || (!!p.c && !p.b), one = p.x ? 2 : 3;
    if (y == null || (!p.b && off > 9)) return l[one];
    const gone = !!p.d || now - y > 97; if (gone && !(p.b && p.d)) return l[one];   // (long ago, and not known how old)
    const a = (gone ? p.d : now) - y;
    if (!wed && a < (p.x ? 12 : 13)) return l[0];
    if (!wed && a < (p.x ? 21 : 23)) return l[1];
    return p.x ? l[a < 42 ? 2 : a < 62 ? 3 : 4] : l[a < 33 ? 2 : a < 62 ? 3 : 4];
  };
  globalThis.Ages = { FIG, guess, figure };
})();
