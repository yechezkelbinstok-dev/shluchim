# Who holds France and the Low Countries, day by day, 8 May - 30 Jun 1940, on the w1940fr map grid (half its resolution). Made from zones1939.py.
# Until 24 June: the Axis area of the owner's "World War II Every Day" video, traced day by day (tools/tracer.py); the video decides
# only where the front runs. Every coast and border is ours (France of the border set S1940-06); the strip where the video's
# Germany overlaps our France before the attack takes the state of the nearest properly traced ground; holes filled, specks
# and slivers gone, edges smoothed. From the armistice (in force 25 June): the occupied zone exactly, north and west of the
# demarcation line (data/history-demarcation-1940.geojson). Output: out/zones1940.bin (0 France, 1 Germany) and a check sheet.
import json, sys, datetime, numpy as np, cv2, scipy.ndimage as nd
from pyproj import Transformer
from shapely.geometry import Polygon
from shapely.ops import unary_union
S = {s['name']: s for s in json.load(open('frames.json'))}['w1940fr']; R = 0.5
T = Transformer.from_crs('EPSG:4326', S['proj'], always_xy=True); xc, yc = T.transform(*S['center']); k = S['k'] / 1000
# the grid reaches PY map pixels above the w1940fr map (to 54 N), so all of the Netherlands and its border with Germany are on
# it; journey.py hands this offset to journey.html (out/zones1940.json 'off')
PY = 660
W, H = int(S['W'] * R), int((S['H'] + PY) * R)
def px(lo, la): x, y = T.transform(np.asarray(lo), np.asarray(la)); return np.stack([(S['W'] / 2 + (x - xc) * k) * R, (S['H'] / 2 - (y - yc) * k + PY) * R], -1)
def raster(polys):
    m = np.zeros((H, W), np.uint8)
    for p in polys:
        rings = [np.round(px(*np.array(r).T)).astype(np.int32) for r in p]
        cv2.fillPoly(m, [rings[0]], 1)
        for h in rings[1:]: cv2.fillPoly(m, [h], 0)
    return m.astype(bool)
FILM = json.load(open('../film/ww2_zone_borders.json'))   # = data/history-ww2-zone-borders.json (setup_workdir.sh puts it there)
FRA = raster([rr for f in FILM['sets']['S1940-06']['f'] if f['n'] == 'France' for rr in f['r']])
# the Low Countries too (the Germans came into France through them): Belgium and Luxembourg from the same border set, the
# Netherlands (unchanged since 1929) from the film's 1929 set
LOW = raster([rr for f in FILM['sets']['S1940-06']['f'] if f['n'] in ('Belgium', 'Luxembourg') for rr in f['r']]
             + [rr for f in json.load(open('../film/film.json'))['sets']['C1929']['f'] if f['n'] == 'Netherlands' for rr in f['r']]) & ~FRA
POL = FRA | LOW                                             # (named POL as in the 1939 script: the ground the zones cover)
km = 1 / (S['k'] * R)                                       # km per grid pixel
disk = lambda r_km: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(r_km / km) + 1,) * 2)
def clean(m, close_km=6, open_km=5, hole_km2=4000):
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, disk(close_km)).astype(bool)
    lab, n = nd.label(~m); sizes = nd.sum(np.ones_like(m), lab, range(1, n + 1))           # fill holes (not the outside)
    for i, sz in enumerate(sizes, 1):
        if sz * km * km < hole_km2 and not (lab == i)[[0, -1], :].any() and not (lab == i)[:, [0, -1]].any(): m[lab == i] = True
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, disk(open_km)).astype(bool)
    return m
