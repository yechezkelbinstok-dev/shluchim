# mark, on a rendered frame, the middle of the land of a country that is on the picture (red cross) and where its name is
import sys, json, math, subprocess, numpy as np
sys.path.insert(0, '/home/user/shetachim/work/video/design/journey'); import namecentre as N
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
from PIL import Image, ImageDraw
clip, name, t, video, out = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4], sys.argv[5]
C = json.load(open(f'out/{clip}_clip.json')); CV = json.load(open(f"out/{C['canvas']}.json")); cfg = json.load(open(f'/home/user/shetachim/work/video/design/journey/journeys/names/cfg/{clip}.json'))
fill = [q['fill'] for q in cfg['names'] if N.key(q['name']) == name][0]
f = int(round(t * 60)); cx, cy, s = C['frames']['cam'][f][:3]; r = C['frames']['cam'][f][3] if len(C['frames']['cam'][f]) > 3 else 0
import datetime as dt
D = C['frames']['date']; day = dt.datetime.fromtimestamp(D[f] / 1000, dt.timezone.utc).strftime('%Y-%m-%d')
fills = {}
for fl in CV['fills']: fills[fl['n']] = unary_union([fills.get(fl['n'], Polygon()), N.P_(fl['p'])])
G = dict(fills)
for e in sorted(CV.get('events', []), key=lambda e: e['d']):
    if e['d'] > day: break
    q = N.P_(e['p'])
    for n in list(G):
        if not G[n].is_empty and G[n].intersects(q): G[n] = G[n].difference(q)
    G[e['to']] = G.get(e['to'], Polygon()).union(q)
g = unary_union([G.get(n, Polygon()) for n in fill]); c_, s_ = math.cos(r), math.sin(r)
corners = [(cx + (c_ * u + s_ * v) / s, cy + (-s_ * u + c_ * v) / s) for u, v in ((-960, -460), (960, -460), (960, 420), (-960, 420))]
vis = g.intersection(Polygon(corners)); m = vis.centroid
def S(x, y): dx, dy = x - cx, y - cy; return 960 + s * (c_ * dx - s_ * dy), 540 + s * (s_ * dx + c_ * dy)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', video, '-frames:v', '1', out], check=True)
im = Image.open(out).convert('RGB'); d = ImageDraw.Draw(im)
X, Y = S(m.x, m.y); d.line((X - 25, Y, X + 25, Y), fill=(255, 0, 0), width=5); d.line((X, Y - 25, X, Y + 25), fill=(255, 0, 0), width=5)
for poly in getattr(vis, 'geoms', [vis]):
    if poly.geom_type == 'Polygon': d.line([S(*p) for p in poly.exterior.coords], fill=(255, 0, 0), width=2)
im.save(out); print(name, t, 'middle of the land on the picture at', round(X), round(Y))
