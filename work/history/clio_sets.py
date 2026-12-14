# The countries in a given year before 1816, from Cliopatria (data/history-borders.topojson), for the film's first maps (the
# Alter Rebbe's time, 1745-1812). The owner, Dec 14: CShapes from 1886, CShapes-Europe for Europe 1816-1885, Cliopatria before
# that.
# Put together here, under the Czar in these years though Cliopatria draws them apart: Sloboda Ukraine, the Zaporozhian Host and
# the Kalmyk Khanate (Russian Empire). In 1812 Cliopatria cuts Napoleon's conquest out of Russia ('First French Empire') and
# keeps Bessarabia apart: both are Russia's here (the clip shows the land the French held as an occupation, from its own data);
# its 'Confederation of the Rhine' over East Prussia is Prussia. The Habsburg lands are one name before and after 1804
# ('Habsburg Monarchy', then 'Austrian Empire'): 'Austria', so the colour and the name stay the same.
# Saxony, which Cliopatria draws inside Poland-Lithuania while its elector was Poland's king, is a land of its own.
#   python3 -I clio_sets.py REPO LAND.json FILM.json A1745=1745 ...
#   (writes those sets into FILM.json's 'sets', as cshapes_sets.py does: 'f' fills on the land, 'b' border lines)
import json, sys, os
import numpy as np
from shapely.geometry import shape, box
from shapely.ops import unary_union
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cshapes_sets import make_set

MERGE = {'Sloboda Ukraine': 'Russian Empire', 'Zaporozhian Cossacks': 'Russian Empire', 'Kalmyk Khanate': 'Russian Empire',
         'Bessarabia': 'Russian Empire', 'Habsburg Monarchy': 'Austria', 'Austrian Empire': 'Austria'}

def topo(path):
    T = json.load(open(path)); sc, tr = T['transform']['scale'], T['transform']['translate']; arcs = []
    for a in T['arcs']:
        c = np.cumsum(np.asarray(a, float), axis=0); arcs.append(list(zip(c[:, 0] * sc[0] + tr[0], c[:, 1] * sc[1] + tr[1])))
    def ring(ix):
        out = []
        for i in ix: p_ = arcs[i] if i >= 0 else arcs[~i][::-1]; out += p_ if not out else p_[1:]
        return out
    feats = []
    for gm in T['objects']['borders']['geometries']:
        t = gm.get('type')
        if t == 'Polygon': g = {'type': 'Polygon', 'coordinates': [ring(r) for r in gm['arcs']]}
        elif t == 'MultiPolygon': g = {'type': 'MultiPolygon', 'coordinates': [[ring(r) for r in p] for p in gm['arcs']]}
        else: continue
        feats.append((gm['properties'], shape(g).buffer(0)))
    return feats

def polities(feats, year, BB=box(-12, 30, 62, 72)):
    """{name: geometry} in Cliopatria's slice of that year, inside BB, with the merges above"""
    by = {}
    for p, g in feats:
        if p['Name'].startswith('(') or not (p['FromYear'] <= year <= p['ToYear']) or not g.intersects(BB): continue
        by.setdefault(MERGE.get(p['Name'], p['Name']), []).append(g.intersection(BB))
    P = {n: unary_union(v).buffer(0) for n, v in by.items()}
    if year == 1812 and 'First French Empire' in P:
        # Napoleon's conquest inside Russia, as Cliopatria has it for 1812, back to Russia (east of the Duchy of Warsaw and
        # Prussia; the French Empire proper is far to the west)
        inside = P['First French Empire'].intersection(box(22.0, 50.0, 45.0, 58.5))
        for o in ('Duchy of Warsaw', 'Confederation of the Rhine', 'Austria', 'Kingdom of Prussia'):
            if o in P: inside = inside.difference(P[o])
        P['Russian Empire'] = P['Russian Empire'].union(inside).buffer(0)
        P['First French Empire'] = P['First French Empire'].difference(inside).buffer(0)
    plc = P.get('Polish-Lithuanian Commonwealth')
    if plc is not None and plc.geom_type == 'MultiPolygon':
        # Saxony, its kings' own electorate (in union with Poland under Augustus II and III), drawn by Cliopatria as part of
        # Poland-Lithuania: a land of its own here, cut off from Poland by Prussian Silesia (every piece west of 15.5 E)
        sx = [g for g in plc.geoms if g.centroid.x < 15.5]
        if sx:
            P['Polish-Lithuanian Commonwealth'] = unary_union([g for g in plc.geoms if g.centroid.x >= 15.5]).buffer(0)
            P['Electorate of Saxony'] = unary_union(sx + [P[n] for n in ('Electorate of Saxony',) if n in P]).buffer(0)
    if year >= 1807 and 'Confederation of the Rhine' in P:
        ep = P['Confederation of the Rhine'].intersection(box(18.5, 53.0, 23.0, 56.0))      # East Prussia
        P['Confederation of the Rhine'] = P['Confederation of the Rhine'].difference(ep)
        P['Kingdom of Prussia'] = P.get('Kingdom of Prussia', ep.buffer(0)).union(ep).buffer(0)
    return {n: g for n, g in P.items() if not g.is_empty}

if __name__ == '__main__':
    repo, landp, filmp = sys.argv[1:4]
    land = unary_union([shape(f['geometry']).buffer(0) for f in json.load(open(landp))['features']]).intersection(box(-130, 10, 75, 75)).buffer(0)
    feats = topo(os.path.join(repo, 'data/history-borders.topojson'))
    film = json.load(open(filmp)) if os.path.exists(filmp) else {'sets': {}}
    for kv in sys.argv[4:]:
        key, year = kv.split('='); P = polities(feats, int(year)); film['sets'][key] = make_set(P, land, BB=box(-12, 30, 62, 72))
        print(key, year, len(film['sets'][key]['f']), 'fills', len(film['sets'][key]['b']), 'border lines', sorted(P)[:40], flush=True)
    json.dump(film, open(filmp, 'w'), separators=(',', ':'))
