#!/usr/bin/env python3
"""The world's countries year by year for the growth map (web/growth.html), drawn on today's borders at full detail.

Owner, Dec 23: "Your whole screw up was the fact that you did low poly and these weird rendering problems ... you're gonna
do this properly" (northern Israel's places put in Lebanon, a Moroccan school in Algeria). So:

- Today's areas at full detail (.cache/regions-hi.geojson, which scripts/build-growth-geo.mjs writes from the main map's
  data/world-all.json, Antarctica included) are what the past is drawn on.
- Each area, in each span of days in which what held it stayed the same, is split among what held it then:
    CShapes 2.0 (ETH Zurich ICR; Schvitz, Girardin, Ruegger, Weidmann, Cederman and Gleditsch 2022; CC BY-NC-SA 4.0),
    every country from 1886, until today's map takes over on PAST_END (the annexation decrees of 30 Sep 2022);
    and in Europe, from Feb 1938 to the surrender (7 May 1945), Stanford's month maps ("Building the New Order:
    1938-1945", Stanford University; data/history-borders-ww2.topojson): the Reich with what it annexed, the General
    Government, the Protectorate, the Reichskommissariats, occupied France and Vichy (owner, Dec 23: "It should show the
    proper Nazi occupation borders"). Each month's map holds from its date to the next one's.
  A piece left by two lines that are the same border drawn twice (a thin strip, or a few km2) goes back to the piece
  beside it, so a border that did not move is today's line, at today's detail, and a place near it stays on its side.
  Where the border really ran elsewhere (interwar Poland, Jerusalem 1948-67, Koenigsberg) CShapes' or Stanford's line
  is kept.
- Judea and Samaria, 1948 to 1967: part of Jordan (owner, Dec 23: "it should be an annexed part of Jordan"). It is
  called Judea and Samaria in every file of this project.
- Today's areas the past leaves out (CShapes has no microstates, Greenland, Antarctica...) are drawn as today in every
  year ('old' 1); Hong Kong and Macau as today until they were China's.

Writes .cache/growth-past.geojson: the units, each {g: the Gleditsch-Ward code (0: no country's land; 9001 on: Stanford's
units that were no state, as data/growth-past-names.json names them; 20000 + a code: that country under German or Axis
occupation), a: the first day, b: the last ('' if it lasts until today's map), iso: the area of today's map it is most
of}, and 'old'. Run by scripts/build-growth-geo.mjs (needs shapely 2).
"""
import datetime, json, math, os, sys
from collections import defaultdict
import shapely
from shapely.geometry import shape, mapping, Polygon, MultiPolygon
from shapely.ops import unary_union, polygonize
from shapely.strtree import STRtree

ROOT = os.getcwd()
CACHE = os.path.join(ROOT, '.cache')
REGIONS = os.path.join(CACHE, 'regions-hi.geojson')
CSHAPES = os.path.join(CACHE, 'CShapes-2.0.geojson')
CSHAPES_URL = 'https://icr.ethz.ch/data/cshapes/CShapes-2.0.geojson'
WW2 = os.path.join(ROOT, 'data/history-borders-ww2.topojson')
OUT = os.path.join(CACHE, 'growth-past.geojson')
FROM = '1889-01-01'           # (the map's first year is 5650, from September 1889)
PAST_END = '2022-09-30'       # (as scripts/build-growth.py has it: today's map from the next day)
CSHAPES_LAST = '2019-12-31'   # (CShapes' last day: a unit there on it lasts until PAST_END)
DROP = {2, 3, 4, 20, 21}      # the US, Alaska, Hawaii, Canada, Newfoundland: their states and provinces are today's
OLD = 0.8                     # an area CShapes leaves this share of out is drawn as today
OLD_UNTIL = {'HKG': '1997-07-01', 'MAC': '1999-12-20'}
GRID = 1e-6                   # degrees: every cut on this grid, so the pieces' edges are the same
WW2_FROM, WW2_TO = '1938-02-28', '1945-05-07'
# Judea and Samaria (CShapes' 6631) was Jordan's from the 1948 war to the Six-Day War
AS_OF = {6631: 663}
# Gaza: Israel's from the Six-Day War until the disengagement (its last soldiers left on 12 Sep 2005), then on its own,
# as on today's map (CShapes keeps it in Israel); it has the code of the Gaza Strip of 1948-67, 6511
GAZA_FROM, GAZA_CODE, GAZA_AREAS = '2005-09-12', 6511, ('GAZA', 'HELD-GAZA')

