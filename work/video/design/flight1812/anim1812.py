# Data for the 1812 clip on the w1812 world canvas: Russia's legal border, the French-held area for every day
# (24 Jun - 31 Dec 1812), the front, Napoleon's whereabouts, the Alter Rebbe's route and the captions.
# The French area is built from: the line of 7 Aug (work/history/front_1812_aug.json), revealed from the Neman eastward on the
# dates the army reached Vilna, Minsk, Vitebsk; then a corridor along the Smolensk-Moscow road, opened on the dates the army reached
# each town and closed again on the retreat; the flanks (Polotsk, Vitebsk, Minsk) are given up on the days the Russians retook them.
import json, sys, os, datetime, numpy as np, shapefile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import front
from pyproj import Transformer
from shapely.geometry import Polygon, LineString, Point, box, shape, MultiPolygon
from shapely.ops import unary_union, substring
from shapely import affinity
S = {s['name']: s for s in json.load(open('frames.json'))}['w1812']; W, H = S['W'], S['H']
T = Transformer.from_crs('EPSG:4326', S['proj'], always_xy=True); xc, yc = T.transform(*S['center']); k = S['k'] / 1000
def px(lon, lat):
    x, y = T.transform(lon, lat); return W / 2 + (np.asarray(x) - xc) * k, H / 2 - (np.asarray(y) - yc) * k
def to_px(g):
    if g.is_empty: return g
    if g.geom_type == 'Polygon':
        ext = np.asarray(g.exterior.coords); X, Y = px(ext[:, 0], ext[:, 1])
        holes = []
        for i in g.interiors:
            a = np.asarray(i.coords); hx, hy = px(a[:, 0], a[:, 1]); holes.append(list(zip(hx, hy)))
        return Polygon(list(zip(X, Y)), holes).buffer(0)
    if g.geom_type in ('MultiPolygon', 'GeometryCollection'): return unary_union([to_px(q) for q in g.geoms if q.geom_type in ('Polygon', 'MultiPolygon')])
    if g.geom_type == 'LineString':
        a = np.asarray(g.coords); X, Y = px(a[:, 0], a[:, 1]); return LineString(list(zip(X, Y)))
    raise ValueError(g.geom_type)
FILM = json.load(open('../film/film.json')); ST = FILM['sets']['C1812']['f']
def geo(names, west_of=None):
    g = unary_union([Polygon(r[0], r[1:]).buffer(0) for f in ST if f['n'] in names for r in f['r']])
    return g.intersection(box(west_of, 30, 80, 80)) if west_of else g
# Russia in its legal border of summer 1812: the data cuts Napoleon's conquest out as "French Empire", and keeps Bessarabia apart
RU = unary_union([geo({'Russian Empire', 'Bessarabia'}), geo({'First French Empire'}, west_of=23.0)]).buffer(0.01).buffer(-0.01)
D = [d for d in front.DEFS if d['held'] == 'Held by France'][0]
L, zones, _, _ = front.held(D, RU)
BASE = zones[0][1]                                    # held on 7 Aug, lon/lat
RU_px = to_px(RU.intersection(box(15, 45, 48, 60))).buffer(0)
BASE_px = to_px(BASE).buffer(0)
def day(s): return datetime.date.fromisoformat(s)
def interp(keys, d):
    """keys: [(date, value)], piecewise linear in time, held at the ends"""
    ks = [(day(a), v) for a, v in keys]
    if d <= ks[0][0]: return ks[0][1]
    for (a, va), (b, vb) in zip(ks, ks[1:]):
        if d <= b: t = (d - a).days / max(1, (b - a).days); return va + (vb - va) * t
    return ks[-1][1]
# the advance from the Neman to the line of 7 Aug: everything west of this longitude
ADV = [('1812-06-23', 23.6), ('1812-06-24', 24.2), ('1812-06-28', 25.6), ('1812-07-08', 27.8), ('1812-07-18', 28.8), ('1812-07-23', 30.2), ('1812-07-28', 30.8), ('1812-08-07', 31.3)]
# the road to Moscow and the day the army reached each point; the same points on the way back
ROAD = [(30.42, 54.51), (30.69, 54.57), (31.20, 54.60), (31.40, 54.56), (32.05, 54.78), (33.30, 54.91), (34.30, 55.21), (35.00, 55.55), (35.82, 55.52), (36.03, 55.50), (37.62, 55.75)]
GO = ['1812-08-07', '1812-08-11', '1812-08-13', '1812-08-14', '1812-08-17', '1812-08-24', '1812-08-29', '1812-09-01', '1812-09-07', '1812-09-09', '1812-09-14']
BACK = ['1812-11-20', '1812-11-19', '1812-11-17', '1812-11-16', '1812-11-14', '1812-11-06', '1812-11-03', '1812-11-01', '1812-10-30', '1812-10-29', '1812-10-19']
ROAD_px = LineString(list(zip(*px(np.array([p[0] for p in ROAD]), np.array([p[1] for p in ROAD])))))
cum = [0.0] + list(np.cumsum([Point(ROAD_px.coords[i]).distance(Point(ROAD_px.coords[i + 1])) for i in range(len(ROAD) - 1)]))
def reach(dates, d):
    """how far along the road (px) the army is on day d, given the day it reached each point"""
    keys = [(a, cum[i]) for i, a in enumerate(dates)]
    keys.sort(key=lambda x: x[0])
    return interp(keys, d)
