# Border changes of the war years on their real days, for the WW2 maps (w1939, w1939eu, w1939pl, w1940, w1940fr).
# Each of these maps is built from one Stanford month map (S1939-09: 30 Aug 1939; S1940-06: 31 May 1940), so on its own its
# borders never move. The owner: the de facto borders must change on their real dates (France, Poland ...). Here each change
# the Stanford month maps show on a map's ground in its clip's months is cut out as a piece of land, with who held it before
# and after and the day it changed hands. The month maps give only the month; the days are ours, with their sources below.
# out/NAME.json gets
#   'events': [{d, from, to, base, p}]   the pieces (map pixels, cut from the map's own fills), oldest first; base: who
#                                  holds most of the piece in the map's own fills
#   'bver':   [{d, b}]             the border lines before the first change (d ''), then after each day's changes
# The map's own 'fills' and 'borders' stay as they were. journey.html paints each piece in the colour of who holds it,
# cross-fading on the day, and cross-fades the border lines; zones_dated.py lets the occupiers' hatching go there on the day.
#   python3 -I dated_borders.py [map ...]    (in WORK/design. ../film/ww2_borders.topojson = data/history-borders-ww2.topojson,
#                                             ../film/world_all.json = data/world-all.json; setup_workdir.sh puts them there)
import os, json, sys, warnings, numpy as np
warnings.filterwarnings('ignore', category=DeprecationWarning)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # (run with -I)
from pyproj import Transformer
from shapely.geometry import shape, Polygon, MultiPolygon, box
from shapely.ops import unary_union, transform
from borders_from_fills import border_lines
# (day, Stanford month map before, month map after, from, to, cut): cut 'UKR' keeps only Western Ukraine (SOUTH below), '-UKR'
# the rest
EVENTS = [
    # Before the war (for the piece from Riga in 1930 to the war, journeys/poland.py: the map shows the borders of the 1930s,
    # the earliest month map's (Feb 1938), until each change; Europe's borders did not move from 1930 to then but for the Saar,
    # 1935, never on that clip's picture). The days, each the day the new holder came in:
    # Austria: the Anschluss, German troops in on 12 March 1938 and the law of union on 13 March
    ('1938-03-13', '1938-02-28', '1938-03-31', 'Austria', 'Germany', None),
    # the Sudetenland: the Munich agreement, German troops in from 1 October 1938 (in stages to 10 October)
    ('1938-10-01', '1938-08-30', '1938-09-30', 'Czechoslovakia', 'Germany', None),
    # Zaolzie (Teschen) to Poland: Polish troops in on 2 October 1938
    ('1938-10-02', '1938-09-30', '1938-10-31', 'Czechoslovakia', 'Poland', None),
    # the south of Slovakia and of Ruthenia to Hungary: the First Vienna Award (2 November 1938), Hungarian troops in from 5 November
    ('1938-11-05', '1938-10-31', '1938-11-30', 'Czechoslovakia', 'Hungary', None),
    # Slovakia declares itself a state on 14 March 1939; the Germans march into Bohemia and Moravia on 15 March (the Protectorate
    # proclaimed on the 16th); Hungary takes Carpatho-Ukraine from 15 March (all of it by the 18th)
    ('1939-03-14', '1939-02-28', '1939-03-31', 'Czechoslovakia', 'Slovakia', None),
    ('1939-03-15', '1939-02-28', '1939-03-31', 'Czechoslovakia', 'Protectorate of Bohemia and Moravia', None),
    ('1939-03-15', '1939-02-28', '1939-04-30', 'Czechoslovakia', 'Hungary', None),
    # Memel: ceded by Lithuania on 22 March 1939, German troops in on 23 March
    ('1939-03-23', '1939-02-28', '1939-03-31', 'Lithuania', 'Germany', None),
    # Danzig, annexed to the Reich on the first day of the war, 1 Sep 1939 (Forster's proclamation and the Reich law of that day)
    ('1939-09-01', '1939-08-30', '1939-09-30', 'Danzig', 'Germany', None),
    # western Poland annexed to the Reich, and the rest made the General Government, both in force 26 Oct 1939 (Hitler's
    # decrees of 8 and 12 Oct 1939)
    ('1939-10-26', '1939-09-30', '1939-10-31', 'Poland', 'Germany', None),
    ('1939-10-26', '1939-09-30', '1939-10-31', 'Poland', 'General Government', None),
    # Vilna and its region, handed to Lithuania by the Soviets: the Lithuanian army entered Vilna on 28 Oct 1939
    ('1939-10-28', '1939-09-30', '1939-10-31', 'Poland', 'Lithuania', None),
    # annexed by the Soviet Union by laws of its Supreme Soviet: Western Ukraine 1 Nov 1939, Western Belarus 2 Nov 1939 (split
    # as SOUTH below: today's Ukraine-Belarus border follows the line drawn between them then)
    ('1939-11-01', '1939-09-30', '1939-10-31', 'Poland', 'Soviet Union', 'UKR'),
    ('1939-11-02', '1939-09-30', '1939-10-31', 'Poland', 'Soviet Union', '-UKR'),
    # the strips of Orava and Spis given to Slovakia by the German-Slovak agreement signed in Berlin on 21 Nov 1939 (IPN)
    ('1939-11-21', '1939-10-31', '1939-11-30', 'General Government', 'Slovakia', None),
    # Finland's cessions to the Soviet Union: the Moscow peace treaty, in force at noon on 13 Mar 1940
    ('1940-03-13', '1940-02-28', '1940-03-31', 'Finland', 'Soviet Union', None),
    # Eupen-Malmedy, annexed by Hitler's decree of 18 May 1940
    ('1940-05-18', '1940-04-30', '1940-05-31', 'Belgium', 'Germany', None),
    # Alsace and Moselle, under German civil administration (Gauleiters Wagner and Burckel as Chefs der Zivilverwaltung) and
    # annexed in fact from 2 Aug 1940 (fr.wikipedia, "CdZ-Gebiet Elsass", "CdZ-Gebiet Lothringen")
    ('1940-08-02', '1940-06-30', '1940-07-31', 'France', 'Germany', None),
]
# (the month maps also split Yugoslavia in April 1941, at w1940's eastern edge: never on screen in fr1940, so left out. France
# into the occupied zone and Vichy France is the zones' work, zones1940.py)
MAPS = {'w1939': ('1938-03-01', '1940-03-31'), 'w1939eu': ('1938-03-01', '1940-03-31'), 'w1939pl': ('1938-03-01', '1940-03-31'),
        'w1940': ('1940-05-01', '1941-06-30'), 'w1940fr': ('1940-05-01', '1941-06-30')}
