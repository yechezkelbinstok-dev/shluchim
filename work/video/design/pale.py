# The Pale of Settlement (Tchum HaMoshav) for a frame's year, 1791-1917: the 15 provinces in their 1897 borders
# (Heidelberg 1897 census GIS, CC BY 4.0) cut to what Russia actually held that year (Cliopatria).
# Also the area held by Germany and Austria-Hungary on the frame's day in 1915 (our trace of the war video).
import json, sys, os, re, datetime, numpy as np, shapefile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import front
# (front.DEFS holds every dated front; for_date picks the one for the frame's day)
from pyproj import Transformer
from shapely.geometry import shape, Polygon, box
from shapely.ops import unary_union
W, H = 1920, 1080
PALE = {'Vilenskaya', 'Kovenskaya', 'Grodnenskaya', 'Minskaya', 'Vitebskaya', 'Mogilevskaya', 'Volynskaya', 'Podolskaya', 'Kiyevskaya',
        'Chernigovskaya', 'Poltavskaya', 'Ekaterinoslavskaya', 'Khersonskaya', 'Tavricheskaya', 'Bessarabskaya'}
FROM = {'Chernigovskaya': 1794, 'Poltavskaya': 1794, 'Kiyevskaya': 1794, 'Minskaya': 1794, 'Volynskaya': 1794, 'Podolskaya': 1794}  # 1791 decree: Belarus and New Russia only
PROV = {}
try:
    r = shapefile.Reader('../pale/1897RussianEmpire', encoding='utf-8')
    for sr in r.shapeRecords():
        nm = sr.record['NAMEENG'].split()[0]
        if nm in PALE: PROV[nm] = shape(sr.shape.__geo_interface__).buffer(0)
    assert len(PROV) == 15, sorted(PROV)
except Exception: print('(no 1897 census shapes: no Pale drawn; fine for a map after August 1915)')
FILM = json.load(open('../film/film.json')); SPECS = {s['name']: s for s in json.load(open('frames.json'))}
FRONT = {f['properties']['date']: shape(f['geometry']).buffer(0) for f in json.load(open('/home/user/shetachim/data/history-front-1915.geojson'))['features']}
COAST = unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('land.json'))['features'] if f['geometry']]).boundary
MON = {m: i for i, m in enumerate(['January','February','March','April','May','June','July','August','September','October','November','December'], 1)}
for n in sys.argv[1:]:
    s = SPECS[n]; F = json.load(open(f'out/{n}.json'))
    W, H = s.get('W', 1920), s.get('H', 1080)
    d, m, y = (re.match(r'(?:(\d+) )?(?:(\w+) )?(\d{4})$', F['en']).groups()); year = int(y)
    T = Transformer.from_crs('EPSG:4326', s['proj'], always_xy=True); xc, yc = T.transform(*s['center']); k = s['k'] / 1000
    VB = box(s['center'][0] - 30, s['center'][1] - 16, s['center'][0] + 30, s['center'][1] + 16)
    def polys(g):
        out = []
        g = g.intersection(VB)
        for q in getattr(g, 'geoms', [g]):
            if q.geom_type != 'Polygon' or q.is_empty: continue
            rings = []
            for cs in [q.exterior.coords] + [i.coords for i in q.interiors]:
                c = np.asarray(cs); x, yy = T.transform(c[:, 0], c[:, 1]); rings.append([[round(W / 2 + (a - xc) * k, 1), round(H / 2 - (b - yc) * k, 1)] for a, b in zip(x, yy)])
            out.append(rings)
        return out
    F['pale'] = []
    # in force from the 1791 decree until August 1915, when the war let Jews live in towns of the interior (abolished formally in 1917)
    if PROV and 1791 <= year and (year, MON.get(m, 1) if m else 1) < (1915, 8):
        ru = unary_union([Polygon(rr[0], rr[1:]).buffer(0) for f in FILM['sets'][s['set']]['f'] if f['n'] == 'Russian Empire' for rr in f['r']])
        pale = unary_union([g for nm, g in PROV.items() if FROM.get(nm, 1791) <= year]).intersection(ru.buffer(0.02))
        F['pale'] = polys(pale.simplify(0.01))
    F['occupied'] = []; F['front'] = []; F['zone_lines'] = []
    D = front.for_date(datetime.date(year, MON[m], int(d)).isoformat()) if d and m else None
    if D:
        ru = unary_union([Polygon(rr[0], rr[1:]).buffer(0) for f in FILM['sets'][s['set']]['f'] if f['n'] == 'Russian Empire' for rr in f['r']])
        ah = unary_union([Polygon(rr[0], rr[1:]).buffer(0) for f in FILM['sets'][s['set']]['f'] if f['n'] == 'Austria-Hungary' for rr in f['r']])
        L, zones, rest, ah_rest = front.held(D, ru, ah)
        drop = {'Russian Empire'} | ({'Austria-Hungary'} if ah_rest is not None else set())
        F['fills'] = [f for f in F['fills'] if f['n'] not in drop and not f['n'].startswith('Held')] + [{'n': 'Russian Empire', 'p': polys(rest)}] + \
                     ([{'n': 'Austria-Hungary', 'p': polys(ah_rest)}] if ah_rest is not None else []) + [{'n': nm, 'p': polys(g)} for nm, g in zones]
        de = dict(zones).get('Held by Germany'); at = dict(zones).get('Held by Austria-Hungary')
        def lines_px(g):
            out = []
            g = g.intersection(VB)
            for l in getattr(g, 'geoms', [g]):
                if l.geom_type != 'LineString' or len(l.coords) < 2: continue
                c = np.asarray(l.coords); x, yy = T.transform(c[:, 0], c[:, 1]); out.append([[round(W / 2 + (a - xc) * k, 1), round(H / 2 - (b - yc) * k, 1)] for a, b in zip(x, yy)])
            return out
        F['front'] = lines_px(L)
        F['zone_lines'] = lines_px(at.boundary.intersection(de.buffer(0.02)))
        # pre-war borders that now run inside held land (Germany / German-held Russia, and so on) go faint
        from shapely.geometry import LineString as LS
        held = unary_union([Polygon(r_[0], r_[1:]).buffer(0) for f in F['fills'] if f['n'].startswith('Held') for r_ in f['p']]).buffer(4)
        keep, faint = [], []
        def parts(g, out):
            for q in getattr(g, 'geoms', [g]):
                if q.geom_type == 'LineString' and len(q.coords) > 1: out.append([[round(a, 1), round(b, 1)] for a, b in q.coords])
        for l in F['borders']:
            ls = LS(l); parts(ls.difference(held), keep); parts(ls.intersection(held), faint)
        F['borders'], F['borders_faint'] = keep, faint
        rh = dict(zones).get('Held by Russia'); print('  held: Germany %.1f, Austria %.1f, Russia-in-Galicia %.2f sq deg; line simple %s' % (de.area, at.area, rh.area if rh is not None else 0, L.is_simple))
    json.dump(F, open(f'out/{n}.json', 'w'), separators=(',', ':'), ensure_ascii=False)
    print(n, year, 'pale', len(F['pale']), 'occupied', len(F['occupied']))
