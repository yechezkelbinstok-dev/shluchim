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
RU = unary_union([geo({'Russian Empire', 'Bessarabia'}), geo({'First French Empire'}).intersection(box(22.0, 50.0, 45.0, 58.5)).difference(geo({'Duchy of Warsaw', 'Confederation of the Rhine', 'Austrian Empire'}))]).buffer(0.01).buffer(-0.01)
_land = unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('land.json'))['features'] if f['geometry']]).intersection(box(22.0, 51.5, 25.0, 54.8))
_all = unary_union([Polygon(r[0], r[1:]).buffer(0) for f in ST for r in f['r']])
_gaps = [q for q in getattr(_land.difference(_all), 'geoms', [_land.difference(_all)]) if q.geom_type == 'Polygon' and q.area < 0.6 and q.distance(RU) < 0.05]
RU = unary_union([RU] + _gaps).buffer(0.01).buffer(-0.01)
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
GO = ['1812-08-07', '1812-08-11', '1812-08-14', '1812-08-15', '1812-08-17', '1812-08-24', '1812-08-29', '1812-09-01', '1812-09-07', '1812-09-09', '1812-09-14']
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
# ---- the French-held land: shapes drawn by hand every few days (work/history/held_1812.json), blended smoothly
# between them: each shape becomes a signed distance field, a moment between two shapes is the blend of their fields,
# so the edge sweeps across the map instead of jumping. Worked out every 1/8 day (more than one shape per frame).
import cv2
HK = json.load(open('/home/user/shetachim/work/history/held_1812.json'))['keys']
def chaikin_open(pts, n):
    r = np.asarray(pts, float)
    for _ in range(n):
        if len(r) < 3: break
        a, b = r[:-1], r[1:]; q = np.empty((2 * len(a), 2)); q[0::2] = 0.75 * a + 0.25 * b; q[1::2] = 0.25 * a + 0.75 * b
        r = np.vstack([r[:1], q, r[-1:]])
    return [list(map(float, p)) for p in r]
def key_shape(kk, byname):
    if 'tiny' in kk: return Polygon(kk['tiny']).buffer(0) if kk['tiny'] else Polygon()
    if 'same' in kk: return byname[kk['same']]
    if kk['edge'] == 'front_1812_aug':
        e = chaikin_open(list(front.line(D).coords), 3); x1, y1 = e[-1]
        return Polygon([(9.0, 58.6), (e[0][0], 58.6)] + [tuple(p) for p in e] + [(20.0, y1), (20.0, 43.0), (9.0, 43.0)]).buffer(0)
    e = chaikin_open(kk['edge'], 4); x0, y0 = e[0]; x1, y1 = e[-1]
    ring = [(9.0, 58.6), (x0, 58.6)] + [tuple(p) for p in e] + [(20.0, y1), (20.0, 43.0), (9.0, 43.0)]
    return Polygon(ring).buffer(0)
byname = {}
for dk, kk in HK: byname[dk] = key_shape(kk, byname)
GS = 2                                                    # fields on a grid of half the world's pixels
gw, gh = W // GS, H // GS
RU_mask = np.zeros((gh, gw), np.uint8)
def fill(mask, g):
    for p in getattr(g, 'geoms', [g]):
        if p.geom_type == 'Polygon' and not p.is_empty: cv2.fillPoly(mask, [np.round(np.asarray(p.exterior.coords) / GS).astype(np.int32)], 1)
fill(RU_mask, RU_px)
def sdf(g):
    if g.is_empty: return np.full((gh, gw), 400.0, np.float32)
    m = np.zeros((gh, gw), np.uint8); fill(m, to_px(g.intersection(RU)) if not g.is_empty else g); m &= RU_mask
    din = cv2.distanceTransform(m, cv2.DIST_L2, 5); dout = cv2.distanceTransform(1 - m, cv2.DIST_L2, 5)
    return cv2.GaussianBlur((dout - din).astype(np.float32), (0, 0), 1.5)
def mask_of(g):
    m = np.zeros((gh, gw), np.uint8)
    if not g.is_empty: fill(m, to_px(g.intersection(RU)))
    return m & RU_mask
