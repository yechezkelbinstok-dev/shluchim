# The partitions of Poland on the map (settled Dec 15): the new holder's land spreads from its old border over a second and a half, the border line on its edge, with no look of an occupation.
#   for a date in countries.PUSH: Push(film, date).at(frame) -> [(how far it has come, the land it takes), ...] or None
import numpy as np, cv2, shapely, skia
import atlas as at, countries as co
from skimage.measure import find_contours
N, ST = 90, 2.5
class Push:
    def __init__(s, F, day, when):
        t = np.datetime64(day, 'ms').astype(np.int64); i = int(np.searchsorted(F.date, t)); s.f0 = 10 ** 9
        if not 0 < i < len(F.date): return
        s.f0 = i if when == 'after' else i - N; s.new = day; s.old = str(np.datetime64(int(t) - 86400000, 'ms'))[:10]
        # (one level of detail for the sweep, whatever the scale)
        F.state(s.old, 2); F.state(s.new, 2); k0, k1 = (next(k for a, b, k in F.S if a <= d < b) for d in (s.old, s.new)); s.R = []
        G0, G1 = F._own[k0, at.level(F.area, 2)], F._own[k1, at.level(F.area, 2)]; geom = lambda g: shapely.unary_union([shapely.make_valid(shapely.Polygon(p[0], p[1:])) for q in g for p in q])
        for H in G1:
            if H not in G0 or H not in ('Prussia', 'Russian Empire', 'Austria'): continue
            a, b = geom(G0[H]), geom(G1[H]); r = shapely.make_valid(b.difference(a.buffer(.5))); r = [p for p in getattr(r, 'geoms', [r]) if p.geom_type == 'Polygon' and p.area > 400 and p.buffer(-4).area > 100]
            if not r: continue
            r = shapely.unary_union(r); x0, y0, x1, y1 = r.buffer(30).bounds
            class g: pass
            g.x0, g.y0, g.W, g.H = x0, y0, int((x1 - x0) / ST) + 1, int((y1 - y0) / ST) + 1
            def ras(q):
                m = np.zeros((g.H, g.W), np.uint8)
                for p in getattr(q, 'geoms', [q]):
                    if p.geom_type == 'Polygon': cv2.fillPoly(m, [np.round((np.asarray(c.coords) - (x0, y0)) / ST * 16).astype(np.int32) for c in (p.exterior, *p.interiors)], 1, cv2.LINE_8, 4)
                return m
            A, B = ras(a), ras(r)
            if not A.any(): continue
            d = cv2.GaussianBlur(cv2.distanceTransform(1 - A, cv2.DIST_L2, 5) * ST, (0, 0), 3); far = float(d[B > 0].max()); s.R.append((H, d, g, far, at.path([[np.asarray(c.coords) for c in (p.exterior, *p.interiors)] for p in getattr(r.buffer(2.5), 'geoms', [r.buffer(2.5)])])))
        print('push', day, [(h, round(f)) for h, _, _, f, _ in s.R], flush=True)
    def at(s, f):
        if not s.f0 <= f < s.f0 + N or not s.R: return None
        u = (f - s.f0 + 1) / N; u = u * u * (3 - 2 * u); E = []
        for H, d, g, far, clip in s.R:
            p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
            for c in find_contours(np.pad(u * (far + 6) - d, 1, constant_values=-9.), 0.): p.addPoly([skia.Point(float((x - 1) * ST + g.x0), float((y - 1) * ST + g.y0)) for y, x in c], True)
            E.append((p, clip))
        return E
