# python3 -I spotsearch.py CLIP 'NAME' halfw halfh polity t0 t1 [t0 t1 ...]
# For each use-range [t0, t1] (s): spots for the name inside the polity (Cliopatria, the range's first year - 1), never left cut
# off at the edge or under the date/caption with the camera still, clear of the names drawn (out/draw_CLIP.json), most shown.
import sys, json, math, datetime
import numpy as np
# (mk inlined: map px <-> lon/lat for a canvas in frames.json)
import json, sys
from pyproj import Transformer
def mk(canvas, frames='frames.json'):
    S = {s['name']: s for s in json.load(open(frames))}[canvas]; W, H = S['W'], S['H']
    T = Transformer.from_crs('EPSG:4326', S['proj'], always_xy=True); xc, yc = T.transform(*S['center']); k = S['k'] / 1000
    I = Transformer.from_crs(S['proj'], 'EPSG:4326', always_xy=True)
    def lonlat(x, y): return I.transform((x - W / 2) / k + xc, yc - (y - H / 2) / k)
    def px(lon, lat): x, y = T.transform(lon, lat); return [W / 2 + (x - xc) * k, H / 2 - (y - yc) * k]
    return px, lonlat
from shapely.geometry import Polygon, Point, box as sbox
from shapely.ops import unary_union
from shapely.prepared import prep
CLIP, NAME, HW, HH, POL = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
RANGES = [(float(a), float(b)) for a, b in zip(sys.argv[6::2], sys.argv[7::2])]
C = json.load(open(f'out/{CLIP}_clip.json')); cam = np.array([c[:3] for c in C['frames']['cam']], float); D = C['frames']['date']; NF = len(cam)
px, ll = mk(C['canvas'])
DR = json.load(open(f'out/draw_{CLIP}.json')); DRf = np.array([d['f'] for d in DR])
T = json.load(open('../film/borders.topojson')); sc, tr = T['transform']['scale'], T['transform']['translate']; arcs = []
for a in T['arcs']:
    c = np.cumsum(np.asarray(a, float), axis=0); arcs.append(list(zip(c[:, 0] * sc[0] + tr[0], c[:, 1] * sc[1] + tr[1])))
def ring(ix):
    out = []
    for i in ix: p_ = arcs[i] if i >= 0 else arcs[~i][::-1]; out += p_ if not out else p_[1:]
    return out