KD = [datetime.datetime.fromisoformat(dk if 'T' in dk else dk + 'T00:00') for dk, _ in HK]; KM = [mask_of(byname[dk]) for dk, _ in HK]
PAIR = {}
def pair(i):
    """for shapes i, i+1: the land gained and lost between them, and for each such pixel how far along (0..1) the edge reaches it"""
    if i in PAIR: return PAIR[i]
    PAIR.clear()
    A, B = KM[i], KM[i + 1]
    dA = cv2.distanceTransform(1 - A, cv2.DIST_L2, 5)        # distance to the earlier shape
    dBo = cv2.distanceTransform(B, cv2.DIST_L2, 5)            # distance to the edge of the later shape, from inside it
    dAo = cv2.distanceTransform(A, cv2.DIST_L2, 5); dB = cv2.distanceTransform(1 - B, cv2.DIST_L2, 5)
    gain = (B == 1) & (A == 0); loss = (A == 1) & (B == 0); both = (A == 1) & (B == 1)
    rg = dA / np.maximum(dA + dBo, 1e-6); rl = dAo / np.maximum(dAo + dB, 1e-6)
    PAIR[i] = (gain, loss, both, cv2.GaussianBlur(rg.astype(np.float32), (0, 0), 1.2), cv2.GaussianBlur(rl.astype(np.float32), (0, 0), 1.2))
    return PAIR[i]
def corridor(d):
    """the strip along the Moscow road, out to the army's reach at moment d"""
    if not (day('1812-08-07') <= d.date() <= day('1812-11-21')): return Polygon()
    dd = d.date(); fr = (d - datetime.datetime.combine(dd, datetime.time())).total_seconds() / 86400
    nxt = dd + datetime.timedelta(days=1)
    f = lambda q: reach(GO, q) if q <= day('1812-10-19') else reach(BACK, q)
    a = f(dd) * (1 - fr) + f(nxt) * fr
    if a <= 0.2: return Polygon()
    # tapered: broad around Smolensk, narrowing toward Moscow, with the occupied city itself as a small bulge
    KM = 2.2                                                          # world px per km
    widths = [(0, 40), (cum[4], 42), (cum[5], 28), (cum[6], 19), (cum[7], 14), (cum[9], 11), (cum[10], 9)]   # (distance along road, half-width km)
    def half(x):
        for (x0, w0), (x1, w1) in zip(widths, widths[1:]):
            if x <= x1: return (w0 + (w1 - w0) * (x - x0) / max(1e-6, x1 - x0)) * KM
        return widths[-1][1] * KM
    # the head is the column itself (narrow); the land around fills out over the four days after the army passes
    t_now = (d - datetime.datetime(1812, 8, 7)).total_seconds() / 86400
    arr = [((day(x) - day('1812-08-07')).days, c) for x, c in zip(GO, cum)]
    def arrival(x):
        for (t0, c0), (t1, c1) in zip(arr, arr[1:]):
            if x <= c1: return t0 + (t1 - t0) * (x - c0) / max(1e-6, c1 - c0)
        return arr[-1][0]
    retreat = d > datetime.datetime(1812, 10, 19)
    def width(x):
        w = half(x)
        return w if retreat else max(min(4 * KM, 0.5 * a), w * min(1.0, max(0.0, (t_now - arrival(x)) / 4.0)))   # the head grows from nothing
    n = max(2, int(a / 8)); pts = [(ROAD_px.interpolate(a * j / n), width(a * j / n)) for j in range(n + 1)]
    g = unary_union([p_.buffer(r_, quad_segs=12) for p_, r_ in pts])
    if a >= cum[10] - 1: g = unary_union([g, Point(ROAD_px.coords[-1]).buffer(22 * KM * (1.0 if retreat else min(1.0, max(0.25, (t_now - arrival(cum[10])) / 3.0))), quad_segs=16)])
    return g
def held_at(d):
    t = (d - datetime.datetime(1812, 6, 20)).total_seconds() / 86400
    ks = [(k - datetime.datetime(1812, 6, 20)).total_seconds() / 86400 for k in KD]
    i = max(0, min(len(ks) - 2, int(np.searchsorted(ks, t, side='right')) - 1))
    u = min(1.0, max(0.0, (t - ks[i]) / max(1e-6, ks[i + 1] - ks[i])))
    gain, loss, both, rg, rl = pair(i)
    S = np.ones((gh, gw), np.float32); S[both] = -1; S[gain] = (rg - u)[gain]; S[loss] = (u - rl)[loss]
    big = cv2.resize(S, (W, H), interpolation=cv2.INTER_LINEAR)
    m = (big < 0).astype(np.uint8)
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    g = unary_union([Polygon(chaikin(c[:, 0, :].astype(float))).buffer(0) for c in cs if len(c) >= 4 and cv2.contourArea(c) > 200])
    g = unary_union([g, corridor(d)])
    return g.intersection(RU_px).buffer(0) if not g.is_empty else g
