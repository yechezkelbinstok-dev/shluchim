# OpenHistoricalMap's borders for one day, projected for the atlas: who holds what, and the border lines cut to end exactly at the coast.
import json, glob, re, os, numpy as np, shapely
from shapely.geometry import LineString, MultiLineString, Polygon
from shapely.ops import polygonize, unary_union, linemerge
from prep_common import pr
def day(s, end=False):
    if str(s or '').startswith('-'): return '0000'
    m = re.match(r'(\d{1,4})(?:-(\d\d))?(?:-(\d\d))?', str(s or ''))
    if not m: return None
    y, mo, d = m.groups(); return f'{int(y):04d}-{mo or "01"}-{d or "01"}'
def on(D, date):
    L = json.load(open(f'{D}/list.json')); o = []
    for i, t in L.items():
        a, b = day(t.get('start_date')) or '0000', day(t.get('end_date')) or '9999'
        if a <= date < b and os.path.exists(f'{D}/rel/{i}.json'): o.append((i, t.get('name:en') or t.get('name') or '?', a, b))
    return o
def poly(D, i, tol=None):
    e = json.load(open(f'{D}/rel/{i}.json')); O, I, ways = [], [], {}
    for m in e.get('members', []):
        g = m.get('geometry')
        if m['type'] != 'way' or not g or len(g) < 2 or m.get('role') not in ('outer', 'inner', ''): continue
        l = LineString([(q['lon'], q['lat']) for q in g if q]); (I if m['role'] == 'inner' else O).append(l); ways[m['ref']] = l
    P = unary_union(list(polygonize(O))) if O else Polygon()
    if I: P = P.difference(unary_union(list(polygonize(I))))
    return pr(P.buffer(0)), {k: pr(l) for k, l in ways.items()}
