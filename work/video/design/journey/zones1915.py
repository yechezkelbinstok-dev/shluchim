# Who holds each part of the Russian Empire's western lands, day by day, 10 Jul - 8 Oct 1915 (the German and Austrian
# advance of summer 1915), on the w1915 map grid (half its resolution), for the 1915 clip (journeys/ru1915.py).
# The front comes from our day-by-day trace of the owner's "World War I Every Day" video (data/history-front-1915.geojson,
# the area the Central Powers hold); every coast and border is ours: the area is the Russian Empire of the w1915 map, and the
# last day is exactly the October 1915 front the clip shows on the trip (the map's 'Held by Germany' and 'Held by
# Austria-Hungary', from work/history/front_1915_autumn.json). In between: holes from the video's numbers and labels filled,
# specks gone, edges smoothed; the occupied area only grows (so trace noise never flickers back) and never passes the
# October front; Austria's part is the Austrian zone of the October map (the Lublin zone and Volhynia), the rest German.
# Output: out/zones1915.bin (the format of zones1939.bin: state 0 Russian, 1 German, 2 Austrian, 3 the enemy's own land,
# 255 sea and everywhere else), .json and a
# check sheet. Run from the work folder's design/: python3 -I zones1915.py
import json, datetime, numpy as np, cv2, scipy.ndimage as nd
from pyproj import Transformer
S = {s['name']: s for s in json.load(open('frames.json'))}['w1915']; R = 0.5
T = Transformer.from_crs('EPSG:4326', S['proj'], always_xy=True); xc, yc = T.transform(*S['center']); k = S['k'] / 1000
W, H = int(S['W'] * R), int(S['H'] * R)
km = 1 / (S['k'] * R)                                       # km per grid pixel
def px(lo, la): x, y = T.transform(np.asarray(lo), np.asarray(la)); return np.stack([(S['W'] / 2 + (x - xc) * k) * R, (S['H'] / 2 - (y - yc) * k) * R], -1)
def fill_rings(m, rings):
    cv2.fillPoly(m, [rings[0]], 1)
    for h in rings[1:]: cv2.fillPoly(m, [h], 0)
def raster_px(polys):                                       # polygons in map pixels (the map json's fills)
    m = np.zeros((H, W), np.uint8)
    for p in polys: fill_rings(m, [np.round(np.array(r) * R).astype(np.int32) for r in p])
    return m.astype(bool)
def raster_geo(g):                                          # a GeoJSON (Multi)Polygon in lon/lat
    m = np.zeros((H, W), np.uint8)
    for p in (g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]):
        fill_rings(m, [np.round(px(*np.array(r).T)).astype(np.int32) for r in p])
    return m.astype(bool)
disk = lambda r_km: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * max(1, int(r_km / km)) + 1,) * 2)
def clean(m, close_km=8, open_km=6, hole_km2=4000):
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, disk(close_km)).astype(bool)
    lab, n = nd.label(~m); sizes = nd.sum(np.ones_like(m), lab, range(1, n + 1))
    for i, sz in enumerate(sizes, 1):                        # fill holes (not the outside)
        if sz * km * km < hole_km2 and not (lab == i)[[0, -1], :].any() and not (lab == i)[:, [0, -1]].any(): m[lab == i] = True
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, disk(open_km)).astype(bool)
    return cv2.GaussianBlur(m.astype(np.float32), (0, 0), 4 / km) > 0.5     # round the edge a little (about 4 km)

