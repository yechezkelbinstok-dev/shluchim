# Which chabad.org listing dates are upload dates, not openings (owner, Dec 8: "put them in their own category").
#  batch: a day on which 4+ listings of one country went up (a network typing in its listings), where the dated ones
#         among them (high/medium years from real sources) mostly began 2+ years before that day; or any day of 20+.
#  batch (city): 2+ listings of one city put up the same day (a center typing in its departments): of those with known
#         years, 44 of 63 began 2+ years earlier, against 342 of 1,451 for listings put up alone (Dec 8 check).
#  republished: the date is over a year later than listing numbers around it allow (numbers run in order of creation).
#  late2004: listed between July 23 and Dec 31 2004, the backlog after chabad.org's first online day (Nov 11 check:
#         only 49% of these were listed within a year of their start).
# Writes the 'unusable' list into data/chabad-listing-dates.json and prints the groups.
import json, collections, statistics, datetime as dt, sys
D = json.load(open('data/chabad-listing-dates.json'))['dates']
G = json.load(open('web/data/centers.geojson'))
C = json.load(open('data/founding-years.json'))['centers']
info = {}
for f in G['features']:
    for c in f['properties']['centers']: info[c['id']] = dict(country=f['properties']['country'], city=c.get('city'), type=c.get('type'), name=c.get('name'))
def real_year(k):  # a year from a real source (not the listing date itself)
    v = C.get(k) or {}
    if v.get('year') and v.get('confidence') in ('high', 'medium') and 'chabad.org listing' not in (v.get('source') or '') + ' ' + (v.get('how') or ''):
        return v['year']
ids = sorted(D, key=int)
day = lambda s: dt.date.fromisoformat(s)
flags = {}
# 1) batches
groups = collections.defaultdict(list)
for k, d in D.items():
    if d != '2004-07-22': groups[(d, info.get(k, {}).get('country', '?'))].append(k)
perday = collections.Counter(d for d in D.values())
out_groups = []
for (d, cc), ks in sorted(groups.items()):
    if len(ks) < 4 and perday[d] < 20: continue
    yrs = [real_year(k) for k in ks if real_year(k)]
    older = sum(1 for y in yrs if y <= int(d[:4]) - 2)
    is_batch = perday[d] >= 20 or (len(yrs) == 0 and len(ks) >= 6) or (yrs and older / len(yrs) >= 0.5)
    out_groups.append(dict(date=d, country=cc, n=len(ks), dated=len(yrs), older=older, years=sorted(yrs), batch=is_batch, ids=ks))
    if is_batch:
        for k in ks: flags.setdefault(k, ('batch', f'{d}: one of {len(ks)} {cc} listings put up that day' + (f' ({perday[d]} that day in all)' if perday[d] > len(ks) else '') + (f'; {older} of the {len(yrs)} with known years began 2+ years earlier' if yrs else '')))
# 1b) same city, same day
cg = collections.defaultdict(list)
for k, d in D.items():
    if d > '2004-12-31': cg[(d, info.get(k, {}).get('country', '?'), (info.get(k, {}).get('city') or '').strip().lower())].append(k)
for (d, cc, city), ks in cg.items():
    if len(ks) >= 2 and city:
        for k in ks: flags.setdefault(k, ('batch', f'{d}: one of {len(ks)} listings in {info[k]["city"]} put up the same day (a center typing in several listings at once)'))
# 2) republished: compare with the median date of the 10 listings numbered just before it
num = [int(k) for k in ids]
for i, k in enumerate(ids):
    if D[k] == '2004-07-22' or i < 10: continue
    prev = sorted(day(D[ids[j]]) for j in range(i - 10, i))
    exp = prev[len(prev) // 2]
    if (day(D[k]) - exp).days > 365:
        flags.setdefault(k, ('republished', f'listed {D[k]}, but the listings numbered just before it went up around {exp}: re-published, the date was reset'))
# 3) late 2004
for k, d in D.items():
    if '2004-07-23' <= d <= '2004-12-31':
        flags.setdefault(k, ('late2004', f'listed {d}, in the backlog after chabad.org\'s first online day (only about half of those were listed within a year of their start)'))
# the unusable dates go into data/chabad-listing-dates.json under 'unusable' (kind, why) for any later fallback to honor
LD = json.load(open('data/chabad-listing-dates.json'))
LD['unusable_about'] = ("Listing dates that are upload dates, not openings, so never to be used as a year, not even at the end "
    "(owner, Dec 8): 'batch' (a network's or a center's listings typed in together), 'republished' (date reset), "
    "'late2004' (the backlog after the first online day). Built by work/founding-years/listing_batches.py.")
LD['unusable'] = {k: {'kind': a, 'why': b} for k, (a, b) in sorted(flags.items(), key=lambda x: int(x[0]))}
json.dump(LD, open('data/chabad-listing-dates.json', 'w'), indent=0, ensure_ascii=False)
json.dump(out_groups, open('/tmp/claude-0/s/938014850218/scratchpad/groups.json', 'w'), ensure_ascii=False)
print(collections.Counter(a for a, b in flags.values()))
for g in out_groups:
    if g['batch']: print('BATCH', g['date'], g['country'], g['n'], 'dated', g['dated'], 'older', g['older'], g['years'][:10])
print('-- not batches (groups of 4+):')
for g in out_groups:
    if not g['batch']: print('  ok', g['date'], g['country'], g['n'], 'dated', g['dated'], 'older', g['older'], g['years'][:10])
