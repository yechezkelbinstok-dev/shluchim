# Premium base for a frame: our own hillshade from real elevation (open terrain tiles, z8, about 400 m a pixel),
# worked out on a grid twice the screen size and brought down, so the relief is sharp and soft at once.
# Land colour comes from Natural Earth II, blurred into a colour field (its own baked relief is too coarse at this zoom).
# Water gets a gentle depth: lighter at the shore, a little deeper offshore.
import json, sys, os, math, subprocess, numpy as np, cv2
from pyproj import Transformer
W, H, SS = 1920, 1080, 2
CACHE = '../dem/tiles'
SPECS = {s['name']: s for s in json.load(open('frames.json'))}

def tile_xy(lon, lat, z):
    n = 2 ** z; lat = np.clip(lat, -85, 85)
    return (lon + 180) / 360 * n, (1 - np.log(np.tan(np.radians(lat)) + 1 / np.cos(np.radians(lat))) / math.pi) / 2 * n

def fetch(tiles, Z):
    os.makedirs(CACHE, exist_ok=True)
    need = [t for t in tiles if not os.path.exists(f'{CACHE}/{Z}_{t[0]}_{t[1]}.png')]
    if need:
        lst = '\n'.join(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{x}/{y}.png\n  out={CACHE}/{Z}_{x}_{y}.png' for x, y in need)
        with open('../dem/list.txt', 'w') as f:
            for x, y in need: f.write(f'{x} {y}\n')
        subprocess.run(f"cat ../dem/list.txt | xargs -P 16 -n 2 sh -c 'curl -s --retry 4 -o {CACHE}/{Z}_$0_$1.png https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/$0/$1.png'", shell=True, check=True)
    print('tiles', len(tiles), 'new', len(need), flush=True)

def frame(n):
    s = SPECS[n]; T = Transformer.from_crs('EPSG:4326', s['proj'], always_xy=True); I = Transformer.from_crs(s['proj'], 'EPSG:4326', always_xy=True)
    global W, H, SS; W, H, SS = s.get('W', 1920), s.get('H', 1080), s.get('SS', 2)
    xc, yc = T.transform(*s['center']); k = s['k'] / 1000.0
    w, h = W * SS, H * SS
    gx, gy = np.meshgrid((np.arange(w) + 0.5) / SS, (np.arange(h) + 0.5) / SS)
    lo, la = I.transform(xc + (gx - W / 2) / k, yc - (gy - H / 2) / k); lo, la = np.asarray(lo), np.asarray(la)
    need = 1000 / s['k'] / 1.5                               # metres a tile pixel may cover
    Z = int(min(10, max(7, math.ceil(math.log2(156543 * math.cos(math.radians(s['center'][1])) / need)))))
    Z = s.get('Z', Z)                                         # (the world map, g1947: z5, about as fine as its own pixels)
    tx, ty = tile_xy(lo, la, Z)
    x0, x1, y0, y1 = int(tx.min()), int(tx.max()), int(ty.min()), int(ty.max())
    fetch([(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)], Z)
    M = np.zeros(((y1 - y0 + 1) * 256, (x1 - x0 + 1) * 256), np.float32)
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            im = cv2.imread(f'{CACHE}/{Z}_{x}_{y}.png')
            if im is None: continue
            b, g, r = [im[..., i].astype(np.float32) for i in range(3)]
            M[(y - y0) * 256:(y - y0 + 1) * 256, (x - x0) * 256:(x - x0 + 1) * 256] = r * 256 + g + b / 256 - 32768
    E = cv2.remap(M, ((tx - x0) * 256 - 0.5).astype(np.float32), ((ty - y0) * 256 - 0.5).astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    E = np.maximum(E, 0)                                     # sea floor out; the sea gets its own treatment
    # hillshade on the screen grid: three lights from the north-west quarter, sun at 40 degrees
    step = 1 / (k * SS)                                      # metres per supersampled pixel
    ex = s.get('exaggerate', 4.0 * min(1.0, s['k'] ** -0.35))        # calmer when zoomed in
    dzdx = np.gradient(E, axis=1) / step * ex; dzdy = -np.gradient(E, axis=0) / step * ex
    slope = np.arctan(np.hypot(dzdx, dzdy)); aspect = np.arctan2(dzdy, -dzdx)
    zen = math.radians(50)
    def lit(az):
        a = math.radians(360 - az + 90)
        return np.cos(zen) * np.cos(slope) + np.sin(zen) * np.sin(slope) * np.cos(a - aspect)
    sh = 0.55 * lit(315) + 0.25 * lit(270) + 0.20 * lit(350)
    r = sh / math.cos(zen)                                   # 1 on flat ground
    m = 1 + 0.85 * (r - 1)                                   # how hard the relief bites
    m = np.clip(m, 0.55, 1.18)
    m = cv2.resize(m.astype(np.float32), (W, H), interpolation=cv2.INTER_AREA)
    # land colour field from Natural Earth II, blurred, pulled back, lightened
    C = cv2.imread(f'out/{n}_terrain.png')
    b_, g_, r_ = [C[..., i].astype(int) for i in range(3)]
    wat = ((b_ > g_ + 8) & (b_ > r_ + 20)).astype(np.uint8)
    C = cv2.inpaint(C, cv2.dilate(wat, np.ones((5, 5), np.uint8)), 7, cv2.INPAINT_TELEA).astype(np.float32) / 255
    C = cv2.GaussianBlur(C, (0, 0), 9)
    L = C @ np.array([0.114, 0.587, 0.299], np.float32)
    C = C * 0.7 + L[..., None] * 0.3
    C = C / C.mean() * 0.70
    C = C * 0.55 + np.array([0.75, 0.79, 0.82], np.float32) * 0.45   # toward a warm neutral, so the country tints read clean
    C = C * 0.9 + np.array([0.86, 0.88, 0.89], np.float32) * 0.1   # a breath of paper-white so it never goes muddy
    land = np.clip(C * m[..., None], 0, 1)
    # water with depth: lighter by the shore
    F = json.load(open(f'out/{n}.json'))
    mask = np.zeros((H, W), np.uint8)
    for p in F['land']: cv2.fillPoly(mask, [np.round(np.array(r_)).astype(np.int32) for r_ in p], 255, lineType=cv2.LINE_AA)
    lk = np.zeros((H, W), np.uint8)
    for p in F['lakes']: cv2.fillPoly(lk, [np.round(np.array(r_)).astype(np.int32) for r_ in p], 255, lineType=cv2.LINE_AA)
    # bays and lakes the vector lakes miss: broad water in the Natural Earth II image (thin rivers opened away)
    big = cv2.morphologyEx(wat * 255, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    gone = np.zeros((H, W), np.uint8)
    for p in F.get('reservoirs_gone', []): cv2.fillPoly(gone, [np.round(np.array(r_)).astype(np.int32) for r_ in p], 255)
    big[cv2.dilate(gone, np.ones((9, 9), np.uint8)) > 0] = 0            # modern reservoirs stay out
    vec = cv2.dilate(np.maximum(255 - mask, lk), np.ones((5, 5), np.uint8)) > 0
    nl, lab = cv2.connectedComponents((big > 0).astype(np.uint8))
    keep = np.unique(lab[vec & (lab > 0)])
    big = np.where(np.isin(lab, keep), big, 0).astype(np.uint8)          # only bays that join real water
    lk = np.maximum(lk, cv2.GaussianBlur(big, (0, 0), 1.2))
    cv2.imwrite(f'out/{n}_water.png', 255 - np.minimum(mask, 255 - lk))
    a = (mask.astype(np.float32) / 255) * (1 - lk.astype(np.float32) / 255)
    dist = cv2.distanceTransform((a < 0.5).astype(np.uint8), cv2.DIST_L2, 5)
    t = np.clip(dist / 90, 0, 1) ** 0.7
    shore, deep = np.array([0.82, 0.76, 0.66], np.float32), np.array([0.74, 0.65, 0.53], np.float32)   # BGR
    water = shore * (1 - t[..., None]) + deep * t[..., None]
    out = land * a[..., None] + water * (1 - a[..., None])
    # one fine shore line for sea, lakes and bays alike, from the final mask
    cs, _ = cv2.findContours((a > 0.5).astype(np.uint8), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
    ov = np.zeros((H, W), np.uint8); cv2.drawContours(ov, [c for c in cs if len(c) > 6], -1, 255, 1, cv2.LINE_AA)
    al = ov.astype(np.float32)[..., None] / 255 * 0.5
    out = out * (1 - al) + np.array([0.46, 0.36, 0.23], np.float32) * al
    cv2.imwrite(f'out/{n}_base.png', np.clip(out * 255, 0, 255).astype(np.uint8))
    print('base', n, flush=True)

for n in sys.argv[1:]: frame(n)
