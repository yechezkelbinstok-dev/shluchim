# The Chabad houses as dots for the film from Yud Shevat on: each spot on the map (web/data/centers.geojson) from the day its
# first center there began (data/founding-years.json).
#   python3 -I world_dots.py REPO OUT.json
# The dates: a center with a sure year ('high' or 'medium') has that year, and its month or day where known. A center whose year
# is less sure ('low': a Merkos record, or when its chabad.org listing went up) has that year. A center with no year (in the
# by-2004, fallback, batch, open and range lists, or not looked up yet) is given one the way the centers of its area spread
# over the years (the owner, Dec 19: "for the remaining 20% do it realistically alongside the 80, in what makes sense for
# that area or country or whatever in terms of year like spread them across realistically"): a year drawn from the years of
# the dated centers of its shetach (its country where the shetach has too few), never before the first of them, and never
# after what is known of it ('by', the day its listing went up). The draw is fixed by the center's id, so it is the same each
# time. A day within the year, where only the year is known, is fixed by the id too.
# OUT: {'dots': [[lon, lat, 'YYYY-MM-DD', sure], ...] (sorted by date), 'counts': {...}}
import json, sys, hashlib, collections, numpy as np
REPO, OUT = sys.argv[1], sys.argv[2]
F = json.load(open(f'{REPO}/data/founding-years.json'))['centers']
G = json.load(open(f'{REPO}/web/data/centers.geojson'))['features']
TODAY = 2026
h = lambda s, k: int(hashlib.md5(f'{s}:{k}'.encode()).hexdigest()[:8], 16) / 0xffffffff
spot, where = {}, {}
for g in G:
    lo, la = g['geometry']['coordinates']
    for c in g['properties']['centers']: spot[c['id']] = (round(lo, 4), round(la, 4)); where[c['id']] = g['properties'].get('country')
# the years known, by shetach and by country
known = {}
for i, v in F.items():
    if v.get('year') and i in spot: known[i] = v['year']
by_sh, by_co = collections.defaultdict(list), collections.defaultdict(list)
for i, y in known.items():
    by_sh[F[i].get('shetach')].append(y); by_co[where[i]].append(y)
allyears = sorted(known.values())
def draw(i):
    v = F.get(i, {}); ys = by_sh.get(v.get('shetach')) if v.get('shetach') and len(by_sh.get(v.get('shetach'), [])) >= 8 else None
    if ys is None: ys = by_co.get(where.get(i)) if len(by_co.get(where.get(i), [])) >= 5 else allyears
    ys = sorted(ys); hi = TODAY
    if v.get('by'): hi = min(hi, int(v['by']))
    if v.get('listed'): hi = min(hi, int(str(v['listed'])[:4]))
    # (a center with no year is one of the shluchim's, not one of the few old institutions of Eretz Yisroel: from 1940 on where
    #  the area has centers from then)
    if any(y >= 1940 for y in ys): ys = [y for y in ys if y >= 1940]
    lo = ys[0]
    # (and never before the first dated center of its own country: none in Uzbekistan before the 1990s)
    if by_co.get(where.get(i)): lo = max(lo, min(by_co[where[i]]))
    if v.get('after'): lo = max(lo, int(v['after']))
    pool = [y for y in ys if lo <= y <= hi] or [min(max(lo, ys[0]), hi)]
    return pool[int(h(i, 'y') * len(pool)) % len(pool)]
import re
def day_of(i, y, d):
    d = str(d or '')
    if re.fullmatch(r'\d{4}-\d{2}-\d{2}.*', d) and d[:4] == str(y): return d[:10]
    if re.fullmatch(r'\d{4}-\d{2}', d) and d[:4] == str(y): return f'{d}-{1 + int(h(i, "d") * 28):02d}'
    doy = int(h(i, 'd') * 364); import datetime as dt
    return (dt.date(y, 1, 1) + dt.timedelta(days=doy)).isoformat()
cnt = collections.Counter(); per = {}
for i, (lo, la) in spot.items():
    v = F.get(i, {}); c = v.get('confidence')
    if v.get('year') and c in ('high', 'medium'): y, sure, k = v['year'], True, 'sure'
    # (a low year before 1940 outside Eretz Yisroel is no year: Mahané Israel in Yerres, 1884 in its Merkos record)
    elif v.get('year') and (v['year'] >= 1940 or where.get(i) == 'ISR'): y, sure, k = v['year'], False, 'low'
    else: y, sure, k = draw(i), False, 'spread'
    cnt[k] += 1
    dd = day_of(i, y, v.get('date') if v.get('year') == y else None)
    key = (lo, la)
    if key not in per or dd < per[key][2]: per[key] = [lo, la, dd, sure]
# (the first two shluchim's spots on their days, as the captions have them: Reb Michoel Lipsker in Meknes, Iyar 5710; Reb Shlomo
#  Matusof in Casablanca, Shevat 5711; and no dot in Morocco before the first of them)
import datetime as dt
FIRST = [((-5.555, 33.895), '1950-05-01'), ((-7.59, 33.57), '1951-02-04')]
FLOOR = {'MAR': '1950-05-01'}
cof = {}
for i, (lo, la) in spot.items(): cof[(lo, la)] = where.get(i)
for (x, y), d in FIRST:
    k = min(per, key=lambda q: (q[0] - x) ** 2 + (q[1] - y) ** 2)
    if (k[0] - x) ** 2 + (k[1] - y) ** 2 < 0.15 ** 2: per[k][2] = d
for k, q in per.items():
    fl = FLOOR.get(cof.get(k))
    if fl and q[2] < fl and (q[0], q[1]) not in [p for p, _ in FIRST]:
        q[2] = (dt.date.fromisoformat(fl) + dt.timedelta(days=60 + int(h(str(k), 'm') * 300))).isoformat()
dots = sorted(per.values(), key=lambda q: q[2])
json.dump({'dots': dots, 'counts': dict(cnt)}, open(OUT, 'w'))
yc = collections.Counter(int(q[2][:4]) // 10 * 10 for q in dots)
print(f'{len(spot)} centers ({dict(cnt)}), {len(dots)} dots; by decade: ' + ', '.join(f'{k}s {v}' for k, v in sorted(yc.items())))
