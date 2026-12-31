import re
f='/home/user/shluchim/web/family.html'; s=open(f).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
# ---- layout
R("display: grid; grid-template: auto minmax(0, 1fr) auto / minmax(0, 1fr); background: var(--bg)","display: grid; grid-template: auto minmax(0, 1fr) auto / minmax(0, 1fr) auto; background: var(--bg)")
R("header { background: var(--bar); border-bottom: 1px solid var(--hair); z-index: 5; display: grid;","header { grid-column: 1 / -1; background: var(--bar); border-bottom: 1px solid var(--hair); z-index: 5; display: grid;")
R(".p .at svg {",".p .at.no { font-weight: 400; color: var(--muted); }\n.p .at svg {")
R("""/* ---------- the bar below: the one the tree is open at */
#who { background: var(--bar);""","""/* ---------- the bar below: the one the tree is open at (pressed, his profile) */
#who { grid-column: 1; background: var(--bar);""")
R("""#who .tx { flex: 1; min-width: 0; }""","""#who .tx { flex: 1; min-width: 0; }
#who button.tx { display: flex; align-items: center; gap: 12px; }
#who button.tx > span:nth-child(2) { min-width: 0; }
#who button.tx > .i { width: 17px; height: 17px; stroke-width: 2.2; color: var(--muted); transform: rotate(90deg); }
html[dir="rtl"] #who button.tx > .i { transform: rotate(90deg); }""")
R("""/* ---------- a sheet: the families, or how two are related */""","""/* ---------- a person's profile (owner, Dec 31: "a proper profile for people like complete with locations for example and info
   about them … proper info presented well"): beside the tree; on a phone, a sheet over it */
#prof { display: none; background: var(--bar); z-index: 4; overflow: hidden auto; overscroll-behavior: contain; outline: none; position: relative; }
.prof #prof { display: block; }
#prof .x { position: absolute; inset-inline-end: 6px; top: 6px; width: 44px; height: 44px; display: grid; place-items: center; color: var(--muted); }
#prof .x:hover { color: var(--ink); }
#prof .x .i { width: 18px; height: 18px; }
#prof .hd { display: flex; align-items: center; gap: 14px; padding: 20px 46px 0 18px; }
html[dir="rtl"] #prof .hd { padding: 20px 18px 0 46px; }
#prof .hd .ph { width: 84px; height: 84px; }
#prof h1 { margin: 0; font-size: 20px; line-height: 1.2; font-weight: 680; letter-spacing: -.01em; text-wrap: balance; }
#prof .hd .sub { color: var(--muted); font-size: 14px; line-height: 1.35; margin-top: 3px; }
#prof .say { margin: 14px 18px 0; font-size: 15px; line-height: 1.42; text-wrap: pretty; }
#prof .acts { margin: 14px 18px 0; }
#prof .acts > * { flex: 1 1 0; padding: 0 8px; min-width: 0; }
#prof dl { display: grid; grid-template-columns: 92px minmax(0, 1fr); gap: 11px 14px; margin: 18px 18px 0; padding-top: 16px; border-top: 1px solid var(--hair); font-size: 14.5px; line-height: 1.38; }
#prof dt { color: var(--muted); font-size: 13.5px; line-height: 1.48; }
#prof dd { margin: 0; min-width: 0; overflow-wrap: break-word; }
#prof dd > span { display: block; }
#prof dd > span + span { margin-top: 2px; }
#prof dd.li > span + span { margin-top: 6px; }
#prof dd .no { color: var(--muted); }
#prof dd button { color: var(--accent); font-weight: 550; }
#prof dd button:hover, #prof .doc:hover span { text-decoration: underline; text-underline-offset: 2.5px; }
#prof section { margin: 18px 18px 0; padding-top: 14px; border-top: 1px solid var(--hair); }
#prof h2 { margin: 0 0 4px; font-size: 14.5px; font-weight: 660; }
#prof h2 span { color: var(--muted); font-weight: 500; margin-inline-start: 5px; }
#prof .row { width: calc(100% + 16px); margin: 0 -8px; padding: 7px 8px; gap: 11px; }
#prof .row .ph { width: 40px; height: 40px; }
#prof .row b { font-size: 14.5px; }
#prof .row .un { font-weight: 500; color: var(--muted); }
#prof .row.at { align-items: flex-start; }
#prof .row.at > svg { flex: none; width: 13px; height: 17px; margin: 1px 2px 0; fill: var(--accent); }
#prof .doc { display: flex; align-items: center; gap: 9px; min-height: 44px; color: var(--accent); font-weight: 580; }
#prof .doc .i { width: 18px; height: 18px; }
#prof .end { height: calc(18px + env(safe-area-inset-bottom)); }
#dim { display: none; }
@media (min-width: 900px) {
  #prof { grid-column: 2; grid-row: 2 / 4; width: clamp(340px, 29vw, 392px); border-inline-start: 1px solid var(--hair); }
  .prof #who { display: none; }
}
@media (max-width: 899px) {
  #prof { position: fixed; inset: auto 0 0; z-index: 42; max-width: 560px; margin: 0 auto; max-height: 90dvh; border-radius: 20px 20px 0 0; box-shadow: 0 -10px 40px rgb(10 18 26 / .3); animation: sheet .28s cubic-bezier(.2, .8, .2, 1); }
  #prof::before { content: ""; position: absolute; top: 7px; left: 50%; width: 38px; height: 4px; margin-left: -19px; border-radius: 2px; background: var(--hair); }
  #prof .hd { padding-top: 24px; }
  .prof #dim { display: block; position: fixed; inset: 0; z-index: 41; background: rgb(10 18 26 / .42); animation: veil .2s; }
}

/* ---------- a sheet: the families, or how two are related */""")
R("""  @keyframes sheet { from { transform: translateY(60%); } }
}
@media (prefers-reduced-motion: reduce) { .move .p, .move .kids { transition: none; } .move #lines, .p.new > .in, .sheet, #veil { animation: none; } }""","""}
@keyframes sheet { from { transform: translateY(60%); } }
@media (prefers-reduced-motion: reduce) { .move .p, .move .kids { transition: none; } .move #lines, .p.new > .in, .sheet, #veil, #prof, #dim { animation: none; } }""")
R("""<section id="who" aria-live="polite"></section>
""","""<section id="who" aria-live="polite"></section>
<div id="dim"></div>
<aside id="prof" tabindex="-1"></aside>
""")
# ---- places on the cards, in the search and in the bar
R("""  const place = (i, n = 2) => { const c = cities(i).map((x) => x[0]); return""","""  const home = (i) => { const l = P[i].l == null ? null : D.pl[P[i].l]; return l ? l[HE ? 1 : 0] || l[HE ? 0 : 1] : ''; }; // (where he lived, or served)
  const place = (i, n = 2) => { const c = cities(i).map((x) => x[0]); if (!c.length) return esc(home(i)); return""")