RETREAT = [('1812-11-20', 31.3), ('1812-11-21', 30.4), ('1812-11-28', 28.4), ('1812-12-05', 26.4), ('1812-12-10', 25.2), ('1812-12-14', 23.9), ('1812-12-22', 20.5)]
CORR = 66                                             # corridor half-width: 30 km at 2.2 px/km
def west_of(lon):
    return to_px(box(10, 40, lon, 62).segmentize(0.2))
def held(d):
    if d < day('1812-06-24'): return Polygon()
    g = BASE_px.intersection(west_of(interp(ADV, d))) if d <= day('1812-08-07') else BASE_px
    if d >= day('1812-08-07') and d < day('1812-12-01'):
        a = reach(GO, d) if d <= day('1812-10-19') else reach(BACK, d) if d <= day('1812-11-20') else 0
        if d > day('1812-10-19'):
            end = a; g = unary_union([g, substring(ROAD_px, 0, end).buffer(CORR)]) if end > 1 else g
        elif a > 1: g = unary_union([g, substring(ROAD_px, 0, a).buffer(CORR)])
    if d > day('1812-11-20'): g = g.intersection(west_of(interp(RETREAT, d)))
    # flanks the Russians took back: Polotsk 20 Oct, Vitebsk 7 Nov, Minsk 16 Nov
    if d >= day('1812-10-20'): g = g.difference(to_px(box(27.6, 55.25, 32, 57).segmentize(0.2)))
    if d >= day('1812-11-07'): g = g.difference(to_px(box(29.4, 54.85, 32, 57).segmentize(0.2)))
    if d >= day('1812-11-16'): g = g.difference(to_px(box(26.6, 50, 31, 54.12).segmentize(0.2)))
    return g.intersection(RU_px).buffer(0)
def rings(g):
    out = []
    for p in getattr(g, 'geoms', [g]):
        if p.geom_type != 'Polygon' or p.is_empty or p.area < 30: continue
        p = p.simplify(0.8)
        out.append([[[round(x, 1), round(y, 1)] for x, y in p.exterior.coords]] + [[[round(x, 1), round(y, 1)] for x, y in i.coords] for i in p.interiors])
    return out
def lines(g):
    out = []
    for l in getattr(g, 'geoms', [g]):
        if l.geom_type == 'LineString' and len(l.coords) > 1: out.append([[round(x, 1), round(y, 1)] for x, y in l.simplify(0.6).coords])
    return out
inner = RU_px.buffer(-4)
# the French-held land, day by day, as the owner's Napoleonic video draws it (its blue, inside Russia's legal border)
TR = json.load(open('../video/french_1812.json'))['days']
if os.path.exists('../video/french_1812_road.json'): TR.update(json.load(open('../video/french_1812_road.json'))['days'])   # 8 Aug - 5 Dec again, keeping the thin strip to Moscow
def chaikin(r, n=2):
    r = np.asarray(r)
    for _ in range(n):
        a, b = r[:-1], r[1:]; q = np.empty((2 * len(a) + 1, 2)); q[0:-1:2] = 0.75 * a + 0.25 * b; q[1:-1:2] = 0.25 * a + 0.75 * b; q[-1] = q[0]; r = q
    return r
def traced(dk):
    # before the war the video colours Russia in the French bloc's blue (allies since Tilsit); it turns olive on 25 June
    if dk < '1812-06-24': return Polygon()
    keys = sorted(k for k in TR if k <= max(dk, '1812-06-25'))
    if not keys: return Polygon()
    polys = []
    for rr in TR[keys[-1]]:
        try: polys.append(Polygon(rr[0]).buffer(0))     # no holes: the holes are the video's army-size numbers and lakes
        except Exception: pass
    g = unary_union(polys).intersection(RU)
    if g.is_empty: return g
    g = to_px(g).buffer(0)
    out = []
    for p in getattr(g, 'geoms', [g]):
        if p.geom_type != 'Polygon' or p.area < 60: continue
        out.append(Polygon(chaikin(p.exterior.coords), [chaikin(i.coords) for i in p.interiors if Polygon(i).area > 60]).buffer(0))
    g = unary_union(out) if out else Polygon()
    # the video draws the advance beyond Smolensk as a thin strip along the Moscow road: the same here, out to the army's reach that day
    d = day(dk)
    if day('1812-08-07') <= d <= day('1812-11-20'):
        a = reach(GO, d) if d <= day('1812-10-19') else reach(BACK, d)
        if a > 1: g = unary_union([g, substring(ROAD_px, 0, a).buffer(29)])
    return g.intersection(RU_px).buffer(0)
DAYS = {}
d = day('1812-06-20')
while d <= day('1812-12-31'):
    g = traced(d.isoformat()); DAYS[d.isoformat()] = {'held': rings(g), 'front': lines(g.boundary.intersection(inner)) if not g.is_empty else []}
    d += datetime.timedelta(days=1)
