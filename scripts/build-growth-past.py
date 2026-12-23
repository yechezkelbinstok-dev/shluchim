#!/usr/bin/env python3
"""The world's countries year by year for the growth map (web/growth.html; owner, Dec 23: "You should be using year by
year maps of the world"): CShapes 2.0 (ETH Zurich ICR; Schvitz, Girardin, Ruegger, Weidmann, Cederman and Gleditsch
2022; CC BY-NC-SA 4.0, https://icr.ethz.ch/data/cshapes/), each country's borders from 1886 to 2019 as they were held
(Crimea is Russia's from 18 March 2014). The map's years begin with 5650 (1890), so all of them are CShapes'; before 1886
it would be CShapes-Europe (1816-1885) for Europe and Cliopatria elsewhere (owner, Dec 23). Today's map takes over from
30 September 2022, the last change, the day Russia signed the annexation decrees for Donetsk, Luhansk, Zaporizhzhia and
Kherson (owner, Dec 23: "There were country changes all the way up to today. You can use today's map from when the last
country changes ... factor in when the Ukraine situation happened"): scripts/build-growth.py has the date (PAST_END).

Run by scripts/build-growth-geo.mjs, after today's map (web/data/growth-world-geo.json), in two steps:
  raw   each CShapes unit that was there after 1888, but the US, Canada, Alaska, Hawaii and Newfoundland, whose states
        and provinces are today's in every year: .cache/growth-past-raw.geojson, which build-growth-geo.mjs simplifies
        (its borders shared) into .cache/growth-past-simple.geojson;
  cut   each of those cut to today's land as the map draws it, so its coast is today's: the strips of coast and the
        islands it leaves out (CShapes' coast is on a 0.02 degree grid) each to the unit nearest it in each span of
        years (NEAR at most); today's areas it leaves out (it has no microstates and no small islands: Monaco, Andorra,
        the Isle of Man, Greenland...), of which it covers less than a fifth, drawn as they are today in every year
        ('old' 1), and Hong Kong and Macau, which it has inside China, drawn as they are today until they were China's
        ('old' that day); and the land that was no country's for a span of years (inner Africa and Arabia before they
        were divided, the days between two units), a unit of its own with g 0.
Writes .cache/growth-past.geojson: the units, {g: the Gleditsch-Ward code (0: no country's), a: the first day, b: the
last day ('' if it lasts until today's map), iso: the area of today's map it is most of}, and 'old'.
Run from the repository root:  python3 -I scripts/build-growth-past.py raw|cut  (needs shapely: pip install shapely)
"""
import datetime, json, os, sys, urllib.request
from collections import defaultdict
from shapely.geometry import shape, mapping, Polygon, MultiPolygon
from shapely.ops import unary_union
from shapely.strtree import STRtree

ROOT = os.getcwd()
CACHE = os.path.join(ROOT, '.cache')
SRC = 'https://icr.ethz.ch/data/cshapes/CShapes-2.0.geojson'
TODAY = os.path.join(ROOT, 'web/data/growth-world-geo.json')
RAW = os.path.join(CACHE, 'growth-past-raw.geojson')
SIMPLE = os.path.join(CACHE, 'growth-past-simple.geojson')
OUT = os.path.join(CACHE, 'growth-past.geojson')
FROM = '1889-01-01'      # (the map's first year is 5650, from September 1889)
LAST = '2019-12-31'      # (CShapes' last day: a unit there on it lasts until today's map)
END = '9999-12-31'
DROP = {2, 3, 4, 20, 21}  # the US, Alaska, Hawaii, Canada, Newfoundland
OLD = 0.8                # a share of an area of today's map that CShapes leaves out, from which it is drawn as today
OLD_UNTIL = {'HKG': '1997-07-01', 'MAC': '1999-12-20'}
NEAR = 0.3               # degrees: how far a strip of coast or an island may be from the unit it goes to
SMALL = 1e-6             # square degrees: a piece smaller than this is left out


