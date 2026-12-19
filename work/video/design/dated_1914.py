# The border changes of 1826-1914 on the w1813 map, on their days: until now the map kept the borders of the Congress of
# Vienna (dated_clio.py) in the west all the way to the 1920s (dated_1920s.py), so the German and Italian states stood apart
# through 1915 and the war of 1915 showed the old line between Russian Poland and Galicia inside the occupied land (the owner,
# Dec 19: "YOURE TELLING ME YOU HAVENT BEEN SWITCHING BORDERS FROM THE HISTORICAL DATA FOR EVERY FUCKING YEAR"). Each change
# CShapes Europe (data/history-borders-cshapes-eu.geojson, by year) shows from one year to the next on the map's land is cut
# out as a piece, from its old holder to its new one, with the day it happened (DATES; CShapes gives the year only), and the
# border lines are made again for that day. Same output as dated_clio.py and dated_1920s.py, which journey.html reads.
#   python3 -I dated_1914.py REPO w1813      (in WORK/design, after dated_clio.py and before dated_1920s.py, which is then run
#                                              again: it builds its 1922 step on the map as these changes leave it)
import os, sys, json, warnings, numpy as np
warnings.filterwarnings('ignore', category=DeprecationWarning)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyproj import Transformer
from shapely.geometry import Polygon, box, shape
from shapely.ops import unary_union, transform
from borders_from_fills import border_lines
REPO = sys.argv[1]
Y0, Y1 = 1826, 1914
# the map's names for CShapes Europe's (as dated_clio.py's CS_NAMES, and the united states under the name of the one that made them:
# Germany is the map's Prussia, Italy Sardinia's successor)
CSN = {'Russia': 'Russian Empire', 'Russia (Soviet Union)': 'Russian Empire', 'Austria-Hungary': 'Austria', 'Germany': 'Kingdom of Prussia',
       'Germany (Prussia)': 'Kingdom of Prussia', 'Saxony': 'Kingdom of Saxony', 'Bavaria': 'Kingdom of Bavaria', 'Cracow': 'Free City of Krakow',
       'Sweden': 'Kingdom of Sweden', 'Hesse-Kassel (Electoral)': 'Hesse-Kassel', 'Hesse-Darmstadt (Ducal': 'Hesse-Darmstadt', 'Wolfenbuttel': 'Brunswick',
       'Piedmont': 'Kingdom of Italy', 'Italy/Sardinia': 'Kingdom of Italy', 'Italy': 'Kingdom of Italy', 'Netherlands': 'United Kingdom of the Netherlands',
       'Württemberg': 'Kingdom of Württemberg', 'Turkey (Ottoman Empire)': 'Ottoman Empire', 'Rumania': 'Kingdom of Romania', 'Romania': 'Kingdom of Romania',
       'Bulgaria': 'Kingdom of Bulgaria', 'Hanover': 'Kingdom of Hanover', 'Kingdom of Naples': 'Kingdom of Naples', 'Serbia': 'Kingdom of Serbia',
       'Montenegro': 'Montenegro', 'Greece': 'Kingdom of Greece', 'Belgium': 'Kingdom of Belgium'}