axis = json.load(open('../video/axis_france_1940.json'))['days']
days = sorted(d for d in axis if d <= '1940-06-24'); print(len(days), days[0], days[-1])
# the strip where the video's Germany overlaps our France before the attack takes the state of its nearest neighbour
d0 = days[0]; a0 = clean(raster(axis[d0]), open_km=8) & POL; MIS = a0.copy()
_, (iy, ix) = nd.distance_transform_edt(MIS | ~POL, return_indices=True)   # (its nearest traced ground, never the outside)
print('misfit strip on', d0, round(MIS.sum() * km * km), 'km2 of', round(POL.sum() * km * km))
# Germany itself, so the gaps the video's army numbers leave in the German area are closed holes and get filled
GERP = raster([rr for f in FILM['sets']['S1940-06']['f'] if f['n'] in ('Germany', 'Nazi Germany') for rr in f['r']]) & ~POL
# where the video's coast sits off ours a strip can stay 'Allied' long after it fell, so the known dates hold: Luxembourg
# 10 May, the Netherlands 15 May, Belgium 28 May, the Channel coast north of the Somme once Dunkirk fell (4 June)
fl = lambda nm, st_: [rr for f in FILM['sets'][st_]['f'] if f['n'] == nm for rr in f['r']]
FELL = [('1940-05-11', raster(fl('Luxembourg', 'S1940-06'))), ('1940-05-15', raster([rr for f in json.load(open('../film/film.json'))['sets']['C1929']['f'] if f['n'] == 'Netherlands' for rr in f['r']])),
        ('1940-05-29', raster(fl('Belgium', 'S1940-06'))), ('1940-06-05', raster([[[(-6, 50.0), (9, 50.0), (9, 54), (-6, 54)]]]) & FRA)]
ST = []; A0 = None
for d in days:
    a = clean(raster(axis[d]) | GERP, open_km=8, hole_km2=60000) & POL
    a &= cv2.morphologyEx(a.astype(np.uint8), cv2.MORPH_OPEN, disk(6)).astype(bool)   # no thin slivers along the old border
    if A0 is not None: a |= A0                               # the Germans only gain ground in this campaign
    for d_, m_ in FELL:
        if d >= d_: a |= m_ & POL
    A0 = a
    st = np.where(a, 1, 0).astype(np.uint8); st = np.where(MIS, st[iy, ix], st); st[~POL] = 255
    # thin strips of 'French' ground left between the German area and the sea are the video's coast sitting off ours
    if (st == 1).any():
        f0 = st == 0; thin = f0 & ~cv2.morphologyEx(f0.astype(np.uint8), cv2.MORPH_OPEN, disk(14)).astype(bool)
        lab, n = nd.label(thin); near = cv2.dilate((st == 1).astype(np.uint8), disk(4)).astype(bool); sea = cv2.dilate((st == 255).astype(np.uint8), disk(4)).astype(bool)
        if n: hit = np.intersect1d(np.unique(lab[thin & near]), np.unique(lab[thin & sea])); st[np.isin(lab, hit[hit > 0])] = 1
        # and specks of it inside or against the German area (a pocket worth showing, like Lille or Dunkirk, is far bigger)
        lab, n = nd.label(st == 0)
        if n:
            sz = nd.sum(np.ones_like(lab), lab, range(1, n + 1)); near = cv2.dilate((st == 1).astype(np.uint8), disk(3)).astype(bool)
            small = [i + 1 for i in range(n) if sz[i] < 80]; touch = set(np.unique(lab[near & (st == 0)]))
            st[np.isin(lab, [i for i in small if i in touch])] = 1
    # (the share among our own ground only, so the rim along the old border doesn't come out Allied)
    m = cv2.GaussianBlur((st == 1).astype(np.float32), (0, 0), 3 / km) / np.maximum(cv2.GaussianBlur(POL.astype(np.float32), (0, 0), 3 / km), 1e-3)
    out = np.where(m > 0.5, 1, 0).astype(np.uint8); out[~POL] = 255
    # scraps of 'French' ground left inside the German area (thin strips and small bits where the video's lines sat): German.
    # (the video's rivers come out as thin 'French' strips through the German area). What is kept must be at least 16 km
    # across and 500 km2 (the Lille and Dunkirk pockets are bigger); islands off the coast, apart from the German area, stay
    f0 = out == 0; keep = cv2.morphologyEx(f0.astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21))).astype(bool) & f0
    lab, n = nd.label(keep)
    if n: sz = nd.sum(np.ones_like(lab), lab, range(1, n + 1)); keep &= np.r_[False, sz >= 750][lab]
    lab, n = nd.label(f0 & ~keep)
    if n:
        nearG = cv2.dilate((out == 1).astype(np.uint8), disk(3)).astype(bool)
        out[np.isin(lab, np.setdiff1d(np.unique(lab[nearG & (lab > 0)]), [0]))] = 1
    if ST: out[(ST[-1] == 1) & POL] = 1                    # and never back
    ST.append(out)
