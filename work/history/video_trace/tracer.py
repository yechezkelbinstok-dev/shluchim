# Trace one side's area, day by day, from a fixed-map "Every Day" video (Miller map, fitted at 1920x1080; frames read at 4K)
import json, re, sys, os, tempfile, datetime, subprocess, numpy as np, cv2
from pyproj import Transformer
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
cfg = json.load(open(sys.argv[1]))
F = json.load(open(cfg['fit'])); s, tx, ty, _ = F['params']; SC = cfg.get('scale', 2)   # 4K = 2 x the 1920 fit
s, tx, ty = s * SC, tx * SC, ty * SC; W, H = 1920 * SC, 1080 * SC
inv = Transformer.from_crs('+proj=mill', 'EPSG:4326', always_xy=True)
def px2ll(u, v): return inv.transform((np.asarray(u) - tx) / s, -(np.asarray(v) - ty) / s)
TMP = os.path.join(tempfile.gettempdir(), f'tracer_date_{os.getpid()}.png')   # the date stamp, for tesseract (one per run, so runs side by side don't mix)
M = {m: i + 1 for i, m in enumerate(['JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV','DEC'])}
def frame(t):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', cfg['video'], '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 3)
def read_date(a):
    crop = 255 - a[10 * SC:120 * SC, 20 * SC:350 * SC]; crop = cv2.resize(crop, (660, 220))
    cv2.imwrite(TMP, crop[..., ::-1])
    txt = subprocess.run(['tesseract', TMP, '-', '--psm', '6'], capture_output=True, text=True).stdout.upper().replace('0CT', 'OCT')
    m = re.search(r'(\d{1,2})\s*([A-Z0]{3})\.?\s*(1[89]\d\d)', txt)
    if not m: return None
    try: return datetime.date(int(m.group(3)), M[m.group(2).replace('0', 'O')], int(m.group(1)))
    except (KeyError, ValueError): return None
def mask(a):
    hsv = cv2.cvtColor(a, cv2.COLOR_RGB2HSV).astype(int); h, sa, va = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    c = cfg['hsv']; m = (h >= c[0]) & (h <= c[1]) & (sa >= c[2]) & (sa <= c[3]) & (va >= c[4]) & (va <= c[5])
    text = (sa < 40) & (va > 205)
    m = m.astype(np.uint8); k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9 * SC, 9 * SC))
    m = np.where(text, cv2.morphologyEx(m, cv2.MORPH_CLOSE, k), m).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (cfg.get('open', 3) * SC, cfg.get('open', 3) * SC)))
    m[:130 * SC, :420 * SC] = 0; m[1000 * SC:, :] = 0
    return m
def polys(m):
    cs, hier = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE); out = []
    if hier is None: return None
    hier = hier[0]; minA = cfg.get('min_px', 400) * SC * SC   # smallest piece kept, in 1920-scale px
    def ring(cc): cc = cc[:, 0, :].astype(float); lo, la = px2ll(cc[:, 0], cc[:, 1]); return list(zip(lo, la))
    for i, c in enumerate(cs):
        if hier[i][3] != -1 or cv2.contourArea(c) < minA or len(c) < 4: continue
        holes = [cs[j] for j in range(len(cs)) if hier[j][3] == i and cv2.contourArea(cs[j]) > minA and len(cs[j]) >= 4]
        out.append(Polygon(ring(c), [ring(hh) for hh in holes]).buffer(0))
    return unary_union(out).intersection(box(*cfg['region'])).simplify(0.004)
d0 = datetime.date.fromisoformat(cfg['anchor_date']); t0 = cfg['anchor_t']; rate = cfg['days_per_s']
D = datetime.date.fromisoformat(cfg['from']); END = datetime.date.fromisoformat(cfg['to']); out = {}
while D <= END:
    t = t0 + (D - d0).days / rate
    a = frame(t); lab = read_date(a)
    if lab and abs((lab - D).days) <= 4:   # trust the stamp, and nudge the pace estimate
        if lab != D: t0 -= (lab - D).days / rate * 0.5
    else: lab = D
    g = polys(mask(a))
    if g is not None and not g.is_empty:
        def rnd(c): return [round(c[0], 3), round(c[1], 3)]
        rr = []
        for p in getattr(g, 'geoms', [g]):
            if p.geom_type == 'Polygon': rr.append([[rnd(c) for c in p.exterior.coords]] + [[rnd(c) for c in i.coords] for i in p.interiors])
        out[lab.isoformat()] = rr
    D += datetime.timedelta(days=cfg.get('step', 1))
json.dump({'about': cfg['about'], 'days': out}, open(cfg['out'], 'w'), separators=(',', ':'))
print(len(out), 'days', min(out), max(out))
