# Give a built map new country fills from its border set in ../film/film.json (the 1915 and 1929 sets are now made from
# CShapes by work/history/cshapes_sets.py, Dec 14), keeping everything else on it: the land, relief, rivers and names. Each
# fill is the set's country as design.py draws it, cut to the map's own land (a sharper map that lies over another, made by
# warp_canvas.py, covers only its own piece). Run merge_borders.py after it for the borders, then, on the Riga-to-Riga maps,
# fix_border_ends.py.
#   python3 -I reborder.py w1929eu m1929eu ...      (in the work folder's design/)
import json, sys, numpy as np
from pyproj import Transformer
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
FILM = json.load(open('../film/film.json')); SPECS = {s['name']: s for s in json.load(open('frames.json'))}
def pg(rings): return Polygon(rings[0], [r for r in rings[1:] if len(r) > 3]).buffer(0)
for n in sys.argv[1:]:
    s = SPECS[n]; W, H = s.get('W', 1920), s.get('H', 1080)
    T = Transformer.from_crs('EPSG:4326', s['proj'], always_xy=True); I = Transformer.from_crs(s['proj'], 'EPSG:4326', always_xy=True)
    xc, yc = T.transform(*s['center']); k = s['k'] / 1000
    def px(cs):
        c = np.asarray(cs); x, y = T.transform(c[:, 0], c[:, 1]); return np.stack([W / 2 + (x - xc) * k, H / 2 - (y - yc) * k], 1)
    F = json.load(open(f'out/{n}.json'))
    cover = unary_union([pg(r) for r in F['land'] if len(r[0]) > 3]).buffer(0.5)
    # its lon/lat box (the cover's edges sampled), with design.py's margin
    x0, y0, x1, y1 = cover.bounds; t = np.linspace(0, 1, 40)
    ex = np.concatenate([x0 + (x1 - x0) * t, np.full(40, x1), x1 - (x1 - x0) * t, np.full(40, x0)])
    ey = np.concatenate([np.full(40, y0), y0 + (y1 - y0) * t, np.full(40, y1), y1 - (y1 - y0) * t])
    lo, la = I.transform(xc + (ex - W / 2) / k, yc - (ey - H / 2) / k)
    VB = box(min(lo) - 3, min(la) - 2, max(lo) + 3, max(la) + 2)
    fills = []
    for f in FILM['sets'][s['set']]['f']:
        out = []
        for r in f['r']:
            g = pg(r)
            if not g.intersects(VB): continue
            gv = g.intersection(VB)
            for p in getattr(gv, 'geoms', [gv]):
                if p.geom_type != 'Polygon' or p.is_empty: continue
                q = Polygon(px(p.exterior.coords), [px(i.coords) for i in p.interiors]).buffer(0).intersection(cover)
                for e in getattr(q, 'geoms', [q]):
                    if e.geom_type == 'Polygon' and e.area > 0.5:
                        out.append([[[round(a, 1), round(b, 1)] for a, b in e.exterior.coords]] + [[[round(a, 1), round(b, 1)] for a, b in i.coords] for i in e.interiors])
        if out: fills.append({'n': f['n'], 'p': out})
    print(n, s['set'], 'fills', len(F['fills']), '->', len(fills), flush=True)
    F['fills'] = fills
    json.dump(F, open(f'out/{n}.json', 'w'), separators=(',', ':'), ensure_ascii=False)
