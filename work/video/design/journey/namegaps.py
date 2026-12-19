# Country names a piece leaves off: for every 2 s of the clip, each country whose land covers a good part of the picture
# (CNT_MIN of it) with no country name drawn for it anywhere on the picture, and each country name drawn with most of its
# country off the picture or at its very edge. Needs out/CLIP_clip.json, out/draw_CLIP.json (dumpdraw.js) and the canvas.
#   python3 -I namegaps.py CLIP [names.json]     (names.json: {map name: shown name}, else the clip's own guesses)
import sys, json, math, numpy as np
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
CLIP = sys.argv[1]
C = json.load(open(f'out/{CLIP}_clip.json')); DR = {d['f']: d for d in json.load(open(f'out/draw_{CLIP}.json'))}
CV = json.load(open(f"out/{C['canvas']}.json")); D = np.array(C['frames']['date']); NF = len(D)
P_ = lambda P: unary_union([Polygon(r[0], r[1:]).buffer(0) for r in P if len(r[0]) >= 3])
fills = {}
for fl in CV['fills']: fills[fl['n']] = unary_union([fills.get(fl['n'], Polygon()), P_(fl['p'])])
EV = sorted(CV.get('events', []), key=lambda e: e['d'])
import datetime as dt
def state(ms):
    G = dict(fills); day = dt.datetime.utcfromtimestamp(ms / 1000).strftime('%Y-%m-%d')
    for e in EV:
        if e['d'] > day: break
        q = P_(e['p'])
        for n in list(G): G[n] = G[n].difference(q)
        G[e['to']] = G.get(e['to'], Polygon()).union(q)
    return G
SCR = box(0, 80, 1920, 960); CNT_MIN = 0.06
seen = {}
last_day, G = None, None
for f in range(0, NF, 120):
    ms = D[f]; day = dt.datetime.utcfromtimestamp(ms / 1000).strftime('%Y-%m-%d')
    if day != last_day: G = state(ms); last_day = day
    cx, cy, s, *r = C['frames']['cam'][f]; rot = r[0] if r else 0; c, sn = math.cos(rot), math.sin(rot)
    def m2s(x, y): dx, dy = x - cx, y - cy; return 960 + s * (c * dx - sn * dy), 540 + s * (sn * dx + c * dy)
    fd = min(DR, key=lambda k: abs(k - f)); drawn = [n for n in DR[fd]['n'] if n[1] in ('country', 'add', 'region')] if fd is not None else []
    names = {n[0].replace('\n', ' ').replace('– ', '–').replace('- ', '-') for n in drawn}
    for n, g in G.items():
        if g.is_empty: continue
        sg = unary_union([Polygon([m2s(x, y) for x, y in q.exterior.coords]).buffer(0) for q in getattr(g, 'geoms', [g]) if q.geom_type == 'Polygon'])
        a = sg.intersection(SCR).area / SCR.area
        if a >= CNT_MIN:
            seen.setdefault(n, []).append((round(f / 60, 1), round(a, 2), sorted(names)))
NM = {'Polish-Lithuanian Commonwealth': ['POLAND–LITHUANIA'], 'Russian Empire': ['RUSSIAN EMPIRE', 'SOVIET UNION'], 'Kingdom of Prussia': ['PRUSSIA', 'GERMAN EMPIRE', 'GERMANY'],
      'Austria': ['AUSTRIA', 'HABSBURG MONARCHY', 'AUSTRIAN EMPIRE', 'AUSTRIA-HUNGARY'], 'Principality of Moldavia': ['OTTOMAN EMPIRE', 'MOLDAVIA'],
      'Ottoman Empire': ['OTTOMAN EMPIRE', 'TURKEY'], 'Duchy of Warsaw': ['DUCHY OF WARSAW'], 'Kingdom of Sweden': ['SWEDEN'], 'Second Polish Republic': ['POLAND'],
      'Republic of Latvia': ['LATVIA'], 'Republic of Lithuania': ['LITHUANIA'], 'Estonia': ['ESTONIA'], 'Republic of Finland': ['FINLAND'],
      'Czechoslovakia': ['CZECHOSLOVAKIA'], 'Kingdom of Romania': ['ROMANIA'], 'Kingdom of Hungary': ['HUNGARY'], 'Crimean Khanate': ['CRIMEAN KHANATE'],
      'Duchy of Courland': ['COURLAND'], 'Kingdom of Saxony': ['SAXONY'], 'Denmark': ['DENMARK']}
if len(sys.argv) > 2: NM.update(json.load(open(sys.argv[2])))
for n, v in sorted(seen.items(), key=lambda t: -len(t[1])):
    want = NM.get(n, [n.upper()]); miss = [t for t, a, nm in v if not any(w in nm for w in want)]
    runs = []
    for t in miss:
        if runs and t - runs[-1][1] <= 2.01: runs[-1][1] = t
        else: runs.append([t, t])
    print(f'{n} ({"/".join(want)}): on the picture at {len(v)} samples, unnamed at {len(miss)}: ' + ', '.join(f'{a}-{b}s' for a, b in runs[:12]))
