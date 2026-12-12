# Reproject a built map canvas into another projection, as a new canvas: out/SRC.json (every line, area and name),
# out/SRC_base.png and out/SRC_wateralpha.png become out/DST.json, DST_base.png, DST_wateralpha.png and DST_water.png (for
# match_detail.py), plus DST_feather.png: the canvas's own outline, faded over 8% of its width, which journey.html uses in
# place of the plain rectangle when a layer's ground is not a rectangle in the new projection. The new canvas keeps the old
# one's pixel size at its centre and is the box round the old one's outline. Its spec goes into frames.json and
# frames_DST.json. Used for the Riga-to-Riga clip: every 1929-30 map in the main map's Mercator (lon_0=-25).
#   python3 -I warp_canvas.py SRC DST ['+proj=merc +lon_0=-25 +datum=WGS84']     (run in the work folder's design/)
import json, sys, math, numpy as np, cv2
from pyproj import Transformer
src, dst = sys.argv[1], sys.argv[2]
PROJ = sys.argv[3] if len(sys.argv) > 3 else '+proj=merc +lon_0=-25 +datum=WGS84'
SPECS = json.load(open('frames.json')); S = {s['name']: s for s in SPECS}[src]
Ws, Hs, ks = S['W'], S['H'], S['k'] / 1000
Ts = Transformer.from_crs('EPSG:4326', S['proj'], always_xy=True); Is = Transformer.from_crs(S['proj'], 'EPSG:4326', always_xy=True)
Tt = Transformer.from_crs('EPSG:4326', PROJ, always_xy=True); It = Transformer.from_crs(PROJ, 'EPSG:4326', always_xy=True)
xcs, ycs = Ts.transform(*S['center'])
def s2ll(x, y): return Is.transform((np.asarray(x, float) - Ws / 2) / ks + xcs, ycs - (np.asarray(y, float) - Hs / 2) / ks)
# the new scale: one old pixel at the centre is one new pixel
a = np.array(Tt.transform(*s2ll(Ws / 2 - 0.5, Hs / 2))); b = np.array(Tt.transform(*s2ll(Ws / 2 + 0.5, Hs / 2)))
kt = 1 / float(np.hypot(*(b - a)))                      # new px per projected metre
# the old canvas's outline in the new projection, and the box round it
n = 600
ex = np.concatenate([np.linspace(0, Ws, n), np.full(n, Ws), np.linspace(Ws, 0, n), np.zeros(n)])
ey = np.concatenate([np.zeros(n), np.linspace(0, Hs, n), np.full(n, Hs), np.linspace(Hs, 0, n)])
mx, my = Tt.transform(*s2ll(ex, ey))
x0m, x1m, y0m, y1m = min(mx), max(mx), min(my), max(my)
Wt, Ht = int(math.ceil((x1m - x0m) * kt)), int(math.ceil((y1m - y0m) * kt))
xct, yct = (x0m + x1m) / 2, (y0m + y1m) / 2
cen = It.transform(xct, yct)
def P(x, y):                                             # old px -> new px
    lo, la = s2ll(x, y); X, Y = Tt.transform(lo, la)
    return Wt / 2 + (np.asarray(X) - xct) * kt, Ht / 2 - (np.asarray(Y) - yct) * kt
print(src, '->', dst, f'{Ws}x{Hs} -> {Wt}x{Ht}', 'k', round(kt * 1000, 4), 'centre', [round(c, 4) for c in cen], flush=True)
# ---- rasters: every new pixel looks up where it was on the old canvas
def maps(r0, r1):
    gx, gy = np.meshgrid(np.arange(Wt, dtype=np.float64), np.arange(r0, r1, dtype=np.float64))
    lo, la = It.transform(xct + (gx - Wt / 2) / kt, yct - (gy - Ht / 2) / kt)
    X, Y = Ts.transform(lo, la)
    return ((np.asarray(X) - xcs) * ks + Ws / 2).astype(np.float32), (Hs / 2 - (np.asarray(Y) - ycs) * ks).astype(np.float32)
