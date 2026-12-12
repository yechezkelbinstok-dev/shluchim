# Still-frame designs: projects everything into pixels for one frame and writes frame JSON + a terrain image.
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); from jewish_names import jewish
import json, sys, math, numpy as np, cv2
from pyproj import Transformer
from shapely.geometry import shape, box, LineString, Polygon, mapping
from shapely.ops import unary_union
W, H = 1920, 1080
FILM = json.load(open('../film/film.json'))
LAND = [shape(f['geometry']) for f in json.load(open('land.json'))['features'] if f['geometry']]
LAKES = [shape(f['geometry']) for f in json.load(open('lakes.json'))['features'] if f['geometry']]
RIV = [(f['properties'].get('name') or '', f['properties'].get('scalerank', 9), shape(f['geometry'])) for f in json.load(open('rivers8.json'))['features'] if f['geometry']]
_sl = json.load(open('states_lines.json')); STL = [shape(g) for g in (_sl.get('geometries') or [f['geometry'] for f in _sl.get('features', [])]) if g]
STP = [(f['properties']['name'], f['geometry']['coordinates']) for f in json.load(open('states_pts.json'))['features']]
SR = None
RIVNAME = {'Daugava': 'Western Dvina', 'Dnipro': 'Dnieper', 'Dnepre': 'Dnieper', 'Neman': 'Niemen', 'Neris': 'Vilia', 'Pripyat': 'Pripet',
           'Bug': 'Bug', 'Desna': 'Desna', 'Dniester': 'Dniester', 'Vistula': 'Vistula', 'Hudson': 'Hudson', 'Delaware': 'Delaware',
           'Potomac': 'Potomac', 'Ohio': 'Ohio', 'Mississippi': 'Mississippi', 'Illinois': 'Illinois', 'Susquehanna': 'Susquehanna',
           'Connecticut': 'Connecticut', 'Mohawk': 'Mohawk', 'Allegheny': 'Allegheny', 'Volga': 'Volga', 'Oka': 'Oka', 'Berezina': 'Berezina', 'Sozh': 'Sozh'}
