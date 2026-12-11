# Builds film.json: land, rivers, border sets per scene date, the 1915 front, and the scene list (birth to Yud Shevat 5710)
import json, math, datetime, hashlib, re, sys
from shapely.geometry import shape, box, mapping, Point
from shapely.ops import unary_union
from shapely import set_precision
from pyproj import Transformer
REPO = '/home/user/shetachim'; HERE = '/tmp/claude-0/s/938014850218/scratchpad/film/'
BB = box(-100, 15, 65, 73)
def rnd(c, n=3):
    return [round(c[0], n), round(c[1], n)]
def rings(g):
    out = []
    for p in getattr(g, 'geoms', [g]):
        if p.geom_type == 'Polygon' and p.area > 2e-4:
            out.append([[rnd(c) for c in p.exterior.coords]] + [[rnd(c) for c in i.coords] for i in p.interiors if i.length > 0.05])
    return out
def chaikin(cs, n=2):
    for _ in range(n):
        o = [cs[0]]
        for a, b in zip(cs, cs[1:]):
            o += [(0.75 * a[0] + 0.25 * b[0], 0.75 * a[1] + 0.25 * b[1]), (0.25 * a[0] + 0.75 * b[0], 0.25 * a[1] + 0.75 * b[1])]
        o.append(cs[-1]); cs = o
    return cs
feat = lambda f: [shape(x['geometry']) for x in json.load(open(f))['features'] if x['geometry']]
land = unary_union([g.buffer(0) for g in feat(HERE + 'land.json')]).intersection(BB)
landp = land.buffer(0)
print('land ok', flush=True)
SHORT = {'Polish-Lithuanian Commonwealth': 'Poland–Lithuania', 'Union of Soviet Socialist Republics': 'Soviet Union', 'Soviet Union': 'Soviet Union',
         'Kingdom of Prussia': 'Prussia', 'Nazi Germany': 'Germany', 'German Empire': 'Germany', 'Habsburg Monarchy': 'Austria',
         'Austrian Empire': 'Austria', 'Second Polish Republic': 'Poland', 'Congress Poland': 'Kingdom of Poland', 'United States of America': 'United States',
         'French Third Republic': 'France', 'Kingdom of Great Britain': 'Great Britain', 'United Kingdom of Great Britain and Ireland': 'United Kingdom',
         'Ottoman Empire': 'Ottoman Empire', 'Russian Empire': 'Russian Empire', 'General Government': 'General Government', 'Vichy France': 'Vichy France'}
def short(n):
    if n in SHORT: return SHORT[n]
    return re.sub(r'^(Kingdom|Republic|Grand Duchy|Duchy|Principality|Electorate|Empire|Sultanate) of (the )?', '', n)
def cut_set(polys):  # polys: {name: geom}
    P = {n: g.intersection(BB) for n, g in polys.items()}; P = {n: g for n, g in P.items() if not g.is_empty and g.area > 0.01}
    allp = unary_union(list(P.values())); fills = []; labels = []
    for n, g in P.items():
        others = unary_union([h for k, h in P.items() if k != n])
        ext = g.union(g.buffer(0.2).difference(allp)).difference(others).intersection(landp)
        if ext.is_empty: continue
        fills.append({'n': n, 'r': rings(ext)})
        big = max(getattr(ext, 'geoms', [ext]), key=lambda q: q.area)
        if big.area > 4: rp = big.representative_point(); labels.append({'t': short(n), 'p': rnd((rp.x, rp.y), 2), 'a': round(big.area, 1)})
    lines = []; names = list(P)
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a, b = P[names[i]], P[names[j]]
            if not a.buffer(0.05).intersects(b): continue
            s = a.boundary.intersection(b.buffer(0.03)).intersection(landp.buffer(-0.03))
            for l in getattr(s, 'geoms', [s]):
                if l.geom_type == 'LineString' and l.length > 0.3:
                    lines.append([rnd(c) for c in l.coords])
    return {'f': fills, 'b': lines, 'l': labels}
CL = json.load(open(HERE + 'clio.json'))['features']
def clio_slice(y):
    by = {}
    for f in CL:
        p = f['properties']
        if p['Name'].startswith('(') or not f['geometry'] or not (p['FromYear'] <= y <= p['ToYear']): continue
        by.setdefault(p['Name'], []).append(shape(f['geometry']).buffer(0))
    return {n: unary_union(v) for n, v in by.items()}, min((f['properties']['ToYear'] for f in CL if f['properties']['FromYear'] <= y <= f['properties']['ToYear']), default=y)
ST = None
def stan_month(d):
    global ST
    if ST is None: ST = json.load(open(HERE + 'stan.json'))['features']
    ds = sorted({f['properties']['date'] for f in ST}); pick = max([x for x in ds if x <= d] or [ds[0]])
    by = {}
    for f in ST:
        if f['properties']['date'] == pick and f['geometry']: by.setdefault(f['properties']['name'] or '?', []).append(shape(f['geometry']).buffer(0))
    return {n: unary_union(v) for n, v in by.items()}, pick
# ---- scenes from the timeline
R = {r['id']: r for r in json.load(open(REPO + '/data/history-records.json'))['records']}
TL = [t for t in json.load(open(REPO + '/data/history-lives.json'))['timeline'] if t['date'] <= '1950-01-28']
def ll(p): return [round(p['lon'], 4), round(p['lat'], 4), p.get('label') or p.get('name')] if isinstance(p, dict) and p.get('lat') is not None else None
def iso(d, fallback):
    if not d: d = fallback
    d = str(d)
    return d if len(d) == 10 else (d + '-15' if len(d) == 7 else d[:4] + '-07-01')