# Stanford's names: the states CShapes has, by their code; the units that were no state; the microstates, which the
# past leaves to today's map
STATE = {'Germany': 255, 'Soviet Union': 365, 'Italy': 325, 'United Kingdom': 200, 'Ireland': 205, 'France': 220,
         'Spain': 230, 'Portugal': 235, 'Switzerland': 225, 'Sweden': 380, 'Norway': 385, 'Denmark': 390,
         'Finland': 375, 'Iceland': 395, 'Netherlands': 210, 'Belgium': 211, 'Luxembourg': 212, 'Hungary': 310,
         'Romania': 360, 'Bulgaria': 355, 'Greece': 350, 'Turkey': 640, 'Yugoslavia': 345, 'Albania': 339,
         'Estonia': 366, 'Latvia': 367, 'Lithuania': 368, 'Poland': 290, 'Czechoslovakia': 315,
         'Czecho-Slovakia': 315, 'Slovakia': 317, 'Austria': 305, 'Danzig': 291}
NEW = {'General Government': 9001, 'Protectorate of Bohemia and Moravia': 9002, 'Protectorate of Bohemia Moravia': 9002,
       'Reichskommissariat Ostland': 9003, 'Reichkommissariat Ostland': 9003, 'Reichskommissariat Ukraine': 9004,
       'Croatia': 9005, 'Serbian Residual State': 9006, 'Transnistria': 9007, 'Vichy France': 9008,
       'Italian Social Republic': 9009, 'Carpatho-Ukraine': 9011, 'Montenegro': 9012}
ONLY = set(os.environ.get('ONLY', '').split()) - {''}   # (to try some areas: ONLY='RUS UKR'; nothing is written)
MICRO = {'Andorra', 'Liechtenstein', 'Monaco', 'San Marino', 'Vatican', 'Gibraltar', 'Malta', 'Cyprus'}


def log(*a):
    print(*a, file=sys.stderr, flush=True)


def day_after(d):
    return (datetime.date.fromisoformat(d) + datetime.timedelta(days=1)).isoformat()


def day_before(d):
    return (datetime.date.fromisoformat(d) - datetime.timedelta(days=1)).isoformat()


def km2(g):
    if g.is_empty:
        return 0.0
    lat = g.centroid.y
    return g.area * 111.32 * 111.32 * max(math.cos(math.radians(lat)), 0.05)


def polys(g):
    out = []
    for p in getattr(g, 'geoms', [g]):
        if p.geom_type == 'Polygon' and not p.is_empty:
            out.append(p)
        elif p.geom_type in ('MultiPolygon', 'GeometryCollection'):
            out.extend(polys(p))
    return out


def bits(g, n=64):
    """g's outline in short lines, so what borders a small piece is found without walking a whole country's outline."""
    out = []
    for ln in shapely.get_parts(shapely.get_parts(g.boundary)):
        xy = shapely.get_coordinates(ln)
        for i in range(0, len(xy) - 1, n):
            out.append(shapely.LineString(xy[i:i + n + 1]))
    return out


def neighbour(p, tree, segs, owner):
    """The index of what shares the longest border with p, or None."""
    pb, shared = p.boundary, defaultdict(float)
    for i in tree.query(p.buffer(1e-5)):
        ln = pb.intersection(segs[i]).length
        if ln > 0:
            shared[owner[i]] += ln
    return max(shared, key=shared.get) if shared else None


