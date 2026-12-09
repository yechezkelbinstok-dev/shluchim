# Match COL announcement articles (harvest.json from col_harvest.py) to listings with no real year:
# the shliach's surname in Hebrew (data/hebrew/last-names.json) and the place in Hebrew (nativeName / cities.json)
# both in the article's title or snippet.  python3 col_match.py harvest.json out.json
import json, re, sys
H = json.load(open(sys.argv[1]))
FY = json.load(open('data/founding-years.json'))['centers']
LD = json.load(open('data/chabad-listing-dates.json'))['dates']
LN = json.load(open('data/hebrew/last-names.json'))
CT = json.load(open('data/hebrew/cities.json'))
GEN = re.compile(r'חב"ד|חב״ד|בית|מרכז|ישיבת|ישיבה|תלמוד|תורה|גן|גני|ילדים|בית הכנסת|בית כנסת|כנסת|של|ה?שכונת|רמת|קרית|קריית|נווה|מעלה|גבעת|הר|כפר|מגדל|העמק|הגליל|ע"ש|ע״ש|ליובאוויטש|ליובאוויטש|חבד|ל?נוער|מוסדות|הגדול|החדש|הצעירים|לבית|נשים|ובנות|בנות|בנים|ישראל|צעירי|אגודת|מעון|מכון|קהילת|קהילה|ל?סטודנטים|אוניברסיטת|תלמודי|ה?רבי|מנחם|מענדל|יוסף|יצחק|שניאורסון|דרך|המרכזי|לוי|שמחה')
def norm(s): return re.sub(r'[״"׳\'`]', '"', s or '')
T = []
for f in json.load(open('web/data/centers.geojson'))['features']:
    p = f['properties']
    for c in p.get('centers') or []:
        i = str(c['id']); e = FY.get(i)
        if e and e['confidence'] in ('high', 'medium', 'low'): continue
        if c.get('type') in ('Mikvah',) : continue
        sur = set()
        for x in c.get('personnel') or []:
            h = LN.get((x.get('lastName') or '').strip())
            if h: sur.add(h)
        places = set()
        hc = CT.get(c.get('city') or '')
        if hc: places.add(hc)
        nn = norm(c.get('nativeName'))
        if re.search('[א-ת]', nn):
            rest = re.sub(r'\s+', ' ', GEN.sub(' ', nn)).strip(' -–,.()"')
            for w in re.split(r'[-–,()/]', rest):
                w = w.strip(' "')
                if len(w) >= 3: places.add(w)
        T.append({'id': i, 'name': c['name'], 'he': c.get('nativeName'), 'city': c.get('city'), 'country': p.get('country'),
                  'conf': e['confidence'] if e else None, 'listed': LD.get(i), 'sur': sorted(sur), 'places': sorted(places)})
out = []
arts = [(k, v, norm(v['title'] + ' ' + v['snippet'])) for k, v in H.items()]
for t in T:
    hits = []
    for k, v, txt in arts:
        s = [x for x in t['sur'] if re.search(r'(?<![א-ת])' + re.escape(x) + r'(?![א-ת])', txt)]
        pl = [x for x in t['places'] if re.search(r'(?<![א-ת])[לבו]?' + re.escape(norm(x)) + r'(?![א-ת])', txt)]
        if s and pl: hits.append({'art': k, 'ym': v['ym'], 'title': v['title'], 'snip': v['snippet'][:300], 'sur': s, 'pl': pl})
    if hits:
        t['hits'] = sorted(hits, key=lambda h: h['ym'] or '9999')
        out.append(t)
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
import collections
print('targets', len(T), 'with hits', len(out), collections.Counter(t['country'] == 'ISR' for t in out))