F = json.load(open('out/w1915.json')); FL = {f['n']: f['p'] for f in F['fills']}
FG, FA = raster_px(FL['Held by Germany']), raster_px(FL['Held by Austria-Hungary'])
FIN = FG | FA                                               # the October front: the last day
# the Russian Empire before the war, on land only (the map's fills run out over the sea a little, and the front must not be
# drawn along a coast)
LAND = raster_px(F['land']); RU = (raster_px(FL['Russian Empire']) | FIN) & LAND
# the enemy's own land next to it (state 3): where Russian-held ground meets it, that border is the front
ENEMY = (raster_px(FL['German Empire']) | raster_px(FL['Austria-Hungary'])) & LAND & ~RU & ~raster_px(FL['Held by Russia'])
# Austria's sphere: its October zone, and for any ground in between, whichever October zone is nearer
_, (iy, ix) = nd.distance_transform_edt(~FIN, return_indices=True); AUS = FA[iy, ix]
DAY0, DAYF, LAST_TRACE = '1915-07-10', '1915-10-08', '1915-10-01'
TR = {f['properties']['date']: f['geometry'] for f in json.load(open('../film/front_1915_days.geojson'))['features']}
days = [d for d in sorted(TR) if DAY0 <= d <= LAST_TRACE]
assert days[0] == DAY0, days[:3]
ST, occ = [], np.zeros((H, W), bool)
NEAR_OUT = nd.distance_transform_edt(RU) * km < 12          # within 12 km of a coast or of the Empire's border
for d in days:
    occ = occ | (clean(raster_geo(TR[d])) & RU & FIN)      # only grows, never past October's front
    # the video's coasts and borders are a few km off ours: a thin Russian strip left along a coast or border behind the
    # German lines, or a small Russian pocket behind the front, is the trace's error, not history (occupied with the land by it)
    r0 = RU & ~occ; thin = r0 & ~cv2.morphologyEx(r0.astype(np.uint8), cv2.MORPH_OPEN, disk(5)).astype(bool) & NEAR_OUT
    lab, n = nd.label(r0 & ~thin); big = np.bincount(lab.ravel())[1:] * km * km >= 3000
    occ = occ | ((thin | (r0 & ~np.r_[False, big][lab])) & FIN)
    ST.append(np.where(RU, np.where(occ, np.where(AUS, 2, 1), 0), np.where(ENEMY, 3, 255)).astype(np.uint8))
days.append(DAYF); ST.append(np.where(RU, np.where(FIN, np.where(FA, 2, 1), 0), np.where(ENEMY, 3, 255)).astype(np.uint8))
ST = np.stack(ST)
t0 = datetime.date.fromisoformat(days[0]); dn = [(datetime.date.fromisoformat(d) - t0).days for d in days]
print(len(days), 'days', days[0], '-', days[-1], ' occupied km2:', ' '.join(f'{d[5:]}:{int(((s == 1) | (s == 2)).sum() * km * km / 1000)}k' for d, s in zip(days[::8] + [days[-1]], list(ST[::8]) + [ST[-1]])))

# the moment each pixel changes hands. The traced days are uneven (the video's map moves in steps, some days barely, the next
# day twice as far), so the front does not follow every day: it slides from one weekly position to the next, each pixel at the
# fraction given by where it lies between the old front and the new one, and two weekly schedules half a week apart are
# averaged so the speed never changes at once. Each pixel changes once (Russian to German or Austrian), so its time is enough.
def change_times(targets):
    sel = sorted({min(range(len(days)), key=lambda i: abs(dn[i] - t)) for t in targets} | {0, len(days) - 1})
    T = np.full(H * W, np.nan)
    for i, j in zip(sel, sel[1:]):
        a, b = ST[i], ST[j]; ch = ((a != b) & RU).reshape(-1)
        if not ch.any(): continue
        occ_a, occ_b = (a == 1) | (a == 2), (b == 1) | (b == 2)
        d_old = nd.distance_transform_edt(~occ_a)            # from ground already held at the start of the step
        d_new = nd.distance_transform_edt(occ_b | ~RU)       # from ground still Russian at its end
        fr = d_old / np.maximum(d_old + d_new, 1e-3)
        # a pocket taken in the step (nowhere next to ground still Russian at its end) fills from its edges inward over the
        # whole step, not all at once
        lab, n = nd.label(ch.reshape(H, W))
        if n:
            near = nd.minimum(d_new, lab, np.arange(1, n + 1)); far = nd.maximum(d_old, lab, np.arange(1, n + 1))
            pk = np.r_[False, np.asarray(near) > 3]; fr = np.where(pk[lab], d_old / np.maximum(np.r_[1, far][lab], 1e-3), fr)
        fr = fr.reshape(-1)
        T[ch] = dn[i] + fr[ch] * (dn[j] - dn[i])
    return T