def bit_tree(geoms):
    segs, owner = [], []
    for j, g in enumerate(geoms):
        for b in bits(g):
            segs.append(b)
            owner.append(j)
    return STRtree(segs), segs, owner


def join(ps):
    """One shape of pieces that only touch (as cut on the grid): a coverage union, which is fast, or else a full one."""
    if len(ps) == 1:
        return ps[0]
    try:
        g = shapely.coverage_union_all(ps)
    except shapely.errors.GEOSException:
        g = None
    if g is None or not g.is_valid or abs(g.area - sum(p.area for p in ps)) > 1e-9 * max(g.area, 1e-12) + 1e-12:
        g = shapely.union_all(ps, grid_size=GRID)
    return clean(g)


def clean(g):
    g = shapely.make_valid(g)
    g = shapely.set_precision(g, GRID)
    return unary_union(polys(g) or [Polygon()]) if g.geom_type == 'GeometryCollection' else g


def only_polys(g):
    """g's polygons alone: a union on the grid can leave a sliver collapsed to a line beside them."""
    return unary_union(polys(g) or [Polygon()]) if g.geom_type == 'GeometryCollection' else g


def overlay(op, a, b):
    """op on a and b on the grid; when GEOS finds a ring it cannot follow (a cut made by clip_by_rect, say), on the two
    made valid on the grid first."""
    a, b = only_polys(a), only_polys(b)
    try:
        return clean(op(a, b, grid_size=GRID))
    except shapely.errors.GEOSException:
        return clean(op(only_polys(clean(a)), only_polys(clean(b)), grid_size=GRID))


def inter(a, b):
    return overlay(shapely.intersection, a, b)


def diff(a, b):
    return overlay(shapely.difference, a, b)


def topo_shapes(t, obj):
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
        yield g.get('properties') or {}, s


# ---------- the sources ----------

def cshapes_units():
    if not os.path.exists(CSHAPES):
        import urllib.request
        os.makedirs(CACHE, exist_ok=True)
        log('downloading', CSHAPES_URL)
        urllib.request.urlretrieve(CSHAPES_URL, CSHAPES)
    out = []
    for f in json.load(open(CSHAPES, encoding='utf-8'))['features']:
        p = f['properties']
        a = '%04d-%02d-%02d' % (p['gwsyear'], p['gwsmonth'], p['gwsday'])
        b = '%04d-%02d-%02d' % (p['gweyear'], p['gwemonth'], p['gweday'])
        if b < FROM or p['gwcode'] in DROP or not f['geometry']:
            continue
        out.append({'code': AS_OF.get(p['gwcode'], p['gwcode']), 'a': max(a, FROM), 'b': PAST_END if b >= CSHAPES_LAST else b,
                    'geom': clean(shape(f['geometry']))})
    return out


def stanford_sets():
    """Each month's map: (from, to, [(code, geom)], coverage). Kept in .cache, since cleaning them takes minutes."""
    import hashlib, pickle
    key = hashlib.sha1(open(WW2, 'rb').read() + json.dumps([STATE, NEW, sorted(MICRO), GRID, WW2_FROM, WW2_TO]).encode()).hexdigest()[:16]
    pk = os.path.join(CACHE, f'growth-ww2-{key}.pickle')
    if os.path.exists(pk):
        return pickle.load(open(pk, 'rb'))
    sets = stanford_sets_made()
    pickle.dump(sets, open(pk, 'wb'))
    return sets


def ostland_ukraine(sets):
    """Stanford's maps of September 1941 to July 1942 give the two Reichskommissariats each other's names (the one
    named Ukraine holds Riga and Minsk): Ostland is the northern one, Ukraine the southern."""
    out = []
    for d, to, items, cov in sets:
        fix = [(9003 if c in (9003, 9004) and g.centroid.y > 52.5 else 9004 if c in (9003, 9004) else c, g) for c, g in items]
        out.append((d, to, fix, cov))
    return out