# from the armistice (in force 25 June 1940): the occupied zone exactly, north and west of the demarcation line
from shapely.geometry import shape as shp, LineString as LS
from shapely.ops import split
line = shp(json.load(open('../film/demarcation_1940.geojson'))['features'][0]['geometry'])
if line.geom_type == 'MultiLineString':
    from shapely.ops import linemerge; line = linemerge(line)
c = list(line.coords); ext = LS([(c[0][0] + (c[0][0] - c[1][0]) * 30, c[0][1] + (c[0][1] - c[1][1]) * 30)] + c + [(c[-1][0] + (c[-1][0] - c[-2][0]) * 30, c[-1][1] + (c[-1][1] - c[-2][1]) * 30)])
fr = unary_union([Polygon(rr[0], rr[1:]).buffer(0) for f in FILM['sets']['S1940-06']['f'] if f['n'] == 'France' for rr in f['r']])
from shapely.geometry import Point
# the occupied pieces: those holding towns that were in the occupied zone, and the Atlantic islands (the line's ends are
# drawn on far beyond it, so the cut can leave odd pieces in the Alps: they stay free)
parts = list(split(fr.buffer(0), ext).geoms)
ANCH = [Point(*q) for q in [(2.352, 48.857), (-0.579, 44.838), (-1.559, 43.483), (-4.486, 48.39), (7.752, 48.573), (3.057, 50.63), (5.041, 47.322), (0.689, 47.394)]]
occ = unary_union([p for p in parts if any(p.contains(q) for q in ANCH) or (p.centroid.x < -1 and p.centroid.y > 43.3 and p.area < 0.2)])
print('armistice pieces', len(parts), 'occupied', round(occ.area, 2), 'of', round(fr.area, 2), 'sq deg')
def polys_of(g): return [[list(q.exterior.coords)] + [list(i.coords) for i in q.interiors] for q in getattr(g, 'geoms', [g]) if q.geom_type == 'Polygon']
OCC = (raster(polys_of(occ)) & FRA) | LOW                  # and all of the Low Countries
print('occupied zone', round(OCC.sum() * km * km), 'km2 of', round(POL.sum() * km * km))
ST = np.stack(ST)
# ---- the moment each pixel changes hands, as in zones1915.py (the owner: no jumping from move to move). The traced days are
# uneven (the video's map moves in steps), so the front does not follow every day: it slides from one position to the next
# a few days on, each pixel at the fraction given by where it lies between the old front and the new one, two such schedules
# half a step apart averaged so the speed never changes at once, then a speed limit so no stretch of ground is taken all at
# once. Germany itself counts as German from the start, so the first advance sets out from the border.
SIDE = {'Germany': 1, 'Nazi Germany': 1}
OUT = np.full((H, W), 255, np.uint8)
for f in FILM['sets']['S1940-06']['f']:
    if f['n'] in SIDE: OUT[raster(f['r'])] = SIDE[f['n']]
GH = ~POL & (OUT == 1)
t0 = datetime.date.fromisoformat(days[0]); dn = [(datetime.date.fromisoformat(d) - t0).days for d in days]
day = lambda d: (datetime.date.fromisoformat(d) - t0).days
iA = len(days) - 1; held = lambda i: (ST[i] == 1) | GH
CH = (ST[0] == 0) & (ST[iA] == 1)                          # taken in the campaign (each once: the Germans only gain ground)
def change_times(targets):
    sel = sorted({min(range(len(days)), key=lambda i: abs(dn[i] - t)) for t in targets} | {0, iA})
    T = np.full((H, W), np.nan, np.float32)
    for i, j in zip(sel, sel[1:]):
        ch = (ST[i] == 0) & (ST[j] == 1)
        if not ch.any(): continue
        d_old = nd.distance_transform_edt(~held(i))            # from ground already German at the start of the step
        d_new = nd.distance_transform_edt(held(j) | ~POL)      # from ground still French at its end
        fr = d_old / np.maximum(d_old + d_new, 1e-3)
        lab, n = nd.label(ch)                                   # a pocket taken in the step fills from its edges inward
        if n:
            near = nd.minimum(d_new, lab, np.arange(1, n + 1)); far = nd.maximum(d_old, lab, np.arange(1, n + 1))
            pk = np.r_[False, np.asarray(near) > 3]; fr = np.where(pk[lab], d_old / np.maximum(np.r_[1, far][lab], 1e-3), fr)
        T[ch] = (dn[i] + fr * (dn[j] - dn[i]))[ch]
    return T
