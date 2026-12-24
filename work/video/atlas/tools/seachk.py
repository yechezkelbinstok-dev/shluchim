# every way by ship against the land: where it runs over it, away from its two harbours.   seachk.py [CLIP ...]
import sys, os, pickle, numpy as np, shapely; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import film, prep_common as pc, atlas as at
L = {}
def land(a):
    if a not in L: v = pickle.load(open(f'{at.D}/{a}/land.pkl', 'rb')); g = [shapely.make_valid(shapely.Polygon(q[0], [r for r in q[1:] if len(r) > 3])) for q in v[[k for k in sorted(v) if k < 20][-1]] if len(q[0]) > 3]; L[a] = shapely.STRtree(g)
    return L[a]
for c in sys.argv[1:] or [q for p in film.PARTS for q in p]:
    f = film.Film(c); t = land(f.area); inv = pc.tr(f.area)[1]; W = [(f'leg {i}', f.path[(f.pd >= g['d0']) & (f.pd <= g['d1'])]) for i, g in enumerate(f.C['legs']) if g['mode'] == 'sea'] + [('other', np.asarray(g['pts'], float)) for o in f.C.get('others') or [] for g in o['segs'] if g.get('mode') == 'sea']
    for n, P in W:
        if len(P) < 2: continue
        l = shapely.LineString(P); ends = shapely.MultiPoint([P[0], P[-1]]).buffer(14)
        for i in t.query(l, predicate='intersects'):
            x = l.intersection(t.geometries[i]).difference(ends)
            for g in getattr(x, 'geoms', [x]):
                if g.length > .5: m = g.interpolate(.5, normalized=True); lo, la = inv.transform(m.x * 1000, -m.y * 1000); print(c, n, f'{g.length:.1f} km over land at {la:.2f} {lo:.2f}', flush=True)
    print(c, len(W), 'ways by sea', flush=True)