def frame(spec):
    global W, H; W, H = spec.get('W', 1920), spec.get('H', 1080)
    T = Transformer.from_crs('EPSG:4326', spec['proj'], always_xy=True); I = Transformer.from_crs(spec['proj'], 'EPSG:4326', always_xy=True)
    xc, yc = T.transform(*spec['center']); k = spec['k'] / 1000.0   # px per metre
    def px(lon, lat):
        x, y = T.transform(lon, lat); return (W / 2 + (np.asarray(x) - xc) * k, H / 2 - (np.asarray(y) - yc) * k)
    # the view in lon/lat (edges sampled), plus margin
    ex = np.concatenate([np.linspace(0, W, 40), np.full(40, W), np.linspace(W, 0, 40), np.zeros(40)])
    ey = np.concatenate([np.zeros(40), np.linspace(0, H, 40), np.full(40, H), np.linspace(H, 0, 40)])
    lo, la = I.transform(xc + (ex - W / 2) / k, yc - (ey - H / 2) / k)
    VB = box(min(lo) - 3, min(la) - 2, max(lo) + 3, max(la) + 2)
    def ring_px(cs, step=1):
        cs = np.asarray(cs)[::step]; x, y = px(cs[:, 0], cs[:, 1]); return [[round(a, 1), round(b, 1)] for a, b in zip(x, y)]
    def polys_px(geoms):
        out = []
        for g in geoms:
            if not g.intersects(VB): continue
            g = g.intersection(VB)
            for p in getattr(g, 'geoms', [g]):
                if p.geom_type == 'Polygon' and not p.is_empty: out.append([ring_px(p.exterior.coords)] + [ring_px(i.coords) for i in p.interiors])
        return out
    def lines_px(geoms):
        out = []
        for g in geoms:
            if not g.intersects(VB): continue
            g = g.intersection(VB)
            for l in getattr(g, 'geoms', [g]):
                if l.geom_type == 'LineString' and len(l.coords) > 1: out.append(ring_px(l.coords))
        return out
    F = {'W': W, 'H': H}
    F['land'] = polys_px(LAND); F['lakes'] = polys_px([g.buffer(0) for g in LAKES])
    F['rivers'] = lines_px([g for n, r, g in RIV if r <= spec.get('river_rank', 7)])
    # country tints and borders of the year
    st = FILM['sets'][spec['set']]
    F['fills'] = []
    for f in st['f']:
        geoms = [Polygon(r[0], r[1:]).buffer(0) for r in f['r']]
        pp = polys_px(geoms)
        if pp: F['fills'].append({'n': f['n'], 'p': pp})
    F['borders'] = lines_px([LineString(l) for l in st['b'] if len(l) > 1])
    F['states'] = lines_px(STL) if spec.get('states') else []
    F['state_names'] = [[*map(float, px(*c)), n] for n, c in STP] if spec.get('states') else []
    # graticule
    gr = []
    for L in range(-180, 181, 5): gr.append(ring_px([[L, a] for a in np.linspace(-80, 85, 120)]))
    for A in range(-80, 86, 5): gr.append(ring_px([[o, A] for o in np.linspace(-180, 180, 400)]))
    F['grat'] = gr
    # river labels: snap each wanted name to its longest visible piece, at the middle, along the line
    rl = []
    for n, r, g in RIV:
        nm = RIVNAME.get(n)
        if not nm or nm in spec.get('skip_rivers', []) or not g.intersects(VB): continue
        g2 = g.intersection(VB)
        for l in getattr(g2, 'geoms', [g2]):
            if l.geom_type != 'LineString' or l.length < 1.2: continue
            m = l.interpolate(0.5, normalized=True); a = l.interpolate(0.42, normalized=True); b = l.interpolate(0.58, normalized=True)
            (x, y), (x1, y1), (x2, y2) = [tuple(map(float, px(p.x, p.y))) for p in (m, a, b)]
            ang = math.atan2(y2 - y1, x2 - x1)
            if ang > math.pi / 2: ang -= math.pi
            if ang < -math.pi / 2: ang += math.pi
            rl.append([round(x, 1), round(y, 1), round(ang, 3), nm, l.length])
    best = {}
    for x, y, a, nm, ln in rl:
        if nm not in best or ln > best[nm][4]: best[nm] = [x, y, a, nm, ln]
    F['river_labels'] = [v[:4] for v in best.values()]
    F['towns'] = [[*map(float, px(t[0], t[1])), jewish(t[2], t[0], t[1]), t[3]] for t in spec.get('towns', [])]
    F['regions'] = [[*map(float, px(r[0], r[1])), r[2], r[3]] for r in spec.get('regions', [])]
    F['story'] = [dict(s, x=float(px(s['lon'], s['lat'])[0]), y=float(px(s['lon'], s['lat'])[1])) for s in spec.get('story', [])]
    if spec.get('route'):
        rt = spec['route']; dense = []
        for (a0, b0), (a1, b1) in zip(rt, rt[1:]):
            for u in np.linspace(0, 1, 60, endpoint=False): dense.append([a0 + (a1 - a0) * u, b0 + (b1 - b0) * u])
        dense.append(rt[-1]); F['route'] = ring_px(dense); F['progress'] = spec.get('progress', 1)
    if spec.get('trail'):
        rt = spec['trail']; dense = []
        for (a0, b0), (a1, b1) in zip(rt, rt[1:]):
            for u in np.linspace(0, 1, 40, endpoint=False): dense.append([a0 + (a1 - a0) * u, b0 + (b1 - b0) * u])
        dense.append(rt[-1]); F['trail'] = ring_px(dense)
    for key in ('heb', 'en', 'chapter', 'caption', 'name'): F[key] = spec.get(key, '')
    F['km_per_px'] = 1 / (k * 1000)
    # terrain: sample the shaded relief for every pixel
    global SR
    if SR is None: SR = cv2.imread('ne/SR_HR.tif', cv2.IMREAD_GRAYSCALE)
    gx, gy = np.meshgrid(np.arange(W, dtype=np.float64), np.arange(H, dtype=np.float64))
    lo, la = I.transform(xc + (gx - W / 2) / k, yc - (gy - H / 2) / k)
    mx = ((np.asarray(lo) + 180) * 60 - 0.5).astype(np.float32); my = ((90 - np.asarray(la)) * 60 - 0.5).astype(np.float32)
    rel = cv2.remap(SR, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    cv2.imwrite(f"out/{spec['name']}_relief.png", rel)
    json.dump(F, open(f"out/{spec['name']}.json", 'w'), separators=(',', ':'), ensure_ascii=False)
    print('frame', spec['name'], len(F['land']), len(F['fills']), len(F['rivers']), flush=True)
if __name__ == '__main__':
    import os; os.makedirs('out', exist_ok=True)
    for s in json.load(open(sys.argv[1])): frame(s)
