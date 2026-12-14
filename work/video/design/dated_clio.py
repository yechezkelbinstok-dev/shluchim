# Border changes of the Alter Rebbe's years (1745-1812) on their real days, for the w1745 map (its set A1745 is Cliopatria's
# 1745, from work/history/clio_sets.py). Each change Cliopatria shows on the map's ground in those years is cut out as a piece
# of land, with who held it before and after and the day it changed hands: Cliopatria gives only the year, the days are ours,
# with their sources below. The wartime occupations Cliopatria draws as land changing hands (East Prussia 1758-62, Moldavia
# and the Crimean Khanate's steppe from 1769, Moldavia again 1806-12, Napoleon's march of 1812) are left out: only what was
# annexed by a treaty or a decree. The French-held land of 1812 is the clip's own (zones).
# Same output as dated_borders.py, which journey.html reads:
#   'events': [{d, from, to, base, p}]   the pieces (map pixels), oldest first; base: who holds most of it on the map's fills
#   'bver':   [{d, b}]                   the border lines before the first change (d ''), then after each day's changes
#   python3 -I dated_clio.py REPO w1745      (in WORK/design; REPO for data/history-borders.topojson and work/history)
import os, sys, json, warnings, numpy as np
warnings.filterwarnings('ignore', category=DeprecationWarning)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO = sys.argv[1]; sys.path.insert(0, os.path.join(REPO, 'work', 'history'))
from pyproj import Transformer
from shapely.geometry import Polygon, box
from shapely.ops import unary_union, transform
from borders_from_fills import border_lines
from clio_sets import topo, polities
PLC = 'Polish-Lithuanian Commonwealth'
# (day, who held it, a year Cliopatria shows them holding it, who took it, a year Cliopatria shows them holding it)
EVENTS = [
    # the first partition: the partition treaties signed in St Petersburg, 5 Aug 1772
    ('1772-08-05', PLC, 1771, 'Russian Empire', 1772),
    ('1772-08-05', PLC, 1771, 'Kingdom of Prussia', 1772),
    ('1772-08-05', PLC, 1771, 'Austria', 1772),
    # the treaty of Kuchuk Kainarji, 21 Jul 1774: Azov, Kerch, Kinburn and the steppe north of the Crimea to Russia
    ('1774-07-21', 'Ottoman Empire', 1768, 'Russian Empire', 1775),
    ('1774-07-21', 'Crimean Khanate', 1768, 'Russian Empire', 1775),
    # Bukovina, from Moldavia to Austria: the convention of Constantinople, 7 May 1775
    ('1775-05-07', 'Principality of Moldavia', 1768, 'Austria', 1775),
    # the Crimean Khanate annexed: Catherine's manifesto of 8 Apr 1783 (19 Apr new style)
    ('1783-04-19', 'Crimean Khanate', 1782, 'Russian Empire', 1783),
    # the treaty of Jassy, 9 Jan 1792: the land between the Bug and the Dniester to Russia
    ('1792-01-09', 'Ottoman Empire', 1790, 'Russian Empire', 1792),
    # the second partition: the Russian-Prussian treaty of 23 Jan 1793 (Cliopatria has it in 1792)
    ('1793-01-23', PLC, 1791, 'Russian Empire', 1792),
    ('1793-01-23', PLC, 1791, 'Kingdom of Prussia', 1792),
    # Courland: its diet submits to Russia, and Catherine's manifesto of 15 Apr 1795 annexes it
    ('1795-04-15', 'Duchy of Courland', 1793, 'Russian Empire', 1794),
    # the third partition: the treaty of 24 Oct 1795 (Cliopatria has it in 1794)
    ('1795-10-24', PLC, 1793, 'Russian Empire', 1794),
    ('1795-10-24', PLC, 1793, 'Kingdom of Prussia', 1794),
    ('1795-10-24', PLC, 1793, 'Austria', 1794),
    # the treaties of Tilsit, 7-9 Jul 1807: the Duchy of Warsaw out of Prussia's share of Poland (Cliopatria draws it as the
    # French empire's until 1809), and the Bialystok district to Russia
    ('1807-07-09', 'Kingdom of Prussia', 1806, 'Duchy of Warsaw', 1810),
    ('1807-07-09', 'Kingdom of Prussia', 1806, 'Russian Empire', 1809),
    # Finland, from Sweden to Russia: the treaty of Fredrikshamn, 17 Sep 1809
    ('1809-09-17', 'Kingdom of Sweden', 1808, 'Russian Empire', 1809),
    # the treaty of Schonbrunn, 14 Oct 1809: western Galicia to the Duchy of Warsaw (Cliopatria has it in 1811). (The Tarnopol
    # district, given to Russia then and back to Austria in 1815, Cliopatria leaves Austrian: left so, as the clip never shows it
    # after 1809)
    ('1809-10-14', 'Austria', 1808, 'Duchy of Warsaw', 1812),
    # Bessarabia, from Moldavia and the Ottomans to Russia: the treaty of Bucharest, 28 May 1812 (Cliopatria draws all of
    # Moldavia Russian from 1807 to 1813, the years of the war and its occupation: what Russia keeps is what it holds in 1814)
    ('1812-05-28', 'Principality of Moldavia', 1805, 'Russian Empire', 1814),
    ('1812-05-28', 'Ottoman Empire', 1805, 'Russian Empire', 1814),
]
def parts(g): return [q for q in getattr(g, 'geoms', [g]) if q.geom_type == 'Polygon' and not q.is_empty]
def polys(g): return [[[[round(x, 1), round(y, 1)] for x, y in q.exterior.coords]] + [[[round(x, 1), round(y, 1)] for x, y in i.coords] for i in q.interiors] for q in parts(g)]

