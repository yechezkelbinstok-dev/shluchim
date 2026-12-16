# The Pale of Settlement (Tchum HaMoshav) on a dated map, version by version, for the journey clips (the owner, Dec 15: "why'd
# you get rid of the Pale of Settlement that we agreed would be there"): the 15 provinces in their 1897 borders
# (data/history-pale-provinces-1897.geojson, Heidelberg 1897 census GIS, CC BY 4.0, as pale.py), each from the decree that
# opened it to Jews, cut to the land Russia holds that day on this map (its fills and dated changes: dated_clio.py).
#   23 Dec 1791, Catherine's decree: White Russia (Mogilev, Vitebsk) and New Russia (Ekaterinoslav, Kherson, Taurida)
#   23 Jun 1794: Minsk, Volhynia, Podolia, Kiev, Chernigov and Poltava as well
#   Lithuania (Vilna, Kovno, Grodno) from the third partition, 24 Oct 1795 (and Bialystok, Russian from 1807)
#   and with them all the land of each partition, to the border of the time (OPENED below)
#   Bessarabia from its annexation, 28 May 1812 (Jewish Encyclopedia, 'Bessarabia'; Jewish Virtual Library: included in the
#   Pale on annexation). (It was left out here before, as added only later: wrong, and seen once rashab went to Nikolaev.)
# Lines between provinces are not drawn, only the Pale's outline, so the 1897 inner borders do not show.
# Output: out/CANVAS_pale.json, [{d: date the version comes, p: polygons in map pixels}]. Run from the work folder's design/:
#   python3 -I journey/pale_dated.py w1745 /home/user/shetachim/data/history-pale-provinces-1897.geojson
import sys, json, numpy as np
from pyproj import Transformer
from shapely.geometry import shape, Polygon, MultiPolygon
import shapely
from shapely.ops import unary_union
cv, src = sys.argv[1], sys.argv[2]
S = {s['name']: s for s in json.load(open('frames.json'))}[cv]
T = Transformer.from_crs('EPSG:4326', S['proj'], always_xy=True); xc, yc = T.transform(*S['center']); k = S['k'] / 1000
def to_px(x, y, z=None):
    X, Y = T.transform(np.asarray(x), np.asarray(y)); return S['W'] / 2 + (X - xc) * k, S['H'] / 2 - (Y - yc) * k
FROM = {'Mogilevskaya': '1791-12-23', 'Vitebskaya': '1791-12-23', 'Ekaterinoslavskaya': '1791-12-23', 'Khersonskaya': '1791-12-23',
        'Tavricheskaya': '1791-12-23', 'Minskaya': '1794-06-23', 'Volynskaya': '1794-06-23', 'Podolskaya': '1794-06-23',
        'Kiyevskaya': '1794-06-23', 'Chernigovskaya': '1794-06-23', 'Poltavskaya': '1794-06-23',
        'Vilenskaya': '1795-10-24', 'Kovenskaya': '1795-10-24', 'Grodnenskaya': '1795-10-24', 'Bessarabskaya': '1812-05-28'}
PROV = {}
for f in json.load(open(src))['features']:
    nm = f['properties']['name'].split()[0]
    if nm in FROM: PROV[nm] = shapely.transform(shape(f['geometry']), lambda c: np.stack(to_px(c[:, 0], c[:, 1]), 1)).buffer(0)
assert len(PROV) == 15, sorted(PROV)
F = json.load(open(f'out/{cv}.json'))
def geo(polys): return unary_union([Polygon(p[0], p[1:]).buffer(0) for p in polys]) if polys else Polygon()
RU0 = geo([p for f in F['fills'] if f['n'] == 'Russian Empire' for p in f['p']])
EV = sorted([e for e in F['events'] if 'Russian Empire' in (e['from'], e['to'])], key=lambda e: e['d'])
def russia(d):
    g = RU0
    for e in EV:
        if e['d'] > d: break
        g = g.union(geo(e['p'])) if e['to'] == 'Russian Empire' else g.difference(geo(e['p']))
    return g.buffer(0)
LAND = geo(F['land'])
# and all the land Russia took from Poland-Lithuania in each partition, from the decree that opened it (and Bialystok, from
# Prussia in 1807): the 1897 provinces were drawn after, and their lines do not follow the borders of the time (the owner,
# Dec 15, circling a strip between Minsk and Brisk outside the Tchum in 1794: Russian from 1793, in 1897 in Grodno province).
# Courland (1795, the Duchy's own event) never in it
OPENED = {'1772-08-05': '1791-12-23', '1793-01-23': '1794-06-23', '1795-10-24': '1795-10-24', '1807-07-09': '1807-07-09'}
GAIN = [(OPENED[e['d']], geo(e['p'])) for e in EV if e['to'] == 'Russian Empire' and e['d'] in OPENED
        and e['from'] in ('Polish-Lithuanian Commonwealth', 'Kingdom of Prussia')]
def pale(d):
    # (closed over a few pixels, so the gaps between the provinces' own outlines do not leave slits inside)
    open_ = unary_union([g for nm, g in PROV.items() if FROM[nm] <= d] + [g for od, g in GAIN if od <= d]).buffer(4).buffer(-4)
    # (and none of a partition's land before the decree that opened it, even where a province opened earlier reaches into it:
    # the 1897 Mogilev and Vitebsk provinces run west of the 1772 border into land Russia took in 1793 and opened only in
    # 1794, so the T'chum grew a sliver in 1793 and then the rest in 1794; the owner, Dec 15: "the tchum first get the tiny
    # bit bigger and only then adjusts to fit the new border")
    later = [g for od, g in GAIN if od > d]
    if later: open_ = open_.difference(unary_union(later))
    # (a hair over Russia's edge, so the outline runs along its border rather than a pixel inside it)
    return open_.intersection(russia(d).buffer(1.5)).intersection(LAND).buffer(0)
days = sorted({'1791-12-23', '1794-06-23', '1812-05-28'} | {e['d'] for e in EV if e['d'] > '1791-12-23' and e['d'] < '1812-01-01'})
out, prev = [], None
for d in days:
    g = pale(d).simplify(0.6)
    # (tiny bits along the coast and the rivers dropped: they would draw as specks)
    g = unary_union([Polygon(q.exterior, [h for h in q.interiors if Polygon(h).area > 3000]) for q in getattr(g, 'geoms', [g]) if q.area > 60])
    if prev is not None and g.symmetric_difference(prev).area < 1000: continue    # (slivers along a border that moved: Courland, 1795)
    polys = [[[[round(x, 1), round(y, 1)] for x, y in r.coords] for r in [q.exterior, *q.interiors]] for q in getattr(g, 'geoms', [g])]
    out.append({'d': d, 'p': polys}); prev = g
    print(d, 'area %.0f px, %d pieces' % (g.area, len(polys)))
json.dump(out, open(f'out/{cv}_pale.json', 'w'), separators=(',', ':'))