STEP = 4
TT = (change_times(np.arange(0, dn[iA] + 1, STEP)) + change_times(np.r_[0, np.arange(STEP / 2, dn[iA] + 1, STEP)])) / 2
kmr = km * np.cos(np.radians(47))                          # km per grid pixel on the ground in France (the map is Mercator)
VMAX = 50 / kmr                                             # zone px a day (50 km a day)
# pockets (Lille, Dunkirk): ground cut off from the rest of France on some day. The backward pass (from what is still French
# at the end) must not pull them earlier, so they take only the forward limit (they fill from their edges)
POCKET = np.zeros((H, W), bool)
for i in range(len(days)):
    lab, n = nd.label(ST[i] == 0)
    if n > 1: sz = np.bincount(lab.ravel())[1:]; POCKET |= (lab > 0) & (lab != 1 + int(np.argmax(sz)))
POCKET &= CH; print('pocket ground', round(POCKET.sum() * kmr * kmr), 'km2')
C8 = np.array([[1.4142, 1, 1.4142], [1, 1e6, 1], [1.4142, 1, 1.4142]], np.float32)
# the advance may also cross narrow water along the coast (the Gironde, the Loire mouth, to the islands): without this, ground
# beyond an estuary has no path from the Germans and so no speed limit, and turns German out of nowhere
LAND = raster([rr for f in FILM['sets']['S1940-06']['f'] for rr in f['r']]) | POL
BRIDGE = ~LAND & cv2.dilate(POL.astype(np.uint8), disk(15)).astype(bool)
def limited(T0, src, area, v):
    """earliest times >= T0 over area, spreading from src no faster than v px a day (also across BRIDGE water)"""
    dom = area | (BRIDGE & ~src)
    lab, _ = nd.label(dom | src, structure=np.ones((3, 3)))
    ok = np.zeros(lab.max() + 1, bool); ok[np.unique(lab[src])] = True; ok[0] = False
    reach = dom & ok[lab]; T0 = np.where(area, T0, 0).astype(np.float32)
    D = np.full((H, W), np.inf, np.float32); D[src] = 0; D[reach] = T0[reach]
    st_ = C8 / v
    for it in range(40000):
        E = np.maximum(T0, nd.grey_erosion(D, structure=-st_))
        dif = float((E[reach] - D[reach]).max()); D[reach] = E[reach]
        if dif < 1e-3: break
    return D, reach & area
def speed_limit(T2):
    T2 = np.where(CH, T2, 0).astype(np.float32)
    D1, r1 = limited(T2, held(0) & ~CH, CH, VMAX)
    D2, r2 = limited(np.float32(dn[iA]) - T2, (ST[iA] == 0) & POL, CH & ~POCKET, VMAX); D2 = dn[iA] - D2
    with np.errstate(invalid='ignore'): TL = np.where(r1 & r2, (D1 + D2) / 2, np.where(r1, D1, np.where(r2, D2, T2)))
    TL, _ = limited(np.where(CH, TL, 0).astype(np.float32), held(0) & ~CH, CH, VMAX)
    return np.where(CH, np.clip(TL, 0.01, None), 0).astype(np.float32)
import time; t_ = time.time(); TL = speed_limit(TT); print('speed limit', round(time.time() - t_), 's')
def pace(T):                                                # ground taken in each half day, in thousand km2
    h = np.histogram(T[CH], bins=np.arange(0, dn[iA] + 0.51, 0.5))[0] * kmr * kmr / 1000; return ' '.join(f'{v:.0f}' for v in h)