CAN = {'Nazi Germany': 'Germany', 'Union of Soviet Socialist Republics': 'Soviet Union', 'French Third Republic': 'France',
       'Vichy France': 'France', 'Czecho-Slovakia': 'Czechoslovakia'}                    # (one country under two names in the month maps or the map's fills)
can = lambda n: CAN.get(n, n)

def topo(path, obj):
    T = json.load(open(path)); sc, tr = T['transform']['scale'], T['transform']['translate']; arcs = []
    for a in T['arcs']:
        x = y = 0; pts = []
        for dx, dy in a: x += dx; y += dy; pts.append((x * sc[0] + tr[0], y * sc[1] + tr[1]))
        arcs.append(pts)
    def ring(ix):
        out = []
        for i in ix: p = arcs[i] if i >= 0 else arcs[~i][::-1]; out += p if not out else p[1:]
        return out
    feats = []
    for gm in T['objects'][obj]['geometries']:
        t = gm.get('type')
        if t == 'Polygon': g = {'type': 'Polygon', 'coordinates': [ring(r) for r in gm['arcs']]}
        elif t == 'MultiPolygon': g = {'type': 'MultiPolygon', 'coordinates': [[ring(r) for r in p] for p in gm['arcs']]}
        else: continue
        feats.append((gm.get('properties', {}), shape(g).buffer(0)))
    return feats