def stanford_sets_made():
    by = defaultdict(list)
    for p, g in topo_shapes(json.load(open(WW2, encoding='utf-8')), 'borders'):
        if p['name'] in MICRO:
            continue
        by[p['date']].append((p, g))
    dates = sorted(d for d in by if WW2_FROM <= d <= WW2_TO)
    sets = []
    for i, d in enumerate(dates):
        to = day_before(dates[i + 1]) if i + 1 < len(dates) else WW2_TO
        items = []
        for p, g in by[d]:
            n, st = p['name'], (p['status'] or '').lower()
            if n in NEW:
                code = NEW[n]
            elif n in STATE:
                code = STATE[n] + 20000 if 'occupied' in st else STATE[n]
            else:
                log('  Stanford name not known:', n, d)
                continue
            items.append((code, clean(g)))
        cov = clean(unary_union([g for _, g in items]))
        sets.append((d, min(to, WW2_TO), items, cov))
    return sets


# ---------- splitting an area ----------

def snap(R, Rkm, pieces):
    """pieces: [(code, geom)] inside R; the uncovered rest is code 0. Strips and specks go to the piece beside them.
    Returns {code: geom}."""
    covered = clean(shapely.union_all([g for _, g in pieces], grid_size=GRID)) if pieces else Polygon()
    rest = diff(R, covered) if not covered.is_empty else R
    parts = [(c, p) for c, g in pieces for p in polys(g)] + [(0, p) for p in polys(rest)]
    small = min(150.0, 0.05 * Rkm)
    # (one country holding it but for specks: all of it is that country's)
    tot = defaultdict(float)
    for c, p in parts:
        tot[c] += p.area
    top = max(tot, key=tot.get)
    if top != 0 and tot[top] >= 0.995 * R.area:
        return {top: R}
    others = [c for c in tot if c not in (top, 0)]
    if top != 0 and all(km2(unary_union([p for c2, p in parts if c2 == c]).envelope) < small and
                        tot[c] < 0.002 * R.area for c in others) and tot[top] >= 0.9 * R.area:
        return {top: R}

    def sliver(p):
        a = km2(p)
        if a < small:
            return True
        return a < 0.02 * Rkm and p.buffer(-0.025).area < 0.15 * p.area
    keep = [(c, p) for c, p in parts if not sliver(p)]
    drop = [(c, p) for c, p in parts if sliver(p)]
    if not keep:
        keep, drop = [max(parts, key=lambda x: x[1].area)], [x for x in parts if x is not max(parts, key=lambda x: x[1].area)]
    if len({c for c, _ in keep}) == 1:
        return {keep[0][0]: R}
    tot = defaultdict(float)
    for c, p in keep:
        tot[c] += p.area
    dominant = max(tot, key=tot.get)
    out = defaultdict(list)
    for c, p in keep:
        out[c].append(p)
    if drop:
        tree, segs, owner = bit_tree([p for _, p in keep])
        for c, p in drop:
            j = neighbour(p, tree, segs, owner)
            out[keep[j][0] if j is not None else dominant].append(p)
    res = {c: join(ps) for c, ps in out.items()}
    # (an area nearly all one country's is all its)
    top = max(res, key=lambda c: res[c].area)
    if res[top].area >= 0.995 * R.area:
        return {top: R}
    return res