print('taken per half day, traced:  ', pace(np.where(CH, TT, 0))); print('taken per half day, smoothed:', pace(TL))
# the days the towns fell. The trace is a day or two late in places (the video's map lags), so the times are bent to match,
# smoothly over about 60 km round each town (Gaussian weights solved to hit each date), then the speed limit again, until every
# town is within half a day. Sources (Wikipedia, "Battle of France", "Battle of the Netherlands", "Battle of Belgium",
# "Siege of Lille (1940)", "Battle of Dunkirk"): Rotterdam 14 May, Brussels 17 May, Antwerp 18 May, the coast at Noyelles by
# Abbeville 20 May, Lille 31 May, Dunkirk 4 June, Paris 14 June.
FELL = [('Rotterdam', 4.48, 51.92, '1940-05-14'), ('Brussels', 4.352, 50.847, '1940-05-17'), ('Antwerp', 4.40, 51.22, '1940-05-18'),
        ('Noyelles', 1.71, 50.18, '1940-05-20'), ('Lille', 3.057, 50.63, '1940-05-31'), ('Dunkirk', 2.38, 51.03, '1940-06-04'), ('Paris', 2.352, 48.857, '1940-06-14')]
AXY = np.array([px(lo, la) for _, lo, la, _ in FELL]); ADAY = np.array([day(d) for *_, d in FELL], float)
SIG = 60 / kmr; yy, xx = np.mgrid[0:H, 0:W]
G = [np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * SIG ** 2)).astype(np.float32) for x, y in AXY]
PHI = np.array([[g[int(round(y)), int(round(x))] for x, y in AXY] for g in G]).T
def at(T, x, y):
    x, y = int(round(x)), int(round(y)); w = T[y - 3:y + 4, x - 3:x + 4][CH[y - 3:y + 4, x - 3:x + 4]]; return float(np.median(w)) if w.size else float('nan')
print('  traced, days off:', ' '.join(f'{n}:{at(np.where(CH, TT, np.nan), x, y) - d:+.1f}' for (n, *_), (x, y), d in zip(FELL, AXY, ADAY)))
base = np.where(CH, TL, 0).astype(np.float32); fade = np.clip(np.minimum(base, dn[iA] - base) / 4, 0, 1); want = np.zeros(len(FELL))
for rnd in range(6):
    c = np.linalg.solve(PHI, want); bend = sum(ci * g for ci, g in zip(c, G))
    TB = speed_limit(np.where(CH, np.clip(base + bend * fade, 0.01, dn[iA]), 0).astype(np.float32))
    err = ADAY - np.array([at(TB, x, y) for x, y in AXY])
    print('  towns, days off after round', rnd + 1, ' '.join(f'{n}:{e:+.1f}' for (n, *_), e in zip(FELL, err)))
    if np.abs(err).max() < 0.5: break
    want = want + err
TL = TB
# ground the trace has German by 24 June that the Germans could not have reached by then at this pace (the video jumps them
# down the coast south of the Gironde; they got there only after the armistice, at Hendaye on 27 June): still French on the
# 24th, it is taken in the advance after the armistice, carrying on from where the front is
LEFT = CH & (TL > dn[iA]); print('left for after the armistice', round(LEFT.sum() * kmr * kmr), 'km2')
CH = CH & ~LEFT; TL = np.where(CH, TL, 0).astype(np.float32); print('taken per half day, final:   ', pace(TL))
# ---- after the armistice (in force 25 June 1940; worked out, not recorded day by day):
# the Germans move on into the rest of the occupied zone (down the Atlantic coast to Spain) at a steady pace from 25 June;
# the ground they held beyond the demarcation line they give up, the far edge first, back to the line by early July; and the
# rest of France, under the Vichy government, takes the lighter German colour from 26 June (journey.html fades it in).
ARM, VICHY = day('1940-06-25'), day('1940-06-26')
stA = ST[iA].copy(); stA[LEFT] = 0; X1 = OCC & POL & (stA == 0); X2 = POL & ~OCC & (stA == 1); X3 = POL & ~OCC & (stA == 0)
T1, r1 = limited(np.where(LEFT, dn[iA], ARM).astype(np.float32), (stA == 1) | GH, X1, 80 / kmr)
# each piece of ground given up goes from its far edge back to the line at 25 km a day; a piece not on the line (the video's
# Axis area also holds the Italians' few km by Menton) simply turns Vichy on 26 June
dl = nd.distance_transform_edt(~OCC); T2_ = np.full((H, W), VICHY, np.float32); lab, n = nd.label(X2, structure=np.ones((3, 3)))
onl = cv2.dilate(OCC.astype(np.uint8), disk(3)).astype(bool)
for i in range(1, n + 1):
    m_ = lab == i
    if (m_ & onl).any(): T2_[m_] = VICHY + (dl[m_].max() - dl[m_]) / (25 / kmr); print('  piece given up', round(m_.sum() * kmr * kmr), 'km2 over', round(float(T2_[m_].max()) - VICHY, 1), 'days')