def chaikin(r, n=3):
    r = np.asarray(r, float)
    if len(r) < 3: return r
    r = np.vstack([r, r[:1]])
    for _ in range(n):
        a, b = r[:-1], r[1:]; q = np.empty((2 * len(a) + 1, 2)); q[0:-1:2] = 0.75 * a + 0.25 * b; q[1:-1:2] = 0.25 * a + 0.75 * b; q[-1] = q[0]; r = q
    return r
Q0 = datetime.datetime(1812, 6, 23, 0); QSTEP = 3                 # hours: 1/8 day
Q = []; d = Q0
while d <= datetime.datetime(1812, 12, 31):
    g = held_at(d); Q.append({'held': rings(g), 'front': lines(g.boundary.intersection(inner)) if not g.is_empty else []})
    d += datetime.timedelta(hours=QSTEP)
DAYS = {}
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
NAMES = ['Liadi', 'Krasne', 'Smolensk', 'Dorogobuzh', 'Vyazma', 'Mozhaisk', 'Vladimir', 'Riazan', 'Sapozhok', 'Tambov', 'Yeletz', 'Livni', 'Orel', 'Kursk', 'Piena', 'Haditch']   # Jewish names (jewish_names.py)
FIX = {'1812-10': '1812-10-30', '1812-12': '1812-12-29'}
route = []
for r, nm in zip(R, NAMES):
    x, y = px(r['lon'], r['lat'])
    route.append({'name': nm, 'x': round(float(x), 1), 'y': round(float(y), 1), 'arrive': FIX.get(r['date'], r['date']), 'leave': FIX.get(r['end'], r['end']) if r['end'] else FIX.get(r['date'], r['date'])})
route[14]['leave'] = '1812-12-27'
# each leg along the roads of the 1820s (roads.py: Imperiia post and carriage roads), or None where no road is known
RL = json.load(open('route1812_roads.json'))
for i, L in enumerate(RL):
    if L:
        xs, ys = px(np.array([q[0] for q in L]), np.array([q[1] for q in L]))
        line_ = LineString(list(zip(xs, ys))).simplify(0.7)
        route[i]['road'] = [[round(x, 1), round(y, 1)] for x, y in line_.coords]
caps = [('1812-06-24', 'Napoleon invades Russia. The Alter Rebbe backs the Czar: a French victory, he writes, would make Yidden richer but cut their hearts off from Hashem'),
        ('1812-08-07', 'As the French close in on Liadi, he flees east with 300 families, having his house burned so nothing of his is left for Napoleon'),
        ('1812-12-27', 'Chof-Daled Teves: histalkus of the Alter Rebbe on the road, in the village of Piena. He is buried in Haditch')]
F = json.load(open('out/w1812.json'))
# legal Russia replaces the data's corridor; East Prussia is Prussia; Bessarabia is Russia's
def polys_px(g):
    return rings(g)
F['fills'] = [f for f in F['fills'] if f['n'] not in ('Russian Empire', 'First French Empire', 'Bessarabia')] + [{'n': 'Russian Empire', 'p': rings(RU_px)}]
# the Pale of Settlement of 1812: the 15 provinces (1897 borders) inside Russia
PALE = {'Vilenskaya', 'Kovenskaya', 'Grodnenskaya', 'Minskaya', 'Vitebskaya', 'Mogilevskaya', 'Volynskaya', 'Podolskaya', 'Kiyevskaya',
        'Chernigovskaya', 'Poltavskaya', 'Ekaterinoslavskaya', 'Khersonskaya', 'Tavricheskaya', 'Bessarabskaya'}
sr = shapefile.Reader('../pale/1897RussianEmpire', encoding='utf-8')
pale = unary_union([shape(x.shape.__geo_interface__).buffer(0) for x in sr.shapeRecords() if x.record['NAMEENG'].split()[0] in PALE]).intersection(RU)
band = RU.difference(RU.buffer(-0.3))                 # a strip just inside Russia's border
pale = RU.intersection(unary_union([pale, pale.buffer(0.3).intersection(band)])).buffer(0.02).buffer(-0.02).simplify(0.01)
F['pale'] = rings(to_px(pale.intersection(box(15, 45, 48, 60))))
for f in F['fills']:
    if f['n'] == 'Confederation of the Rhine': f['n'] = 'Kingdom of Prussia'
json.dump(F, open('out/w1812.json', 'w'), separators=(',', ':'), ensure_ascii=False)
json.dump({'q0': '1812-06-23T00:00:00Z', 'qstep': QSTEP, 'q': Q, 'napoleon': nap, 'route': route, 'captions': caps}, open('out/w1812_anim.json', 'w'), separators=(',', ':'), ensure_ascii=False)
print('shapes', len(Q), 'route', len(route), 'size', os.path.getsize('out/w1812_anim.json') // 1024, 'KB')
