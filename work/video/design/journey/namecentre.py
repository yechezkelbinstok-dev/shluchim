# How well each country name sits in its country, as a viewer sees it: for every stretch a name is shown (the built clip's
# labels_add 'wins'), every half second, where the name is on the picture against the part of its country that is on the
# picture (the owner, Dec 23: UNITED STATES "on New England when the Rebbe and his mother are coming to NYC"). Prints the
# stretches whose name sits far from the middle of the land you can see: 'off' is the distance from that middle in units of
# the land's own size on the picture (the square root of its area there), 0 = right in the middle, 0.5 = well to one side.
#   python3 -I namecentre.py CLIP [CLIP ...]     (run in the build folder, after a build; reads journeys/names/cfg/CLIP.json)
import sys, os, json, math, datetime as dt, numpy as np
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
J_DIR = os.environ.get('JDIR', os.path.dirname(os.path.abspath(__file__)))
key = lambda t: t.replace('\n', ' ').replace('– ', '–').strip()
P_ = lambda Q: unary_union([Polygon(r[0], r[1:]).buffer(0) for r in Q if len(r[0]) >= 3])

def check(CLIP, limit=0.35):
    C = json.load(open(f'out/{CLIP}_clip.json')); CV = json.load(open(f"out/{C['canvas']}.json"))
    cfg = json.load(open(f'{J_DIR}/journeys/names/cfg/{CLIP}.json'))
    FILL = {key(q['name']): q['fill'] for q in cfg['names']}
    cam = C['frames']['cam']; D = np.array(C['frames']['date'], dtype=np.int64); NF = len(cam)
    fills = {}
    for fl in CV['fills']: fills[fl['n']] = unary_union([fills.get(fl['n'], Polygon()), P_(fl['p'])])
    EV = sorted(CV.get('events', []), key=lambda e: e['d'])
    days = [dt.datetime.fromtimestamp(x / 1000, dt.timezone.utc).strftime('%Y-%m-%d') for x in D]
    nev = np.array([sum(1 for e in EV if e['d'] <= dd) for dd in days]); st = {}
    def state(k):
        if k not in st:
            j = max([i for i in st if i < k], default=0); G = dict(st[j]) if j in st else dict(fills)
            for e in EV[j:k]:
                q = P_(e['p'])
                for n in list(G):
                    if not G[n].is_empty and G[n].intersects(q): G[n] = G[n].difference(q)
                G[e['to']] = G.get(e['to'], Polygon()).union(q)
            st[k] = G
        return st[k]
    rows = []
    for q in C.get('labels_add', []):
        nm = key(q['name'])
        if nm not in FILL: continue
        x, y = q['x'], q['y']; mv = sorted(q.get('moves') or [])
        for a, b in q.get('wins', []):
            offs = []
            for f in range(int(a), int(b), 30):
                px, py = x, y
                for fm, x1, y1, *_ in mv:
                    if f >= fm: px, py = x1, y1
                cx, cy, s = cam[f][:3]; r = cam[f][3] if len(cam[f]) > 3 else 0.0
                g = unary_union([state(nev[f]).get(n, Polygon()) for n in FILL[nm]])
                if g.is_empty: continue
                vis = g.intersection(box(cx - 1300 / s, cy - 1300 / s, cx + 1300 / s, cy + 1300 / s))
                # (the land on the picture: the picture's own box, turned with the camera)
                c_, s_ = math.cos(r), math.sin(r)
                corners = [(cx + (c_ * u + s_ * v) / s, cy + (-s_ * u + c_ * v) / s) for u, v in ((-960, -460), (960, -460), (960, 420), (-960, 420))]
                vis = vis.intersection(Polygon(corners))
                if vis.is_empty or vis.area * s * s < 2000: continue
                m = vis.centroid; d = math.hypot(px - m.x, py - m.y) * s / math.sqrt(vis.area * s * s)
                offs.append((d, f))
            if not offs: continue
            worst = max(offs); mean = sum(o for o, _ in offs) / len(offs)
            rows.append((round(mean, 2), round(worst[0], 2), CLIP, q['name'].replace('\n', ' '), round(a / 60, 1), round(b / 60, 1), round(worst[1] / 60, 1)))
    return rows

if __name__ == '__main__':
    allr = []
    for c in sys.argv[1:]: allr += check(c)
    allr.sort(reverse=True)
    print('mean off | worst off | clip | name | shown from-to s | worst at s')
    for r in allr: print(*r, sep=' | ')