def polity(y):
    ps = []
    for g in T['objects']['borders']['geometries']:
        p = g.get('properties') or {}
        if p.get('Name') == POL and p['FromYear'] <= y <= p['ToYear']:
            for pg in (g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']]):
                ps.append(Polygon([tuple(px(*q)) for q in ring(pg[0])], [[tuple(px(*q)) for q in ring(r)] for r in pg[1:]]).buffer(0))
    return unary_union(ps)
yr = lambda f: datetime.datetime.utcfromtimestamp(D[min(f, NF - 1)] / 1000).year
SW, SH = 1920, 1080
UP, DN = HH * 1.44 + 2, HH * 0.56 + 2; HW = HW + 2
import os; STEP = float(os.environ.get('STEP', 16))
for t0, t1 in RANGES:
    f0, f1 = int(t0 * 60), min(NF, int(t1 * 60)); y0 = yr(f0) - 1
    P = polity(y0); PP = prep(P.buffer(-4))
    zmed = float(np.median(cam[f0:f1, 2])); zmin = float(cam[f0:f1, 2].min())
    # the screen part of the polity in the middle of the range's still frames, for centrality
    sx0, sy0, sx1, sy1 = P.bounds; best = []
    sub = cam[f0:f1]
    mv = np.r_[0, np.abs(np.diff(sub[:, 0] * sub[:, 2])) + np.abs(np.diff(sub[:, 1] * sub[:, 2]))]
    CAND = [tuple(map(float, c.split(','))) for c in os.environ['CAND'].split(';')] if os.environ.get('CAND') else [(x, y) for x in np.arange(sx0, sx1, STEP) for y in np.arange(sy0, sy1, STEP)]
    for x, y in CAND:
        if True:
            # inside at the closest zoom it has in the range (the box biggest in map px there: the letters' line, 7 points)
            hw_m = HW / zmin
            if not all(PP.contains(Point(x + k * hw_m / 3, y)) for k in range(-3, 4)):
                if os.environ.get('CAND'): print('   %d,%d not inside' % (x, y))
                continue
            X = sub[:, 2] * (x - sub[:, 0]) + 960; Y = sub[:, 2] * (y - sub[:, 1]) + 540
            # still: the name's own screen motion under 1.3 px a frame
            sp = np.r_[0, np.abs(np.diff(X)) + np.abs(np.diff(Y))]; still = sp < 1.3
            whole = (X - HW >= 0) & (X + HW <= SW) & (Y - UP >= 0) & (Y + DN <= SH)
            anyon = (X + HW > 0) & (X - HW < SW) & (Y + DN > 0) & (Y - UP < SH)
            cut = anyon & ~whole & still
            # runs of cut frames longer than 30
            bad = 0; r = 0
            for v in cut:
                r = r + 1 if v else 0
                if r > 30: bad = 1; break
            if bad:
                if os.environ.get('CAND'): print('   %d,%d cut off, still, at %.1fs' % (x, y, (f0 + int(np.nonzero(cut)[0][0])) / 60))
                continue
            # date/caption and other names, at the dumped frames in the range
            hit = txt = 0
            for i in np.nonzero((DRf >= f0) & (DRf < f1))[0]:
                d = DR[i]; f = d['f'] - f0
                if not (whole[f] or anyon[f]): continue
                bx = (X[f] - HW - 4, Y[f] - UP - 4, X[f] + HW + 4, Y[f] + DN + 4)
                ov = lambda b: b and b[0] < bx[2] and b[2] > bx[0] and b[1] < bx[3] and b[3] > bx[1]
                if ov(d['d']) or ov(d['c']): txt += 1
                if any(ov(n[2:]) for n in d['n'] if n[0] != NAME): hit += 1
            WZ = float(os.environ.get('WIDE', 9))
            wide = sub[:, 2] < WZ
            shown = int((whole & wide).sum())
            if shown < float(os.environ.get('MINFRAC', 0.9)) * wide.sum():
                if os.environ.get('CAND'): print('   %d,%d shown only %.1f of %.1fs wide' % (x, y, shown / 60, wide.sum() / 60))
                if not os.environ.get('CAND'): continue
            # how far from the middle of the country's part on the picture, on average over the frames it is shown (every second)
            ds = []
            for f in np.nonzero(whole & wide)[0][::60]:
                cx, cy, z = sub[f]; vis = P.intersection(sbox(cx - 960 / z, cy - 540 / z, cx + 960 / z, cy + 540 / z))
                if vis.is_empty: continue
                m = vis.centroid; ds.append(math.hypot((x - m.x) * z, (y - m.y) * z))
            dist = float(np.mean(ds)) if ds else 999
            best.append((-600 * hit - 600 * txt - dist + float(os.environ.get('SHOWW', 0)) * shown / 60, shown, hit, txt, round(x), round(y), round(dist)))
    best.sort(reverse=True)
    print(f'range {t0}-{t1}s ({y0 + 1}), zoom median {zmed:.2f}, min {zmin:.2f}: {len(best)} spots')
    seen = []
    for b in best:
        if any(abs(b[4] - q[4]) < 40 and abs(b[5] - q[5]) < 40 for q in seen): continue
        seen.append(b)
        print('   score %d shown %.1fs hits %d txt %d at %d,%d' % (b[0], b[1] / 60, b[2], b[3], b[4], b[5]), 'lonlat %.2f,%.2f' % ll(b[4], b[5]), 'from the middle %d px' % b[6])
        if len(seen) >= 8: break