R("""` +${at.length - 2}` : ''}</span>` : ''}</button>${up""","""` +${at.length - 2}` : ''}</span>` : home(i) ? `<span class="at no">${PIN}${esc(home(i))}</span>` : ''}</button>${up""")
# ---- the bar
a=s.index("  function bar() {"); b=s.index("  // the address: whose tree it is, and who's picked")
s=s[:a]+r"""  const acts = (i) => `${way ? `<button type="button" data-way>${ic('back')}<span>${L('Back', 'חזרה')}</span></button>` : ''}${way || i !== base ? `<button type="button" data-open>${ic('fam')}<span>${L('Family', 'משפחה')}</span></button>` : count(i) > KIDS[i].length || all ? `<button type="button" data-all class="${all ? 'on' : ''}" aria-pressed="${all}">${ic('tree')}<span>${L('Descendants', 'צאצאים')}</span></button>` : ''}<button type="button" data-rel>${ic('rel')}<span>${L('Related to', 'הקשר אל')}</span></button>`;
  function bar() {
    const i = focus;
    $('#who').innerHTML = `<button type="button" class="tx" data-prof>${face(i)}<span><h1>${esc(nm(i))}</h1><span class="sub">${[esc(nee(i)), place(i), life(i), nesius(i)].filter(Boolean).join(', ')}</span></span>${ic('back')}</button>
      <div class="acts"><button type="button" data-prof>${ic('man')}<span>${L('Profile', 'פרופיל')}</span></button>${acts(i)}</div>`;
    profile();
  }

  // ---------- a person's profile: who he is, where and when, what he did, and his family, each one a press away
  const wide = matchMedia('(min-width: 900px)'), prof = $('#prof'), PACK = new Map(); // (data/people: the facts, in 128 packs)
  let up = false, away = false; // on a phone: open; beside the tree: closed by hand
  const pack = (n) => { if (!PACK.has(n)) PACK.set(n, fetch(`data/people/${n}.json`).then((r) => r.json()).catch(() => { PACK.delete(n); return {}; }).then((j) => { if (PACK.has(n)) PACK.set(n, j); return j; })); return PACK.get(n); };
  const his = (j, i) => (j[i] && j[i].n === P[i].n[0] ? j[i] : {});
  function profile() {
    const i = focus, on = i != null && (wide.matches ? !away : up);
    document.body.classList.toggle('prof', on);
    if (!on) { prof.innerHTML = ''; return; }
    const j = pack(i % 128), ready = !(j instanceof Promise);
    fill(i, ready ? his(j, i) : null); prof.scrollTop = 0;
    if (!ready) j.then((k) => { if (focus === i && document.body.classList.contains('prof')) fill(i, his(k, i)); });
  }
  function fill(i, o) {
    const p = P[i], one = (a) => (a ? a[HE ? 1 : 0] || '' : ''), any = (a) => (a ? a[HE ? 1 : 0] || a[HE ? 0 : 1] || '' : ''), other = p.n[HE ? 0 : 1], reb = p.r && !p.r[1];
    const top = `<button type="button" class="x" data-shut aria-label="${L('Close', 'סגירה')}">${ic('x')}</button>
      <div class="hd">${face(i)}<div><h1>${esc(nm(i))}</h1>${other && other !== nm(i) ? `<div class="sub"><bdi>${esc(other)}</bdi></div>` : ''}${p.m ? `<div class="sub">${esc(nee(i))}</div>` : ''}${p.d === 1 && !(o && o.d) ? `<div class="sub">${L('obm', 'ע״ה')}</div>` : ''}</div></div>`;
    if (!o) { prof.innerHTML = `${top}<div class="acts">${acts(i)}</div>`; return; }
    const rows = [], add = (t, v, li) => { v = v.filter(Boolean); if (v.length) rows.push(`<dt>${t}</dt><dd${li ? ' class="li"' : ''}>${v.map((x) => `<span>${x}</span>`).join('')}</dd>`); };
    const when = (z, y) => [z && z.d ? esc(one(z.d)) : y > 1 ? yr(y) : '', z && z.g ? `<span class="no">${esc(one(z.g))}</span>` : '', z && z.p ? esc(any(z.p)) : ''];
    const towns = new Set((p.c || []).map(([id]) => (H[id] || [])[0])), out = (o.w || []).filter((x) => !towns.has(x[0].split(',')[0]) && !(o.l || []).some((y) => y[0] === x[0]));
    add(L('Known as', 'כינוי'), [esc(one(o.k))]);
    if (p.r) add(L('Nesius', 'נשיאות'), [`${yr(p.r[0])}–${p.r[1] ? yr(p.r[1]) : ''}`]);
    if (!reb) { add(L('Born', 'לידה'), when(o.b, p.b)); add(L('Passed away', 'פטירה'), when(o.d, p.d)); if (o.u) add(L('Buried', 'קבורה'), [esc(any(o.u))]); }
    add(L('Home', 'מגורים'), (o.l || []).map((x) => esc(any(x))));
    add(L('Active in', 'מקום פעילות'), out.map((x) => esc(any(x))));
    add(L('Positions', 'תפקידים'), ((o.r || [])[HE ? 1 : 0] || []).map(esc), 1);
    add(p.x ? L('Learned from', 'למדה אצל') : L('Learned from', 'למד אצל'), (o.t || []).map((t) => (typeof t === 'number' ? `<button type="button" data-go="${t}">${esc(nm(t))}</button>` : esc(one(t)))));
    add(L('Books', 'ספרים'), ((o.o || [])[HE ? 1 : 0] || []).map(esc), 1);
    const at = (p.c || []).map((c, n) => { const h = (o.h || [])[n], e = h && h[0] === c[0] ? h : (o.h || []).find((z) => z[0] === c[0]) || [], w = H[c[0]] || [], t = [w[HE ? 1 : 0] || w[0], HE ? w[3] || w[2] : w[2]].filter(Boolean).join(', '); return `<a class="row at" href="./?who=${encodeURIComponent(c.join('|'))}">${PIN}<span><b>${esc(any(e[1]) || t)}</b>${one(e[2]) ? `<span class="sub">${esc(one(e[2]))}</span>` : ''}${any(e[1]) ? `<span class="sub">${esc(t)}</span>` : ''}</span></a>`; });
    // (the family: whom each is married to, and where; the years of those who've passed away)
    const kin = (j, who, say) => `<button type="button" class="row" data-go="${j}">${face(j)}<span><b${P[j].n[0] || P[j].n[1] ? '' : ' class="un"'}>${esc(P[j].n[0] || P[j].n[1] ? nm(j) : who[P[j].x ? 1 : 0])}</b>${say.filter(Boolean).length ? `<span class="sub">${say.filter(Boolean).join(', ')}</span>` : ''}</span></button>`;
    const wed = (j) => { const m = mate(j); return m != null && (P[m].n[0] || P[m].n[1]) ? esc(L(`Married to ${mid(nm(m))}`, `${P[j].x ? 'נשואה' : 'נשוי'} ${le(nm(m))}`)) : ''; };
    const wedTo = (j) => (P[j].d || P[j].b && P[j].b < 5670 ? wed(j).replace(/^נשואה /, 'נישאה ').replace(/^נשוי /, 'נישא ') : wed(j));
    const of = (j) => { const f = known(j).find((q) => P[q].n[0] || P[q].n[1]); return f == null ? '' : esc(L(`${P[j].x ? 'daughter' : 'son'} of ${mid(nm(f))}`, `${P[j].x ? 'בת' : 'בן'} ${nm(f)}`)); };
    const sec = (t, list, n) => (list.length ? `<section><h2>${t}${n ? `<span>${list.length}</span>` : ''}</h2>${list.join('')}</section>` : '');
    const ms = matesOf(i), ks = kidsOf(i), pa = known(i), bs = byAge(sibs(i)), up_ = pa.length > 1 ? L('Parents', 'הורים') : pa.length ? (P[pa[0]].x ? L('Mother', 'אם') : L('Father', 'אב')) : '';
    const bt = bs.every((j) => P[j].x) ? [L('Sister', 'אחות'), L('Sisters', 'אחיות')] : bs.every((j) => !P[j].x) ? [L('Brother', 'אח'), L('Brothers', 'אחים')] : ['', L('Brothers and sisters', 'אחים ואחיות')];
    prof.innerHTML = `${top}${one(o.s) ? `<p class="say">${esc(one(o.s))}</p>` : ''}<div class="acts">${acts(i)}</div>${rows.length ? `<dl>${rows.join('')}</dl>` : ''}
      ${sec(L('On the map', 'במפה'), at)}
      ${sec(p.x ? L('Husband', 'בעלה') : ms.length > 1 ? L('Wives', 'נשותיו') : L('Wife', 'אשתו'), ms.map((j) => kin(j, [L('Husband', 'בעלה'), L('Wife', 'אשתו')], [esc(nee(j)), of(j), life(j)])))}
      ${sec(up_, pa.map((j) => kin(j, [L('Father', 'אב'), L('Mother', 'אם')], [esc(nee(j)), place(j), life(j)])))}
      ${sec(ks.length > 1 ? L('Children', 'ילדים') : P[ks[0] ?? 0].x ? L('Daughter', 'בת') : L('Son', 'בן'), ks.map((j) => kin(j, [L('Son', 'בן'), L('Daughter', 'בת')], [wedTo(j), place(j), P[j].d ? life(j) : ''])), ks.length > 1)}
      ${sec(bt[bs.length > 1 ? 1 : 0], bs.map((j) => kin(j, [L('Brother', 'אח'), L('Sister', 'אחות')], [wedTo(j), place(j), P[j].d ? life(j) : ''])), bs.length > 1)}
      ${p.a && !reb ? `<section><a class="doc" href="article.html?a=${encodeURIComponent(p.a)}">${ic('book')}<span>${L('Chabadpedia', 'חב״דפדיה')}</span></a></section>` : ''}<div class="end"></div>`;
  }
  // (a phone's Back closes it; and goes back from one relative to the one before)
  const mark = () => (up ? { prof: 1 } : null);
  function showProf(on) {
    if (wide.matches) away = !on; else { up = on; history[on ? 'pushState' : 'replaceState'](mark(), '', location.href); }
    profile(); if (on) prof.focus({ preventScroll: true }); else { const b = $('#who [data-prof]'); if (b) b.focus({ preventScroll: true }); }
  }
  wide.addEventListener('change', () => { up = false; profile(); });
  $('#dim').onclick = () => showProf(false);
  { // (pulled down from its top, it closes)
    let y0 = null, dy = 0;
    prof.addEventListener('touchstart', (e) => { y0 = !wide.matches && e.touches.length === 1 && prof.scrollTop <= 0 ? e.touches[0].clientY : null; dy = 0; }, { passive: true });
    prof.addEventListener('touchmove', (e) => { if (y0 == null) return; dy = e.touches[0].clientY - y0; if (dy <= 0) { if (dy < -4) y0 = null; prof.style.transform = ''; return; } if (e.cancelable) e.preventDefault(); prof.style.transform = `translateY(${dy}px)`; }, { passive: false });
    const end = () => { if (y0 == null) return; y0 = null; if (dy > 110) { prof.style.transform = ''; showProf(false); } else { prof.style.transition = 'transform .2s'; prof.style.transform = ''; setTimeout(() => { prof.style.transition = ''; }, 220); } };
    prof.addEventListener('touchend', end); prof.addEventListener('touchcancel', end);
  }
"""+s[b:]
R("""x: '<path d="M5 5l10 10M15 5 5 15"/>' };""","""x: '<path d="M5 5l10 10M15 5 5 15"/>', man: '<circle cx="10" cy="6.4" r="3.3"/><path d="M3.8 17c0-3.6 2.6-5.4 6.2-5.4s6.2 1.8 6.2 5.4"/>' };""")
# ---- picking, going, back
R("""  function pick(i) {
    focus = i; bar(); paint(true); history.replaceState(null, '', here());""","""  function pick(i, h = 'replaceState') {
    focus = i; bar(); paint(true); if (h) history[h](mark(), '', here());""")
