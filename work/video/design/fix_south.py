# The north coast of the Black Sea on the w1813 map, Russian from the Treaty of Jassy (9 Jan 1792) as it was.
# The map's 1745 base (CShapes/Cliopatria's set) and dated_clio.py's changes left two things there that no clip showed until
# rashab went to Nikolaev for the Rebbe's birth (the owner, Dec 16): the coast from the Dniester to the Dnieper and a bit of the
# Crimea still Ottoman (in a pink strip, with a border line along it), and a patch of steppe between the Bug and the Dnieper
# in no country at all (bare, with the T'chum's outline running round it). Russia had the land between the Bug and the Dnieper
# from Kuchuk Kainarji (1774) and Yedisan, to the Dniester, from Jassy (1792): every clip on this map begins after 1812, so
# one day serves. Here both become one dated piece, Russian from 9 Jan 1792, and the border lines along it go from the map's
# border versions from 1812 on (Bessarabia Russian too, so all its neighbours are Russia's then; every clip on this map
# begins later). The other lines are kept exactly as they are: worked out again from the colours they came out a little
# different elsewhere, which would show at the joins with the pieces already rendered.
#   python3 -I fix_south.py w1813     (in WORK/design, after dated_clio.py; then journey/pale_dated.py and dated_1920s.py)
import os, sys, json, warnings
warnings.filterwarnings('ignore', category=DeprecationWarning)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from pyproj import Transformer
from shapely.geometry import Polygon, LineString
from shapely.ops import unary_union
from borders_from_fills import border_lines
DAY, AREA = '1792-01-09', (30.0, 44.0, 40.0, 48.6)          # (lon, lat box: from the Dniester's mouth east; Dobruja stays out)
def parts(g): return [q for q in getattr(g, 'geoms', [g]) if q.geom_type == 'Polygon' and not q.is_empty]
def polys(g): return [[[[round(x, 1), round(y, 1)] for x, y in q.exterior.coords]] + [[[round(x, 1), round(y, 1)] for x, y in i.coords] for i in q.interiors] for q in parts(g)]
poly = lambda P: unary_union([Polygon(r[0], r[1:]).buffer(0) for r in P if len(r[0]) >= 3])

name = sys.argv[1]
s = {f['name']: f for f in json.load(open('frames.json'))}[name]; F = json.load(open(f'out/{name}.json')); k = s['k']
F['events'] = [e for e in F['events'] if not e.get('south')]
T = Transformer.from_crs('EPSG:4326', s['proj'], always_xy=True); xc, yc = T.transform(*s['center']); kk = k / 1000
def to_px(lon, lat): X, Y = T.transform(np.asarray(lon), np.asarray(lat)); return F['W'] / 2 + (X - xc) * kk, F['H'] / 2 - (Y - yc) * kk
def lbox(a0, b0, a1, b1, n=60):
    ring = [(a0 + (a1 - a0) * t, b0) for t in np.linspace(0, 1, n)] + [(a1, b0 + (b1 - b0) * t) for t in np.linspace(0, 1, n)] + \
           [(a1 - (a1 - a0) * t, b1) for t in np.linspace(0, 1, n)] + [(a0, b1 - (b1 - b0) * t) for t in np.linspace(0, 1, n)]
    return Polygon(list(zip(*to_px([p[0] for p in ring], [p[1] for p in ring]))))
BOX = lbox(*AREA)
# (and the little bits of Moldavia and of the Ottomans the set leaves inside Bessarabia, between the Prut and the Dniester:
#  Russian from the Treaty of Bucharest, 28 May 1812; one ran as a thin lilac streak across it, south-west of Tiraspol)
BESS, BDAY = lbox(28.0, 45.55, 30.3, 48.6), '1812-05-28'

def state(until):
    G = {}
    for fl in F['fills']: G[fl['n']] = unary_union([G.get(fl['n'], Polygon()), poly(fl['p'])]).buffer(0)
    for e in sorted(F['events'], key=lambda e: e['d']):
        if e['d'] > until: break
        P = poly(e['p'])
        for m in G: G[m] = G[m].difference(P)
        G[e['to']] = G.get(e['to'], Polygon()).union(P).buffer(0)
    return {m: g.buffer(0) for m, g in G.items() if not g.is_empty}

G = state('1899-12-31')
LAND = poly(F['land'])
gap = LAND.intersection(BOX).difference(unary_union(list(G.values()))).buffer(0)
gap = unary_union([q for q in parts(gap) if q.area / k / k > 20 and not q.buffer(-0.7).is_empty])
otto = G.get('Ottoman Empire', Polygon()).intersection(BOX).buffer(0)
otto = unary_union([q for q in parts(otto) if q.area / k / k > 20])
print(f'gap {round(gap.area / k / k)} km2, Ottoman {round(otto.area / k / k)} km2')
bits = {}
for m in ('Principality of Moldavia', 'Ottoman Empire'):
    for q in parts(G.get(m, Polygon()).intersection(BESS)):
        rim = q.buffer(3).difference(q).intersection(LAND)
        if q.area / k / k < 400 and rim.intersection(G['Russian Empire']).area > 0.8 * rim.area: bits[m] = bits.get(m, []) + [q]
for m, qs in bits.items(): print(f'  in Bessarabia: {m} {len(qs)} bits, {round(sum(q.area for q in qs) / k / k)} km2')
new = [e for e in ({'d': DAY, 'from': 'Ottoman Empire', 'to': 'Russian Empire', 'base': 'Ottoman Empire', 'south': 1, 'p': polys(otto)},
                   {'d': DAY, 'from': '', 'to': 'Russian Empire', 'base': 'Russian Empire', 'south': 1, 'p': polys(gap)}) if e['p']]
i = next((j for j, e in enumerate(F['events']) if e['d'] > DAY), len(F['events']))
F['events'][i:i] = new
new = [{'d': BDAY, 'from': m, 'to': 'Russian Empire', 'base': m, 'south': 1, 'p': polys(unary_union(qs))} for m, qs in bits.items()]
i = next((j for j, e in enumerate(F['events']) if e['d'] > BDAY), len(F['events']))
F['events'][i:i] = new
# (a line in the box goes if the land on both sides of it is one country's that day: the lines along the strip, and along
#  the thin ends of the patch, which were too thin to be pieces of their own)
from shapely.prepared import prep
for v in F['bver']:
    if v['d'] and '1812-05-28' <= v['d'] < '1900':
        G = state(v['d']); PG = {m: prep(g) for m, g in G.items()}; PB = prep(lbox(26.5, 44.0, 40.0, 48.6))
        def who(x, y):
            from shapely.geometry import Point
            q = Point(x, y); return next((m for m, g in PG.items() if g.contains(q)), None)
        def same(l):
            if not PB.intersects(LineString(l)): return False
            for (x0, y0), (x1, y1) in zip(l, l[1:]):
                dx, dy = x1 - x0, y1 - y0; n_ = (dx * dx + dy * dy) ** 0.5
                if n_ < 1e-6: continue
                mx, my, ox, oy = (x0 + x1) / 2, (y0 + y1) / 2, -dy / n_ * 2.5, dx / n_ * 2.5
                a, b = who(mx + ox, my + oy), who(mx - ox, my - oy)
                if a is None or a != b: return False
            return True
        n0 = len(v['b']); v['b'] = [l for l in v['b'] if not same(l)]
        print('  border lines', v['d'], n0, '->', len(v['b']))
json.dump(F, open(f'out/{name}.json', 'w'), separators=(',', ':'), ensure_ascii=False)
