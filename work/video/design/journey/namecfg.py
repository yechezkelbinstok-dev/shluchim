# A first name config for nameplan2.py, from the piece itself: every country of the map that covers a good part of the picture
# for a second or more, under its display name (journey.py's NICE, or the map's own), most seen first, with a two-line form
# for names of two or more words. Edit by hand after (a name that changes with the date: from/until).
#   python3 -I namecfg.py CLIP PREV > journeys/names/cfg/CLIP.json      (run in the build folder, after a build)
import sys, json, re, datetime as dt, numpy as np
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
CLIP, PREV = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] != 'null' else None)
src = open('/home/user/shetachim/work/video/design/journey/journey.py').read()
i = src.index('NICE = {') + 7; d_ = 0
for j_, ch in enumerate(src[i:]):
    d_ += ch == '{'; d_ -= ch == '}'
    if d_ == 0: break
NICE = eval(src[i:i + j_ + 1])
C = json.load(open(f'out/{CLIP}_clip.json')); CV = json.load(open(f"out/{C['canvas']}.json")); D = C['frames']['date']; NF = len(D)
P_ = lambda Q: unary_union([Polygon(r[0], r[1:]).buffer(0) for r in Q if len(r[0]) >= 3])
fills = {}
for fl in CV['fills']: fills[fl['n']] = unary_union([fills.get(fl['n'], Polygon()), P_(fl['p'])])
EV = sorted(CV.get('events', []), key=lambda e: e['d'])
seen = {}; last = None
for f in range(0, NF, 60):
    day = dt.datetime.fromtimestamp(D[f] / 1000, dt.timezone.utc).strftime('%Y-%m-%d')
    if day != last:
        G = dict(fills)
        for e in EV:
            if e['d'] > day: break
            q = P_(e['p'])
            for n in list(G): G[n] = G[n].difference(q)
            G[e['to']] = G.get(e['to'], Polygon()).union(q)
        last = day
    cx, cy, s = C['frames']['cam'][f][:3]; scr = box(cx - 960 / s, cy - 460 / s, cx + 960 / s, cy + 420 / s)
    for n, g in G.items():
        if g.is_empty: continue
        a = g.intersection(scr).area / scr.area
        if a >= 0.03: seen[n] = seen.get(n, 0) + 1
out = []
for n, k in sorted(seen.items(), key=lambda t: -t[1]):
    name = NICE.get(n) or (n.upper() if len(n.split()) <= 2 and not any(w in n for w in ('Kingdom', 'Republic', 'Empire', 'Duchy', 'Principality', 'State', 'Free', 'Mandate', 'British', 'French', 'Italian', 'Spanish', 'Portuguese', 'Belgian', 'Occupied', 'Held', 'Protectorate')) else None)
    if not name or k < 2: continue
    w = name.split(' '); two = None
    if len(w) >= 2:
        best = min(range(1, len(w)), key=lambda j: abs(len(' '.join(w[:j])) - len(' '.join(w[j:]))))
        two = ' '.join(w[:best]) + '\n' + ' '.join(w[best:])
    elif '-' in name and len(name) > 9: two = name.replace('-', '-\n', 1)
    q = {'name': name, 'fill': [n], 'min': 0.04 if k > 20 else 0.03}
    if two: q['two'] = two
    if len(name) > 11: q['small'] = True
    out.append(q)
print(json.dumps({'prev': PREV, 'names': out}, ensure_ascii=False, indent=1))
