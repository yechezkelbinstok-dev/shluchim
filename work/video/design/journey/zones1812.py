# The land Napoleon's army holds inside the Russian Empire, hour by hour from 23 Jun to 31 Dec 1812, on the w1745 map grid
# (half its resolution), for the Alter Rebbe's clip (journeys/alter_rebbe.py). Ported from the 1812 clip's own map
# (flight1812/anim1812.py), the same history: the shapes drawn by hand every few days (work/history/held_1812.json: the land
# west of each edge; on 7 Aug the line of front_1812_aug.json), blended smoothly from one to the next (each pixel changes hands
# at the fraction given by where it lies between the old edge and the new), and the strip along the Smolensk-Moscow road,
# opened on the days the army reached each town (its head the column itself, the land either side filling out over the next
# four days) and closed again on the retreat. The area is the Russian Empire of the w1745 map in June 1812: its fill and the
# land that came to it by then (the partitions, Bialystok in 1807, Bessarabia in May 1812).
# Output: out/zones1812.bin (the format of zones1915.bin: state 0 Russian, 1 held by the French, 255 outside; up to three
# changes a pixel), .json and a check sheet. Run from the work folder's design/: python3 -I zones1812.py
import sys, json, datetime, numpy as np, cv2
sys.path.insert(0, '/home/user/shetachim/work/video/design'); import front
from pyproj import Transformer
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union
S = {s['name']: s for s in json.load(open('frames.json'))}['w1745']; R = 0.5
T = Transformer.from_crs('EPSG:4326', S['proj'], always_xy=True); xc, yc = T.transform(*S['center']); k = S['k'] / 1000
W, H = int(S['W'] * R), int(S['H'] * R)
KM = S['k'] * R                                             # grid pixels per km
def px(lo, la): x, y = T.transform(np.asarray(lo), np.asarray(la)); return np.stack([(S['W'] / 2 + (x - xc) * k) * R, (S['H'] / 2 - (y - yc) * k) * R], -1)
def fill_rings(m, rings):
    cv2.fillPoly(m, [rings[0]], 1)
    for h in rings[1:]: cv2.fillPoly(m, [h], 0)
def raster_px(polys):                                       # polygons in map pixels (the map json's fills and pieces)
    m = np.zeros((H, W), np.uint8)
    for p in polys: fill_rings(m, [np.round(np.array(r) * R).astype(np.int32) for r in p])
    return m.astype(bool)
def raster_geo(g):                                          # a shapely (Multi)Polygon in lon/lat
    m = np.zeros((H, W), np.uint8)
    for p in getattr(g, 'geoms', [g]):
        if p.geom_type != 'Polygon' or p.is_empty: continue
        fill_rings(m, [np.round(px(*np.asarray(r.coords).T)).astype(np.int32) for r in [p.exterior, *p.interiors]])
    return m.astype(bool)

# the Russian Empire on 23 Jun 1812, on land
F = json.load(open('out/w1745.json'))
RU = raster_px([f['p'] for f in F['fills'] if f['n'] == 'Russian Empire'][0])
for e in sorted(F['events'], key=lambda e: e['d']):
    if e['d'] > '1812-06-23': continue
    if e['to'] == 'Russian Empire': RU |= raster_px(e['p'])
    elif e['from'] == 'Russian Empire': RU &= ~raster_px(e['p'])
RU &= raster_px(F['land'])

# the hand-drawn shapes (lon/lat), as anim1812.py's key_shape
D = [d for d in front.DEFS if d['held'] == 'Held by France'][0]
def chaikin_open(pts, n):
    r = np.asarray(pts, float)
    for _ in range(n):
        if len(r) < 3: break
        a, b = r[:-1], r[1:]; q = np.empty((2 * len(a), 2)); q[0::2] = 0.75 * a + 0.25 * b; q[1::2] = 0.25 * a + 0.75 * b
        r = np.vstack([r[:1], q, r[-1:]])
    return [list(map(float, p)) for p in r]
