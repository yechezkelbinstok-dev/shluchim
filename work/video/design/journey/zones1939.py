# Who holds each part of pre-war Poland, day by day, 31 Aug - 8 Oct 1939, on the w1939pl map grid (half its resolution).
# From the owner's "World War II Every Day" video: Poland's own area (its blue) and the Soviet area (its brown) are traced
# (tools/tracer.py); the video decides only where the front runs. Every coast and border is ours: the area is our Poland of
# 31 Aug 1939 (border set S1939-09), and where the video's borders sit a little off ours, the strip in between takes the state of
# the nearest properly traced ground. Holes left by the video's numbers and labels are filled; specks and thin slivers go; the
# edges are smoothed. Germany holds whatever Poland and the Soviets do not. Output: out/zones1939.npz (state per day: 0 Poland,
# 1 Germany, 2 Soviet Union) and a check sheet.
import json, sys, datetime, numpy as np, cv2, scipy.ndimage as nd
from pyproj import Transformer
from shapely.geometry import Polygon
from shapely.ops import unary_union
S = {s['name']: s for s in json.load(open('frames.json'))}['w1939pl']; R = 0.5
T = Transformer.from_crs('EPSG:4326', S['proj'], always_xy=True); xc, yc = T.transform(*S['center']); k = S['k'] / 1000
# the grid reaches PX map pixels past the w1939pl map's east edge and PB past its foot, so all of Poland is on it (its north-east
# corner by Latvia, to 28.4 E, and its south tip on the Dniester); same top left, so journey.html needs no offset
PX, PB = 400, 200
W, H = int((S['W'] + PX) * R), int((S['H'] + PB) * R)
def px(lo, la): x, y = T.transform(np.asarray(lo), np.asarray(la)); return np.stack([(S['W'] / 2 + (x - xc) * k) * R, (S['H'] / 2 - (y - yc) * k) * R], -1)
def raster(polys):
    m = np.zeros((H, W), np.uint8)
    for p in polys:
        rings = [np.round(px(*np.array(r).T)).astype(np.int32) for r in p]
        cv2.fillPoly(m, [rings[0]], 1)
        for h in rings[1:]: cv2.fillPoly(m, [h], 0)
    return m.astype(bool)
FILM = json.load(open('../film/ww2_zone_borders.json'))   # = data/history-ww2-zone-borders.json (setup_workdir.sh puts it there)
POL = raster([rr for f in FILM['sets']['S1939-09']['f'] if f['n'] == 'Poland' for rr in f['r']])
km = 1 / (S['k'] * R)                                       # km per grid pixel
disk = lambda r_km: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(r_km / km) + 1,) * 2)
def clean(m, close_km=6, open_km=5, hole_km2=4000):
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, disk(close_km)).astype(bool)
    lab, n = nd.label(~m); sizes = nd.sum(np.ones_like(m), lab, range(1, n + 1))           # fill holes (not the outside)
    for i, sz in enumerate(sizes, 1):
        if sz * km * km < hole_km2 and not (lab == i)[[0, -1], :].any() and not (lab == i)[:, [0, -1]].any(): m[lab == i] = True
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, disk(open_km)).astype(bool)
    return m