STEP = 7
TA = change_times(np.arange(0, dn[-1] + 1, STEP)); TB = change_times(np.r_[0, np.arange(STEP / 2, dn[-1] + 1, STEP)])
TT = (TA + TB) / 2
# a speed limit: where the traced front still takes a wide stretch at once (a whole region with nearly the same time), no part
# of the front moves faster than VMAX. Pushed later (each pixel no sooner than its earliest neighbour plus the time to cross
# at VMAX) and pulled earlier (the same backwards in time, from the ground still Russian at the end), then the two averaged,
# so a fast stretch is spread evenly before and after its traced date; where the two passes come from different sides their
# average can still be too flat, so one more forward pass holds the limit.
VMAX = 12.0                                                 # zone px a day (15 km a day)
C8 = np.array([[1.4142, 1, 1.4142], [1, 1e6, 1], [1.4142, 1, 1.4142]], np.float32) / VMAX
CH = ~np.isnan(TT).reshape(H, W); SRC = np.isin(ST[0], (1, 2, 3))
def limited(T0, src):
    lab, _ = nd.label(CH | src, structure=np.ones((3, 3)))
    ok = np.zeros(lab.max() + 1, bool); ok[np.unique(lab[src])] = True; ok[0] = False
    reach = CH & ok[lab]                                    # changing ground the limit can reach from the sources
    D = np.full((H, W), np.inf, np.float32); D[src] = 0; D[reach] = T0[reach]
    for it in range(20000):
        E = np.maximum(T0, nd.grey_erosion(D, structure=-C8))
        dif = float((E[reach] - D[reach]).max()); D[reach] = E[reach]
        if dif < 1e-4: break
    return D, reach
def speed_limit(T2):
    D1, r1 = limited(T2, SRC)
    D2, r2 = limited(np.float32(dn[-1]) - T2, (ST[-1] == 0) & RU); D2 = dn[-1] - D2
    with np.errstate(invalid='ignore'): TL = np.where(r1 & r2, (D1 + D2) / 2, np.where(r1, D1, np.where(r2, D2, T2)))
    TL, _ = limited(np.where(CH, TL, 0).astype(np.float32), SRC)
    return np.where(CH, np.clip(TL, 0.01, dn[-1]), 0).astype(np.float32)
# the days the towns fell. The trace is some days off at a few of them (Kovno three weeks early), so the times are bent to
# match, smoothly over about 50 km round each town (Gaussian weights solved to hit each date), the bend fading out over the
# first and last ten days so nothing jumps at the start or piles up at the end; then the speed limit, and again until every
# town is within half a day. Sources: Wikipedia, "Great Retreat (Russia)" (after Buttar): Lublin 31 Jul, Chelm 1 Aug,
# Varsha 5 Aug, Kovno 17 Aug, Brisk 26 Aug, Vilna abandoned 17 Sep (taken the 18th); "Rovno offensive" and Rauchensteiner
# (Cambridge): Lutzk 31 Aug; "Battle of Vilnius (1915)": Grodno attacked 1 Sep, given up before the 5th (3 Sep here);
# Museum of Family History: Bialystok 13 Aug. Pinsk (16 Sep in the trace) has no source here and is left as traced.
FELL = [('Lublin', 22.568, 51.247, '1915-07-31'), ('Chelm', 23.472, 51.143, '1915-08-01'), ('Varsha', 21.012, 52.23, '1915-08-05'),
        ('Bialystok', 23.162, 53.133, '1915-08-13'), ('Kovno', 23.903, 54.898, '1915-08-17'), ('Brisk', 23.686, 52.098, '1915-08-26'),
        ('Lutzk', 25.32, 50.75, '1915-08-31'), ('Grodno', 23.83, 53.68, '1915-09-03'), ('Vilna', 25.279, 54.687, '1915-09-18')]
AXY = np.array([px(lo, la) for _, lo, la, _ in FELL]); ADAY = np.array([(datetime.date.fromisoformat(d) - t0).days for *_, d in FELL], float)
SIG = 45 / km; yy, xx = np.mgrid[0:H, 0:W]
G = [np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * SIG ** 2)).astype(np.float32) for x, y in AXY]
PHI = np.array([[g[int(round(y)), int(round(x))] for x, y in AXY] for g in G]).T
def at(T, x, y):
    x, y = int(round(x)), int(round(y)); w = T[y - 2:y + 3, x - 2:x + 3][CH[y - 2:y + 3, x - 2:x + 3]]; return float(np.median(w))
