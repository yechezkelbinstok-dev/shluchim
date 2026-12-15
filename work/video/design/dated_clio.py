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
from shapely.geometry import Polygon, LineString, Point, box, shape
from shapely.ops import unary_union, transform, split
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
# The Mitteler Rebbe's map (w1813) goes on from there. Its fills are Cliopatria's 1745, so the names of 1745 that had changed by
# 1813 are put right first (no line moves: the land is the same, and the clip never shows the west before 1825)
RENAME_1813 = {'Electorate of Saxony': 'Kingdom of Saxony', 'Duchy of Bavaria': 'Kingdom of Bavaria',
               'Kingdom of Great Britain': 'United Kingdom', 'Electorate of Hanover': 'Kingdom of Hanover'}
# Then the Final Act of the Congress of Vienna, 9 Jun 1815: the Duchy of Warsaw shared out (the Kingdom of Poland to the Tsar,
# Posen to Prussia, Cracow a free city), half of Saxony and Swedish Pomerania to Prussia, and the rest of the west as the
# peace left it, from CShapes Europe (the owner, Dec 14: CShapes Europe from 1816). The rest of the west goes over on the same
# day (Norway to Sweden in Nov 1814, the German states, France's borders of 1814 ...): the clip never shows it before 1825.
VIENNA, CS_YEAR = '1815-06-09', 1825
KEEP_1815 = {'Russian Empire', 'Ottoman Empire', 'Principality of Moldavia', 'Principality of Wallachia', 'Kazakh Khanate',
             'Kingdom of Imereti', 'Principality of Svaneti', 'Principality of Mingrelia', 'Principality of Abkhazia',
             'Kingdom of Kartli', 'Kingdom of Kakheti', 'Crimean Khanate', 'Circassia'}
CS_NAMES = {'Russia': 'Russian Empire', 'Austria-Hungary': 'Austria', 'Germany': 'Kingdom of Prussia', 'Saxony': 'Kingdom of Saxony',
            'Bavaria': 'Kingdom of Bavaria', 'Cracow': 'Free City of Krakow', 'Sweden': 'Kingdom of Sweden',
            'Hesse-Kassel (Electoral)': 'Hesse-Kassel', 'Hesse-Darmstadt (Ducal': 'Hesse-Darmstadt', 'Wolfenbuttel': 'Brunswick',
            'Piedmont': 'Kingdom of Sardinia', 'Netherlands': 'United Kingdom of the Netherlands', 'Württemberg': 'Kingdom of Württemberg'}
# Cliopatria's line between Russia and Poland-Lithuania in Ukraine wanders off the Dnieper, and gives Russia a long strip of the
# west bank north of Kiev. Under the treaty of 1686, which held until the second partition, the line is the river: the east bank
# Russia's, the west bank Poland-Lithuania's, but for Kiev and its land on the west bank, from the mouth of the Irpen down to a
# mile past Stayky, out to the Irpen and the Stuhna, with Vasylkiv (ru.wikipedia, Вечный мир (1686), quoting the treaty; the
# owner, Dec 15: "Does this border not just follow the dnieper?"). From just below the Sozh's mouth (51.88 N; from 1772, the Drut's) down to the Tyasmyn's mouth, where
# Poland-Lithuania's land along the river ended; to the north as Cliopatria has it. dnieper1686.json: the river (Natural Earth)
DNIEPER = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dnieper1686.json')))['coords']
KIEV_LAND = [(30.46, 50.78), (30.30, 50.58), (30.15, 50.42), (30.20, 50.20), (30.30, 50.17), (30.55, 50.14), (30.76, 50.12),
             (30.85, 50.04), (30.98, 50.01), (31.3, 50.01), (31.3, 50.86), (30.46, 50.86)]