def atoms_of(R, partitions):
    """The cells R is cut into by every partition's lines, each with its code in each partition; cells with the same
    codes in all of them are one atom. Returns [(geom, codes tuple)]."""
    if all(len(P) == 1 for P in partitions):
        return [(R, tuple(next(iter(P)) for P in partitions))]
    # (each different shape's outline once)
    seen, lines = set(), [R.boundary]
    for P in partitions:
        for g in P.values():
            h = (round(g.area, 9), tuple(round(v, 6) for v in g.bounds))
            if h not in seen:
                seen.add(h)
                lines.append(g.boundary)
    cells = [clean(c) for c in polygonize(shapely.union_all(lines, grid_size=GRID))]
    shapely.prepare(R)
    cells = [c for c in cells if not c.is_empty and R.contains(c.representative_point())]
    # (specks between two near lines go to the cell beside them)
    cells.sort(key=lambda c: c.area)
    big = [c for c in cells if km2(c) >= 30 and c.buffer(-0.02).area >= 0.1 * c.area]
    small = [c for c in cells if not (km2(c) >= 30 and c.buffer(-0.02).area >= 0.1 * c.area)]
    if not big:
        big, small = [R], []
    groups = [[c] for c in big]
    tree, segs, owner = bit_tree(big)
    for c in small:
        j = neighbour(c, tree, segs, owner)
        if j is None:
            groups.append([c])    # (an island: its own cell)
        else:
            groups[j].append(c)
    # (a cell's code in each partition: the one its main piece's inner point is in)
    for P in partitions:
        for g in P.values():
            shapely.prepare(g)
    by = defaultdict(list)
    for g in groups:
        pt = g[0].representative_point()
        codes = []
        for P in partitions:
            k = next((k for k, x in P.items() if x.covers(pt)), None)
            if k is None:
                k = max(P, key=lambda k: P[k].intersection(g[0]).area)
            codes.append(k)
        by[tuple(codes)].append(join(g))
    return [(join(cs), codes) for codes, cs in by.items()]