def day_after(d):
    return END if d >= END else (datetime.date.fromisoformat(d) + datetime.timedelta(days=1)).isoformat()


def topo_shapes(t, obj):
    """A TopoJSON object's geometries as (properties, shapely geometry)."""
    tr, arcs = t.get('transform'), []
    for a in t['arcs']:
        x = y = 0
        pts = []
        for p in a:
            if tr:
                x += p[0]; y += p[1]
                pts.append((x * tr['scale'][0] + tr['translate'][0], y * tr['scale'][1] + tr['translate'][1]))
            else:
                pts.append((p[0], p[1]))
        arcs.append(pts)

    def ring(r):
        out = []
        for i in r:
            a = arcs[i] if i >= 0 else arcs[~i][::-1]
            out.extend(a if not out else a[1:])
        return out
    for g in t['objects'][obj]['geometries']:
        if g['type'] == 'Polygon':
            s = Polygon(ring(g['arcs'][0]), [ring(r) for r in g['arcs'][1:]])
        elif g['type'] == 'MultiPolygon':
            s = MultiPolygon([Polygon(ring(p[0]), [ring(r) for r in p[1:]]) for p in g['arcs']])
        else:
            continue
        yield g.get('properties') or {}, s.buffer(0)


def polys(g):
    return [p for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon' and p.area >= SMALL]


def raw():
    src = os.path.join(CACHE, 'CShapes-2.0.geojson')
    if not os.path.exists(src):
        os.makedirs(CACHE, exist_ok=True)
        print('downloading', SRC, file=sys.stderr)
        urllib.request.urlretrieve(SRC, src)
    feats = []
    for f in json.load(open(src, encoding='utf-8'))['features']:
        p = f['properties']
        a = '%04d-%02d-%02d' % (p['gwsyear'], p['gwsmonth'], p['gwsday'])
        b = '%04d-%02d-%02d' % (p['gweyear'], p['gwemonth'], p['gweday'])
        if b < FROM or p['gwcode'] in DROP:
            continue
        feats.append({'type': 'Feature', 'properties': {'g': p['gwcode'], 'a': a, 'b': '' if b >= LAST else b}, 'geometry': f['geometry']})
    feats.sort(key=lambda f: (f['properties']['a'], f['properties']['g']))
    json.dump({'type': 'FeatureCollection', 'features': feats}, open(RAW, 'w'), separators=(',', ':'))
    print(f'{RAW}: {len(feats)} units', file=sys.stderr)


def cut():
    today = [(p['r'], g) for p, g in topo_shapes(json.load(open(TODAY, encoding='utf-8')), 'regions') if not p['r'].startswith(('US-', 'CA-'))]
    units = []
    for f in json.load(open(SIMPLE, encoding='utf-8'))['features']:
        if f['geometry']:
            p = f['properties']
            units.append({'g': p['g'], 'a': p['a'], 'b': p['b'] or END, 'geom': shape(f['geometry']).buffer(0)})
    # today's areas it leaves out
    utree = STRtree([u['geom'] for u in units])
    by_r = defaultdict(list)
    for r, g in today:
        by_r[r].append(g)
    old = dict(OLD_UNTIL)
    for r, gs in sorted(by_r.items()):
        g = unary_union(gs)
        near = [units[i]['geom'] for i in utree.query(g)]
        left = g.difference(unary_union(near)) if near else g
        if g.area and left.area / g.area >= OLD and r not in OLD_UNTIL:
            old[r] = 1
    print('drawn as today in every year:', ' '.join(r for r, v in old.items() if v == 1), file=sys.stderr)
    # each cut to today's land
    land = unary_union([g for r, g in today if old.get(r) != 1])
    lparts = polys(land)
    ltree = STRtree(lparts)
    for u in units:
        near = [lparts[i] for i in ltree.query(u['geom'])]
        u['cut'] = unary_union([p.intersection(u['geom']) for p in near]) if near else None
    units = [u for u in units if u['cut'] is not None and polys(u['cut'])]
    print(f'{len(units)} units cut to today\'s land', file=sys.stderr)
    # the area of today's map each unit is most of (a lasting unit's is that area's; another's, its name if it has none
    # of its own in data/growth-past-names.json)
    rtree = STRtree([g for r, g in today])
    for u in units:
        share = defaultdict(float)
        for i in rtree.query(u['cut']):
            share[today[i][0]] += today[i][1].intersection(u['cut']).area
        u['iso'] = max(share, key=share.get) if share else None
    # the strips and islands it leaves out: each to the unit nearest it then
    ever = unary_union([u['cut'] for u in units])
    pieces = polys(land.difference(ever))
    ctree = STRtree([u['cut'] for u in units])
    extra, n_given = defaultdict(list), 0
    for piece in pieces:
        dist = {}
        for i in ctree.query(piece.buffer(NEAR)):
            d = units[i]['cut'].distance(piece)
            if d <= NEAR:
                dist[int(i)] = d
        edges = sorted({max(units[i]['a'], FROM) for i in dist} | {day_after(units[i]['b']) for i in dist})
        given = set()
        for t in edges:
            alive = [i for i in dist if units[i]['a'] <= t <= units[i]['b']]
            if alive:
                given.add(min(alive, key=lambda i: (dist[i], i)))
        if not given:  # (an island far off, the Russian Arctic's: with the country it is part of today, in every year)
            r = max(((r, today_g.intersection(piece).area) for r, today_g in today if today_g.intersects(piece)), key=lambda x: x[1], default=(None, 0))[0]
            g = next((u['g'] for u in units if u['b'] >= END and u['iso'] == r), None) if r else None
            given = {i for i, u in enumerate(units) if g is not None and u['g'] == g}
        for i in given:
            extra[i].append(piece)
        n_given += bool(given)
    for i, ps in extra.items():
        units[i]['cut'] = unary_union([units[i]['cut']] + ps)
    print(f'{len(pieces)} strips and islands, {n_given} given to a unit', file=sys.stderr)
    # the land that was no country's, for each span of years in which what the countries held stayed the same
    days = sorted({max(u['a'], FROM) for u in units} | {day_after(u['b']) for u in units if u['b'] < END})
    spans = []
    for t in days:
        alive = [i for i, u in enumerate(units) if u['a'] <= t <= u['b']]
        area = round(sum(units[i]['cut'].area for i in alive), 3)
        if spans and area == spans[-1][2]:
            continue
        spans.append([t, alive, area])
    nobody = []
    for j, (t, alive, _) in enumerate(spans):
        left = polys(land.difference(unary_union([units[i]['cut'] for i in alive])))
        left = [p for p in left if p.area >= 1e-3]
        if left:
            b = (datetime.date.fromisoformat(spans[j + 1][0]) - datetime.timedelta(days=1)).isoformat() if j + 1 < len(spans) else END
            area = round(sum(p.area for p in left), 3)
            if nobody and nobody[-1]['area'] == area and day_after(nobody[-1]['b']) == t:
                nobody[-1]['b'] = b  # (the same land as the span before)
            else:
                nobody.append({'g': 0, 'a': t, 'b': b, 'cut': unary_union(left), 'area': area})
    print(f'{len(spans)} spans; land no country held: {len(nobody)} units', file=sys.stderr)
    feats = []
    for u in sorted(units + nobody, key=lambda u: (u['a'], u['g'])):
        p = {'g': u['g'], 'a': u['a'], 'b': '' if u['b'] >= END else u['b']}
        if u.get('iso'):
            p['iso'] = u['iso']
        feats.append({'type': 'Feature', 'properties': p, 'geometry': mapping(unary_union(polys(u['cut'])))})
    json.dump({'type': 'FeatureCollection', 'old': old, 'features': feats}, open(OUT, 'w'), separators=(',', ':'))
    print(f'{OUT}: {len(feats)} units, {os.path.getsize(OUT) // 1024} KB', file=sys.stderr)


if __name__ == '__main__':
    {'raw': raw, 'cut': cut}[sys.argv[1]]()
