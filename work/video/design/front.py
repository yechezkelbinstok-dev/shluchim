# Dated front lines (work/history/front_*.json) and what each side holds, from the pre-war borders and the line.
import json, glob, shapefile
from shapely.geometry import LineString, Point, shape, box
from shapely.ops import linemerge, substring, unary_union, split
DEFS = [json.load(open(p)) for p in sorted(glob.glob('/home/user/shetachim/work/history/front_*.json'))]
def for_date(day):
    return next((d for d in DEFS if d['valid'][0] <= day <= d['valid'][1]), None)
RIVER_NAMES = {'Dnepre': ['Dnepre', 'Dnipro']}
def _river(name):
    names = RIVER_NAMES.get(name, [name])
    gs = [shape(f['geometry']) for f in json.load(open('rivers8.json'))['features'] if f['geometry'] and (f['properties'].get('name') or '') in names]
    if not gs:
        r = shapefile.Reader('../ne_eu/ne_10m_rivers_europe', encoding='utf-8')
        gs = [shape(s.shape.__geo_interface__) for s in r.shapeRecords() if s.record['name'] in names]
    u = unary_union(gs)
    if u.geom_type == 'LineString': return u
    m = linemerge(u); return m if m.geom_type == 'LineString' else max(m.geoms, key=lambda g: g.length)
def line(D):
    out = []
    for seg in D['path']:
        if 'pts' in seg: out += seg['pts']; continue
        R = _river(seg['river']); a, b = R.project(Point(seg['from'])), R.project(Point(seg['to']))
        cs = list(substring(R, min(a, b), max(a, b)).coords)
        out += [list(c) for c in (cs[::-1] if a > b else cs)]
    return LineString(out)
AUSTRIAN = {'Lyublinskaya', 'Radomskaya', 'Keletskaya', 'Volynskaya'}   # 1915: Lublin zone (southern Russian Poland) and occupied Volhynia
def held(D, ru, ah=None):
    """Returns the line, a list of (name, area) held behind it, what Russia still holds, and (1915) Austria's own land left."""
    L = line(D); c = list(L.coords)
    ext = LineString(D['ext_north'] + c + D['ext_south'])
    west = [p for p in split(box(9.0, 43.0, 46.0, 63.0), ext).geoms if p.contains(Point(D['test_inside'][0]))][0]
    occ = ru.intersection(west)
    if D['held'] != 'split-1915': return L, [(D['held'], occ)], ru.difference(west), None
    try:
        r = shapefile.Reader('../pale/1897RussianEmpire', encoding='utf-8')
        au = unary_union([shape(s.shape.__geo_interface__).buffer(0) for s in r.shapeRecords() if s.record['NAMEENG'].split()[0] in AUSTRIAN])
    except Exception:   # (no 1897 census shapes here: the same provinces as drawn on map w1915, saved Dec 14)
        au = shape(json.load(open('/home/user/shetachim/data/shapes/austrian-zone-1915.geojson'))['features'][0]['geometry'])
    ru_held = ah.difference(west).intersection(box(22.0, 48.6, 27.0, 51.0))
    at, de = occ.intersection(au), occ.difference(au)
    # slivers left where the 1897 province outlines and the border data disagree: give each to the zone it touches
    big = [g for g in getattr(de, 'geoms', [de]) if g.area >= 0.3]; small = [g for g in getattr(de, 'geoms', [de]) if g.area < 0.3]
    at = unary_union([at] + [g for g in small if g.buffer(0.02).intersection(at).area > 0]); de = unary_union(big + [g for g in small if g.buffer(0.02).intersection(at).area == 0])
    return L, [('Held by Germany', de), ('Held by Austria-Hungary', at), ('Held by Russia', ru_held)], ru.difference(west), ah.difference(ru_held)