def main():
    regions = []
    for f in json.load(open(REGIONS, encoding='utf-8'))['features']:
        p = f['properties']
        if p['r'].startswith(('US-', 'CA-')) or (ONLY and p['k'] not in ONLY):
            continue
        regions.append((p['k'], p['r'], clean(shape(f['geometry']))))
    log(f'{len(regions)} areas of today\'s map')
    cs = cshapes_units()
    gaza = unary_union([clean(shape(f['geometry'])) for f in json.load(open(REGIONS, encoding='utf-8'))['features'] if f['properties']['k'] in GAZA_AREAS])
    for u in [u for u in cs if u['code'] == 666 and u['b'] >= GAZA_FROM and u['geom'].intersects(gaza)]:
        if u['a'] < GAZA_FROM:
            cs.append({'code': 666, 'a': u['a'], 'b': day_before(GAZA_FROM), 'geom': u['geom']})
            u['a'] = GAZA_FROM
        u['geom'] = diff(u['geom'], gaza)
    cs.append({'code': GAZA_CODE, 'a': GAZA_FROM, 'b': PAST_END, 'geom': gaza})
    log(f'{len(cs)} CShapes units')
    ww = ostland_ukraine(stanford_sets())
    log(f'{len(ww)} Stanford month maps, {ww[0][0]} to {ww[-1][1]}')
    days = {FROM}
    for u in cs:
        days.add(u['a'])
        if u['b'] < PAST_END:
            days.add(day_after(u['b']))
    for a, b, _, _ in ww:
        days.add(a)
        days.add(day_after(b))
    days = sorted(d for d in days if FROM <= d <= PAST_END)
    spans = [(d, day_before(days[i + 1]) if i + 1 < len(days) else PAST_END) for i, d in enumerate(days)]
    log(f'{len(spans)} spans of days')
    ctree = STRtree([u['geom'] for u in cs])
    old = dict(OLD_UNTIL)
    feats_atoms = []   # (atom geom, region k, region r, codes per span)
    t0 = datetime.datetime.now()
    for n, (k, r, R) in enumerate(regions):
        Rkm = km2(R)
        box = R.bounds
        near = [int(i) for i in ctree.query(R)]
        near = [i for i in near if cs[i]['geom'].intersects(R)]
        # (each unit's piece of it, cut once: the big units clipped to its box first)
        piece = {i: inter(R, shapely.clip_by_rect(cs[i]['geom'], *box)) for i in near}
        near = [i for i in near if not piece[i].is_empty]
        # (what CShapes leaves out of it, in every year)
        if k not in OLD_UNTIL:
            ever = unary_union([piece[i] for i in near]) if near else Polygon()
            if R.area - ever.area >= OLD * R.area:
                old[k] = 1
                continue
        wclip = {}
        cache, pcache, scache, partitions, which = {}, {}, {}, [], []
        for a, b in spans:
            alive = tuple(i for i in near if cs[i]['a'] <= a and b <= cs[i]['b'])
            wset = next((j for j, (wa, wb, _, cov) in enumerate(ww) if wa <= a and b <= wb and cov.intersects(R)), None)
            key = (alive, wset)
            if key not in cache:
                pieces = []
                if wset is not None:
                    if wset not in wclip:
                        _, _, items, cov = ww[wset]
                        cov = shapely.clip_by_rect(cov, *box)
                        wclip[wset] = (cov, [(code, inter(R, shapely.clip_by_rect(g, *box))) for code, g in items if g.intersects(R)])
                    cov, items = wclip[wset]
                    for code, x in items:
                        if not x.is_empty:
                            pieces.append((code, x))
                for i in alive:
                    if wset is None:
                        pieces.append((cs[i]['code'], piece[i]))
                        continue
                    ck = (i, wset)
                    if ck not in pcache:
                        pcache[ck] = diff(piece[i], cov)
                    if not pcache[ck].is_empty:
                        pieces.append((cs[i]['code'], pcache[ck]))
                # (the same pieces as in another span are split the same way)
                psig = tuple(sorted((c, round(g.area, 9), tuple(round(v, 6) for v in g.bounds)) for c, g in pieces))
                if psig not in scache:
                    scache[psig] = snap(R, Rkm, pieces)
                P = scache[psig]
                sig = tuple(sorted((c, round(g.area, 7)) for c, g in P.items()))
                idx = next((j for j, Q in enumerate(partitions) if Q[0] == sig), None)
                if idx is None:
                    partitions.append((sig, P))
                    idx = len(partitions) - 1
                cache[key] = idx
            which.append(cache[key])
        atoms = atoms_of(R, [P for _, P in partitions])
        for g, codes in atoms:
            feats_atoms.append((g, k, r, [codes[w] for w in which]))
        if True:
            log(f'  {n + 1}/{len(regions)} {k}: {len(partitions)} ways it was split, {len(atoms)} atoms ({(datetime.datetime.now() - t0).seconds}s)')
    log('drawn as today in every year:', ' '.join(r for r, v in old.items() if v == 1))
    # the units: a code's atoms, over a run of spans in which they stayed the same
    units = []
    by_code = defaultdict(lambda: defaultdict(set))
    for ai, (g, k, r, codes) in enumerate(feats_atoms):
        for s, c in enumerate(codes):
            by_code[c][s].add(ai)
    for c, per in by_code.items():
        run = None
        for s in range(len(spans) + 1):
            cur = frozenset(per.get(s, ())) if s < len(spans) else None
            if run and cur == run[1]:
                continue
            if run and run[1]:
                units.append({'g': c, 'a': spans[run[0]][0], 'b': '' if s == len(spans) else spans[s - 1][1], 'atoms': run[1]})
            run = (s, cur) if cur else None
    log(f'{len(units)} units')
    feats = []
    for u in sorted(units, key=lambda u: (u['a'], u['g'])):
        share = defaultdict(float)
        for ai in u['atoms']:
            share[feats_atoms[ai][1]] += feats_atoms[ai][0].area
        iso = max(share, key=share.get)
        iso = next((r for g, k, r, _ in feats_atoms if k == iso), iso)
        geom = clean(unary_union([feats_atoms[ai][0] for ai in u['atoms']]))
        p = {'g': u['g'], 'a': u['a'], 'b': u['b'], 'iso': iso}
        feats.append({'type': 'Feature', 'properties': p, 'geometry': mapping(geom)})
    if ONLY:
        log(f'{len(feats)} units (a trial: nothing written)')
        return
    json.dump({'type': 'FeatureCollection', 'old': old, 'features': feats}, open(OUT, 'w'), separators=(',', ':'))
    log(f'{OUT}: {len(feats)} units, {os.path.getsize(OUT) // 1024} KB ({(datetime.datetime.now() - t0).seconds}s)')


if __name__ == '__main__':
    main()