print('Atlantic coast taken by day', round(float(T1[r1].max()) - ARM, 1) if r1.any() else '-', 'after 25 June')
N = H * W; s0 = ST[0].copy(); s0[GH] = 1; s0 = s0.reshape(-1)
ev_t = np.zeros((3, N), np.uint16); ev_s = np.full((3, N), 255, np.uint8)
def put(mask, T, v):
    idx = np.flatnonzero(mask.reshape(-1)); k_ = (ev_s[:, idx] != 255).sum(0); tt = np.maximum(1, np.round(T.reshape(-1)[idx] * 100)).astype(np.uint16)
    ev_t[k_, idx] = tt; ev_s[k_, idx] = v
put(CH, TL, 1); put(X1 & r1, T1, 1); put(X2, np.asarray(T2_, np.float32), 2); put(X3, np.full((H, W), VICHY, np.float32), 2)
LAST = int(np.ceil(max(float(TL[CH].max()), float(T1[r1].max()) if r1.any() else 0, float(np.max(T2_[X2])) if X2.any() else 0, VICHY))) + 1
hdr = np.array([W, H, int(R * 1000), LAST], np.int32)
with open('out/zones1940.bin', 'wb') as fo:
    fo.write(hdr.tobytes()); fo.write(s0.tobytes()); fo.write(ev_t.tobytes()); fo.write(ev_s.tobytes())
json.dump({'day0': days[0], 'off': [0, -PY], 'about': 'off: top left of the grid in w1940fr map pixels. out/zones1940.bin: int32 W,H,R*1000,last day; uint8 state at day 0 (0 France, 1 Germany (Germany itself too), 2 Vichy France, 255 outside); uint16 x3 change times (1/100 day); uint8 x3 new states'}, open('out/zones1940.json', 'w'))
print('written', W, H, 'last day', LAST)
# check sheet: the clip's own states (the final times) on a dozen days, with towns
def state_at(d):
    T_ = int(round(day(d) * 100)); st = s0.copy()
    for k_ in range(3):
        m_ = (ev_t[k_] > 0) & (ev_t[k_] <= T_); st[m_] = ev_s[k_][m_]
    return st.reshape(H, W)
COL = {0: (215, 170, 120), 1: (140, 140, 140), 2: (190, 190, 200)}
tiles = []
for d in ('1940-05-10', '1940-05-13', '1940-05-16', '1940-05-19', '1940-05-22', '1940-05-26', '1940-05-30', '1940-06-04', '1940-06-08', '1940-06-11',
          '1940-06-14', '1940-06-17', '1940-06-20', '1940-06-24', '1940-06-26', '1940-06-28', '1940-07-01', '1940-07-05', '1940-07-10', '1940-07-20'):
    st = state_at(d); im = np.zeros((H, W, 3), np.uint8) + 235
    for v, c in COL.items(): im[st == v] = c
    e = cv2.Canny((st.astype(np.int16) * 60 % 255).astype(np.uint8), 10, 30) > 0; im[e] = (20, 20, 20)
    for nm, lo, la in [('Paris', 2.352, 48.857), ('Brussels', 4.352, 50.847), ('Amsterdam', 4.90, 52.37), ('Vichy', 3.426, 46.128), ('Lyon', 4.835, 45.764),
                       ('Bordeaux', -0.579, 44.838), ('Dunkirk', 2.38, 51.03), ('Sedan', 4.94, 49.70), ('Nice', 7.262, 43.71), ('Brest', -4.49, 48.39)]:
        x, y = px(lo, la).astype(int); cv2.circle(im, (x, y), 4, (0, 0, 0), -1); cv2.putText(im, nm, (x + 5, y - 4), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)
    cv2.putText(im, d, (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 0, 0), 2); tiles.append(cv2.resize(im, (W // 3, H // 3)))
cv2.imwrite('out/zones1940_check.jpg', np.vstack([np.hstack(tiles[i:i + 5]) for i in range(0, len(tiles), 5)]), [cv2.IMWRITE_JPEG_QUALITY, 75])