# Napoleon's headquarters
NAP = [('1812-06-24', 23.90, 54.90), ('1812-06-28', 25.28, 54.69), ('1812-07-16', 25.28, 54.69), ('1812-07-18', 27.69, 55.14), ('1812-07-22', 27.69, 55.14),
       ('1812-07-25', 29.46, 55.05), ('1812-07-28', 30.20, 55.19), ('1812-08-13', 30.20, 55.19), ('1812-08-14', 30.97, 54.60), ('1812-08-17', 32.05, 54.78),
       ('1812-08-24', 32.05, 54.78), ('1812-08-29', 34.30, 55.21), ('1812-09-01', 35.00, 55.55), ('1812-09-07', 35.82, 55.52), ('1812-09-09', 36.03, 55.50),
       ('1812-09-14', 37.62, 55.75), ('1812-10-19', 37.62, 55.75), ('1812-10-24', 36.47, 55.01), ('1812-10-29', 36.03, 55.50), ('1812-11-01', 34.30, 55.21),
       ('1812-11-09', 32.05, 54.78), ('1812-11-14', 32.05, 54.78), ('1812-11-16', 31.40, 54.56), ('1812-11-19', 30.42, 54.51), ('1812-11-26', 28.38, 54.33),
       ('1812-11-28', 28.38, 54.33), ('1812-12-03', 26.85, 54.31), ('1812-12-05', 26.40, 54.48)]
nap = [[a, *[round(float(v), 1) for v in px(lo, la)]] for a, lo, la in NAP]
# the route, from the Mitteler Rebbe's letter 8 and the other sources in data/veyadata
R = json.load(open('route1812.json'))
NAMES = ['Liadi', 'Krasny', 'Smolensk', 'Dorogobuzh', 'Vyazma', 'Mozhaysk', 'Vladimir', 'Ryazan', 'Sapozhok', 'Tambov', 'Yelets', 'Livny', 'Orel', 'Kursk', 'Pena', 'Haditch']
FIX = {'1812-10': '1812-10-30', '1812-12': '1812-12-29'}
route = []
for r, nm in zip(R, NAMES):
    x, y = px(r['lon'], r['lat'])
    route.append({'name': nm, 'x': round(float(x), 1), 'y': round(float(y), 1), 'arrive': FIX.get(r['date'], r['date']), 'leave': FIX.get(r['end'], r['end']) if r['end'] else FIX.get(r['date'], r['date'])})
route[14]['leave'] = '1812-12-27'
caps = [('1812-06-24', 'Napoleon invades Russia. The Alter Rebbe backs the Czar: a French victory, he writes, would make Yidden richer but cut their hearts off from Hashem'),
        ('1812-08-07', 'As the French close in on Liadi, he flees east with 300 families, having his house burned so nothing of his is left for Napoleon'),
        ('1812-12-27', 'Chof-Daled Teves: histalkus of the Alter Rebbe in Pena, while still fleeing. He is buried in Haditch')]
F = json.load(open('out/w1812.json'))
# legal Russia replaces the data's corridor; East Prussia is Prussia; Bessarabia is Russia's
def polys_px(g):
    return rings(g)
F['fills'] = [f for f in F['fills'] if f['n'] not in ('Russian Empire', 'First French Empire', 'Bessarabia')] + [{'n': 'Russian Empire', 'p': rings(RU_px)}]
# the Pale of Settlement of 1812: the 15 provinces (1897 borders) inside Russia
PALE = {'Vilenskaya', 'Kovenskaya', 'Grodnenskaya', 'Minskaya', 'Vitebskaya', 'Mogilevskaya', 'Volynskaya', 'Podolskaya', 'Kiyevskaya',
        'Chernigovskaya', 'Poltavskaya', 'Ekaterinoslavskaya', 'Khersonskaya', 'Tavricheskaya', 'Bessarabskaya'}
sr = shapefile.Reader('../pale/1897RussianEmpire', encoding='utf-8')
pale = unary_union([shape(x.shape.__geo_interface__).buffer(0) for x in sr.shapeRecords() if x.record['NAMEENG'].split()[0] in PALE]).intersection(RU.buffer(0.02)).simplify(0.01)
F['pale'] = rings(to_px(pale.intersection(box(15, 45, 48, 60))))
for f in F['fills']:
    if f['n'] == 'Confederation of the Rhine': f['n'] = 'Kingdom of Prussia'
json.dump(F, open('out/w1812.json', 'w'), separators=(',', ':'), ensure_ascii=False)
json.dump({'days': DAYS, 'napoleon': nap, 'route': route, 'captions': caps}, open('out/w1812_anim.json', 'w'), separators=(',', ':'), ensure_ascii=False)
print('days', len(DAYS), 'route', len(route), 'size', os.path.getsize('out/w1812_anim.json') // 1024, 'KB')
for t in ['1812-06-28', '1812-07-23', '1812-08-07', '1812-08-20', '1812-09-14', '1812-11-10', '1812-11-25', '1812-12-12']:
    print(t, 'held polys', len(DAYS[t]['held']), 'front lines', len(DAYS[t]['front']))
