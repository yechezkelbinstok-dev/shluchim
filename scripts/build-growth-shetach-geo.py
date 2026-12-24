#!/usr/bin/env python3
"""Builds the shapes of the world growth map's Shetachim view (web/growth.html): web/data/growth-world-shetach.json
(light, loaded when the view is chosen) and growth-world-shetach-hi.json (full detail, loaded once the map is zoomed
in), one object `pieces`: each piece of land of one shetach, as the main map cuts the world (data/world-all.json,
scripts/build-data.mjs), and the pieces the US and Canada's history cuts besides (Southeast Ohio, South Jersey,
Pittsburgh, Montreal, Worcester: data/shetach-history.json's extraAreas, as web/data/history-geo.json has them), cut
here out of the same pieces so that every border is shared point for point. Properties: id (the piece, as the
histories key it: '<state or country>:<shetach>'), r (its area on the growth map's other view: a US state, a Canadian
province, else the country), name, s (its shetach today, where it has one).

Owner, Dec 24: "There should also be an option in the growth map to do by shetachim I think".
Run from the repository root:  python3 -I scripts/build-growth-shetach-geo.py   (needs shapely, and mapshaper from npm)
"""
import importlib.util, json, os, subprocess, tempfile
from shapely.geometry import box, mapping
from shapely.ops import polygonize, unary_union
from shapely.prepared import prep

ROOT = os.getcwd()
spec = importlib.util.spec_from_file_location('history_geo', os.path.join(ROOT, 'scripts/build-history-geo.py'))
hg = importlib.util.module_from_spec(spec); spec.loader.exec_module(hg)
arcs_of, geom_of, polys, multi = hg.arcs_of, hg.geom_of, hg.polys, hg.multi
OUT, OUT_HI = 'web/data/growth-world-shetach.json', 'web/data/growth-world-shetach-hi.json'
MS = os.environ.get('MAPSHAPER') or os.path.join(ROOT, 'node_modules/.bin/mapshaper')


def load(path):
    t = json.load(open(path))
    arcs = arcs_of(t)
    out = {}
    for g in t['objects']['areas']['geometries']:
        geom = geom_of(g, arcs)
        if geom is not None and not geom.is_empty:
            out[g['properties']['id']] = [g['properties'], geom.buffer(0) if not geom.is_valid else geom]
    return out


def name_of(p):
    c = p['country']
    if c == 'MEX': return 'Mexico'
    if c == 'AUS': return 'Australia'
    if p.get('as') == 'RUS': return 'Russia'
    if c == 'ATA': return 'Antarctica'
    if str(p.get('state') or '').startswith('HELD-'): return 'Israel'
    return p['name']


def area_of(p):
    return p['state'] if p['country'] in ('US', 'CA') else (p.get('as') or p['country'])


def split(whole, inside, rest):
    """`whole` (the main map's piece) cut along the line between the history's two pieces `inside` and `rest`: each
    face of the lines of all three goes to the one it lies in; a small one (where the two maps' lines part a little,
    along a coast or a state line, and the history's own slivers) to the one it shares the most edge with"""
    lines = unary_union([whole.boundary, inside.boundary, rest.boundary])
    pw, pi = prep(whole), prep(inside)
    faces = [f for f in polygonize(lines) if pw.contains(f.representative_point())]
    big, small = [f for f in faces if f.area >= 1e-3], [f for f in faces if f.area < 1e-3]
    a = [f for f in big if pi.contains(f.representative_point())]
    b = [f for f in big if not pi.contains(f.representative_point())]
    ua, ub = unary_union(a), unary_union(b)
    for f in small:
        la, lb = f.boundary.intersection(ua.boundary).length, f.boundary.intersection(ub.boundary).length
        (a if la > lb or (la == lb and pi.contains(f.representative_point())) else b).append(f)
    return multi(polys(unary_union(a))), multi(polys(unary_union(b)))


def main():
    W = load('data/world-all.json')
    H = load('web/data/history-geo.json')
    hist = json.load(open('data/shetach-history.json'))
    pieces = {k: [dict(p), g] for k, (p, g) in W.items()}
    for sid, x in hist['extraAreas'].items():
        parent = x.get('carvedFrom')
        if sid not in H or parent not in pieces:
            raise SystemExit(f'{sid}: not in web/data/history-geo.json, or {parent} not in data/world-all.json')
        pp, whole = pieces[parent]
        if sid == 'US-OH:southeast-ohio':  # (a straight line: as scripts/build-history-geo.py cuts it)
            cut = box(-85, 37, -79, hg.OHIO_CUT)
            part, rest = multi(polys(whole.intersection(cut))), multi(polys(whole.difference(cut)))
        else:
            part, rest = split(whole, H[sid][1], H[parent][1])
        pieces[parent][1] = rest
        pieces[sid] = [dict(pp, id=sid), part]
    feats = []
    for k, (p, g) in pieces.items():
        if g.is_empty:
            continue
        props = {'id': k, 'r': area_of(p), 'name': name_of(p)}
        if p.get('shetach') and k not in hist['extraAreas']: props['s'] = p['shetach']
        feats.append({'type': 'Feature', 'properties': props, 'geometry': mapping(g)})
    with tempfile.TemporaryDirectory() as tmp:
        src, geo = os.path.join(tmp, 'pieces.json'), os.path.join(tmp, 'geo.json')
        json.dump({'type': 'FeatureCollection', 'features': feats}, open(src, 'w'))
        # (as the growth map's areas: islands under 4 km² left off, except a piece's only land)
        subprocess.run([MS, '-i', src, '-filter-islands', 'min-area=4km2', 'remove-empty', '-o', geo, 'format=geojson'], check=True, capture_output=True)
        subprocess.run([MS, '-i', geo, '-rename-layers', 'pieces', '-o', os.path.join(ROOT, OUT_HI), 'format=topojson', 'quantization=1000000'], check=True, capture_output=True)
    # (a border two pieces share made one line, and the light file made from the full one: scripts/join-growth-edges.mjs)
    subprocess.run(['node', '-e', f"import('./scripts/join-growth-edges.mjs').then((m) => m.joinFile({json.dumps(OUT_HI)}, {json.dumps(OUT)}, 'pieces', true))"], check=True)
    for f in (OUT, OUT_HI):
        t = json.load(open(f))
        print(f, len(t['objects']['pieces']['geometries']), 'pieces', f'{os.path.getsize(f) / 1024:.0f} KB')


if __name__ == '__main__':
    main()