R("history.pushState(null, '', `?p=${encodeURIComponent(keyOf(i))}${a ? '&all=1' : ''}`); openAt(i, { all: a, ms: 450 }); };","history.pushState(mark(), '', `?p=${encodeURIComponent(keyOf(i))}${a ? '&all=1' : ''}`); openAt(i, { all: a, ms: 450 }); };")
R("""    said = $('#who').innerHTML;
""","""    said = $('#who').innerHTML; profile();
""")
a=s.index("  $('#who').addEventListener('click'"); b=s.index("\n",a)
print(s[a:b])
s=s[:a]+"""  // (what's pressed below the tree, and in the profile: there, someone on the chart is picked, and anyone else's own tree opens)
  const press = (e) => {
    const on = (k) => e.target.closest(`[data-${k}]`), g = on('go');
    if (g) { const i = +g.dataset.go; if (CH.cards.some((c) => c.i === i)) pick(i, 'pushState'); else go(i); if (wide.matches) return; prof.focus({ preventScroll: true }); }
    else if (on('shut')) showProf(false); else if (on('prof')) showProf(true);
    else if (on('all')) { calm(); go(focus, !all); } else if (on('open')) { calm(); go(focus); }
    else if (on('way')) { up = false; focus = null; $('#who').innerHTML = said; profile(); paint(true); history.replaceState(null, '', here()); }
    else if (on('rel')) { const i = way ? null : focus; calm(); ask(i, null); } else if (on('close')) go(way[0]);
  };
  // (on a phone, the tree is under the profile: out of its way)
  const calm = () => { if (up) { up = false; history.replaceState(null, '', location.href); profile(); } };
  $('#who').addEventListener('click', press); prof.addEventListener('click', press);"""+s[b:]
R("""  addEventListener('popstate', route);""","""  addEventListener('popstate', (e) => {
    const q = new URLSearchParams(location.search), at = find(q.get('at')) ?? base;
    up = !wide.matches && !!(e.state && e.state.prof);
    // (the same tree: only whoever was picked before)
    if (!way && !q.has('to') && (find(q.get('p')) ?? HOME()) === base && q.has('all') === all && CH.cards.some((c) => c.i === at)) { shut(); pick(at, ''); } else route();
  });""")
R("""    const at = find(q.get('at')); if (at != null && CH.cards.some((c) => c.i === at)) pick(at);""","""    const at = find(q.get('at')); if (at != null && CH.cards.some((c) => c.i === at)) pick(at, '');""")
R("""    if (e.key === 'Escape') { shut(); return; }""","""    if (e.key === 'Escape') { if (veil.hidden && up) showProf(false); shut(); return; }""")
R("""  route();
  document.documentElement.dataset.ready""","""  up = !wide.matches && !!(history.state && history.state.prof);
  route();
  document.documentElement.dataset.ready""")
open(f,'w').write(s)
