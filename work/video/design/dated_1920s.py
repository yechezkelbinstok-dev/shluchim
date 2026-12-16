# The borders of the 1920s on the w1813 map, for the Frierdiker Rebbe's years in Russia (journeys/frierdiker_rebbe.py, 1920-1929).
# w1813's own changes (dated_clio.py) end with the Congress of Vienna, 1815; the 1915 pieces of rashab borrow the war from w1915
# and keep those borders. Here the map goes over, on one day, to the borders of CShapes' 1929 (film.json set C1929, the same
# set as the 1929 maps of rr1930): the Soviet Union, Poland, the Baltic states, Finland, Romania, Weimar Germany ... They hold
# from 1923 (Memel to Lithuania, Jan 1923) to 1938 on this map's ground. The day is 30 Dec 1922, the Soviet Union's founding:
# the clip's camera is then close on Rostov, where no line changes (the earlier border changes of 1918-21 never come on the
# picture, and nothing of them is shown).
# Names: the land that stays the Tsar's and then the Soviet Union's keeps the map's name for it ('Russian Empire', one colour
# throughout), and so do Germany (the map's 'Kingdom of Prussia'), Austria, Turkey, France, Spain and Switzerland; the clip's own labels name them. Every
# other new holder is a piece of its own, painted in its colour on the day (journey.html, as dated_clio's).
#   python3 -I dated_1920s.py w1813     (in WORK/design, after dated_clio.py; ../film/film.json from setup_workdir.sh)
import os, sys, json, warnings
warnings.filterwarnings('ignore', category=DeprecationWarning)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyproj import Transformer
from shapely.geometry import Polygon, box
from shapely.ops import unary_union, transform
from borders_from_fills import border_lines
DAY = '1922-12-30'
SAME = {'Union of Soviet Socialist Republics': 'Russian Empire', 'Weimar Republic': 'Kingdom of Prussia', 'Republic of Austria': 'Austria',
        'Republic of Turkey': 'Ottoman Empire',
        # (and in the west, which the clip never shows, the map's names for the same countries: no piece to paint)
        'French Third Republic': 'France', 'Kingdom of Spain': 'Spain', 'Swiss Confederation': 'Switzerland'}
def parts(g): return [q for q in getattr(g, 'geoms', [g]) if q.geom_type == 'Polygon' and not q.is_empty]
def polys(g): return [[[[round(x, 1), round(y, 1)] for x, y in q.exterior.coords]] + [[[round(x, 1), round(y, 1)] for x, y in i.coords] for i in q.interiors] for q in parts(g)]
poly = lambda P: unary_union([Polygon(r[0], r[1:]).buffer(0) for r in P if len(r[0]) >= 3])

SET = json.load(open('../film/film.json'))['sets']['C1929']['f']
SPECS = {s['name']: s for s in json.load(open('frames.json'))}
for name in sys.argv[1:]:
    s = SPECS[name]; F = json.load(open(f'out/{name}.json')); W, H, k = F['W'], F['H'], s['k']
    F['events'] = [e for e in F.get('events', []) if e['d'] != DAY]; F['bver'] = [v for v in F.get('bver', []) if v['d'] != DAY]
    T = Transformer.from_crs('EPSG:4326', s['proj'], always_xy=True); xc, yc = T.transform(*s['center']); kk = k / 1000
    I = Transformer.from_crs(s['proj'], 'EPSG:4326', always_xy=True)
    lonlat = lambda x, y: I.transform(xc + (x - W / 2) / kk, yc - (y - H / 2) / kk)
    def to_px(x, y, z=None):
        import numpy as np
        X, Y = T.transform(np.asarray(x), np.asarray(y)); return W / 2 + (X - xc) * kk, H / 2 - (Y - yc) * kk
    MB = box(-3 * W, -3 * H, 4 * W, 4 * H)
    # the map as it stands after its last change: its fills, with each dated piece gone over to its new holder in turn
    G = {}
    for fl in F['fills']: G[fl['n']] = unary_union([G.get(fl['n'], Polygon()), poly(fl['p'])]).buffer(0)
    for e in sorted(F['events'], key=lambda e: e['d']):
        P = poly(e['p'])
        for n in G: G[n] = G[n].difference(P)
        G[e['to']] = G.get(e['to'], Polygon()).union(P).buffer(0)
    G = {n: g.buffer(0) for n, g in G.items() if not g.is_empty}
    R = unary_union(list(G.values())).buffer(0)
    # 1929, on the same land
    N = {}
    for f in SET:
        m = SAME.get(f['n'], f['n'])
        g = unary_union([Polygon(r[0], r[1:]).buffer(0) for r in f['r'] if len(r[0]) >= 3])
        if g.is_empty or not g.intersects(box(-15, 30, 75, 75)): continue
        g = transform(to_px, g.intersection(box(-15, 30, 75, 75))).buffer(0).intersection(MB).intersection(R)
        if not g.is_empty: N[m] = N.get(m, Polygon()).union(g).buffer(0)
    thin = max(0.7, 0.35 * k)
    left = R.difference(unary_union(list(N.values()))).buffer(0)
    for q in parts(left):           # (land the set leaves out, its coasts not quite ours: to the neighbour it shares most edge with)
        best = max(N, key=lambda n: q.buffer(thin).intersection(N[n]).area)
        if q.buffer(thin).intersection(N[best]).area > 0: N[best] = N[best].union(q)
        elif q.area / k / k > 300: print(f'    left {round(q.area / k / k)} km2 at {tuple(round(v, 2) for v in lonlat(q.centroid.x, q.centroid.y))}')
    N = {n: g.buffer(0) for n, g in N.items()}
    G0 = {fl['n']: poly(fl['p']) for fl in F['fills']}
    n_out = 0
    for a, ga in G.items():
        for b, gb in N.items():
            if a == b: continue
            piece = ga.intersection(gb).buffer(0)
            piece = unary_union([q for q in parts(piece) if q.area >= 1.0 and not q.buffer(-thin).is_empty])
            if piece.is_empty or piece.area / k / k < 20: continue
            base = max(G0, key=lambda n: piece.intersection(G0[n]).area)
            F['events'].append({'d': DAY, 'from': a, 'to': b, 'base': base, 'p': polys(piece)}); n_out += 1
            if piece.area / k / k > 2000: print(f'  {DAY} {a} -> {b}: {round(piece.area / k / k)} km2 (base {base})')
    F['bver'].append({'d': DAY, 'b': border_lines(F, k, [{'n': n, 'p': polys(g)} for n, g in N.items() if not g.is_empty])})
    print(name, n_out, 'pieces on', DAY, '; holders:', sorted(N))
    json.dump(F, open(f'out/{name}.json', 'w'), separators=(',', ':'), ensure_ascii=False)