STAN = topo('../film/ww2_borders.topojson', 'borders')
MONTHS = sorted({p['date'] for p, _ in STAN})
_WA = topo('../film/world_all.json', 'areas')
# Western Ukraine and Western Belarus, as split in 1939: today's Ukraine, and what is Poland or Lithuania today south of 51.5 N
# (Przemysl, Sanok); Western Belarus the rest (today's Belarus, and Bialystok)
SOUTH = unary_union([g for p, g in _WA if p.get('country') == 'UKR'] + [box(-180, -90, 180, 51.5)]).difference(
    unary_union([g for p, g in _WA if p.get('country') == 'BLR']))
def held(owner, month, B):
    assert month in MONTHS, month
    return unary_union([g.intersection(B) for p, g in STAN if p['date'] == month and can(p['name']) == owner and g.intersects(B)])
def parts(g): return [q for q in getattr(g, 'geoms', [g]) if q.geom_type == 'Polygon' and not q.is_empty]
def polys(g): return [[[[round(x, 1), round(y, 1)] for x, y in q.exterior.coords]] + [[[round(x, 1), round(y, 1)] for x, y in i.coords] for i in q.interiors] for q in parts(g)]

SPECS = {s['name']: s for s in json.load(open('frames.json'))}
for name in sys.argv[1:] or list(MAPS):
    s = SPECS[name]; F = json.load(open(f'out/{name}.json')); W, H, k = F['W'], F['H'], s['k']
    T = Transformer.from_crs('EPSG:4326', s['proj'], always_xy=True); I = Transformer.from_crs(s['proj'], 'EPSG:4326', always_xy=True)
    xc, yc = T.transform(*s['center']); kk = k / 1000
    def to_px(x, y, z=None):
        X, Y = T.transform(np.asarray(x), np.asarray(y)); return W / 2 + (X - xc) * kk, H / 2 - (Y - yc) * kk
    ex = np.r_[np.linspace(0, W, 50), np.full(50, W), np.linspace(W, 0, 50), np.zeros(50)]; ey = np.r_[np.zeros(50), np.linspace(0, H, 50), np.full(50, H), np.linspace(H, 0, 50)]
    lo, la = I.transform(xc + (ex - W / 2) / kk, yc - (ey - H / 2) / kk); B = box(min(lo) - 4, min(la) - 3, max(lo) + 4, max(la) + 3)   # (the map's fills reach 3 degrees past its edges)
    # the Channel Islands, held by Germany from 30 June 1940 (Guernsey that day, Jersey on 1 July), have no fill of their own
    # (they are part of the United Kingdom's): on the 1940 maps they get one, so the clip can show them occupied (fr1940 'whole')
    if name.startswith('w1940') and not any(f['n'] == 'Channel Islands' for f in F['fills']):
        x0, y0 = to_px(-2.8, 49.8); x1, y1 = to_px(-2.0, 49.1)
        uk = next(f for f in F['fills'] if f['n'] == 'United Kingdom')
        ci = [q for q in uk['p'] if all(x0 <= v[0] <= x1 and y0 <= v[1] <= y1 for v in q[0])]
        if ci: uk['p'] = [q for q in uk['p'] if q not in ci]; F['fills'].append({'n': 'Channel Islands', 'p': ci}); print(name, 'Channel Islands:', len(ci), 'islands')
    a0, a1 = MAPS[name]; evs = []
    for d, m0, m1, fr, to, cut in EVENTS:
        if not a0 <= d <= a1: continue
        P = held(fr, m0, B).intersection(held(to, m1, B))
        if cut == 'UKR': P = P.intersection(SOUTH)
        elif cut == '-UKR': P = P.difference(SOUTH)
        P = transform(to_px, P).buffer(0)
        P = unary_union([q for q in parts(P) if q.area >= 1.0])
        if P.is_empty: continue
        gone = not any(can(p['name']) == fr and p['date'] == m1 and g.intersects(B) for p, g in STAN)
        evs.append((d, fr, to, P, gone))
    if not evs: print(name, 'no changes on this map'); continue
    # the map's own fills by country (one name per country)
    G = {}
    for fl in F['fills']:
        for p in fl['p']:
            if len(p[0]) >= 3: G.setdefault(can(fl['n']), []).append(Polygon(p[0], p[1:]).buffer(0))
    G = {n: unary_union(v) for n, v in G.items()}
    G0 = dict(G)                                    # (as the map's fills have it, for each piece's 'base')
    thin = max(0.7, 0.35 * k)                       # (a sliver: under about 0.7 km or 0.7 px across)
    def tidy(owners, near):
        """slivers left by a cut (the map's fills are a little simplified, the month maps not) go to the neighbour they
        share most edge with"""
        for o in owners:
            if o not in G: continue
            keep, drop = [], []
            for q in parts(G[o]):
                (drop if q.intersects(near) and (q.area < 4 * thin * thin or q.buffer(-thin).is_empty) else keep).append(q)
            if not drop: continue
            G[o] = unary_union(keep) if keep else Polygon()
            for q in drop:
                best = max((n for n in G if n != o and not G[n].is_empty), key=lambda n: q.buffer(thin).intersection(G[n]).area)
                if q.buffer(thin).intersection(G[best]).area > 0: G[best] = G[best].union(q)
    def move(P, fr, to):
        take = P.intersection(G.get(fr, Polygon()))
        if take.is_empty: return
        G[fr] = G[fr].difference(take); G[to] = G.get(to, Polygon()).union(take); tidy([fr, to], P.buffer(3))
    # before the first change: each piece back with whoever held it then (the map of 31 May 1940 already has Eupen-Malmedy
    # German); latest change first
    for d, fr, to, P, gone in reversed(evs): move(P, to, fr)
    def version():
        return [{'n': n, 'p': polys(g)} for n, g in G.items() if not g.is_empty]
    bver = [{'d': '', 'b': border_lines(F, k, version())}]; out = []
    for i, (d, fr, to, P, gone) in enumerate(evs):
        before = G.get(to, Polygon())
        move(P, fr, to)
        if gone and not any(e[1] == fr for e in evs[i + 1:]) and fr in G and not G[fr].is_empty:
            # the last of a country that is no more (Poland): each leftover bit to the neighbour it shares most edge with
            rest = G.pop(fr)
            for q in parts(rest):
                best = max(G, key=lambda n: q.buffer(thin).intersection(G[n]).area)
                if q.buffer(thin).intersection(G[best]).area > 0: G[best] = G[best].union(q)
            print(f'  {fr}: {len(parts(rest))} leftover bits, {round(rest.area / k / k)} map km2, shared out')
        piece = G[to].difference(before).buffer(0)
        piece = unary_union([q for q in parts(piece) if q.area >= 1.0])
        base = max(G0, key=lambda n: piece.intersection(G0[n]).area) if not piece.is_empty else ''
        out.append({'d': d, 'from': fr, 'to': to, 'base': base, 'p': polys(piece)})
        print(f'  {d} {fr} -> {to}: {round(piece.area / k / k)} map km2 in {len(parts(piece))} pieces')
        if i + 1 == len(evs) or evs[i + 1][0] != d: bver.append({'d': d, 'b': border_lines(F, k, version())})
    F['events'] = out; F['bver'] = bver
    print(name, len(out), 'changes,', len(bver), 'border versions,', [len(v['b']) for v in bver], 'lines')
    json.dump(F, open(f'out/{name}.json', 'w'), separators=(',', ':'), ensure_ascii=False)