base = np.where(CH, TT.reshape(H, W), 0).astype(np.float32); fade = np.clip(np.minimum(base, dn[-1] - base) / 10, 0, 1)
want = np.zeros(len(FELL))
for rnd in range(6):
    c = np.linalg.solve(PHI, want); bend = sum(ci * g for ci, g in zip(c, G))
    TL = speed_limit(np.where(CH, np.clip(base + bend * fade, 0.01, dn[-1]), 0).astype(np.float32))
    err = ADAY - np.array([at(TL, x, y) for x, y in AXY])
    print('  towns, days off after round', rnd + 1, ' '.join(f'{n}:{e:+.1f}' for (n, *_), e in zip(FELL, err)))
    if np.abs(err).max() < 0.5: break
    want = want + err
TT = np.where(CH, TL, np.nan).reshape(-1)
# check sheet: the occupied area on a dozen days as the clip shows it (the final times), with towns and the date each fell
land = np.zeros((H, W, 3), np.uint8) + 235; land[RU] = (205, 225, 200)
COL = {1: (200, 150, 110), 2: (110, 180, 215)}
TOWNS = [('Varsha', 21.012, 52.23, '5 Aug'), ('Kovno', 23.903, 54.898, '17 Aug'), ('Brisk', 23.686, 52.098, '26 Aug'), ('Grodno', 23.83, 53.68, '3 Sep'),
         ('Vilna', 25.279, 54.687, '18 Sep'), ('Pinsk', 26.08, 52.11, '16 Sep'), ('Lutzk', 25.32, 50.75, '31 Aug'), ('Bialystok', 23.162, 53.133, '13 Aug'),
         ('Lublin', 22.568, 51.247, '31 Jul'), ('Dvinsk', 26.53, 55.875, 'held'), ('Riga', 24.105, 56.949, 'held'), ('Minsk', 27.567, 53.9, 'held'),
         ('Lubavitch', 30.956, 54.833, '')]
want = ('1915-07-10', '1915-07-25', '1915-08-05', '1915-08-12', '1915-08-19', '1915-08-26', '1915-09-02', '1915-09-09', '1915-09-16',
        '1915-09-23', '1915-10-01', DAYF)
show = sorted({min(days, key=lambda d: abs((datetime.date.fromisoformat(d) - datetime.date.fromisoformat(w)).days)) for w in want})
tiles = []
for d in show:
    dd = (datetime.date.fromisoformat(d) - t0).days; st = np.where(CH & (TT.reshape(H, W) <= dd), ST[-1], ST[0]); im = land.copy()
    for v, c in COL.items(): im[st == v] = c
    e = cv2.Canny((st.astype(np.int16) * 60 % 255).astype(np.uint8), 10, 30) > 0; im[e] = (20, 20, 20)
    for nm, lo, la, fell in TOWNS:
        x, y = px(lo, la).astype(int); cv2.circle(im, (x, y), 4, (0, 0, 0), -1); cv2.putText(im, f'{nm} {fell}', (x + 5, y - 4), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)
    cv2.putText(im, d, (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 0, 0), 2); tiles.append(cv2.resize(im[60:900, 0:900], (450, 420)))
while len(tiles) % 4: tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite('out/zones1915_check.jpg', np.vstack([np.hstack(tiles[i:i + 4]) for i in range(0, len(tiles), 4)]), [cv2.IMWRITE_JPEG_QUALITY, 80])

N = H * W; s0 = ST[0].reshape(-1).copy(); ev_t = np.zeros((3, N), np.uint16); ev_s = np.full((3, N), 255, np.uint8)
idx = np.flatnonzero(~np.isnan(TT)); ev_t[0, idx] = np.maximum(1, np.round(TT[idx] * 100)).astype(np.uint16); ev_s[0, idx] = ST[-1].reshape(-1)[idx]
hdr = np.array([W, H, int(R * 1000), dn[-1]], np.int32)
with open('out/zones1915.bin', 'wb') as fo:
    fo.write(hdr.tobytes()); fo.write(s0.tobytes()); fo.write(ev_t.tobytes()); fo.write(ev_s.tobytes())
json.dump({'day0': days[0], 'about': 'out/zones1915.bin: int32 W,H,R*1000,last day; uint8 state at day 0 (0 Russian, 1 German, 2 Austrian, 3 German or Austrian land, 255 outside); uint16 x3 change times (1/100 day); uint8 x3 new states'}, open('out/zones1915.json', 'w'))
print('written', W, H, 'pixels changing hands', int((ev_t[0] > 0).sum()))
