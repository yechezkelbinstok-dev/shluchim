# Match the directory entries (parse.py) to the map's listings: same city named in the entry, a school-type listing,
# and the name and/or the director's name agreeing. Writes matches.json: per listing, every edition's year.
#   python3 work/founding-years/merkos-dir/match.py <entries.json> <out.json>
import json, re, sys, collections, unicodedata
E = json.load(open(sys.argv[1]))
g = json.load(open('web/data/centers.geojson'))
def norm(s):
    s = unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()
STOP = set('of the and at in for a chabad lubavitch jewish school schools center centre inc academy hebrew day division early childhood program the'.split())
SCHOOL = re.compile(r'school|preschool|pre school|yeshiv|cheder|day care|daycare|seminar|mesivta|kindergarten|talmud|gan |'
                    r'creche|nursery|academy|tots|montessori|learning|elementary|high|machon|beth rivkah|bais rivka|oholei|ohalei|beis|bais|ohr', re.I)
L = []
for f in g['features']:
    p = f['properties']
    for c in p.get('centers') or []:
        if c.get('formerly'): continue
        nm, ty = c.get('name') or '', c.get('type') or ''
        if not SCHOOL.search(nm + ' ' + ty): continue
        city = norm(c.get('city') or p.get('city'))
        ppl = [(norm(x.get('firstName')), norm(x.get('lastName'))) for x in c.get('personnel') or [] if x.get('lastName')]
        L.append({'id': str(c['id']), 'name': nm, 'type': ty, 'city': city, 'country': p.get('country'), 'ppl': ppl,
                  'tok': set(norm(nm).split()) - STOP})
bycity = collections.defaultdict(list)
for l in L:
    if len(l['city']) >= 3: bycity[l['city']].append(l)
res = collections.defaultdict(list)
for e in E:
    t = ' ' + norm(' '.join(e['text'])) + ' '
    head = norm(' '.join(e['text'][:2]))
    htok = set(head.split()) - STOP
    best = None
    for city, ls in bycity.items():
        if f' {city} ' not in t: continue
        for l in ls:
            ttok = set(t.split()) - STOP
            nov = len(l['tok'] & ttok) / len(l['tok']) if l['tok'] else 0   # the share of the listing's name found
            pm = any(ln and len(ln) >= 3 and f' {ln} ' in t for fn, ln in l['ppl'])
            pf = any(ln and fn and f' {ln} ' in t and f' {fn.split()[0]} ' in t for fn, ln in l['ppl'])
            sc = nov + (0.5 if pf else 0.3 if pm else 0)
            ok = nov >= 0.67 or (nov >= 0.34 and pm) or pf
            if ok and (not best or sc > best[0]): best = (sc, l, nov, pm, pf)
    if best:
        sc, l, nov, pm, pf = best
        res[l['id']].append({'year': e['year'], 'ed': e['edition'], 'url': e['url'], 'score': round(sc, 2),
                             'name_overlap': round(nov, 2), 'person': pf or pm, 'entry': e['text'][:4]})
json.dump({'listings': {l['id']: {k: v for k, v in l.items() if k not in ('tok', 'ppl')} for l in L if l['id'] in res},
           'matches': res}, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(E), 'entries;', sum(len(v) for v in res.values()), 'matched to', len(res), 'listings')
