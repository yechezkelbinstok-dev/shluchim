# Who holds France, day by day, 8 May - 30 Jun 1940, on the w1940fr map grid (half its resolution). Made from zones1939.py.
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
W, H = int(S['W'] * R), int(S['H'] * R)
def px(lo, la): x, y = T.transform(np.asarray(lo), np.asarray(la)); return np.stack([(S['W'] / 2 + (x - xc) * k) * R, (S['H'] / 2 - (y - yc) * k) * R], -1)
def raster(polys):
    m = np.zeros((H, W), np.uint8)
    for p in polys:
        rings = [np.round(px(*np.array(r).T)).astype(np.int32) for r in p]
        cv2.fillPoly(m, [rings[0]], 1)
        for h in rings[1:]: cv2.fillPoly(m, [h], 0)
    return m.astype(bool)
FILM = json.load(open('../film/ww2_zone_borders.json'))   # = data/history-ww2-zone-borders.json (setup_workdir.sh puts it there)
POL = raster([rr for f in FILM['sets']['S1940-06']['f'] if f['n'] == 'France' for rr in f['r']])   # (named POL as in the 1939 script: the country)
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
_, (iy, ix) = nd.distance_transform_edt(MIS, return_indices=True)
print('misfit strip on', d0, round(MIS.sum() * km * km), 'km2 of', round(POL.sum() * km * km))
ST = []
for d in days:
    a = clean(raster(axis[d]), open_km=8) & POL
    st = np.where(a, 1, 0).astype(np.uint8); st = np.where(MIS, st[iy, ix], st); st[~POL] = 255
    m = cv2.GaussianBlur((st == 1).astype(np.float32), (0, 0), 3 / km); out = np.where(m > 0.5, 1, 0).astype(np.uint8); out[~POL] = 255; ST.append(out)
# from the armistice (in force 25 June 1940): the occupied zone exactly, north and west of the demarcation line
from shapely.geometry import shape as shp, LineString as LS
from shapely.ops import split
line = shp(json.load(open('../film/demarcation_1940.geojson'))['features'][0]['geometry'])
if line.geom_type == 'MultiLineString':
    from shapely.ops import linemerge; line = linemerge(line)
c = list(line.coords); ext = LS([(c[0][0] + (c[0][0] - c[1][0]) * 30, c[0][1] + (c[0][1] - c[1][1]) * 30)] + c + [(c[-1][0] + (c[-1][0] - c[-2][0]) * 30, c[-1][1] + (c[-1][1] - c[-2][1]) * 30)])
fr = unary_union([Polygon(rr[0], rr[1:]).buffer(0) for f in FILM['sets']['S1940-06']['f'] if f['n'] == 'France' for rr in f['r']])
from shapely.geometry import Point
parts = list(split(fr.buffer(0), ext).geoms); occ = unary_union([p for p in parts if p.intersects(Point(2.35, 48.86).buffer(3.0)) or p.intersects(Point(-1.0, 44.5).buffer(0.5))])
def polys_of(g): return [[list(q.exterior.coords)] + [list(i.coords) for i in q.interiors] for q in getattr(g, 'geoms', [g]) if q.geom_type == 'Polygon']
OCC = raster(polys_of(occ)) & POL
for d in ('1940-06-25', '1940-06-30'):
    st = np.where(OCC, 1, 0).astype(np.uint8); st[~POL] = 255; ST.append(st); days.append(d)
