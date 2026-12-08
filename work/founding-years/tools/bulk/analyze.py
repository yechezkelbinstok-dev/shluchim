# Compare each listing's year with its website's age: the earliest Internet Archive capture and the domain registration.
import json, os, re, collections
fy = json.load(open('/home/user/shetachim/data/founding-years.json'))['centers']
doms = json.load(open('domains.json'))
of = {i: d for d, ids in doms.items() for i in ids}
def wb(d):
    try:
        c = json.load(open(f'wb/{d}.json'))['archived_snapshots'].get('closest')
        return c['timestamp'][:8] if c and c.get('available') else None
    except Exception: return None
def rd(d):
    try:
        ev = {e.get('eventAction'): e.get('eventDate', '')[:10] for e in json.load(open(f'rdap/{d}.json')).get('events', [])}
        return ev.get('registration', '').replace('-', '') or None
    except Exception: return None
rows = []; stat = collections.Counter()
for i, v in fy.items():
    d = of.get(i)
    if not d: stat['no site'] += 1; continue
    shared = len(doms[d]) > 1
    w, r = wb(d), rd(d)
    es = [x for x in (w, r) if x]
    if not es: stat['site, no date'] += 1; continue
    e = min(es); ey = int(e[:4]); y = v.get('year'); conf = v.get('confidence')
    if shared: stat['shared site'] += 1; continue
    if y is None: k = 'no year: gets a by-date'
    elif ey < y - 1: k = 'site 2+ yrs BEFORE our year'
    elif abs(ey - y) <= 1: k = 'site within a year (corroborates)'
    else: k = 'site later'
    stat[(conf, k)] += 1
    rows.append({'id': i, 'name': v.get('name'), 'city': v.get('city'), 'shetach': v.get('shetach'), 'year': y, 'conf': conf, 'how': v.get('how'), 'domain': d, 'wb': w, 'reg': r, 'kind': k})
json.dump(rows, open('rows.json', 'w'), ensure_ascii=False, indent=0)
for k, n in sorted(stat.items(), key=lambda kv: str(kv[0])): print(k, n)
