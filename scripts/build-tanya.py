# python3 scripts/build-tanya.py  ->  web/data/tanya.json, for web/tanya.html (the Tanya's printings by year)
# From data/tanya-printings.json (work/tanya/geocode.py: therebbesimpact.com's records, each point checked). Each printing
# is put in today's area its point is in (web/data/growth-world-geo-hi.json: a country, a US state or Canadian province)
# and in each of the past's countries whose land it is on (web/data/growth-world-past-hi.json, the growth map's year by
# year countries), so that a year's map counts it in the country that held that land then. A printing with no point is
# counted in the country (or state) its record names.
import collections
import importlib.util
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chassidish_names import chassidish  # (owner, Dec 29: "use chassidish spellings like otvotsk")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRINTINGS = os.path.join(ROOT, 'data/tanya-printings.json')
TODAY = os.path.join(ROOT, 'web/data/growth-world-geo-hi.json')
PAST = os.path.join(ROOT, 'web/data/growth-world-past-hi.json')
PAST_NAMES = os.path.join(ROOT, 'data/growth-past-names.json')
HE = os.path.join(ROOT, 'web/data/he.json')
OUT = os.path.join(ROOT, 'web/data/tanya.json')
NEAR_TODAY, NEAR_PAST = 0.25, 0.3  # degrees: a point on a coast the outlines miss


def growth_module():
    spec = importlib.util.spec_from_file_location('build_growth', os.path.join(ROOT, 'scripts/build-growth.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    from shapely.geometry import Point
    from shapely.prepared import prep
    from shapely.strtree import STRtree
    bg = growth_module()
    rows = json.load(open(PRINTINGS, encoding='utf-8'))['printings']
    today = [(p, g) for p, g in bg.topo_shapes(TODAY, 'regions') if g is not None]
    past = bg.topo_shapes(PAST, 'past')
    t_tree, t_prep = STRtree([g for _, g in today]), [prep(g) for _, g in today]
    p_geoms = [g for _, g in past]
    p_tree, p_prep = STRtree(p_geoms), [prep(g) if g is not None else None for g in p_geoms]
    span = [(p['a'], p.get('b') or '9999-12-31') for p, _ in past]

    def today_at(lon, lat):
        pt = Point(lon, lat)
        best = None
        for i in t_tree.query(pt.buffer(NEAR_TODAY)):
            i = int(i)
            d = 0 if t_prep[i].contains(pt) else today[i][1].distance(pt)
            if d <= NEAR_TODAY and (best is None or d < best[0]):
                best = (d, i)
        return today[best[1]][0] if best else None

    def past_at(lon, lat):
        # (in a unit; on no unit's land, the nearest unit of each time: as the growth map's places)
        pt = Point(lon, lat)
        dist = {}
        for i in p_tree.query(pt.buffer(NEAR_PAST)):
            i = int(i)
            if p_geoms[i] is None:
                continue
            d = 0 if p_prep[i].contains(pt) else p_geoms[i].distance(pt)
            if d <= NEAR_PAST:
                dist[i] = d
        out = []
        for i, d in dist.items():
            if not any(dist[j] < d and span[j][0] <= span[i][1] and span[i][0] <= span[j][1] for j in dist if j != i):
                out.append(i)
        return sorted(i for i in out if past[i][0].get('g'))

    # each country's middle (its largest piece's), for the printings with no point
    mid = {}
    for p, g in today:
        r = p['r']
        if p.get('held'):
            continue
        big = max(getattr(g, 'geoms', [g]), key=lambda q: q.area)
        if r not in mid or big.area > mid[r][0]:
            mid[r] = (big.area, big.representative_point())

    places, at = [], {}
    printings = []
    nowhere = collections.Counter()
    for j, x in enumerate(rows):
        if x['lon'] is not None:
            reg = today_at(x['lon'], x['lat'])
            r, k = (reg['r'], reg.get('k') or '') if reg else (x.get('iso3') or '', '')
            units = past_at(x['lon'], x['lat'])
            key = (round(x['lon'], 4), round(x['lat'], 4))
            if key not in at:
                at[key] = len(places)
                places.append({'lon': key[0], 'lat': key[1], 'names': collections.Counter(), 'p': []})
            pl = places[at[key]]
            pl['names'][x.get('name') or x['place'] or x['title']] += 1
            pl['p'].append(j)
            pi = at[key]
            if not reg:
                nowhere[x['place']] += 1
        else:
            # (no point: its state, the US state of Georgia's towns; else its country, the US's and Canada's as a whole)
            r = x.get('state') or {'USA': 'US', 'CAN': 'CA'}.get(x.get('iso3'), x.get('iso3') or '')
            k, pi = '', -1
            m = mid.get(r)
            units = past_at(m[1].x, m[1].y) if m and r not in ('US', 'CA') else []
        title = x['title'] if x['title'] != (x['place'] or '') else ''
        printings.append([x['year'], title, pi, r, k, units])

    he = json.load(open(HE, encoding='utf-8'))
    he_city = he.get('cities') or {}
    place_rows = []
    for pl in places:
        name = pl['names'].most_common(1)[0][0]
        place_rows.append([pl['lon'], pl['lat'], chassidish(name), he_city.get(name) or he_city.get(chassidish(name)) or '', sorted(pl['p'], key=lambda j: rows[j]['year'])])
    out = {
        'about': 'Built by scripts/build-tanya.py from data/tanya-printings.json (therebbesimpact.com\'s "Tanya Printing" records, '
                 'each point checked by work/tanya/geocode.py; GeoNames, CC BY 4.0). printings: [year, its title where it is not '
                 'its place\'s name, its place (index in places, -1: no point), today\'s area it is in (r), the piece\'s key where '
                 'it is held ground (k), the past\'s countries whose land it is on (indexes in growth-world-past.json)]; places: '
                 '[lon, lat, name, Hebrew name, its printings]; pastNames: data/growth-past-names.json\'s; pastEnd, held: as in '
                 'growth-world.json\'s past; heAreas: web/data/he.json\'s.',
        'printings': printings,
        'places': place_rows,
        'pastNames': json.load(open(PAST_NAMES, encoding='utf-8'))['units'],
        # (the growth map's: today's map from the last change of borders, Israel's held ground from when it was taken)
        'pastEnd': bg.PAST_END, 'held': bg.HELD_FROM,
        'heAreas': he.get('areas') or {},
    }
    with open(OUT, 'w', encoding='utf-8') as fh:
        json.dump(out, fh, ensure_ascii=False, separators=(',', ':'))
    years = collections.Counter(x['year'] for x in rows)
    print(f'{len(printings)} printings ({sum(1 for p in printings if p[2] < 0)} with no point), {len(places)} places, '
          f'{years.most_common(1)[0]} the most in a year, {min(years)}-{max(years)}; {os.path.getsize(OUT) // 1024} KB', file=sys.stderr)
    if nowhere:
        print('  on no area of today: ' + ', '.join(f'{n} {c}' for n, c in nowhere.most_common()), file=sys.stderr)
    print('  no past country: ' + ', '.join(sorted({rows[j]['place'] for j, p in enumerate(printings) if not p[5] and p[3][:3] not in ('US-', 'CA-') and p[3] not in ('US', 'CA')}))[:2000], file=sys.stderr)


if __name__ == '__main__':
    main()
