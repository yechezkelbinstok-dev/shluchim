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
    P0, S0, G0, dprev = P, S_, POL & ~P & ~S_, d; st = np.where(P, 0, np.where(S_, 2, 1)).astype(np.uint8); st[~POL] = 255
    # smooth each side's edge a little (a majority vote over about 6 km), keep pockets
    out = st.copy()
    for v in (0, 1, 2):
        m = cv2.GaussianBlur((st == v).astype(np.float32), (0, 0), 3 / km)
        if v == 0: best = m; out[:] = 0
        else: out[m > best] = v; best = np.maximum(best, m)
    out[~POL] = 255; ST.append(out)
ST = np.stack(ST); np.savez_compressed('out/zones1939.npz', days=np.array(days), st=ST, W=W, H=H, R=R)
# check sheet: a dozen days, our coast and borders, towns
land = np.zeros((H, W, 3), np.uint8) + 235
COL = {0: (215, 170, 120), 1: (140, 140, 140), 2: (80, 90, 190)}
show = [d for d in days if d in ('1939-09-01', '1939-09-03', '1939-09-05', '1939-09-07', '1939-09-09', '1939-09-11', '1939-09-13', '1939-09-15', '1939-09-17', '1939-09-19', '1939-09-22', '1939-09-25', '1939-09-28', '1939-10-02', '1939-10-06')]
tiles = []
for d in show:
    st = ST[days.index(d)]; im = land.copy()
    for v, c in COL.items(): im[st == v] = c
    e = cv2.Canny((st.astype(np.int16) * 60 % 255).astype(np.uint8), 10, 30) > 0; im[e] = (20, 20, 20)
    for nm, lo, la in [('Varsha', 21.012, 52.23), ('Krakow', 19.945, 50.065), ('Lodz', 19.457, 51.759), ('Brisk', 23.686, 52.098), ('Lemberg', 24.03, 49.84), ('Lublin', 22.568, 51.247), ('Bialystok', 23.162, 53.133), ('Vilna', 25.279, 54.687), ('Gdynia', 18.53, 54.52), ('Kutno', 19.36, 52.23)]:
        x, y = px(lo, la).astype(int); cv2.circle(im, (x, y), 4, (0, 0, 0), -1); cv2.putText(im, nm, (x + 5, y - 4), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)
    cv2.putText(im, d, (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 0, 0), 2); tiles.append(cv2.resize(im, (W // 2, H // 2)))
while len(tiles) % 5: tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite('out/zones1939_check.jpg', np.vstack([np.hstack(tiles[i:i + 5]) for i in range(0, len(tiles), 5)]), [cv2.IMWRITE_JPEG_QUALITY, 75])

# ---- the moment each piece of ground changes hands: between two days, a pixel that changes from state a to b does so at
# the fraction of the day given by where it lies between the old edge of b and the new edge of a (so the front slides
# smoothly from one day's line to the next, like the 1812 clip). Outside Poland the neighbours count as their own side
# (Germany, Danzig, East Prussia and Slovakia with the Germans, the Soviet Union with the Soviets), so the first day's advance
# starts from the border it crossed.
SIDE = {'Germany': 1, 'Nazi Germany': 1, 'Danzig': 1, 'Slovakia': 1, 'Protectorate of Bohemia and Moravia': 1, 'Soviet Union': 2, 'Union of Soviet Socialist Republics': 2}
OUT = np.full((H, W), 255, np.uint8)
for f in FILM['sets']['S1939-09']['f']:
    if f['n'] in SIDE: OUT[raster(f['r'])] = SIDE[f['n']]
t0 = datetime.date.fromisoformat(days[0]); dn = [(datetime.date.fromisoformat(d) - t0).days for d in days]
N = H * W; s0 = ST[0].reshape(-1).copy(); ev_t = np.zeros((3, N), np.uint16); ev_s = np.full((3, N), 255, np.uint8); ne = np.zeros(N, np.uint8)
for i in range(len(days) - 1):
    a, b = ST[i], ST[i + 1]; ch = (a != b) & POL
    if not ch.any(): continue
    A = np.where(POL, a, OUT); B = np.where(POL, b, OUT); fr = np.zeros((H, W), np.float32)
    for v in (0, 1, 2):
        m = ch & (b == v)
        if not m.any(): continue
        d_old = nd.distance_transform_edt(A != v)          # how far from ground already v at the start of the step
        d_new = nd.distance_transform_edt(B == v)           # how far from ground not yet v at the end
        fr[m] = (d_old[m] / np.maximum(d_old[m] + d_new[m], 1e-3))
    tt = np.maximum(1, np.round((dn[i] + fr * (dn[i + 1] - dn[i])) * 100)).astype(np.uint16).reshape(-1); idx = np.flatnonzero(ch.reshape(-1))
    k_ = np.minimum(ne[idx], 2); ev_t[k_, idx] = tt[idx]; ev_s[k_, idx] = b.reshape(-1)[idx]; ne[idx] = np.minimum(ne[idx] + 1, 3)
print('pixels changing hands: once', (ne == 1).sum(), 'twice', (ne == 2).sum(), 'three times or more', (ne >= 3).sum())
# the occupiers' own countries are theirs on the grid too, so the front runs along the whole border it is fought over:
# Germany (with East Prussia, Danzig and Slovakia) from the start, the Soviet Union from the moment the Soviets cross
home = ~POL.reshape(-1); o_ = OUT.reshape(-1)
s0[home & (o_ == 1)] = 1
t_sov = int(ev_t[ev_s == 2].min()); hs = home & (o_ == 2); ev_t[0, hs] = t_sov; ev_s[0, hs] = 2
print('Soviet border becomes the front at day', t_sov / 100)
hdr = np.array([W, H, int(R * 1000), dn[-1]], np.int32)
with open('out/zones1939.bin', 'wb') as fo:
    fo.write(hdr.tobytes()); fo.write(s0.tobytes()); fo.write(ev_t.tobytes()); fo.write(ev_s.tobytes())
json.dump({'day0': days[0], 'about': 'out/zones1939.bin: int32 W,H,R*1000,last day; uint8 state at day 0 (0 Poland, 1 Germany, 2 Soviet, 255 outside; Germany itself 1, the Soviet Union 2 from the crossing); uint16 x3 change times (1/100 day); uint8 x3 new states'}, open('out/zones1939.json', 'w'))
print('written', W, H)
