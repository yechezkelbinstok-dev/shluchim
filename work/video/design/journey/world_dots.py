# The places with Chabad mosdos, as dots for Part 3: DATA/{founding-years,centers.geojson,growth-world,growth-firsts,growth-closed,past}.json -> OUT.json
#   python3 world_dots.py DATA OUT.json      (DATA: the files of the website's branch: data/founding-years.json, growth-firsts.json, growth-closed.json, web/data/centers.geojson, growth-world.json, growth-world-past-hi.json as past.json)
# From the same data as the website's map of the growth, with its corrections: a place is there from the first year of its listings, a place that closed goes. Not there, as on the website: mikvahs, listings that are not official ones, the offices of Crown Heights.
# What this file adds (the owner, notes 136-140 and "the rebuild with stricter or whatever is fine"):
#  - no place in East Yerushalayim, or anywhere else that Jordan, Syria or Egypt held, before the Six-Day War; none in a town before the town was there
#  - a year that is only a guess (328 places have none in any source) is never before 1970, never before the first place of its town, its area and its country whose year is known, and never after the day the place is first seen in a list
import json, sys, hashlib, collections, re, datetime as dt, numpy as np, shapely, shapely.geometry as sg
D, OUT = sys.argv[1:3]; J = lambda f: json.load(open(f'{D}/{f}')); F = J('founding-years.json')['centers']; G = J('centers.geojson')['features']; W = J('growth-world.json'); FI = J('growth-firsts.json')['countries']; L = W['listings']; WAR = '1967-06-12'
SUN = {'RUS', 'UKR', 'BLR', 'GEO', 'UZB', 'KAZ', 'MDA', 'LTU', 'LVA', 'EST', 'AZE', 'ARM', 'KGZ', 'TJK', 'TKM'}
h = lambda s, k: int(hashlib.md5(f'{s}:{k}'.encode()).hexdigest()[:8], 16) / 0xffffffff
def day_of(i, y, d=''):
    d = str(d or '')
    if re.match(r'\d{4}-\d{2}-\d{2}', d): return d[:10]
    if re.fullmatch(r'\d{4}-\d{2}', d): return f'{d}-{1 + int(h(i, "d") * 28):02d}'
    return (dt.date(int(y), 1, 1) + dt.timedelta(days=int(h(i, 'd') * 364))).isoformat()
km = lambda a, b: np.hypot((a[0] - b[0]) * np.cos(np.radians(a[1])), a[1] - b[1]) * 111.2
# ---- by hand: listing -> (day, why)
HAND = {'119035': ('1967-06-25', 'the Tzemach Tzedek shul: the Old City was Jordan\'s from May 1948; back in the summer of 1967'), '119092': (None, 'a stand at the Kotel: no year known, so not before 1967'), '118082': (None, 'French Hill was built from 1969'),
        '1418905': ('2011-07-01', 'the shul is from 1909, but its rabbis became shluchim in 2011'), '119382': (1983, 'the Cardo was opened again only in the 1980s'),
        '119714': ('1970-09-01', 'the yeshiva moved to Ocean Parkway in Elul 5730'), '425138': ('1971-09-05', 'the yeshiva was in Newark until 1971'), '1684327': ('1990-03-01', 'under communism there were no open mosdos'), '249594': ('1991-08-19', 'the kehilla was registered on that day')}