print('occupied zone', round(OCC.sum() * km * km), 'km2 of', round(POL.sum() * km * km))
ST = np.stack(ST); np.savez_compressed('out/zones1940.npz', days=np.array(days), st=ST, W=W, H=H, R=R)
# check sheet: a dozen days, our coast and borders, towns
land = np.zeros((H, W, 3), np.uint8) + 235
COL = {0: (215, 170, 120), 1: (140, 140, 140)}
show = [d for d in days if d in ('1940-05-10', '1940-05-13', '1940-05-16', '1940-05-19', '1940-05-22', '1940-05-26', '1940-05-30', '1940-06-04', '1940-06-08', '1940-06-11', '1940-06-14', '1940-06-17', '1940-06-20', '1940-06-24', '1940-06-25')]
tiles = []
for d in show:
    st = ST[days.index(d)]; im = land.copy()
    for v, c in COL.items(): im[st == v] = c
    e = cv2.Canny((st.astype(np.int16) * 60 % 255).astype(np.uint8), 10, 30) > 0; im[e] = (20, 20, 20)
    for nm, lo, la in [('Paris', 2.352, 48.857), ('Vichy', 3.426, 46.128), ('Lyon', 4.835, 45.764), ('Bordeaux', -0.579, 44.838), ('Dunkirk', 2.38, 51.03), ('Sedan', 4.94, 49.70), ('Nice', 7.262, 43.71), ('Brest', -4.49, 48.39), ('Tours', 0.69, 47.39)]:
        x, y = px(lo, la).astype(int); cv2.circle(im, (x, y), 4, (0, 0, 0), -1); cv2.putText(im, nm, (x + 5, y - 4), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)
    cv2.putText(im, d, (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 0, 0), 2); tiles.append(cv2.resize(im, (W // 2, H // 2)))
while len(tiles) % 5: tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite('out/zones1940_check.jpg', np.vstack([np.hstack(tiles[i:i + 5]) for i in range(0, len(tiles), 5)]), [cv2.IMWRITE_JPEG_QUALITY, 75])

# ---- the moment each piece of ground changes hands: between two days, a pixel that changes from state a to b does so at
# the fraction of the day given by where it lies between the old edge of b and the new edge of a (so the front slides
# smoothly from one day's line to the next, like the 1812 clip). Outside Poland the neighbours count as their own side
# (Germany, Danzig, East Prussia and Slovakia with the Germans, the Soviet Union with the Soviets), so the first day's advance
# starts from the border it crossed.
SIDE = {'Germany': 1, 'Nazi Germany': 1}
OUT = np.full((H, W), 255, np.uint8)
for f in FILM['sets']['S1940-06']['f']:
    if f['n'] in SIDE: OUT[raster(f['r'])] = SIDE[f['n']]
t0 = datetime.date.fromisoformat(days[0]); dn = [(datetime.date.fromisoformat(d) - t0).days for d in days]
N = H * W; s0 = ST[0].reshape(-1).copy(); ev_t = np.zeros((3, N), np.uint16); ev_s = np.full((3, N), 255, np.uint8); ne = np.zeros(N, np.uint8)
for i in range(len(days) - 1):
    a, b = ST[i], ST[i + 1]; ch = (a != b) & POL
    if not ch.any(): continue
    A = np.where(POL, a, OUT); B = np.where(POL, b, OUT); fr = np.zeros((H, W), np.float32)
    for v in (0, 1):
        m = ch & (b == v)
        if not m.any(): continue
        d_old = nd.distance_transform_edt(A != v)          # how far from ground already v at the start of the step
        d_new = nd.distance_transform_edt(B == v)           # how far from ground not yet v at the end
        fr[m] = (d_old[m] / np.maximum(d_old[m] + d_new[m], 1e-3))
    tt = np.maximum(1, np.round((dn[i] + fr * (dn[i + 1] - dn[i])) * 100)).astype(np.uint16).reshape(-1); idx = np.flatnonzero(ch.reshape(-1))
    k_ = np.minimum(ne[idx], 2); ev_t[k_, idx] = tt[idx]; ev_s[k_, idx] = b.reshape(-1)[idx]; ne[idx] = np.minimum(ne[idx] + 1, 3)
print('pixels changing hands: once', (ne == 1).sum(), 'twice', (ne == 2).sum(), 'three times or more', (ne >= 3).sum())
hdr = np.array([W, H, int(R * 1000), dn[-1]], np.int32)
with open('out/zones1940.bin', 'wb') as fo:
    fo.write(hdr.tobytes()); fo.write(s0.tobytes()); fo.write(ev_t.tobytes()); fo.write(ev_s.tobytes())
json.dump({'day0': days[0], 'about': 'out/zones1940.bin: int32 W,H,R*1000,last day; uint8 state at day 0 (0 France, 1 Germany, 255 outside); uint16 x3 change times (1/100 day); uint8 x3 new states'}, open('out/zones1940.json', 'w'))
print('written', W, H)