# the day of each year's change (CShapes gives the year in which the new holder first holds it; the treaty or annexation day)
DATES = {1831: '1831-01-20',   # Belgium: the London conference recognises it, 20 Jan 1831
         1839: '1839-04-19',   # the treaty of London: Limburg and Luxembourg divided
         1847: '1846-11-16',   # Cracow annexed by Austria, 16 Nov 1846
         1856: '1856-03-30',   # the treaty of Paris: southern Bessarabia from Russia to Moldavia
         1857: '1856-03-30',
         1860: '1859-11-10',   # the treaty of Zurich: Lombardy to Sardinia
         1861: '1861-03-17',   # the Kingdom of Italy proclaimed (Tuscany, Parma, Modena, the Romagna, Naples, the Marche and Umbria)
         1862: '1862-01-24',   # Moldavia and Wallachia one principality, Romania, 24 Jan 1862
         1865: '1864-10-30',   # the treaty of Vienna: Schleswig, Holstein and Lauenburg from Denmark
         1866: '1866-08-23',   # the peace of Prague: Prussia takes Hanover, Hesse-Kassel, Nassau, Frankfurt and Schleswig-Holstein
         1867: '1866-10-12',   # the treaty of Vienna: Venetia to Italy
         1871: '1871-01-18',   # the German Empire proclaimed (Bavaria, Württemberg, Baden, Hesse and the rest); Rome to Italy, Oct 1870
         1872: '1871-05-10',   # the treaty of Frankfurt: Alsace and Lorraine to Germany
         1878: '1878-07-13',   # the congress of Berlin: Romania, Serbia and Montenegro free, Bulgaria, Bosnia under Austria, Bessarabia back to Russia
         1879: '1878-07-13',
         1881: '1881-07-02',   # Thessaly to Greece
         1886: '1885-09-18',   # Eastern Rumelia joins Bulgaria
         1908: '1908-10-06',   # Bosnia annexed by Austria; Bulgaria fully independent
         1909: '1908-10-06',
         1913: '1913-05-30',   # the treaty of London: the Ottomans lose the Balkans west of Enos-Midia
         1914: '1913-08-10'}   # the treaty of Bucharest: Macedonia divided, southern Dobruja to Romania
def allowed(a, b, km2, d):
    """the real changes only: CShapes Europe also has the Danubian principalities Russian in 1829-34 (an occupation after the
    war, not an annexation), Bosnia and Herzegovina as countries of their own in 1885-1908 (Austria held them from 1878), the
    Caucasus by year, and small swaps where its lines move a little between years"""
    BEL, NL = 'Kingdom of Belgium', 'United Kingdom of the Netherlands'
    if d in ('1831-01-20', '1839-04-19'): return BEL in (a, b) and NL in (a, b) or (d == '1839-04-19' and BEL in (a, b) and km2 > 300)
    if d == '1846-11-16': return a == 'Free City of Krakow'
    if d == '1856-03-30': return False                      # (southern Bessarabia, 1856-78: back to Russia before any clip shows it)
    if d == '1885-09-18': return b == 'Kingdom of Bulgaria'
    if b in ('Bosnia', 'Herzegovina'): return False
    if b == 'Kingdom of Prussia' and d in ('1864-10-30', '1866-10-12', '1871-01-18', '1871-05-10'): return True
    if b == 'Kingdom of Italy' or (a == 'Kingdom of Sardinia' and b == 'France'): return km2 > 100
    if 'Russian Empire' in (a, b) and d < '1878': return False
    return km2 >= 1000
def parts(g): return [q for q in getattr(g, 'geoms', [g]) if q.geom_type == 'Polygon' and not q.is_empty]
def polys(g): return [[[[round(x, 1), round(y, 1)] for x, y in q.exterior.coords]] + [[[round(x, 1), round(y, 1)] for x, y in i.coords] for i in q.interiors] for q in parts(g)]
poly = lambda P: unary_union([Polygon(r[0], r[1:]).buffer(0) for r in P if len(r[0]) >= 3])
CS = [(f['properties'], shape(f['geometry']).buffer(0)) for f in json.load(open(os.path.join(REPO, 'data', 'history-borders-cshapes-eu.geojson')))['features']]
def year_set(y):
    S = {}
    for p, g in CS:
        if p['from'] <= y <= p['to']:
            n = CSN.get(p['name'], p['name']); S[n] = S[n].union(g) if n in S else g
    return S