def key_shape(kk, byname):
    # (the first days' ground reaches back west to the border: on the map the land between the frontier and the Niemen at
    # Kovno is Russian too, and the first ground held stood alone in it, as if the French came from the middle of Russia: the
    # owner, Dec 15, "It has to start from the border")
    if 'tiny' in kk: return Polygon([(18.0, kk['tiny'][0][1])] + [tuple(p) for p in kk['tiny']] + [(18.0, kk['tiny'][-1][1])]).buffer(0) if kk['tiny'] else Polygon()
    if 'same' in kk: return byname[kk['same']]
    e = chaikin_open(list(front.line(D).coords), 3) if kk['edge'] == 'front_1812_aug' else chaikin_open(kk['edge'], 4)
    x1, y1 = e[-1]
    return Polygon([(9.0, 58.6), (e[0][0], 58.6)] + [tuple(p) for p in e] + [(20.0, y1), (20.0, 43.0), (9.0, 43.0)]).buffer(0)
HK = json.load(open('/home/user/shetachim/work/history/held_1812.json'))['keys']
byname = {}
for dk, kk in HK: byname[dk] = key_shape(kk, byname)
T0 = datetime.datetime(1812, 6, 23)
hours = lambda d: (d - T0).total_seconds() / 3600
KH = [hours(datetime.datetime.fromisoformat(dk if 'T' in dk else dk + 'T00:00')) for dk, _ in HK]
# (the crossing: the first troops over the Niemen by boat late on 23 Jun, the bridges at Kovno ready by morning, the first day's
# ground held by that evening; the land grows out from the bridges, not all at once: the owner, Dec 15, "Napoleon just
# appears in that initial blob without it being slowly coming out from whatever border he invaded from")
KH[0], KH[1] = hours(datetime.datetime(1812, 6, 23, 22)), hours(datetime.datetime(1812, 6, 24, 18))
CROSS = (23.94, 54.885)                                     # the bridges, just above Kovno
KM_ = [raster_geo(byname[dk]) & RU for dk, _ in HK]
dist = lambda m: cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 5)
PAIR = {}
def pair(i):
    """shapes i, i+1: the land gained and lost between them, and for each such pixel how far along (0..1) the edge reaches it"""
    if i not in PAIR:
        PAIR.clear(); A, B = KM_[i], KM_[i + 1]
        # (from nothing, the distances are from the bridges: the first land is theirs, the rest follows outward)
        Ad = A.copy()
        if not A.any():
            # (from nothing: the first land is that along the frontier, the rest follows east from it, to the bridges at Kovno)
            Ad = B & cv2.dilate((~RU).astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
        dA, dBo, dAo, dB = dist(~Ad), dist(B), dist(A), dist(~B)
        rg = cv2.GaussianBlur((dA / np.maximum(dA + dBo, 1e-6)).astype(np.float32), (0, 0), 1.0)
        rl = cv2.GaussianBlur((dAo / np.maximum(dAo + dB, 1e-6)).astype(np.float32), (0, 0), 1.0)
        PAIR[i] = (B & ~A, A & ~B, A & B, rg, rl)
    return PAIR[i]
def blend(h):
    """the shapes' part at hour h, and for a pixel changing between two shapes the hour it changes"""
    i = max(0, min(len(KH) - 2, int(np.searchsorted(KH, h, side='right')) - 1)); span = max(1e-6, KH[i + 1] - KH[i])
    u = min(1.0, max(0.0, (h - KH[i]) / span)); gain, loss, both, rg, rl = pair(i)
    held = both | (gain & (rg <= u)) | (loss & (rl > u))
    when = np.where(gain, KH[i] + rg * span, np.where(loss, KH[i] + rl * span, np.nan))
    return held, when

# the strip along the road to Moscow, as anim1812.py's corridor (widths in km)
ROAD = [(30.42, 54.51), (30.69, 54.57), (31.20, 54.60), (31.40, 54.56), (32.05, 54.78), (33.30, 54.91), (34.30, 55.21), (35.00, 55.55), (35.82, 55.52), (36.03, 55.50), (37.62, 55.75)]
GO = ['1812-08-07', '1812-08-11', '1812-08-14', '1812-08-15', '1812-08-17', '1812-08-24', '1812-08-29', '1812-09-01', '1812-09-07', '1812-09-09', '1812-09-14']
BACK = ['1812-11-20', '1812-11-19', '1812-11-17', '1812-11-16', '1812-11-14', '1812-11-06', '1812-11-03', '1812-11-01', '1812-10-30', '1812-10-29', '1812-10-19']
RP = px(*np.array(ROAD).T); ROAD_px = LineString(RP)
cum = [0.0] + list(np.cumsum(np.hypot(*np.diff(RP, axis=0).T)))
hday = lambda s: hours(datetime.datetime.fromisoformat(s + 'T00:00'))
def reach(dates, h):
    ks = sorted((hday(a), cum[i]) for i, a in enumerate(dates)); ts, vs = zip(*ks); return float(np.interp(h, ts, vs))
WID = [(0, 40), (cum[4], 42), (cum[5], 28), (cum[6], 19), (cum[7], 14), (cum[9], 11), (cum[10], 9)]
def half(x): return float(np.interp(x, [a for a, _ in WID], [w for _, w in WID])) * KM
ARR = [(hday(x), c) for x, c in zip(GO, cum)]
def arrival(x): return float(np.interp(x, [c for _, c in ARR], [t for t, _ in ARR]))
H_GO, H_TURN, H_END = hday('1812-08-07'), hday('1812-10-19'), hday('1812-11-21')
def corridor(h):
    m = np.zeros((H, W), np.uint8)
    if not (H_GO <= h <= H_END): return m.astype(bool)
    # (by the day, as anim1812.py, the day's fraction moving the head between one day's reach and the next)
    d0 = np.floor(h / 24) * 24; fr = (h - d0) / 24
    f = lambda q: reach(GO, q) if q <= H_TURN else reach(BACK, q)
    a = f(d0) * (1 - fr) + f(d0 + 24) * fr
    if a <= 0.1: return m.astype(bool)
    retreat = h > H_TURN
    def width(x):
        w = half(x)
        return w if retreat else max(min(4 * KM, 0.5 * a), w * min(1.0, max(0.0, (h - arrival(x)) / 96)))
    n = max(2, int(a / 3))
    for j in range(n + 1):
        p = ROAD_px.interpolate(a * j / n); r = width(a * j / n)
        if r > 0.3: cv2.circle(m, (int(round(p.x * 8)), int(round(p.y * 8))), int(round(r * 8)), 1, -1, cv2.LINE_8, 3)
    if a >= cum[10] - 0.5:
        r = 22 * KM * (1.0 if retreat else min(1.0, max(0.25, (h - arrival(cum[10])) / 72)))
        cv2.circle(m, (int(round(RP[-1][0] * 8)), int(round(RP[-1][1] * 8))), int(round(r * 8)), 1, -1, cv2.LINE_8, 3)
    return m.astype(bool)

# every hour: the shapes' part and the strip, together; each pixel's changes (up to three) at the hour they happen, the
# shapes' own to the minute, the strip's at the middle of the hour. Until the turn back from Moscow (19 Oct) each part only
# grows, after it each only shrinks, so an edge never flickers: two shapes drawn by hand a few km apart where the line did not
# move, or the strip's edge (circles along the road) as its head moves on, do not take ground back and forth
STEP = 1.0; HEND = hours(datetime.datetime(1812, 12, 31))
n_ch = np.zeros((H, W), np.uint8); ev_t = np.zeros((3, H, W), np.float32); ev_s = np.full((3, H, W), 255, np.uint8)
HB, _ = blend(0.0); HB &= RU; CC = corridor(0.0) & RU; prev = HB | CC; S0 = prev.copy(); extra = 0
h = STEP
while h <= HEND + 1e-6:
    hb, when = blend(h); c = corridor(h)
    if h <= H_TURN: HB |= hb & RU; CC |= c & RU
    else: HB &= hb; CC &= c
    now = HB | CC
    ch = now != prev
    if ch.any():
        t = np.where(ch & ~np.isnan(when) & (when > h - STEP) & (when <= h), when, h - STEP / 2)
        ys, xs = np.nonzero(ch); kk = n_ch[ys, xs]; ok = kk < 3; extra += int((~ok).sum())
        ev_t[kk[ok], ys[ok], xs[ok]] = t[ys[ok], xs[ok]]; ev_s[kk[ok], ys[ok], xs[ok]] = now[ys[ok], xs[ok]]
        n_ch[ys, xs] = np.minimum(kk + 1, 3)
    prev = now; h += STEP
# (a pixel that changed more than three times keeps its first three changes and then where it ends: its last state)
if extra:
    last = prev; bad = (n_ch == 3) & (ev_s[2] != last); ev_s[2][bad] = last[bad]
# (an even advance: the shapes drawn by hand give the days' ground unevenly, a day's worth in one frame and little the next, so
# the advance before the road to Moscow (to 2 Aug) is timed again: each pixel keeps its place in the order of the ground taken,
# and the ground taken by each hour follows that count smoothed over a day and a half: the owner, Dec 15, "when Napoleon first
# invades and rapidly expands first few seconds it's very jumpy and not so nicely fluid")
HW = hours(datetime.datetime(1812, 8, 2))
g = (ev_s[0] == 1) & (ev_t[0] < HW) & (n_ch > 0)
tg = ev_t[0][g]; t_first = float(tg.min())
grid = np.arange(0.0, HW + 1.0, 1.0); cnt = np.histogram(tg, bins=np.append(grid, HW + 2.0))[0].astype(float)
C = np.cumsum(cnt); kk_ = np.arange(-108, 109); kern = np.exp(-0.5 * (kk_ / 36.0) ** 2); kern /= kern.sum()
rate = np.convolve(np.pad(cnt, 108, mode='edge'), kern, mode='valid'); rate[grid < t_first] = 0
Cs = np.cumsum(rate); Cs *= C[-1] / Cs[-1]
rank = np.searchsorted(np.sort(tg), tg, side='right').astype(float)           # ground taken by this pixel's moment
ev_t[0][g] = np.maximum(t_first, np.interp(rank, Cs, grid)).astype(np.float32)
print('even advance: first', round(t_first / 24, 2), 'days; pixels retimed', int(g.sum()))
print('pixels in Russia', int(RU.sum()), ' ever held', int((n_ch > 0).sum()), ' changing more than 3 times', extra)
dn_last = int(np.ceil(HEND / 24))

# check sheet: the held land on a dozen days, with towns
def state_at(hh):
    st = S0.copy()
    for j in range(3):
        m = (ev_s[j] != 255) & (ev_t[j] <= hh); st[m] = ev_s[j][m] == 1
    return st
TOWNS = [('Vilna', 25.28, 54.69), ('Minsk', 27.56, 53.9), ('Vitebsk', 30.2, 55.19), ('Liadi', 31.01, 54.61), ('Smolensk', 32.05, 54.78),
         ('Vyazma', 34.3, 55.21), ('Mozhaisk', 36.03, 55.5), ('Moscow', 37.62, 55.75), ('Polotsk', 28.8, 55.49), ('Mogilev', 30.34, 53.9),
         ('Bobruisk', 29.23, 53.14), ('Riga', 24.1, 56.95), ('Brisk', 23.69, 52.1)]
land = np.zeros((H, W, 3), np.uint8) + 235; land[RU] = (205, 225, 200)
tiles = []
for d in ['1812-06-25', '1812-07-05', '1812-07-20', '1812-08-07', '1812-08-15', '1812-08-25', '1812-09-05', '1812-09-15', '1812-10-25', '1812-11-10', '1812-11-25', '1812-12-12']:
    im = land.copy(); im[state_at(hday(d)) & RU] = (110, 100, 190)
    for nm, lo, la in TOWNS:
        x, y = px(lo, la).astype(int); cv2.circle(im, (x, y), 3, (0, 0, 0), -1); cv2.putText(im, nm, (x + 4, y - 3), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 0), 1)
    cv2.putText(im, d, (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 0), 2)
    x0, y0 = px(22.0, 58.0).astype(int); x1, y1 = px(39.0, 52.0).astype(int); tiles.append(cv2.resize(im[max(0, y0):y1, max(0, x0):x1], (560, 360)))
cv2.imwrite('out/zones1812_check.jpg', np.vstack([np.hstack(tiles[i:i + 3]) for i in range(0, 12, 3)]), [cv2.IMWRITE_JPEG_QUALITY, 80])

N = H * W; s0 = np.where(RU, S0.astype(np.uint8), 255).reshape(-1).astype(np.uint8)
et = np.where(ev_s != 255, np.maximum(1, np.round(ev_t / 24 * 100)), 0).reshape(3, N).astype(np.uint16); es = ev_s.reshape(3, N)
hdr = np.array([W, H, int(R * 1000), dn_last], np.int32)
with open('out/zones1812.bin', 'wb') as fo:
    fo.write(hdr.tobytes()); fo.write(s0.tobytes()); fo.write(et.tobytes()); fo.write(es.tobytes())
json.dump({'day0': '1812-06-23', 'about': 'out/zones1812.bin: int32 W,H,R*1000,last day; uint8 state at day 0 (0 Russian, 1 held by the French, 255 outside); uint16 x3 change times (1/100 day); uint8 x3 new states'}, open('out/zones1812.json', 'w'))
print('written', W, H, 'pixels changing hands', int((et[0] > 0).sum()))
