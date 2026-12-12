# undated Eretz Yisroel listings: their own people's couple records in The Rebbe's Impact (by name, anywhere in the country),
# kept when the record's place is the listing's town; then the rules. python3 -I match2.py DIR REPO
import json, math, re, sys, collections, importlib.util
D, R = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location('m', D + '/skel.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
recs = [r for r in json.load(open(D + '/recs.json')) if r['country'] == 'Israel' and r['cat'] == 'Shliach']
und = json.load(open(D + '/und.json'))
def dist(a, b):
    la1, lo1 = map(math.radians, a); la2, lo2 = map(math.radians, b)
    return 6371 * 2 * math.asin(math.sqrt(math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2))
def ppl_of(t):  # 'Yosef S. & Sterna Ginsburg' -> his first name, her first name, surname
    parts = re.split(r'\s*&\s*', t); w = parts[-1].split(); last = w[-1] if w else ''
    return (parts[0].split()[0] if parts[0].split() else ''), (w[0] if len(parts) > 1 and len(w) > 1 else ''), last
PL = lambda s: m.skel(re.sub(r'\b(kiryat|kiriat|qiryat|kfar|kefar|moshav|ramat|givat|giv\'at|neve|nave|beit|bet|ha)\b', ' ', m.asc(s)))
def same_town(loc, u):
    a = PL(loc); b = PL(u['city'])
    if not a or not b: return False
    nm = PL(re.sub(r'(?i)\b(chabad|habad|beit|bet|of|the|house|center|centre|shchunat|lubavitch)\b', ' ', u['name']))
    return a == b or (len(a) >= 3 and (a in nm or a in b or b in a)) or {a, b} <= {'zft', 'sfd', 'zfd'}
NOT_HOUSE = re.compile(r'mikv|mikveh|mikvah|colel|kollel|school|preschool|\bgan\b|ganei|library|kitchen|seminar|yeshiv|chesed|bikur|machon|cheder|talmud|maon|beit hakneset|synagog|shul\b|kneset|early interv', re.I)
HOUSE_T = {None, 'Chabad House', 'Israeli Center', 'Campus Chabad House', 'Jewish Community Center', 'Russian Jewry Center'}
# every Eretz Yisroel listing on the map with its people, to see whether a couple leads another house too
fy = json.load(open(R + '/data/founding-years.json'))['centers']; allc = []
for f in json.load(open(R + '/web/data/centers.geojson'))['features']:
    for c in f['properties'].get('centers') or []:
        e = fy.get(str(c['id']))
        if e and e['shetach'] == 'israel': allc.append((str(c['id']), c, e))
def leads(fn, ln):  # house listings on the map whose people include this name
    out = []
    for i, c, e in allc:
        if c.get('type') not in HOUSE_T or NOT_HOUSE.search(e['name'] + ' ' + (c.get('nativeName') or '')): continue
        if any(m.skel(x.get('lastName')) == m.skel(ln) and m.skel((x.get('firstName') or '').split()[0] if x.get('firstName') else '') == m.skel(fn) for x in c.get('personnel') or []): out.append((i, e['name'], e.get('year')))
    return out
res = []
for u in und:
    house = u['type'] in HOUSE_T and not NOT_HOUSE.search(u['name'] + ' ' + (u['native'] or ''))
    lim = 2004 if u['conf'] == 'by2004' else (int(u['listed'][:4]) if u['listed'] else (int(str(u['by'])[:4]) if u['by'] else None))
    hits = []
    dirs = [x for x in u['people'] if x[3]] or u['people'][:1]
    wives = {m.skel((x[0] or '').split()[0]) for x in u['people'] if x[0]}
    for fn, ln, pos_, isd in dirs:
        if not fn or not ln: continue
        f1 = m.skel(fn.split()[0])
        for r in recs:
            h, w, l = ppl_of(r['title'])
            if m.skel(l) != m.skel(ln) or f1 not in (m.skel(h), m.skel(w)): continue
            if w and m.skel(h) == f1 and len(u['people']) > 1 and not any(m.skel(x[1]) == m.skel(ln) and m.skel((x[0] or '').split()[0]) == m.skel(w) for x in u['people']) and any(m.skel(x[1]) == m.skel(ln) and x[0] and m.skel(x[0].split()[0]) != f1 for x in u['people']): continue
            km = dist(tuple(u['pos']), (r['lat'], r['lon'])); town = same_town(r['loc'] or '', u)
            hits.append(dict(year=r['year'], title=r['title'], loc=r['loc'], km=round(km, 1), town=town, rid=r['id'], who=(fn, ln), dir=isd,
                             other=[x for x in leads(h if m.skel(h) == f1 else fn.split()[0], ln) if x[0] != u['id']]))
    ok = [h for h in hits if h['town']]
    v = None; why = ''
    if not hits: why = 'no record'
    elif not ok: why = 'record elsewhere'
    elif not house: why = 'not a house (' + str(u['type']) + ')'
    else:
        ok2 = [h for h in ok if h['year'] != 2026 and (lim is None or h['year'] <= lim)]
        if not ok2: why = 'after listing' if any(h['year'] != 2026 for h in ok) else '2026'
        else:
            h = min(ok2, key=lambda h: h['year'])
            oth = [x for x in h['other']]
            if oth: why = 'leads another house: ' + '; '.join(f'{x[1]} ({x[2]})' for x in oth); v = h
            else: why = 'use'; v = h
    res.append(dict(id=u['id'], name=u['name'], city=u['city'], type=u['type'], conf=u['conf'], lim=lim, why=why, pick=v, hits=hits))
json.dump(res, open(D + '/match2.json', 'w'), ensure_ascii=False, indent=0)
print(collections.Counter(r['why'].split(':')[0].split(' (')[0] for r in res).most_common())