B = cv2.imread(f'out/{src}_base.png', cv2.IMREAD_COLOR); WA = cv2.imread(f'out/{src}_wateralpha.png', cv2.IMREAD_UNCHANGED)
water = WA[..., 3] if WA is not None and WA.ndim == 3 and WA.shape[2] == 4 else cv2.imread(f'out/{src}_water.png', cv2.IMREAD_GRAYSCALE)
ones = np.full((Hs, Ws), 255, np.uint8)
ob, ow, om = np.zeros((Ht, Wt, 3), np.uint8), np.zeros((Ht, Wt), np.uint8), np.zeros((Ht, Wt), np.uint8)
for r0 in range(0, Ht, 512):
    r1 = min(Ht, r0 + 512); mx_, my_ = maps(r0, r1)
    ob[r0:r1] = cv2.remap(B, mx_, my_, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    ow[r0:r1] = cv2.remap(water, mx_, my_, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    om[r0:r1] = cv2.remap(ones, mx_, my_, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
cv2.imwrite(f'out/{dst}_base.png', ob); cv2.imwrite(f'out/{dst}_water.png', ow)
cv2.imwrite(f'out/{dst}_wateralpha.png', np.dstack([np.full_like(ow, 255)] * 3 + [ow]))
# the feather: distance in from the outline over 8% of the width, eased (as journey.html's feather() does for a rectangle)
q = 4; small = cv2.resize(om, (max(1, Wt // q), max(1, Ht // q)), interpolation=cv2.INTER_AREA)
d = cv2.distanceTransform((small > 200).astype(np.uint8), cv2.DIST_L2, 5) * q / (0.08 * Wt)
e = np.clip(d, 0, 1); e = e * e * (3 - 2 * e)
cv2.imwrite(f'out/{dst}_feather.png', np.dstack([np.full_like(small, 255)] * 3 + [(e * 255).round().astype(np.uint8)]))
# ---- vectors
F = json.load(open(f'out/{src}.json'))
def pts(cs):
    if not cs: return cs
    a = np.asarray(cs, float); x, y = P(a[:, 0], a[:, 1]); ok = np.isfinite(x) & np.isfinite(y)
    return [[round(float(u), 1), round(float(v), 1)] for u, v, o in zip(x, y, ok) if o]
def polys(L): return [[r for r in (pts(r) for r in poly) if len(r) > 2] for poly in L]
def lines(L): return [l for l in (pts(l) for l in L) if len(l) > 1]
def at(o, i=0):                                           # a named point [x, y, ...]
    x, y = P(o[i], o[i + 1]); return [round(float(x), 1), round(float(y), 1)]
G = dict(F); G['W'], G['H'] = Wt, Ht
for kk in ('land', 'lakes', 'reservoirs_gone'): G[kk] = polys(F.get(kk, []))
for kk in ('rivers', 'borders', 'states'): G[kk] = lines(F.get(kk, []))
G['fills'] = [{**f, 'p': polys(f['p'])} for f in F.get('fills', [])]
G['rivers2'] = [[rk, l] for rk, l in ((rk, pts(l)) for rk, l in F.get('rivers2', [])) if len(l) > 1]
G['state_names'] = [at(o) + o[2:] for o in F.get('state_names', [])]
G['towns'] = [at(o) + o[2:] for o in F.get('towns', [])]
G['regions'] = [at(o) + o[2:] for o in F.get('regions', [])]
G['labels'] = [[round(v) for v in at(o)] + o[2:] for o in F.get('labels', [])]
rl = []
for x, y, ang, nm in F.get('river_labels', []):
    (u, v), (u2, v2) = at([x, y]), at([x + math.cos(ang) * 10, y + math.sin(ang) * 10]); a2 = math.atan2(v2 - v, u2 - u)
    if a2 > math.pi / 2: a2 -= math.pi
    if a2 < -math.pi / 2: a2 += math.pi
    rl.append([u, v, round(a2, 3), nm])
G['river_labels'] = rl
G['story'] = [dict(s, x=at([s['x'], s['y']])[0], y=at([s['x'], s['y']])[1]) for s in F.get('story', [])]
for kk in ('route', 'trail'):
    if F.get(kk): G[kk] = pts(F[kk])
gr = []                                                   # graticule, drawn anew in the new projection
def tpx(lo, la): X, Y = Tt.transform(lo, la); return [[round(Wt / 2 + (u - xct) * kt, 1), round(Ht / 2 - (v - yct) * kt, 1)] for u, v in zip(X, Y)]
for L_ in range(-180, 181, 5): gr.append(tpx(np.full(120, L_), np.linspace(-80, 85, 120)))
for A_ in range(-80, 86, 5): gr.append(tpx(np.linspace(-180, 180, 400), np.full(400, A_)))
G['grat'] = gr; G['name'] = dst; G['warped_from'] = src
json.dump(G, open(f'out/{dst}.json', 'w'), separators=(',', ':'), ensure_ascii=False)
spec = {**S, 'name': dst, 'proj': PROJ, 'center': [round(cen[0], 5), round(cen[1], 5)], 'k': round(kt * 1000, 6), 'W': Wt, 'H': Ht, 'warped_from': src}
spec.pop('vb', None)
SPECS = [s for s in SPECS if s['name'] != dst] + [spec]; json.dump(SPECS, open('frames.json', 'w'))
json.dump([spec], open(f'frames_{dst}.json', 'w'))
print('wrote', dst, len(G['land']), 'land,', len(G['fills']), 'fills,', len(G['borders']), 'borders,', len(G['towns']), 'towns', flush=True)