# ---- when towns began that are younger than 1948 (the towns past the line of 1949 from Wikipedia's list of settlements, read Dec 24)
TOWN = json.load(open(__file__.rsplit('/', 1)[0] + '/towns_il.json'))
norm = lambda s: re.sub(r'[^a-z]', '', (s or '').lower())
def town0(city): return TOWN.get(norm(city), 0)
# ---- the land of 1948 to 1967 that Israel did not hold
def rings(p):
    sc, tr = p['transform']['scale'], p['transform']['translate']; A = [np.cumsum(np.array(a), 0) * sc + tr for a in p['arcs']]
    def ring(r):
        o = []
        for i in r: a = A[i] if i >= 0 else A[~i][::-1]; o.append(a if not o else a[1:])
        return np.concatenate(o)
    for g in p['objects']['past']['geometries']:
        q = g['properties']
        if q['iso'] in ('JOR', 'SYR', 'EGY', 'ISR') and q['a'] <= '1960-01-01' < q.get('b', '9999'): yield q, shapely.union_all([shapely.make_valid(sg.Polygon(ring(r[0]), [ring(x) for x in r[1:]])) for r in (g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']])])
P0 = list(rings(J('past.json'))); OUTSIDE = shapely.union_all([g for q, g in P0 if q['iso'] != 'ISR' or q['g'] == 6511])
CITY = sg.Polygon([(35.2262, 31.7690), (35.2262, 31.7745), (35.2268, 31.7790), (35.2283, 31.7822), (35.2283, 31.7900), (35.2262, 31.7935), (35.2262, 31.8010), (35.2180, 31.8060), (35.1880, 31.8080), (35.1880, 31.8600), (35.30, 31.8600), (35.30, 31.7050), (35.2350, 31.7050), (35.2220, 31.7300), (35.2300, 31.7500), (35.2300, 31.7690)])   # (Yerushalayim closer up than the borders' own file: past the line of 1949, from the Old City's western wall up to Ramot and Neve Yaakov and down to Gilo; the campus on Har Hatzofim lies in it too)
def held(x, y): p = sg.Point(x, y); return OUTSIDE.contains(p) if not (35.17 < x < 35.30 and 31.70 < y < 31.86) else CITY.contains(p)
# ---- the places whose year a source gives
R, moved = [], []; have = {L[i][0] for q in W['dots'] for i in q[6]}
sp = {c['id']: (*g['geometry']['coordinates'][:2], g['properties']) for g in G for c in g['properties']['centers']}
for q in W['dots']:
    i = min((L[k] for k in q[6]), key=lambda l: l[4] or 9999)[0]; co = 'USA' if q[4][:3] == 'US-' else 'CAN' if q[4][:3] == 'CA-' else q[4]; e = F.get(i, {}); sh = q[8]; d = day_of(i, q[2], q[7]); why = ''; k = {'h': 'sure', 'm': 'sure', 'l': 'low'}[q[3] or 'l']; city = L[q[6][0]][3]
    if q[10]: d = day_of(i, str(q[10])[:4], q[10]); why = 'the shul is older than its joining Chabad'
    af = 0
    if i in HAND: d, why = HAND[i]
    if d is None or isinstance(d, int): af, d, k = d or 0, None, 'guess'
    R.append(dict(i=i, name=L[q[6][0]][1], city=city, co=co, sh=sh, x=q[0], y=q[1], d=d, k=k, why=why, hi=None, after=af))
mik = lambda c: (c.get('type') or '').lower().startswith('mik') or 'mikv' in (c.get('name') or '').lower()
for g in G:
    p = g['properties']; cs = [c for c in p['centers'] if not mik(c) and not c.get('mushroom') and not c.get('formerly')]; x, y = g['geometry']['coordinates'][:2]
    if any(c['id'] in have for c in p['centers']) or not cs or not any(F.get(c['id']) for c in cs) or any(F.get(c['id'], {}).get('year') for c in cs): continue
    c = cs[0]; v = [F.get(q['id'], {}) for q in cs]; hi = [int(str(z)[:4]) for q in v for z in (q.get('by'), q.get('listed'), q.get('lead')) if z]
    co = p.get('country'); co = {'US': 'USA', 'CA': 'CAN'}.get(co, co); R.append(dict(i=c['id'], name=c.get('name'), city=c.get('city') or p.get('city') or '', co=co, sh=p.get('piece') or '', x=round(x, 4), y=round(y, 4), d=None, k='guess', why='', hi=min(hi) if hi else 2024, after=max([int(q['after']) for q in v if q.get('after')] + [HAND[c['id']][0] or 0 if c['id'] in HAND else 0])))
# ---- the floors: town, area, country, the Six-Day War
known = [r for r in R if r['k'] != 'guess']; first = lambda P: min((r['d'] for r in P), default='')
by = lambda key: (lambda m: [m[key(r)].append(r) for r in known] and m)(collections.defaultdict(list)); C, H, N = by(lambda r: (r['co'], norm(r['city']))), by(lambda r: r['sh']), by(lambda r: r['co'])
for r in R:
    r['held'] = held(r['x'], r['y']); t = town0(r['city']) if r['co'] == 'ISR' else 0; r['town'] = t
    if r['k'] == 'guess': continue
    fl, why = max((WAR if r['held'] else '', 'past the line of 1949, so not before the Six-Day War'), (str(t) if t else '', f'the town was founded in {t}'), ((FI.get(r['co']) or {}).get('date') or '' if r['k'] == 'low' and r['co'] != 'MAR' else '', 'before the first shliach in the country'), ('1990-01-15' if r['k'] == 'low' and r['co'] in SUN else '', 'under communism there were no open mosdos'))
    if r['d'] < fl[:len(r['d'])]: r['was'] = r['d']; r['d'] = day_of(r['i'], fl[:4], fl if len(fl) > 4 else '') if r['k'] == 'sure' else (dt.date.fromisoformat(day_of(r['i'], fl[:4], fl if len(fl) > 4 else '')) + dt.timedelta(days=int(h(r['i'], 'w') * 500))).isoformat(); r['why'] = why
for r in R:
    if r['k'] != 'guess': continue
    c = first(C.get((r['co'], norm(r['city'])), [])); a = first(H.get(r['sh'], [])); n = first(N.get(r['co'], []))
    lo = max(1970, int(c[:4] or 0), int(a[:4] or 0), int(n[:4] or 0), r['town'], r['after']); hi = max(r['hi'] or 2004, lo)
    P = [int(q['d'][:4]) for q in H.get(r['sh'], [])]; P = [y for y in P if lo <= y <= hi]
    if len(P) < 6: P = [y for y in (int(q['d'][:4]) for q in N.get(r['co'], [])) if lo <= y <= hi] + P
    P = sorted(P) or [lo]; y = P[int(h(r['i'], 'y') * len(P)) % len(P)]; r['d'] = day_of(r['i'], y); r['why'] = r['why'] or f'no year known: between {lo} and {hi}'
    if c and r['d'] < c: r['d'] = (dt.date.fromisoformat(c) + dt.timedelta(days=40 + int(h(r['i'], 'c') * 300))).isoformat()
# ---- the places that are gone, and those from before a listing of today: from the history of the website's map (not Morocco, which has its own list, and not the hidden shuls and chadorim of the Soviet years)
ENDS = {'first-AUS': '1951-12-09', 'nz-queenstown': '2012', 'tn-djerba-yeshiva': '2011', 'first-TUN': '2011'}   # (the yeshiva of Shepparton moved to Melbourne; the others are last seen in that year)
K = W['historyKeys']; gone = []
for m in W['history']:
    m = dict(zip(K, m)); co = {'US-': 'USA', 'CA-': 'CAN'}.get((m['r'] or '')[:3], m['r']); s, e = str(m['s']), str(m['e'] or '')
    if m['lon'] is None or s < '1947-07' or co in SUN | {'MAR'} or 'r' in m['f'] or m['k'] not in 'shyi': continue
    e = ENDS.get(m['id'], e)
    if len(e) == 4: e += '-12-28'
    elif len(e) == 7: e += '-28'
    gone.append(dict(i=m['id'], name=m['t'], city=m['pl'], co=co, sh='', x=round(m['lon'], 4), y=round(m['lat'], 4), d=day_of(m['id'], s[:4], s if len(s) > 4 else ''), k='gone', why='from the history', out=e or None))
O = []
for r in gone:                                                         # (one that a listing of the same town takes over goes into that listing's dot)
    n = [q for q in R if km((r['x'], r['y']), (q['x'], q['y'])) < 12]; a = first(n)
    if a and a <= r['d']: continue                                     # (there already)
    if a and (r['out'] is None or r['out'] >= a[:len(r['out'])]): q = min(n, key=lambda q: q['d']); q['was'] = q['d']; q['d'] = r['d']; q['why'] = 'a shliach there before today\'s mosad: ' + r['name']; continue
    O.append(r)
A = sorted(R + O, key=lambda r: r['d'])
json.dump({'dots': [[r['x'], r['y'], r['d'], r['k'] == 'sure', r.get('out')] for r in A], 'all': A}, open(OUT, 'w'), ensure_ascii=False)
print(len(A), collections.Counter(r['k'] for r in A), 'gone', [(r['name'][:40], r['city'], r['d'], r['out']) for r in O]); print('moved by the floors', [(r['name'][:30], r['city'], r['was'], r['d'], r['why'][:50]) for r in A if r.get('was')])
print(sorted(collections.Counter(int(r['d'][:3]) * 10 for r in A).items()))
