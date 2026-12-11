# The Pale of Settlement (Tchum HaMoshav) for a frame's year, 1791-1917: the 15 provinces in their 1897 borders
# (Heidelberg 1897 census GIS, CC BY 4.0) cut to what Russia actually held that year (Cliopatria).
# Also the area held by Germany and Austria-Hungary on the frame's day in 1915 (our trace of the war video).
import json, sys, re, datetime, numpy as np, shapefile
from pyproj import Transformer
from shapely.geometry import shape, Polygon, box
from shapely.ops import unary_union
W, H = 1920, 1080
PALE = {'Vilenskaya', 'Kovenskaya', 'Grodnenskaya', 'Minskaya', 'Vitebskaya', 'Mogilevskaya', 'Volynskaya', 'Podolskaya', 'Kiyevskaya',
        'Chernigovskaya', 'Poltavskaya', 'Ekaterinoslavskaya', 'Khersonskaya', 'Tavricheskaya', 'Bessarabskaya'}
FROM = {'Chernigovskaya': 1794, 'Poltavskaya': 1794, 'Kiyevskaya': 1794, 'Minskaya': 1794, 'Volynskaya': 1794, 'Podolskaya': 1794}  # 1791 decree: Belarus and New Russia only
r = shapefile.Reader('../pale/1897RussianEmpire', encoding='utf-8')
PROV = {}
for sr in r.shapeRecords():
    nm = sr.record['NAMEENG'].split()[0]
    if nm in PALE: PROV[nm] = shape(sr.shape.__geo_interface__).buffer(0)
assert len(PROV) == 15, sorted(PROV)
FILM = json.load(open('../film/film.json')); SPECS = {s['name']: s for s in json.load(open('frames.json'))}
FRONT = {f['properties']['date']: shape(f['geometry']).buffer(0) for f in json.load(open('/home/user/shetachim/data/history-front-1915.geojson'))['features']}
COAST = unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('land.json'))['features'] if f['geometry']]).boundary
MON = {m: i for i, m in enumerate(['January','February','March','April','May','June','July','August','September','October','November','December'], 1)}
for n in sys.argv[1:]:
    s = SPECS[n]; F = json.load(open(f'out/{n}.json'))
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
    if 1791 <= year <= 1917:
        ru = unary_union([Polygon(rr[0], rr[1:]).buffer(0) for f in FILM['sets'][s['set']]['f'] if f['n'] == 'Russian Empire' for rr in f['r']])
        pale = unary_union([g for nm, g in PROV.items() if FROM.get(nm, 1791) <= year]).intersection(ru.buffer(0.02))
        F['pale'] = polys(pale.simplify(0.01))
    F['occupied'] = []
    if d and m and year == 1915:
        day = datetime.date(year, MON[m], int(d)).isoformat()
        if day in FRONT:
            occ = FRONT[day]; F['occupied'] = polys(occ)
            # the front: the edge of the held area where it runs through Russia, off the coast
            ru = unary_union([Polygon(rr[0], rr[1:]).buffer(0) for f in FILM['sets'][s['set']]['f'] if f['n'] == 'Russian Empire' for rr in f['r']])
            fr = occ.boundary.intersection(ru.buffer(0.05)).difference(COAST.buffer(0.12)).intersection(VB)
            F['front'] = []
            for l in getattr(fr, 'geoms', [fr]):
                if l.geom_type != 'LineString' or len(l.coords) < 2: continue
                c = np.asarray(l.coords); x, yy = T.transform(c[:, 0], c[:, 1]); F['front'].append([[round(W / 2 + (a - xc) * k, 1), round(H / 2 - (b - yc) * k, 1)] for a, b in zip(x, yy)])
    json.dump(F, open(f'out/{n}.json', 'w'), separators=(',', ':'), ensure_ascii=False)
    print(n, year, 'pale', len(F['pale']), 'occupied', len(F['occupied']))