pol = json.load(open('../video/pol_poland_1939.json'))['days']; sov = json.load(open('../video/sov_poland_1939.json'))['days']
# once the last Polish pocket falls the video has no blue at all, so those days count as empty (a day missing in between is skipped)
last = max(pol); days = sorted(d for d in sov if d in pol or d > last); print(len(days), days[0], days[-1], 'last Polish pocket', last)
# a day caught in one of the video's flashes (the map goes pale for a moment when something happens, so its blue is lost)
# shows far less Poland than the days either side: such days are left out
sh = {d: (raster(pol[d]) & POL).sum() / POL.sum() if d in pol else 0.0 for d in days}
bad = [d for i, d in enumerate(days) if 0 < i < len(days) - 1 and sh[days[i - 1]] > 0.05 and sh[d] < 0.6 * min(sh[days[i - 1]], sh[days[i + 1]])]
days = [d for d in days if d not in bad]; print('flash days left out:', bad)
# the strip where the video's Poland misses ours on the last day before the war: it takes the state of its nearest neighbour
d0 = days[0]; b0 = clean(raster(pol[d0])) & POL; MIS = POL & ~b0
_, (iy, ix) = nd.distance_transform_edt(MIS | ~POL, return_indices=True)   # (its nearest traced ground, never the outside)
print('misfit strip on', d0, round(MIS.sum() * km * km), 'km2 of', round(POL.sum() * km * km))
# the Soviet Union itself, so the gaps the video's big army numbers leave in the Soviet area (on its own side of the border)
# are closed holes and get filled
USSR = raster([rr for f in FILM['sets']['S1939-09']['f'] if f['n'] in ('Soviet Union', 'Union of Soviet Socialist Republics') for rr in f['r']]) & ~POL
GER = raster([rr for f in FILM['sets']['S1939-09']['f'] if f['n'] in ('Germany', 'Nazi Germany', 'Danzig', 'Slovakia', 'Protectorate of Bohemia and Moravia') for rr in f['r']]) & ~POL
# the neighbours in the north and east that were not at war with Poland (the Soviet Union only from 17 Sep)
NEU = raster([rr for f in FILM['sets']['S1939-09']['f'] if f['n'] in ('Lithuania', 'Latvia') for rr in f['r']]) & ~POL | USSR
# (the grid's east edge, past the Soviet border, counts as the Soviet side)
EDGE = np.zeros_like(POL); EDGE[:, -1] = True; NEU |= EDGE
# the sieges, held to the day they ended (the trace's pockets sit a little off the towns, or vanish early): Warsaw to its
# surrender on 28 Sep, Modlin to the 29th, Lwow (Lemberg) to 22 Sep, when it gave itself up to the Soviets (Wikipedia, "Siege
# of Warsaw (1939)", "Battle of Modlin", "Battle of Lwow (1939)"). Each is a circle round the town, Polish until that day
HOLD = [('Warsaw', 21.012, 52.23, 10, '1939-09-28'), ('Modlin', 20.70, 52.43, 6, '1939-09-29'), ('Lemberg', 24.03, 49.84, 8, '1939-09-22')]
kmr0 = km * np.cos(np.radians(52)); YY, XX = np.mgrid[0:H, 0:W]
HM = [(np.hypot(XX - px(lo, la)[0], YY - px(lo, la)[1]) <= r / kmr0) & POL for _, lo, la, r, _ in HOLD]
ST = []; P0 = S0 = G0 = None
for d in days:
    b = clean(raster(pol.get(d, [])), open_km=3, hole_km2=30000) & POL
    s = clean(raster(sov[d]) | USSR, open_km=8, hole_km2=60000) & POL & ~b
    if d < '1939-09-17': s[:] = False                         # (the Soviets crossed on the 17th: no Soviet ground before)
    st = np.where(b, 0, np.where(s, 2, 1)).astype(np.uint8); st[~POL] = 255
    st = np.where(MIS, st[iy, ix], st); st[~POL] = 255
    # ground that is neither Polish nor Soviet in the trace is German only where it joins the Germans' side (Germany itself,
    # or ground they held the day before): a patch cut off from it is a gap in the trace (labels, the video's pale edges),
    # and goes to whichever of the Poles and the Soviets is nearer
    X = st == 1; lab, n = nd.label(X)
    if n:
        side = GER | (G0 if G0 is not None else False); near = cv2.dilate(side.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
        hit = np.unique(lab[near & X]); iso = X & ~np.isin(lab, hit[hit > 0])
        # and no further than a day's march (about 60 km a day) from where the Germans were: the video's noise along the
        # far borders, where its edge sits off ours, is no German gain
        if G0 is not None:
            gap = (datetime.date.fromisoformat(d) - datetime.date.fromisoformat(dprev)).days
            iso |= X & (nd.distance_transform_edt(~(G0 | GER)) * km > 60 * gap)
        if iso.any():
            if d < '1939-09-17' or not (st == 0).any(): st[iso] = 0 if d < '1939-09-17' else 2
            else:
                dP = nd.distance_transform_edt(st != 0); dS = nd.distance_transform_edt(~((st == 2) | USSR | EDGE))
                st[iso & (dP <= dS)] = 0; st[iso & (dP > dS)] = 2
    # Poland only loses ground in this campaign and the Soviets only gain it (the Germans hand land east of the agreed line
    # over to them), so a day's trace can't undo the day before
    P, S_ = st == 0, st == 2
    if P0 is not None:
        P &= P0; S_ = (S_ | S0) & ~P
        # ground the Poles have just lost shows pale in the video for a while (neither blue nor brown): it goes to whichever
        # occupier is nearer (the Soviets only from 17 Sep, when they crossed)
        lost = P0 & ~P & ~S_
        if lost.any():
            dG = nd.distance_transform_edt(~((~P0 & ~S0 & POL) | GER))
            if d >= '1939-09-17':
                dS = nd.distance_transform_edt(~(S_ | USSR | EDGE)); S_ |= lost & (dS < dG)
            else:
                # the video is a day ahead along the eastern border (on the 16th its east is already pale): ground lost
                # nearer Lithuania, Latvia or the Soviet Union than the Germans stays Polish until the Soviets cross
                P |= lost & (nd.distance_transform_edt(~NEU) < dG)
        # a thin German rim left between the Soviet area and Lithuania (or the old Soviet border) goes to the Soviets: a
        # German band less than about 30 km wide that lies nearer the Soviets than the Germans' own wide ground
        if d >= '1939-09-17':
            G = POL & ~P & ~S_; core = cv2.morphologyEx(G.astype(np.uint8), cv2.MORPH_OPEN, disk(15)).astype(bool) | GER
            S_ |= G & (nd.distance_transform_edt(~(S_ | USSR | EDGE)) < nd.distance_transform_edt(~core))
    for (_, _, _, _, until), hm in zip(HOLD, HM):
        if d < until: P |= hm; S_ &= ~hm
    P0, S0, G0, dprev = P, S_, POL & ~P & ~S_, d; st = np.where(P, 0, np.where(S_, 2, 1)).astype(np.uint8); st[~POL] = 255
    # smooth each side's edge a little (a majority vote over about 6 km), keep pockets
    out = st.copy()
    for v in (0, 1, 2):
        m = cv2.GaussianBlur((st == v).astype(np.float32), (0, 0), 3 / km)
        if v == 0: best = m; out[:] = 0
        else: out[m > best] = v; best = np.maximum(best, m)
    out[~POL] = 255; ST.append(out)
ST = np.stack(ST); np.savez_compressed('out/zones1939.npz', days=np.array(days), st=ST, W=W, H=H, R=R)
# ---- the moment each piece of ground changes hands, as in zones1915.py and zones1940.py (the owner: never jumping from move
# to move). The traced days are uneven, so the front does not follow every day: it slides from one position to the next a
# few days on, each pixel at the fraction given by where it lies between the old front and the new one, two such schedules
# half a step apart averaged so the speed never changes at once, then a speed limit so no stretch is taken all at once.
# Each pixel is lost by the Poles once (to the Germans or the Soviets); ground the Germans hand over to the Soviets changes
# again, sliding the same way. Outside Poland the neighbours count as their own side, so the first advance sets out from the
# border it crossed: Germany (with East Prussia, Danzig and Slovakia) from the start, the Soviet Union from the crossing.
SIDE = {'Germany': 1, 'Nazi Germany': 1, 'Danzig': 1, 'Slovakia': 1, 'Protectorate of Bohemia and Moravia': 1, 'Soviet Union': 2, 'Union of Soviet Socialist Republics': 2}
OUT = np.full((H, W), 255, np.uint8)
for f in FILM['sets']['S1939-09']['f']:
    if f['n'] in SIDE: OUT[raster(f['r'])] = SIDE[f['n']]
t0 = datetime.date.fromisoformat(days[0]); dn = [(datetime.date.fromisoformat(d) - t0).days for d in days]
day = lambda d: (datetime.date.fromisoformat(d) - t0).days
kmr = km * np.cos(np.radians(52))                          # km per grid pixel on the ground in Poland (the map is Mercator)
GH, SH = ~POL & (OUT == 1), (~POL & (OUT == 2)) | EDGE
L = len(days) - 1; D17 = day('1939-09-17')
must = {days.index(d) for d in ('1939-09-16', '1939-09-17') if d in days}
def grow_times(M, seed, targets):
    """the time each pixel joins M (a list of masks, one a day, only growing), sliding from day to day"""
    sel = sorted({min(range(len(days)), key=lambda i: abs(dn[i] - t)) for t in targets} | {0, L} | must)
    T = np.full((H, W), np.nan, np.float32)
    for i, j in zip(sel, sel[1:]):
        ch = M[j] & ~M[i]
        if not ch.any(): continue
        d_old = nd.distance_transform_edt(~(M[i] | seed(i)))   # from ground already in M at the start of the step
        d_new = nd.distance_transform_edt(M[j] | ~POL)         # from ground not yet in M at its end
        fr = d_old / np.maximum(d_old + d_new, 1e-3)
        lab, n = nd.label(ch)                                   # a pocket taken in the step fills from its edges inward
        if n:
            near = nd.minimum(d_new, lab, np.arange(1, n + 1)); far = nd.maximum(d_old, lab, np.arange(1, n + 1))
            pk = np.r_[False, np.asarray(near) > 3]; fr = np.where(pk[lab], d_old / np.maximum(np.r_[1, far][lab], 1e-3), fr)
        T[ch] = (dn[i] + fr * (dn[j] - dn[i]))[ch]
    return T
STEP = 4
def stepped(M, seed):
    return (grow_times(M, seed, np.arange(0, dn[L] + 1, STEP)) + grow_times(M, seed, np.r_[0, np.arange(STEP / 2, dn[L] + 1, STEP)])) / 2
LOST = [POL & (ST[i] != 0) for i in range(len(days))]
SOV = [POL & (ST[i] == 2) for i in range(len(days))]
TLo = stepped(LOST, lambda i: GH | (SH if dn[i] >= D17 else False))
TSo = stepped(SOV, lambda i: SH if dn[i] >= D17 else np.zeros_like(POL))
# (a siege holds to its last day, then the circle closes from its edge inward over half a day)
for (_, _, _, _, until), hm in zip(HOLD, HM):
    de = nd.distance_transform_edt(hm); TLo = np.where(hm, np.fmax(np.nan_to_num(TLo, nan=0), day(until) + 0.5 * de / max(de.max(), 1)), TLo)
first = np.zeros((H, W), np.uint8)                          # who takes each pixel from the Poles
for i in range(len(days) - 1, -1, -1): first = np.where(LOST[i], ST[i], first)
C8 = np.array([[1.4142, 1, 1.4142], [1, 1e6, 1], [1.4142, 1, 1.4142]], np.float32)
def limited(T0, src, t_src, area, v):
    """earliest times >= T0 over area, spreading from src (at t_src) no faster than v px a day"""
    lab, _ = nd.label(area | src, structure=np.ones((3, 3)))
    ok = np.zeros(lab.max() + 1, bool); ok[np.unique(lab[src])] = True; ok[0] = False
    reach = area & ok[lab]
    D = np.full((H, W), np.inf, np.float32); D[src] = t_src; D[reach] = T0[reach]
    for it in range(40000):
        E = np.maximum(T0, nd.grey_erosion(D, structure=-C8 / v))
        dif = float((E[reach] - D[reach]).max()); D[reach] = E[reach]
        if dif < 1e-3: break
    return np.where(reach, D, T0)
CHG, CHS = LOST[L] & ~LOST[0] & (first == 1), LOST[L] & ~LOST[0] & (first == 2)
# the Germans from the border at up to 60 km a day; the Soviets from their border, from the crossing (before dawn on the
# 17th) at up to 80 km a day: the trace's first Soviet day is the 17th's evening, so their first day's ground is spread over it
# the days towns fell to the Germans, where the trace is a day or two off: the times bent to match, smoothly over about 50 km
# round each (Gaussian weights solved to hit each date), then the speed limit, until each is within half a day (Wikipedia:
# Krakow 6 Sep, Lodz 8 Sep, Lublin 18 Sep). The sieges above keep their own days
FELL = [('Krakow', 19.945, 50.065, '1939-09-06'), ('Lodz', 19.457, 51.759, '1939-09-08'), ('Lublin', 22.568, 51.247, '1939-09-18')]
AXY = np.array([px(lo, la) for _, lo, la, _ in FELL]); ADAY = np.array([day(d) for *_, d in FELL], float)
SIG = 50 / kmr; G_ = [np.exp(-((XX - x) ** 2 + (YY - y) ** 2) / (2 * SIG ** 2)).astype(np.float32) for x, y in AXY]
PHI = np.array([[g[int(round(y)), int(round(x))] for x, y in AXY] for g in G_]).T
def at0(T, x, y):
    x, y = int(round(x)), int(round(y)); w = T[y - 3:y + 4, x - 3:x + 4]; w = w[np.isfinite(w) & (w > 0)]; return float(np.median(w)) if w.size else float('nan')
base = np.where(CHG, np.nan_to_num(TLo), 0).astype(np.float32); want = np.zeros(len(FELL)); HOLDM = np.any(HM, 0)
for rnd in range(6):
    c = np.linalg.solve(PHI, want); bend = sum(ci * g for ci, g in zip(c, G_)) * ~HOLDM
    TG = limited(np.where(CHG, np.clip(base + bend, 0.01, dn[L]), 0).astype(np.float32), GH | (LOST[0] & ~CHG & ~CHS), 0.0, CHG, 60 / kmr)
    err = ADAY - np.array([at0(np.where(CHG, TG, np.nan), x, y) for x, y in AXY])
    print('  towns, days off after round', rnd + 1, ' '.join(f'{n}:{e:+.1f}' for (n, *_), e in zip(FELL, err)))
    if np.abs(err).max() < 0.5: break
    want = want + err
TS = limited(np.where(CHS, np.maximum(TLo, D17 + 0.2), 0).astype(np.float32), SH, D17 + 0.2, CHS, 80 / kmr)
# ground the Germans hand over to the Soviets: after they took it, sliding as the trace has it
HO = (first == 1) & SOV[L] & ~SOV[0]
TH = np.maximum(np.nan_to_num(TSo, nan=dn[L]), np.where(CHG, TG, 0) + 0.3)
def pace(T, m):                                             # ground changing hands in each half day, thousand km2
    h = np.histogram(T[m], bins=np.arange(0, dn[L] + 0.51, 0.5))[0] * kmr * kmr / 1000; return ' '.join(f'{v:.0f}' for v in h)
print('lost per half day, traced: ', pace(np.nan_to_num(TLo), LOST[L] & ~LOST[0]))
print('lost per half day, final:  ', pace(np.where(CHG, TG, TS), CHG | CHS))
def at(T, lo, la):
    x, y = px(lo, la).astype(int); w = T[y - 3:y + 4, x - 3:x + 4]; w = w[np.isfinite(w) & (w > 0)]; return float(np.median(w)) if w.size else float('nan')
for nm, lo, la in [('Krakow', 19.945, 50.065), ('Lodz', 19.457, 51.759), ('Warsaw', 21.012, 52.23), ('Brisk', 23.686, 52.098), ('Bialystok', 23.162, 53.133), ('Lemberg', 24.03, 49.84), ('Vilna', 25.279, 54.687)]:
    tl = at(np.where(CHG, TG, np.where(CHS, TS, np.nan)), lo, la); th = at(np.where(HO, TH, np.nan), lo, la)
    print(f'  {nm}: lost {t0 + datetime.timedelta(days=tl) if tl == tl else "-"}' + (f', to the Soviets {t0 + datetime.timedelta(days=th)}' if th == th else ''))
N = H * W; s0 = ST[0].copy(); s0[GH] = 1; s0 = s0.reshape(-1)
ev_t = np.zeros((3, N), np.uint16); ev_s = np.full((3, N), 255, np.uint8)
def put(mask, T, v):
    idx = np.flatnonzero(mask.reshape(-1)); k_ = (ev_s[:, idx] != 255).sum(0); tt = np.maximum(1, np.round(T.reshape(-1)[idx] * 100)).astype(np.uint16)
    ev_t[k_, idx] = tt; ev_s[k_, idx] = v
put(CHG, TG, 1); put(CHS, TS, 2); put(HO, TH, 2)
# (ground German from the start in the trace, then the Soviets': the misfit strip along the east has none, but just in case)
X = (ST[0] == 1) & POL & SOV[L]; put(X & ~HO, np.where(X, np.nan_to_num(TSo, nan=dn[L]), 0), 2)
# the Soviet Union itself is the Soviets' on the grid from the crossing, so the front runs along its whole border
hs = SH.reshape(-1); ev_t[0, hs] = int(round((D17 + 0.2) * 100)); ev_s[0, hs] = 2
hdr = np.array([W, H, int(R * 1000), dn[-1]], np.int32)
with open('out/zones1939.bin', 'wb') as fo:
    fo.write(hdr.tobytes()); fo.write(s0.tobytes()); fo.write(ev_t.tobytes()); fo.write(ev_s.tobytes())
json.dump({'day0': days[0], 'about': 'out/zones1939.bin: int32 W,H,R*1000,last day; uint8 state at day 0 (0 Poland, 1 Germany, 2 Soviet, 255 outside; Germany itself 1, the Soviet Union 2 from the crossing); uint16 x3 change times (1/100 day); uint8 x3 new states'}, open('out/zones1939.json', 'w'))
print('written', W, H, 'day0', days[0])
# check sheet: the clip's own states (the final times)
def state_at(d, hour=12):
    T_ = int(round((day(d) + hour / 24) * 100)); st = s0.copy()
    for k_ in range(3):
        m_ = (ev_t[k_] > 0) & (ev_t[k_] <= T_); st[m_] = ev_s[k_][m_]
    return st.reshape(H, W)
tiles = []
for d in ('1939-09-02', '1939-09-04', '1939-09-06', '1939-09-08', '1939-09-10', '1939-09-12', '1939-09-14', '1939-09-16', '1939-09-17', '1939-09-18',
          '1939-09-20', '1939-09-22', '1939-09-24', '1939-09-26', '1939-09-28', '1939-09-30', '1939-10-02', '1939-10-04', '1939-10-06', '1939-10-08'):
    st = state_at(d); im = np.zeros((H, W, 3), np.uint8) + 235
    for v, c in {0: (215, 170, 120), 1: (140, 140, 140), 2: (80, 150, 90)}.items(): im[st == v] = c
    for nm, lo, la in [('Warsaw', 21.012, 52.23), ('Krakow', 19.945, 50.065), ('Lodz', 19.457, 51.759), ('Brisk', 23.686, 52.098), ('Lemberg', 24.03, 49.84), ('Bialystok', 23.162, 53.133), ('Vilna', 25.279, 54.687)]:
        x, y = px(lo, la).astype(int); cv2.circle(im, (x, y), 4, (0, 0, 0), -1); cv2.putText(im, nm, (x + 5, y - 4), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)
    cv2.putText(im, d + ' noon', (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 0, 0), 2); tiles.append(cv2.resize(im, (W // 3, H // 3)))
cv2.imwrite('out/zones1939_check.jpg', np.vstack([np.hstack(tiles[i:i + 5]) for i in range(0, len(tiles), 5)]), [cv2.IMWRITE_JPEG_QUALITY, 75])