def en(d):
    d = str(d)
    if len(d) == 10: return datetime.date.fromisoformat(d).strftime('%-d %B %Y')
    if len(d) == 7: return datetime.date.fromisoformat(d + '-01').strftime('%B %Y')
    return d[:4]
scenes = []
for t in TL:
    r = R[t['id']]; steps = r.get('captionSteps') or []
    if not steps:
        pl = ll(r.get('captionPlace') or r.get('place')); to = ll(r.get('to')) if isinstance(r.get('to'), dict) else None
        via = [ll(v) for v in (r.get('viaPlaces') or []) if ll(v)]
        steps = [dict(text=t['caption'], date=t['date'], heb=t['heb'], _pl=pl, _to=to, _via=via)]
    else:
        steps = [dict(text=s['text'], date=s.get('date') or t['date'], heb=s.get('heb') or t['heb'], _pl=ll(s.get('place')), _to=ll(s.get('to')),
                      _via=[ll(v) for v in (s.get('via') or []) if isinstance(v, dict) and ll(v)]) for s in steps]
    for s in steps:
        if t['id'] == 'vey-route-move1915':
            scenes.append(dict(front=True, iso='1915-05-01', iso1='1915-10-20', heb='', en='', cap='1915: the German army pushes east, deep into Russia',
                               pts=[[21.01, 52.23, 'Warsaw'], [31.03, 54.99, 'Lubavitch'], [26.53, 55.87, 'Dvinsk'], [24.03, 49.84, 'Lemberg']], d=9))
        scenes.append(dict(iso=iso(s['date'], t['date']), heb=s['heb'], en=en(s['date']), cap=s['text'], pl=s['_pl'], to=s['_to'], via=s['_via']))
print(len(scenes), 'scenes', flush=True)
# camera per scene: fit its places in an azimuthal view
for i, s in enumerate(scenes):
    pts = s.get('pts') or [p for p in [s.get('pl')] + (s.get('via') or []) + [s.get('to')] if p]
    if not pts: pts = scenes[i - 1]['pts']
    s['pts'] = pts
    lo = sum(p[0] for p in pts) / len(pts); la = sum(p[1] for p in pts) / len(pts)
    A = Transformer.from_crs('EPSG:4326', f'+proj=aeqd +lat_0={la} +lon_0={lo} +units=km', always_xy=True)
    xs, ys = A.transform([p[0] for p in pts], [p[1] for p in pts])
    w, h = max(xs) - min(xs), max(ys) - min(ys)
    k = min(1500 / (w + 260), 620 / (h + 180)) if len(pts) > 1 else 1.0
    s['cam'] = [round(lo + (max(xs) + min(xs)) / 2 / 111 / math.cos(math.radians(la)), 4), round(la + (max(ys) + min(ys)) / 2 / 111, 4), round(max(0.09, min(k, 6.0)), 4)]
    words = len(s['cap'].split()); s.setdefault('d', round(max(5.0, min(13.0, 2.6 + 0.30 * words)), 1))
# border set per scene; years whose Cliopatria pieces are identical share one set
BBi = [i for i, f in enumerate(CL) if f['geometry'] and not f['properties']['Name'].startswith('(') and shape(f['geometry']).intersects(BB)]
def sig(y): return 'C' + str(min(yy for yy in range(y - 300, y + 1) if tuple(i for i in BBi if CL[i]['properties']['FromYear'] <= yy <= CL[i]['properties']['ToYear']) == tuple(i for i in BBi if CL[i]['properties']['FromYear'] <= y <= CL[i]['properties']['ToYear'])))
for s in scenes:
    y = int(s['iso'][:4])
    s['bset'] = ('S' + s['iso'][:7]) if '1938-02-28' <= s['iso'] <= '1945-05-31' else sig(y)
def build(key):
    if key.startswith('S'):
        polys, pick = stan_month(key[1:] + '-28')
        cp, _ = clio_slice(int(key[1:5])); su = unary_union(list(polys.values())).buffer(0.05)
        for n, g in cp.items():
            g2 = g.difference(su)
            if not g2.is_empty and g2.area > 0.5: polys.setdefault(n, g2)
    else:
        polys, _ = clio_slice(int(key[1:]))
    r = cut_set(polys); print('set', key, len(r['f']), flush=True); return key, r
from multiprocessing import Pool
with Pool(4) as pool: sets = dict(pool.map(build, sorted({s['bset'] for s in scenes})))
# merge identical Cliopatria sets (same slice) to save space
front = {f['properties']['date']: f['geometry'] for f in json.load(open(REPO + '/data/history-front-1915.geojson'))['features']}
def lines_of(geoms): return [[rnd(c) for c in l] for g in geoms for l in (g['coordinates'] if g['type'] == 'MultiLineString' else [g['coordinates']])]
out = {'land': rings(land), 'lakes': rings(unary_union([g.buffer(0) for g in feat(HERE + 'lakes.json')])),
       'rivers': [[rnd(c) for c in l.coords] for g in feat(HERE + 'rivers.json') for l in getattr(g, 'geoms', [g]) if l.geom_type == 'LineString'],
       'sets': sets, 'front': {d: rings(shape(g).buffer(0).simplify(0.02)) for d, g in front.items()}, 'scenes': scenes}
json.dump(out, open(HERE + 'film.json', 'w'), separators=(',', ':'), ensure_ascii=False)
print('done', flush=True)
