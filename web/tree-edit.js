/* The owner's own changes to the family tree, made on the tree itself (owner, Dec 31: "I want ability to edit easily myself like
   on MyHeritage"). Kept in data/tree-edits.json, one after another, written there by the page (with the GitHub key he gave it on
   his device: the map's own, localStorage "shetachim-gh-key"), and laid over the tree whenever it opens. The next time the tree is
   built (scripts/family/teshuros.py) they're built into it, and family.json's "e" says which; those aren't laid over again.
   Everybody is named by the way to him from someone with an article or a listing on the map (data/tree-ways.json: "a:…>k:…"), or
   "e:ID", whoever the change ID added. A change: id, t (when), do, at (who), label (to read by), and
     add      rel son dau bro sis wife husb dad mom; n [given, family, given in Hebrew, family in Hebrew]; m née [en, he]; b, d years (d 1: not known); bd, dd the day, when it's told (h in the Jewish calendar, g in the civil one, by: which of them he put in); l place [en, he]; by: the other parent
     set      any of n, m, b, d, l, x, and bd with b, dd with d (1 a woman, 0 a man); null: taken off
     of       f, m: his father and mother, both on the tree already
     couple   to: his wife, her husband, on the tree already;   uncouple  to
     less     q "f", "m" or "fm": this isn't his father, his mother
     join     to: the two are one person (one: only these two; else whoever stands twice about them too)
     drop     taken off the tree
     undo     what: the ID of the change taken back
   (after 1: put right later, when a batch of changes was gone over; the change it puts right stays as it was made)
   and, for going over them later (scripts/family/edits.py): was, what stood there before; auto, the names the page filled in by itself */