SPECS = {s['name']: s for s in json.load(open('frames.json'))}
for name in sys.argv[2:]:
    s = SPECS[name]; F = json.load(open(f'out/{name}.json')); W, H, k = F['W'], F['H'], s['k']
    days = set(DATES.values())
    F['events'] = [e for e in F.get('events', []) if not (Y0 <= int(e['d'][:4]) <= Y1 and e['d'] in days)]
    F['bver'] = [v for v in F.get('bver', []) if not (v['d'] and Y0 <= int(v['d'][:4]) <= Y1 and v['d'] in days)]
    T = Transformer.from_crs('EPSG:4326', s['proj'], always_xy=True); xc, yc = T.transform(*s['center']); kk = k / 1000
    I = Transformer.from_crs(s['proj'], 'EPSG:4326', always_xy=True)
    lonlat = lambda x, y: I.transform(xc + (x - W / 2) / kk, yc - (y - H / 2) / kk)
    def to_px(x, y, z=None):
        X, Y = T.transform(np.asarray(x), np.asarray(y)); return W / 2 + (X - xc) * kk, H / 2 - (Y - yc) * kk
    MB = box(-3 * W, -3 * H, 4 * W, 4 * H)
    # the map's land at the start: its fills with every dated piece up to 1825 gone over to its holder
    G = {}
    for fl in F['fills']: G[fl['n']] = unary_union([G.get(fl['n'], Polygon()), poly(fl['p'])]).buffer(0)
    for e in sorted([e for e in F['events'] if e['d'] < f'{Y0}'], key=lambda e: e['d']):
        P = poly(e['p'])
        for n in G: G[n] = G[n].difference(P)
        G[e['to']] = G.get(e['to'], Polygon()).union(P).buffer(0)
    R = unary_union(list(G.values())).buffer(0); G0 = {fl['n']: poly(fl['p']) for fl in F['fills']}
    thin = max(0.7, 0.35 * k); bb = box(*[v for v in (lambda b: b)(transform(lambda x, y, z=None: lonlat(np.asarray(x), np.asarray(y)), box(0, 0, W, H)).bounds)])
    prev = year_set(Y0 - 1); out = {}
    # (only the years of known changes, each compared with the last one before it: CShapes' small year-to-year differences in
    #  between, slivers where its lines move a little, are no change of holder)
    for y in sorted(DATES):
        cur = year_set(y); d = DATES[y]; moved = []
        for b, gb in cur.items():
            for a, ga in prev.items():
                if a == b or not ga.intersects(gb): continue
                ll = ga.intersection(gb).intersection(bb)
                if ll.is_empty or ll.area < 0.01: continue
                px_ = transform(to_px, ll).buffer(0).intersection(MB).intersection(R)
                # (the map's own holder of that land, where it is not CShapes' old holder there: the change is between the two)
                for a2, g2 in list(G.items()):
                    piece = px_.intersection(g2).buffer(0)
                    piece = unary_union([q for q in parts(piece) if q.area >= 1.0 and not q.buffer(-thin).is_empty])
                    if piece.is_empty or piece.area / k / k < 50 or a2 == b or not allowed(a2, b, piece.area / k / k, d): continue
                    base = max(G0, key=lambda n: piece.intersection(G0[n]).area)
                    F['events'].append({'d': d, 'from': a2, 'to': b, 'base': base, 'p': polys(piece)}); moved.append((a2, b, piece))
                    G[a2] = G[a2].difference(piece).buffer(0); G[b] = G.get(b, Polygon()).union(piece).buffer(0)
        if moved:
            out.setdefault(d, []).extend((a, b, round(p.area / k / k)) for a, b, p in moved)
            F['bver'] = [v for v in F['bver'] if v['d'] != d]
            fl_ = [{'n': n, 'p': pp} for n, pp in ((n, polys(g)) for n, g in G.items() if not g.is_empty) if pp]
            F['bver'].append({'d': d, 'b': border_lines(F, k, fl_)}); print(' ', d, len(moved), 'pieces', flush=True)
        prev = cur
    F['events'].sort(key=lambda e: e['d']); F['bver'].sort(key=lambda v: v['d'])
    for d, L in sorted(out.items()):
        big = sorted(L, key=lambda t: -t[2])[:8]
        print(d, len(L), 'pieces:', '; '.join(f'{a} -> {b} {km} km2' for a, b, km in big))
    json.dump(F, open(f'out/{name}.json', 'w'), separators=(',', ':'), ensure_ascii=False)