feats = topo(os.path.join(REPO, 'data', 'history-borders.topojson'))
SPECS = {s['name']: s for s in json.load(open('frames.json'))}
for name in sys.argv[2:]:
    s = SPECS[name]; F = json.load(open(f'out/{name}.json')); W, H, k = F['W'], F['H'], s['k']
    T = Transformer.from_crs('EPSG:4326', s['proj'], always_xy=True); xc, yc = T.transform(*s['center']); kk = k / 1000
    def to_px(x, y, z=None):
        X, Y = T.transform(np.asarray(x), np.asarray(y)); return W / 2 + (X - xc) * kk, H / 2 - (Y - yc) * kk
    MB = box(-3 * W, -3 * H, 4 * W, 4 * H)
    YC = {}
    def held(owner, year):
        if year not in YC:
            YC[year] = {n: transform(to_px, g).buffer(0).intersection(MB) for n, g in polities(feats, year).items()}
        return YC[year].get(owner, Polygon())
    G = {}
    for fl in F['fills']:
        for p in fl['p']:
            if len(p[0]) >= 3: G.setdefault(fl['n'], []).append(Polygon(p[0], p[1:]).buffer(0))
    G = {n: unary_union(v) for n, v in G.items()}; G0 = dict(G)
    thin = max(0.7, 0.35 * k)
    def tidy(owners, near):
        """slivers left by a cut (the map's fills are a little simplified, Cliopatria's shapes not) go to the neighbour they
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
    def version(): return [{'n': n, 'p': polys(g)} for n, g in G.items() if not g.is_empty]
    bver = [{'d': '', 'b': border_lines(F, k, version())}]; out = []
    # (a country that is no more after its last change: Poland-Lithuania, Courland, the Crimean Khanate)
    last = {}
    for i, e in enumerate(EVENTS): last[e[1]] = i
    gone_after = {fr for fr in last if fr in (PLC, 'Duchy of Courland', 'Crimean Khanate')}
    I = Transformer.from_crs(s['proj'], 'EPSG:4326', always_xy=True)
    lonlat = lambda x, y: I.transform(xc + (x - W / 2) / kk, yc - (y - H / 2) / kk)
    for i, (d, fr, y0, to, y1) in enumerate(EVENTS):
        P = held(fr, y0).intersection(held(to, y1)).buffer(0)
        P = unary_union([q for q in parts(P) if q.area >= 1.0])
        snap = dict(G)
        take = P.intersection(G.get(fr, Polygon())) if not P.is_empty else Polygon()
        if not take.is_empty:
            G[fr] = G[fr].difference(take); G[to] = G.get(to, Polygon()).union(take); tidy([fr, to], P.buffer(3))
        if fr in gone_after and last[fr] == i and fr in G and not G[fr].is_empty:
            rest = G.pop(fr)
            for q in parts(rest):
                best = max(G, key=lambda n: q.buffer(thin).intersection(G[n]).area)
                if q.buffer(thin).intersection(G[best]).area > 0: G[best] = G[best].union(q)
                if q.area / k / k > 300: print(f'    leftover {round(q.area / k / k)} km2 at {tuple(round(v, 2) for v in lonlat(q.centroid.x, q.centroid.y))} -> {best}')
            print(f'  {fr}: {len(parts(rest))} leftover bits, {round(rest.area / k / k)} km2, shared out')
        # every country's gain this time is a piece of its own (the leftover bits of a country that is no more too, so each
        # is painted in its new owner's colour on the day, as the border lines have it)
        for c in G:
            piece = G[c].difference(snap.get(c, Polygon())).buffer(0)
            piece = unary_union([q for q in parts(piece) if q.area >= 1.0])
            if piece.is_empty or piece.area / k / k < 20: continue          # (slivers of the cuts, a few km2: too small to see)
            base = max(G0, key=lambda n: piece.intersection(G0[n]).area)
            out.append({'d': d, 'from': fr, 'to': c, 'base': base, 'p': polys(piece)})
            print(f'  {d} {fr} -> {c}: {round(piece.area / k / k)} km2 in {len(parts(piece))} pieces (base {base})')
        if i + 1 == len(EVENTS) or EVENTS[i + 1][0] != d: bver.append({'d': d, 'b': border_lines(F, k, version())})
    F['events'] = out; F['bver'] = bver
    print(name, len(out), 'changes,', len(bver), 'border versions,', [len(v['b']) for v in bver], 'lines')
    json.dump(F, open(f'out/{name}.json', 'w'), separators=(',', ':'), ensure_ascii=False)
