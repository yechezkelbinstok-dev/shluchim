# The 1915-16 Eastern Front as a line; what each side holds, from the pre-war borders and the line.
import json, shapefile
from shapely.geometry import LineString, Point, Polygon, shape, box
from shapely.ops import linemerge, substring, unary_union, split
DEF = json.load(open('/home/user/shetachim/work/history/front_1915_autumn.json'))
def _river(name):
    gs = [shape(f['geometry']) for f in json.load(open('rivers8.json'))['features'] if f['geometry'] and (f['properties'].get('name') or '') == name]
    if not gs:
        r = shapefile.Reader('../ne_eu/ne_10m_rivers_europe', encoding='utf-8')
        gs = [shape(s.shape.__geo_interface__) for s in r.shapeRecords() if s.record['name'] == name]
    u = unary_union(gs)
    if u.geom_type == 'LineString': return u
    m = linemerge(u); return m if m.geom_type == 'LineString' else max(m.geoms, key=lambda g: g.length)
def line():
    out = []
    for seg in DEF['path']:
        if 'pts' in seg: out += seg['pts']; continue
        R = _river(seg['river']); a, b = R.project(Point(seg['from'])), R.project(Point(seg['to']))
        cs = list(substring(R, min(a, b), max(a, b)).coords)
        out += [list(c) for c in (cs[::-1] if a > b else cs)]
    return LineString(out)
AUSTRIAN = {'Lyublinskaya', 'Radomskaya', 'Keletskaya', 'Volynskaya'}   # Lublin zone (southern Russian Poland) and occupied Volhynia
def zones(ru, ah):
    """ru, ah: pre-war Russia and Austria-Hungary. Returns line, held by Austria (Russian land), held by Germany (Russian land),
    Russia still holding, held by Russia (Austrian land), Austria still holding."""
    L = line(); c = list(L.coords)
    ext = LineString([(9.0, 57.6), (21.0, 57.6)] + c + [(26.6, 47.9), (26.6, 43.0)])
    west = [p for p in split(box(9.0, 43.0, 46.0, 63.0), ext).geoms if p.contains(Point(21.01, 52.23))][0]
    occ = ru.intersection(west)
    r = shapefile.Reader('../pale/1897RussianEmpire', encoding='utf-8')
    au = unary_union([shape(s.shape.__geo_interface__).buffer(0) for s in r.shapeRecords() if s.record['NAMEENG'].split()[0] in AUSTRIAN])
    ru_held = ah.difference(west).intersection(box(22.0, 48.6, 27.0, 51.0))
    at, de = occ.intersection(au), occ.difference(au)
    # slivers left where the 1897 province outlines and the border data disagree: give each to the zone it touches most
    big = [g for g in getattr(de, 'geoms', [de]) if g.area >= 0.3]; small = [g for g in getattr(de, 'geoms', [de]) if g.area < 0.3]
    at = unary_union([at] + [g for g in small if g.buffer(0.02).intersection(at).area > 0]); de = unary_union(big + [g for g in small if g.buffer(0.02).intersection(at).area == 0])
    return L, at, de, ru.difference(west), ru_held, ah.difference(ru_held)
