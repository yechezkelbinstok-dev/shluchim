# How far a chabad.org listing date falls from the real founding year (owner, Dec 8: "that 10% 3 years or later. Break it down").
# Compares HIGH/MEDIUM years from real sources (not the listing) with listings made after July 22 2004.
#   python3 -I work/founding-years/tools/listing_lag.py
import json, collections, re
C = json.load(open('data/founding-years.json'))['centers']
LD = json.load(open('data/chabad-listing-dates.json')); D = LD['dates']; U = LD['unusable']
G = json.load(open('web/data/centers.geojson'))
info = {}
for f in G['features']:
    p = f['properties']; n = len(p['centers'])
    for c in p['centers']:
        info[str(c['id'])] = dict(country=p.get('country'), type=c.get('type') or '', name=c.get('name') or '', n=n,
                                  mush=bool(c.get('mushroom')))
def from_listing(v):
    s = (v.get('source') or '') + ' ' + (v.get('how') or '')
    return v.get('how') in ('listing', 'directory') or 'jewish-centers/' in (v.get('source') or '')
rows = []
for k, v in C.items():
    if v.get('confidence') not in ('high', 'medium') or not v.get('year') or k not in D: continue
    if D[k] <= '2004-07-22' or from_listing(v): continue
    rows.append(dict(id=k, conf=v['confidence'], year=v['year'], ly=int(D[k][:4]), d=D[k], lag=int(D[k][:4]) - v['year'],
                     bad=U.get(k, {}).get('kind'), **info.get(k, dict(country='?', type='', name=v.get('name'), n=1, mush=False)),
                     how=v.get('how'), src=v.get('source') or ''))
json.dump(rows, open('/dev/null', 'w'))
def b(l):
    return ('early 2+' if l <= -2 else 'early 1' if l == -1 else str(l) if l <= 5 else '6-10' if l <= 10 else '11-20' if l <= 20 else '21+')
ORDER = ['early 2+', 'early 1', '0', '1', '2', '3', '4', '5', '6-10', '11-20', '21+']
def table(rs, title):
    c = collections.Counter(b(r['lag']) for r in rs); n = len(rs)
    print(f"\n{title}: {n}")
    for k in ORDER:
        if c[k]: print(f"  {k:>8}: {c[k]:4} ({100*c[k]/n:4.1f}%)")
    s0 = sum(1 for r in rs if r['lag'] == 0); s1 = sum(1 for r in rs if 0 <= r['lag'] <= 1); s3 = sum(1 for r in rs if r['lag'] >= 3)
    e = sum(1 for r in rs if r['lag'] < 0)
    print(f"  same year {100*s0/n:.0f}%, same or next {100*s1/n:.0f}%, within a year either way {100*sum(1 for r in rs if abs(r['lag'])<=1)/n:.0f}%, 3+ late {100*s3/n:.0f}%, early {100*e/n:.0f}%")
H = [r for r in rows if r['conf'] == 'high']
table(H, 'HIGH years with a listing after July 22 2004 (all)')
table([r for r in H if not r['bad']], 'HIGH, leaving out the unusable listing dates (what a fallback would be)')
table([r for r in H if r['bad']], 'HIGH, only the unusable listing dates (batch / republished / late2004)')
table([r for r in rows if r['conf'] == 'medium' and not r['bad']], 'MEDIUM, usable listing dates (check)')