(function (root) {
  const REPO = 'yechezkelbinstok-dev/shluchim', FILE = 'web/data/tree-edits.json', LOCAL = 'shetachim-tree-edits', KEYK = 'shetachim-gh-key';
  const ABOUT = 'The owner\'s own changes to the family tree, made on the tree itself (web/family.html, Edit) and written here by the page; never edited by hand. What each says: web/tree-edit.js. Built into the tree by scripts/family/teshuros.py.';

  // ---------- laid over the tree. P: the people, as in family.json, changed in place; whoIs: a way -> a number; made: ID -> a number
  const words = (s) => String(s || '').trim().split(/\s+/).filter(Boolean);
  function laid(P, pl, whoIs, made) {
    const now = (n) => { while (was.has(n)) n = was.get(n); return n; }; // (one who was joined to another since)
    const at = (r) => now(r == null ? -1 : made.has(r) ? made.get(r) : /^e:[^>]+$/.test(r) && made.has(r.slice(2)) ? made.get(r.slice(2)) : whoIs(r) ?? -1);
    const kids = (i) => { const o = []; P.forEach((p, k) => { if (p.p && p.p.includes(i)) o.push(k); }); return o; };
    const pair = (a, b) => { for (const [x, y] of [[a, b], [b, a]]) { const s = P[x].s || []; if (!s.includes(y)) P[x].s = [...s, y]; } };
    const town = (l) => { if (!l) return undefined; const n = pl.findIndex((x) => x[0] === l[0]); if (n >= 0) return n; pl.push([l[0], l[1] || '']); return pl.length - 1; };
    const named = (p, n) => { const [g, f, hg, hf] = n; p.n = [[g, f].filter(Boolean).join(' '), [hg, hf].filter(Boolean).join(' ')]; const k = [words(f).length, words(hf).length]; delete p.k; delete p.u; if (k[0] !== 1 || k[1] !== 1) p.k = k; };
    const facts = (p, e) => {
      for (const q of ['b', 'd', 'l']) if (q in e) p.ed = { ...(p.ed || {}), [q]: 1 };
      for (const q of ['b', 'd', 'm']) if (q in e) { if (e[q] == null || e[q] === '') delete p[q]; else p[q] = e[q]; }
      for (const q of ['b', 'd']) if (q in e) { delete p[`${q}d`]; if (e[q] > 1 && e[`${q}d`]) p[`${q}d`] = e[`${q}d`]; } // (the day goes with its year)
      if ('l' in e) { if (e.l) p.l = town(e.l); else delete p.l; }
      if ('x' in e) { if (e.x) p.x = 1; else delete p.x; }
    };
    // (a man with one wife: she's the mother of his children, and he the father of hers)
    const fill = (a, b) => { for (const [x, y] of [[a, b], [b, a]]) if ((P[x].s || []).length === 1 && !!P[x].x !== !!P[y].x) for (const k of kids(x)) { const q = P[k].p, n = P[y].x ? 1 : 0; if (q[n] < 0 && k !== y) q[n] = y; } };
    const setp = (k, f, m) => { const q = P[k].p || [-1, -1]; P[k].p = [f >= 0 ? f : q[0], m >= 0 ? m : q[1]]; if (P[k].p[0] >= 0 && P[k].p[1] >= 0) pair(...P[k].p); };
    const gone = (i) => { P[i] = { n: ['', ''], gone: 1 }; for (const p of P) { if (p.s && p.s.includes(i)) { p.s = p.s.filter((z) => z !== i); if (!p.s.length) delete p.s; } if (p.p && p.p.includes(i)) { p.p = p.p.map((z) => (z === i ? -1 : z)); if (p.p[0] < 0 && p.p[1] < 0) delete p.p; } } };
    const bare = (s) => String(s || '').toLowerCase().replace(/[^a-zא-ת ]/g, '').split(' ')[0].replace(/(?!^)[aeiouyh]/g, '');
    const alike = (a, b) => !!P[a].x === !!P[b].x && (!P[a].n[0] || !P[b].n[0] || bare(P[a].n[0]) === bare(P[b].n[0]) || bare(P[a].n[1]) && bare(P[a].n[1]) === bare(P[b].n[1]));
    function join(i, j, deep) {
      if (i === j || P[i].gone || P[j].gone) return i;
      if ((P[j].c && !P[i].c) || (P[j].a && !P[i].a && !P[i].c) || !P[i].n[0] && P[j].n[0]) [i, j] = [j, i];
      const a = P[i], b = P[j];
      if (b.c) a.c = [...(a.c || []), ...b.c.filter((c) => !(a.c || []).some((z) => z.join() === c.join()))];
      for (const q of ['b', 'd']) if (b[`${q}d`] && (a[q] == null || a[q] === b[q]) && !a[`${q}d`]) a[`${q}d`] = b[`${q}d`];
      for (const q of ['a', 'b', 'd', 'l', 'm', 'f', 'u', 'r']) if (a[q] == null && b[q] != null || q === 'd' && a.d === 1 && b.d) a[q] = b[q];
      const s = [...new Set([...(a.s || []), ...(b.s || [])])].filter((z) => z !== i && z !== j), q = b.p || [-1, -1];
      if (b.p) { const o = a.p || [-1, -1]; a.p = [o[0] >= 0 ? o[0] : q[0], o[1] >= 0 ? o[1] : q[1]]; }
      for (const p of P) { if (p.s && p.s.includes(j)) p.s = [...new Set(p.s.map((z) => (z === j ? i : z)))]; if (p.p && p.p.includes(j)) p.p = p.p.map((z) => (z === j ? i : z)); }
      if (s.length) a.s = s; else delete a.s;
      P[j] = { n: ['', ''], gone: 1 }; for (const [k, v] of made) if (v === j) made.set(k, i); was.set(j, i);
      // (the husband or wife, and the children, who stood twice with him)
      if (deep < 3) {
        for (let n = 0; n < (P[i].s || []).length; n++) for (let m = n + 1; m < P[i].s.length; m++) if (alike(P[i].s[n], P[i].s[m])) { join(P[i].s[n], P[i].s[m], 9); m = n; }
        const ks = kids(i); for (let n = 0; n < ks.length; n++) for (let m = n + 1; m < ks.length; m++) if (!P[ks[n]].gone && !P[ks[m]].gone && P[ks[n]].n[0] && P[ks[m]].n[0] && alike(ks[n], ks[m])) join(ks[n], ks[m], deep + 1);
      }
      return i;
    }
    const was = new Map();
    function one(e) {
      const i = at(e.at), p = P[i]; if (!p || p.gone) return false;
      if (e.do === 'add') {
        const x = /^(dau|sis|wife|mom)$/.test(e.rel) ? 1 : 0, par = e.rel === 'dad' || e.rel === 'mom', n = x ? 1 : 0;
        let k = -1;
        if (par) { k = (p.p || [-1, -1])[n]; if (k >= 0 && (P[k].n[0] || P[k].n[1])) return false; }
        if (k < 0) { P.push({ n: ['', ''], ...(x ? { x: 1 } : {}) }); k = P.length - 1; }
        named(P[k], e.n || ['', '', '', '']); facts(P[k], { ...(e.m ? { m: e.m } : {}), ...(e.b ? { b: e.b, bd: e.bd } : {}), ...(e.d ? { d: e.d, dd: e.dd } : {}), ...(e.l ? { l: e.l } : {}) });
        made.set(e.id, k);
        if (e.rel === 'son' || e.rel === 'dau') { const s = p.s || [], by = e.by === '-' ? -1 : e.by ? at(e.by) : s.length === 1 ? s[0] : -1; P[k].p = p.x ? [by, i] : [i, by]; }
        else if (e.rel === 'bro' || e.rel === 'sis') { if (!p.p) return false; P[k].p = [...p.p]; }
        else if (par) { const o = (p.p || [-1, -1])[1 - n]; setp(i, x ? -1 : k, x ? k : -1); if (o >= 0) fill(o, k); }
        else { pair(i, k); fill(i, k); }
        return true;
      }
      if (e.do === 'set') { const s = e.set || {}; if (s.n) named(p, s.n); facts(p, s); return true; }
      if (e.do === 'of') { const f = e.f ? at(e.f) : -1, m = e.m ? at(e.m) : -1; if (e.f && f < 0 || e.m && m < 0) return false; setp(i, f, m);
        // (only the father told, and he has one wife: she's the mother; and the same for a mother)
        const q = P[i].p, o = q[0] < 0 ? 0 : q[1] < 0 ? 1 : -1, y = o < 0 ? [] : P[q[1 - o]].s || []; if (o >= 0 && y.length === 1 && y[0] !== i && !!P[y[0]].x === !!o) q[o] = y[0];
        return true; }
      if (e.do === 'less') { if (!p.p) return false; p.p = [/f/.test(e.q) ? -1 : p.p[0], /m/.test(e.q) ? -1 : p.p[1]]; if (p.p[0] < 0 && p.p[1] < 0) delete p.p; return true; }
      if (e.do === 'drop') { gone(i); return true; }
      const j = at(e.to); if (j < 0 || !P[j] || P[j].gone) return false;
      if (e.do === 'couple') { pair(i, j); fill(i, j); return true; }
      if (e.do === 'uncouple') { for (const [x, y] of [[i, j], [j, i]]) { P[x].s = (P[x].s || []).filter((z) => z !== y); if (!P[x].s.length) delete P[x].s; } return true; }
      if (e.do === 'join') { join(i, j, e.one ? 9 : 0); return true; }
      return false;
    }
    return { one, at, was };
  }
  // (what's left to lay over it: not taken back, not built in yet)
  const left = (list, built) => { const un = new Set(list.filter((e) => e.do === 'undo').map((e) => e.what)); return list.filter((e) => e.do !== 'undo' && !un.has(e.id) && !(built && e.id in built)); };

  // ---------- kept on this device until the site has them, and written to the site
  function store(tell) {
    let file = [], mine = [], state = 'idle', error = '', running = null;
    const read = () => { try { mine = JSON.parse(localStorage.getItem(LOCAL) || '[]'); } catch (e) { mine = []; } };
    const keep = () => { try { localStorage.setItem(LOCAL, JSON.stringify(mine)); } catch (e) { /* not kept */ } };
    const key = () => { try { return localStorage.getItem(KEYK) || ''; } catch (e) { return ''; } };
    const setKey = (k) => { try { if (k) localStorage.setItem(KEYK, k); else localStorage.removeItem(KEYK); } catch (e) { /* not kept */ } };
    const b64 = (str) => { const b = new TextEncoder().encode(str); let out = ''; for (let i = 0; i < b.length; i += 0x8000) out += String.fromCharCode.apply(null, b.subarray(i, i + 0x8000)); return btoa(out); };
    const unb64 = (str) => new TextDecoder().decode(Uint8Array.from(atob(str.replace(/\s/g, '')), (ch) => ch.charCodeAt(0)));
    // (sent ones stay here too, until the page the site serves has them: that takes it a few minutes)
    const waiting = () => mine.filter((e) => !e.sent);
    const bare = ({ sent, ...e }) => e;
    function load(doc, built) { file = (doc && doc.edits) || []; read(); const have = new Set(file.map((e) => e.id)); mine = mine.filter((e) => !have.has(e.id) && !(built && e.id in built)); keep(); }
    async function push() {
      const H = { Authorization: `Bearer ${key()}`, Accept: 'application/vnd.github+json', 'X-GitHub-Api-Version': '2022-11-28' }, api = `https://api.github.com/repos/${REPO}`;
      const repo = await fetch(api, { headers: H, cache: 'no-store' });
      if (!repo.ok) throw new Error(repo.status === 401 ? 'key' : `GitHub ${repo.status}`);
      const branch = (await repo.json()).default_branch;
      for (let tries = 0; tries < 4; tries++) {
        const got = await fetch(`${api}/contents/${FILE}?ref=${encodeURIComponent(branch)}`, { headers: H, cache: 'no-store' });
        let sha, doc = { _about: ABOUT, edits: [] };
        if (got.ok) { const j = await got.json(); sha = j.sha; doc = JSON.parse(unb64(j.content)); } else if (got.status !== 404) throw new Error(`GitHub ${got.status}`);
        const have = new Set((doc.edits || []).map((e) => e.id)), now = waiting(), fresh = now.filter((e) => !have.has(e.id));
        if (fresh.length) {
          doc.edits = [...(doc.edits || []), ...fresh.map(bare)];
          const labels = [...new Set(fresh.map((e) => e.label).filter(Boolean))];
          const res = await fetch(`${api}/contents/${FILE}`, { method: 'PUT', headers: { ...H, 'Content-Type': 'application/json' }, body: JSON.stringify({ message: `Family tree: ${labels.slice(0, 3).join('; ')}${labels.length > 3 ? ` and ${labels.length - 3} more` : ''}`, content: b64(`${JSON.stringify(doc, null, 1)}\n`), branch, ...(sha ? { sha } : {}) }) });
          if (res.status === 409 || res.status === 422) continue; // (the file changed meanwhile: read it again)
          if (!res.ok) throw new Error(res.status === 403 || res.status === 404 ? 'rights' : `GitHub ${res.status}`);
        }
        const ids = new Set(now.map((e) => e.id)); for (const e of mine) if (ids.has(e.id)) e.sent = 1;
        keep(); return;
      }
      throw new Error('GitHub 409');
    }
    // can this key write here? '' if it can. (a loose scrap of text is handed to GitHub, as no part of the site: nothing changes)
    async function check(k) {
      try { const r = await fetch(`https://api.github.com/repos/${REPO}/git/blobs`, { method: 'POST', headers: { Authorization: `Bearer ${k}`, Accept: 'application/vnd.github+json', 'X-GitHub-Api-Version': '2022-11-28', 'Content-Type': 'application/json' }, body: '{"content":"ok","encoding":"utf-8"}' }); return r.ok ? '' : r.status === 401 ? 'key' : r.status === 403 || r.status === 404 ? 'rights' : `GitHub ${r.status}`; } catch (e) { return 'net'; }
    }
    function sync() {
      if (running) return running;
      if (!key() || !waiting().length) { state = 'idle'; tell(); return Promise.resolve(); }
      state = 'saving'; error = ''; tell();
      running = push().then(() => { state = 'idle'; }, (err) => { state = 'error'; error = err instanceof TypeError ? 'net' : err.message || String(err); }).then(() => { running = null; tell(); if (state === 'idle' && waiting().length) return sync(); return undefined; });
      return running;
    }
    return { load, sync, check, key, setKey, add(list) { read(); mine.push(...list); keep(); return sync(); }, forget(id) { read(); mine = mine.filter((e) => e.id !== id); keep(); },
      get list() { return [...file, ...mine]; }, get waiting() { return waiting(); }, get state() { return state; }, get error() { return error; } };
  }
  const id = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 5);

  // ---------- a day, in the Jewish calendar or the civil one (the day itself: born after nightfall, the Jewish date is the next one's)
  const cal = (() => {
    const H = [['Tishrei', 'תשרי'], ['Cheshvan', 'חשוון'], ['Kislev', 'כסלו'], ['Teves', 'טבת'], ['Shevat', 'שבט'], ['Adar', 'אדר'], ['Adar I', 'אדר א׳'], ['Adar II', 'אדר ב׳'], ['Nissan', 'ניסן'], ['Iyar', 'אייר'], ['Sivan', 'סיוון'], ['Tammuz', 'תמוז'], ['Menachem Av', 'מנחם אב'], ['Elul', 'אלול']];
    const G = [['January', 'ינואר'], ['February', 'פברואר'], ['March', 'מרץ'], ['April', 'אפריל'], ['May', 'מאי'], ['June', 'יוני'], ['July', 'יולי'], ['August', 'אוגוסט'], ['September', 'ספטמבר'], ['October', 'אוקטובר'], ['November', 'נובמבר'], ['December', 'דצמבר']];
    const DAY = 864e5, GREG = Math.round(Date.UTC(1582, 9, 15) / DAY), leap = (y) => (7 * y + 1) % 19 < 7;
    // (the days to Rosh Hashana of a year, counted from Jan 1, 1970)
    const rosh = (y) => {
      const c = Math.floor((y - 1) / 19), r = (y - 1) % 19, m = 235 * c + 12 * r + Math.floor((7 * r + 1) / 19), p = 204 + 793 * (m % 1080), h = 5 + 12 * m + 793 * Math.floor(m / 1080) + Math.floor(p / 1080), q = (p % 1080) + 1080 * (h % 24);
      let d = 1 + 29 * m + Math.floor(h / 24); if (q >= 19440 || (d % 7 === 2 && q >= 9924 && !leap(y)) || (d % 7 === 1 && q >= 16789 && leap(y - 1))) d += 1; if ([0, 3, 5].includes(d % 7)) d += 1;
      return d - 2092591;
    };
    // (its months, with their days)
    const months = (y) => { const n = (rosh(y + 1) - rosh(y)) % 10; return [[0, 30], [1, n === 5 ? 30 : 29], [2, n === 3 ? 29 : 30], [3, 29], [4, 30], ...(leap(y) ? [[6, 30], [7, 29]] : [[5, 29]]), [8, 30], [9, 29], [10, 30], [11, 29], [12, 30], [13, 29]]; };
    const hebrew = (n) => { let y = new Date(n * DAY).getUTCFullYear() + 3762; while (rosh(y) > n) y -= 1; let k = n - rosh(y); for (const [m, l] of months(y)) { if (k < l) return { d: k + 1, m, y }; k -= l; } return null; };
    const day = (d, m, y) => { let n = rosh(y); for (const [k, l] of months(y)) { if (k === m) return d >= 1 && d <= l ? n + d - 1 : null; n += l; } return null; };
    const iso = (n) => new Date(n * DAY).toISOString().slice(0, 10), said = (d, m, y) => `${d ? `${d} ` : ''}${H[m][0]} ${y}`;
    // what was put in: a day (or none), a month ("h5" Jewish, "g1" civil, or none) and a year, of either calendar whatever the month.
    // -> { y: the Jewish year, h: "5 Shevat 5769", g: "2009-01-30", by: "h" or "g" }, or { bad: what's wrong }
    function given(d, mo, yr, today = Math.floor(Date.now() / DAY)) {
      const civil = yr >= 1500 && yr <= 2200;
      if (yr == null) return d || mo ? { bad: 'noyear' } : {};
      if (!Number.isInteger(yr) || yr < 1 || yr > 6000) return { bad: 'year' };
      if (!mo) { if (d) return { bad: 'month' }; const y = civil ? yr + 3760 : yr; return rosh(y) > today ? { bad: 'future' } : { y }; }
      if (d != null && (!Number.isInteger(d) || d < 1 || d > 31)) return { bad: 'day' };
      let m = +mo.slice(1);
      if (mo[0] === 'g') {
        const at = (y) => { const t = new Date(Date.UTC(y, m, d || 15)); return t.getUTCMonth() === m ? Math.round(t / DAY) : null; };
        const n = (civil ? [yr] : [yr - 3761, yr - 3760]).map(at).find((z) => z != null && (civil || hebrew(z).y === yr));
        if (n == null) return { bad: 'day' }; if (n > today) return { bad: 'future' }; if (n < GREG) return { bad: 'year' };
        const h = hebrew(n); return d ? { y: h.y, h: said(h.d, h.m, h.y), g: iso(n), by: 'g' } : { y: h.y, h: String(h.y), g: iso(n).slice(0, 7), by: 'g' }; // (a civil month alone is parts of two Jewish ones)
      }
      const ys = civil ? [yr + 3760, yr + 3761] : [yr], of = (y) => { const l = months(y); if (m > 5 && m < 8 && !leap(y)) return 5; return l.some(([k]) => k === m) ? m : -1; };
      const fits = ys.filter((y) => !civil || new Date((day(d || 1, of(y), y) ?? day(1, of(y) < 0 ? 7 : of(y), y)) * DAY).getUTCFullYear() === yr), y = fits[0] ?? ys[0];
      if (of(y) < 0) return { bad: 'adar' }; m = of(y);
      const n = day(d || 1, m, y); if (n == null) return { bad: 'day' }; if (n > today) return { bad: 'future' };
      return { y, h: said(d, m, y), ...(d && n >= GREG ? { g: iso(n) } : {}), by: 'h' };
    }
    // "5 Shevat 5769" -> { d, m, y }
    const read = (t) => { const q = /^(?:(\d{1,2}) )?(\D+?) (\d{4})$/.exec(t || ''), m = q ? H.findIndex((z) => z[0] === q[2]) : -1; return m < 0 ? null : { d: q[1] ? +q[1] : null, m, y: +q[3] }; };
    return { H, G, given, read, hebrew, day };
  })();

  // ---------- a name in the other language: as others on the tree are written, or letter by letter
  function speller(P) {
    const T = [[new Map(), new Map()], [new Map(), new Map()]]; // [given, family][to Hebrew, to English]
    const put = (m, a, b) => { let c = m.get(a); if (!c) m.set(a, c = new Map()); c.set(b, (c.get(b) || 0) + 1); };
    for (const p of P) {
      if (!p.n[0] || !p.n[1]) continue; const e = words(p.n[0]), h = words(p.n[1]), k = p.k || [1, 1];
      const eg = e.slice(0, e.length - k[0]), hg = h.slice(0, h.length - k[1]), ef = e.slice(e.length - k[0]), hf = h.slice(h.length - k[1]);
      for (const [n, a, b] of [[0, eg, hg], [1, ef, hf]]) if (a.length === b.length) a.forEach((w, z) => { put(T[n][0], w.toLowerCase(), b[z]); put(T[n][1], b[z].replace(/["״'׳]/g, ''), w); });
      if (p.m && p.m[0] && p.m[1] && !/ /.test(p.m[0] + p.m[1])) { put(T[1][0], p.m[0].toLowerCase(), p.m[1]); put(T[1][1], p.m[1].replace(/["״'׳]/g, ''), p.m[0]); }
    }
    const best = (m) => (m ? [...m].sort((a, b) => b[1] - a[1])[0][0] : null);
    const FIN = { כ: 'ך', מ: 'ם', נ: 'ן', פ: 'ף', צ: 'ץ' };
    function toHe(w) {
      let s = w.toLowerCase().replace(/[^a-z]/g, ''), o = ''; if (!s) return '';
      const R = [['tsch', 'טש'], ['sch', 'ש'], ['tch', 'טש'], ['sh', 'ש'], ['ch', 'ח'], ['kh', 'ח'], ['tz', 'צ'], ['ts', 'צ'], ['th', 'ת'], ['ph', 'פ'], ['ck', 'ק'], ['oo', 'ו'], ['ee', 'י'], ['ie', 'י'], ['ei', 'יי'], ['ey', 'י'], ['ay', 'יי'], ['ai', 'יי'], ['oy', 'וי'], ['oi', 'וי'], ['ou', 'ו'], ['w', 'וו'], ['b', 'ב'], ['c', 'ק'], ['d', 'ד'], ['f', 'פ'], ['g', 'ג'], ['h', 'ה'], ['j', 'ג׳'], ['k', 'ק'], ['l', 'ל'], ['m', 'מ'], ['n', 'נ'], ['p', 'פ'], ['q', 'ק'], ['r', 'ר'], ['s', 'ס'], ['t', 'ט'], ['v', 'וו'], ['x', 'קס'], ['y', 'י'], ['z', 'ז'], ['o', 'ו'], ['u', 'ו'], ['i', 'י'], ['e', ''], ['a', 'א']];
      s = s.replace(/([bcdfgklmnprstvz])\1/g, '$1'); if (/^[aeiou]/.test(s)) { o = 'א'; if (/^[ae]/.test(s)) s = s.slice(1); }
      const end = /[ae]h?$/.test(s) ? 'ה' : ''; if (end) s = s.replace(/[ae]h?$/, '');
      while (s) { const r = R.find(([a]) => s.startsWith(a)); if (!r) { s = s.slice(1); continue; } if (r[0] === 'a' && words(w).length && s.length > 2 && o) { s = s.slice(1); if (w.length <= 5) o += 'א'; continue; } o += r[1]; s = s.slice(r[0].length); }
      o += end; const l = o[o.length - 1]; o = o.replace(/ווו+/g, 'וו'); return FIN[l] && o.length > 1 ? o.slice(0, -1) + FIN[l] : o;
    }
    function toEn(w) {
      const M = { א: 'a', ב: 'b', ג: 'g', ד: 'd', ה: 'h', ו: 'o', ז: 'z', ח: 'ch', ט: 't', י: 'i', כ: 'k', ך: 'ch', ל: 'l', מ: 'm', ם: 'm', נ: 'n', ן: 'n', ס: 's', ע: 'e', פ: 'p', ף: 'f', צ: 'tz', ץ: 'tz', ק: 'k', ר: 'r', ש: 'sh', ת: 's' };
      const s = [...w.replace(/["״'׳]/g, '')].map((c) => M[c] || '').join('').replace(/oo/g, 'v').replace(/h$/, 'ah'); return s ? s[0].toUpperCase() + s.slice(1) : '';
    }
    return (t, he, family) => words(t).map((w) => { const n = family ? 1 : 0, k = he ? w.replace(/["״'׳]/g, '') : w.toLowerCase(), z = he ? 1 : 0; return best(T[n][z].get(k)) || best(T[1 - n][z].get(k)) || (he ? toEn(w) : toHe(w)); }).filter(Boolean).join(' ');
  }
  // (the ways file: each person's own, or [whose way it goes on from, the next step])
  function ways(j) { const W = j.w, o = new Array(W.length), get = (i) => { if (o[i] !== undefined) return o[i]; const w = W[i]; return (o[i] = !w ? '' : typeof w === 'string' ? w : `${get(w[0])}>${w[1]}`); }; const by = new Map(); W.forEach((_, i) => { const w = get(i); if (w) by.set(w, i); }); return { of: get, by }; }
  const api = { laid, left, store, id, speller, ways, cal };
  root.TreeEdit = api;
})(globalThis);