DN_LAT = (49.12, 51.88)
# (after the first partition the river is the line further up too, from the Drut's mouth at Rogachev: the land east of it to Russia)
DN_TOP_1772 = 53.08
def dnieper_fix(D, to_px, top=DN_LAT[1], west_to=None):
    """D: {owner: shape in map pixels}: Russia's and Poland-Lithuania's land within 0.6 degrees of the Dnieper between the
    DN_LAT latitudes shared out by the river (and Kiev's land), as the treaty of 1686 has it"""
    RU = 'Russian Empire'
    if PLC not in D or RU not in D: return D
    # (the band's edges cut into short steps first: a straight edge in degrees is a curve on the map, and pieces cut along it
    #  separately left a hair of a line there)
    ln, band = LineString(DNIEPER), box(27.0, DN_LAT[0], 37.0, top).segmentize(0.01)
    east = next(q for q in split(band, ln).geoms if q.contains(Polygon([(31.88, 51.04), (31.9, 51.04), (31.9, 51.06)])))
    R = band.intersection(ln.buffer(0.6)); ru = east.union(Polygon(KIEV_LAND)).intersection(R)
    R, ru = transform(to_px, R), transform(to_px, ru)
    both = D[PLC].union(D[RU]).intersection(R)
    D = dict(D); D[RU] = D[RU].difference(R).union(both.intersection(ru)).buffer(0); D[PLC] = D[PLC].difference(R).union(both.difference(ru)).buffer(0)
    if west_to:   # (above top, up to west_to, before 1772: only Russia's bits of the west bank go to Poland-Lithuania; the east bank there, Homel's, was Lithuania's)
        b2 = box(27.0, top, 37.0, west_to).segmentize(0.01); e2 = next(q for q in split(b2, ln).geoms if q.contains(Point(31.2, 52.5)))
        w2 = transform(to_px, b2.intersection(ln.buffer(0.6)).difference(e2)); mv = D[RU].intersection(w2)
        D[RU] = D[RU].difference(w2).buffer(0); D[PLC] = D[PLC].union(mv).buffer(0)
    return D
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
            if year <= 1791: YC[year] = dnieper_fix(YC[year], to_px, *((DN_TOP_1772,) if year >= 1772 else (DN_LAT[1], DN_TOP_1772)))   # (until the second partition; Cliopatria has it in 1792)
        return YC[year].get(owner, Polygon())
    G = {}
    for fl in F['fills']:
        for p in fl['p']:
            if len(p[0]) >= 3: G.setdefault(fl['n'], []).append(Polygon(p[0], p[1:]).buffer(0))
    G = {n: unary_union(v) for n, v in G.items()}
    if name in ('w1745', 'w1813'): G = dnieper_fix(G, to_px, DN_LAT[1], DN_TOP_1772)
    if name == 'w1813':
        for a, b in RENAME_1813.items():
            if a in G: G[b] = G.pop(a)
        # (Cliopatria's 1745 has Bohemia and Teschen Prussian, the Prussians' march on Prague of 1744: Austrian, as by 1750)
        bo = G['Kingdom of Prussia'].intersection(held('Austria', 1750)).buffer(0)
        G['Kingdom of Prussia'] = G['Kingdom of Prussia'].difference(bo).buffer(0); G['Austria'] = G['Austria'].union(bo).buffer(0)
        print(f'  Bohemia and Teschen back to Austria: {round(bo.area / k / k)} km2')
    G0 = dict(G)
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
    if name in ('w1745', 'w1813'): F['fills'] = version()          # (the map's own colours as fixed, before any change)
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
        # (the first partition takes the river up to the Drut as the line: the map's own shapes given the same fix then, or
        #  the two fixes, to the Sozh before and to the Drut after, left a hair of a line where they met)
        if name in ('w1745', 'w1813') and d == '1772-08-05' and to == 'Russian Empire': G = dnieper_fix(G, to_px, DN_TOP_1772)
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
    if name == 'w1813':
        # ---- the Congress of Vienna: everything west of Russia (and of the Ottomans and Moldavia and Wallachia, which keep
        # their lines) from CShapes Europe, as it stands in 1825 (the year of the Rebbe's journey to Karlsbad, the one time the
        # clip shows the west). Russia gains from it only the Kingdom of Poland, out of the Duchy of Warsaw; CShapes' bits of
        # Russia or Turkey anywhere else in that land are its lines not quite meeting ours, and go to the neighbour.
        CS = [f for f in json.load(open(os.path.join(REPO, 'data', 'history-borders-cshapes-eu.geojson')))['features']
              if f['properties']['from'] <= CS_YEAR <= f['properties']['to']]
        R = unary_union([g for n, g in G.items() if n not in KEEP_1815]).buffer(0)
        DW = G.get('Duchy of Warsaw', Polygon())
        N = {}
        for f in CS:
            cs = f['properties']['name']; m = CS_NAMES.get(cs, cs)
            g = transform(to_px, shape(f['geometry'])).buffer(0).intersection(MB)
            if m == 'Russian Empire': g = g.intersection(DW)
            elif m in KEEP_1815: continue
            g = g.intersection(R)
            if cs == 'United Kingdom':          # (Hanover, the King's other crown: a kingdom of its own on the mainland)
                hv = unary_union([q for q in parts(g) if lonlat(q.centroid.x, q.centroid.y)[0] > 3]); g = g.difference(hv)
                if not hv.is_empty: N['Kingdom of Hanover'] = N.get('Kingdom of Hanover', Polygon()).union(hv)
            if not g.is_empty: N[m] = N.get(m, Polygon()).union(g)
        left = R.difference(unary_union(list(N.values()))).buffer(0)
        for q in parts(left):     # (what CShapes leaves of that land: to the new neighbour it shares most edge with)
            best = max(N, key=lambda n: q.buffer(thin).intersection(N[n]).area)
            if q.buffer(thin).intersection(N[best]).area > 0: N[best] = N[best].union(q)
            elif q.area / k / k > 300: print(f'    left {round(q.area / k / k)} km2 at {tuple(round(v, 2) for v in lonlat(q.centroid.x, q.centroid.y))}')
        old = dict(G)
        G = {n: g for n, g in G.items() if n in KEEP_1815}
        for n, g in N.items(): G[n] = G.get(n, Polygon()).union(g).buffer(0)
        tidy(list(N), R.buffer(3))
        for a, ga in old.items():
            for b, gb in G.items():
                if a == b: continue
                piece = ga.intersection(gb).buffer(0); piece = unary_union([q for q in parts(piece) if q.area >= 1.0 and not q.buffer(-thin).is_empty])
                if piece.is_empty or piece.area / k / k < 20: continue
                base = max(G0, key=lambda n: piece.intersection(G0[n]).area)
                out.append({'d': VIENNA, 'from': a, 'to': b, 'base': base, 'p': polys(piece)})
                if piece.area / k / k > 2000: print(f'  {VIENNA} {a} -> {b}: {round(piece.area / k / k)} km2 (base {base})')
        bver.append({'d': VIENNA, 'b': border_lines(F, k, version())})
        print('  from', VIENNA, ':', sorted(N))
    F['events'] = out; F['bver'] = bver
    print(name, len(out), 'changes,', len(bver), 'border versions,', [len(v['b']) for v in bver], 'lines')
    json.dump(F, open(f'out/{name}.json', 'w'), separators=(',', ':'), ensure_ascii=False)
