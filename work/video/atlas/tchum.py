# The T'chum HaMoshav on the borders of each day, from Catherine's decree on (never called "Pale" on the map):  python3 tchum.py  -> atlas/east/tchum.pkl [(from, {lod: polygons})]
#   23 Dec 1791  White Russia (the land taken from Poland-Lithuania in 1772) and New Russia (Kherson, Yekaterinoslav, Taurida)
#   23 Jun 1794  the land taken in 1793, and Kiev, Chernigov and Poltava
#   24 Oct 1795  the land of the third partition, but Courland;  9 Jul 1807 Bialystok;  1812 Bessarabia, with the border
#   19 Aug 1915  the end
# Each partition's land is read off the state borders of the time (prep_states.py), the provinces off OpenHistoricalMap; Kherson and Yekaterinoslav, which it lacks, off the 1897 census map.
import os, json, pickle, numpy as np, shapely
import prep_common as pc
from shapely.geometry import shape
from shapely.ops import polygonize, unary_union
D = os.environ.get('ATLAS_DATA', '/tmp/claude-0/s/744041121381/scratchpad'); HERE = os.path.dirname(os.path.abspath(__file__)); END = '1915-08-19'
S = json.load(open(f'{D}/atlas/east/states/states.json')); ok = lambda g: shapely.make_valid(g).buffer(0)
def fill(day, *names, lod=5.5):
    n = next(k for a, b, k in S if a <= day < b); o = pickle.load(open(f'{D}/atlas/east/states/{n}.pkl', 'rb')); return ok(unary_union([ok(shapely.Polygon(p[0], p[1:])) for k, g in o['fills'][lod] if k in names for p in g]))
def gub():
    o = {}
    for e in json.load(open(f'{D}/ohm/gub/geom.json'))['elements']:
        L = [shapely.LineString([(q['lon'], q['lat']) for q in m['geometry'] if q]) for m in e['members'] if m['type'] == 'way' and m.get('geometry') and m.get('role') in ('outer', '')]
        o[e['tags']['name:en'].split()[0]] = ok(pc.pr(ok(unary_union(list(polygonize(unary_union(L)))))))
    for f in json.load(open(HERE + '/../../../data/history-pale-provinces-1897.geojson'))['features']:
        k = f['properties']['name'].split()[0]
        if k in ('Khersonskaya', 'Ekaterinoslavskaya'): o[k] = ok(pc.pr(ok(shape(f['geometry']))))
    return o
def make():
    pc.AREA = 'east'; G = gub(); print({k: round(v.area) for k, v in G.items()}, flush=True); PL = ('Poland', 'Polish-Lithuanian Commonwealth')
    w = fill('1772-01-01', *PL).intersection(fill('1774-01-01', 'Russian Empire')); b2 = fill('1792-06-01', *PL).intersection(fill('1794-01-01', 'Russian Empire')); b3 = fill('1794-01-01', *PL).intersection(fill('1796-06-01', 'Russian Empire')).difference(G['Courland'].buffer(1.5)); by = fill('1807-06-20', 'Prussia').intersection(fill('1807-09-01', 'Russian Empire'))
    south = unary_union([G['Khersonskaya'].buffer(3), G['Ekaterinoslavskaya'].buffer(3), G['Taurida']]).difference(unary_union([G['Kharkov'], G['Poltava'], G['Kiev'], G['Podolia']])); land = lambda g: ok(g.buffer(2).buffer(-2))   # (the rough 1897 outlines give way to the sharp ones beside them)
    print('white russia', round(w.area), '1793', round(b2.area), '1795', round(b3.area), 'bialystok', round(by.area), 'south', round(south.area), flush=True)
    gap = pc.pr(shapely.Polygon([(29.3, 47.5), (33.6, 47.5), (33.6, 49.3), (29.3, 49.3)]).segmentize(.05)).difference(G['Kharkov']); fr = lambda q: gap.intersection(fill(q, 'Russian Empire'))   # (between the rough outline of Kherson and the sharp one of Kiev: New Russia too)
    a = land(unary_union([w, south, fr('1792-06-01').difference(G['Poltava'])])); b = land(unary_union([a, b2, fr('1794-07-01'), G['Kiev'], G['Chernigov'], G['Poltava']])); c = land(unary_union([b, b3])); d = land(unary_union([c, by])); e = land(unary_union([d, G['Bessarabia']])); later = unary_union([b2])
    V = [('1791-12-23', a), ('1792-01-09', a), ('1794-06-23', b), ('1795-10-24', c), ('1807-07-09', d), ('1812-07-05', e), ('1816-05-01', e)]; o = []
    for q, g in V:
        r = {}
        for lod in (1.2, 2.6, 5.5):
            x = g.buffer(.3).intersection(fill(q, 'Russian Empire', lod=lod)); x = ok(shapely.simplify(x, .3 / lod)); r[lod] = [[np.asarray(z.coords, np.float32) for z in (p.exterior, *(h for h in p.interiors if shapely.Polygon(h).area > 1500))] for p in getattr(x, 'geoms', [x]) if p.geom_type == 'Polygon' and p.area > 400]
        o.append((q, r)); print(q, round(sum(shapely.Polygon(p[0]).area for p in r[5.5])), 'km2', len(r[5.5]), 'pieces', [round(shapely.Polygon(p[0]).area) for p in r[5.5]][:8], flush=True)
    pickle.dump(o, open(f'{D}/atlas/east/tchum.pkl', 'wb'), 4)
if __name__ == '__main__': make()
