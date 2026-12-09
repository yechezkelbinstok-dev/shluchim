# Per listing with no real year: search COL for "<director's Hebrew surname> <city in Hebrew>" (COL's search is AND,
# newest first) and keep every result (all pages, up to 6). Plain HTTP.  python3 col_search2.py <out.json> [ISR|WORLD|ALL]
import json, re, sys, time, html, subprocess, urllib.parse, os
from concurrent.futures import ThreadPoolExecutor
OUT = sys.argv[1]; SCOPE = sys.argv[2] if len(sys.argv) > 2 else 'ALL'
FY = json.load(open('data/founding-years.json'))['centers']
LD = json.load(open('data/chabad-listing-dates.json'))['dates']
LN = json.load(open('data/hebrew/last-names.json'))
CT = json.load(open('data/hebrew/cities.json'))
res = json.load(open(OUT)) if os.path.exists(OUT) else {}

def page(q, p):
    u = 'https://col.org.il/search/news?q=' + urllib.parse.quote(q) + (f'&page={p}' if p > 1 else '')
    for _ in range(3):
        r = subprocess.run(['curl', '-sS', '-L', '-A', 'Mozilla/5.0', '--max-time', '30', u], capture_output=True)
        t = r.stdout.decode('utf-8', 'ignore')
        if '<html' in t: break
        time.sleep(3)
    out = []
    for m in re.finditer(r'<article class="item_with_share.*?</article>', t, re.S):
        a = m.group(0)
        idm = re.search(r'href="/news/(\d+)"', a); tm = re.search(r'<h3>.*?title="([^"]*)"', a, re.S)
        sm = re.search(r'<p class="articleText">(.*?)<a class="readmore"', a, re.S)
        ym = re.search(r'/uploads/(?:crop/)?(\d{4})/(\d{2})/', a)
        if idm:
            out.append({'art': idm.group(1), 'title': html.unescape(tm.group(1)) if tm else '',
                        'snip': html.unescape(re.sub(r'<[^>]+>', '', sm.group(1))).strip() if sm else '',
                        'ym': f'{ym.group(1)}-{ym.group(2)}' if ym else None})
    more = bool(re.search(r'page=%d' % (p + 1), t))
    return out, more

def search(q):
    arts = []
    for p in range(1, 7):
        o, more = page(q, p); arts += o
        if not more or not o: break
        time.sleep(0.3)
    return arts

jobs = []
for f in json.load(open('web/data/centers.geojson'))['features']:
    pr = f['properties']
    isr = pr.get('country') == 'ISR'
    if SCOPE == 'ISR' and not isr: continue
    if SCOPE == 'WORLD' and (isr or pr.get('country') in ('US', 'CA')): continue
    for c in pr.get('centers') or []:
        i = str(c['id']); e = FY.get(i)
        if e and e['confidence'] in ('high', 'medium', 'low'): continue
        if i in res: continue
        ppl = c.get('personnel') or []
        dirs = [x for x in ppl if x.get('isDirector')] or ppl[:2]
        sur = []
        for x in dirs[:3]:
            h = LN.get((x.get('lastName') or '').strip())
            if h and h not in sur: sur.append(h)
        city = CT.get(c.get('city') or '')
        if not sur or not city: continue
        jobs.append((i, [f'{s} {city}' for s in sur]))
print('jobs', len(jobs), flush=True)

def run(job):
    i, qs = job
    return i, {q: search(q) for q in qs}

n = 0
with ThreadPoolExecutor(3) as ex:
    for i, r in ex.map(run, jobs):
        res[i] = r; n += 1
        if n % 25 == 0:
            json.dump(res, open(OUT, 'w'), ensure_ascii=False); print(n, flush=True)
json.dump(res, open(OUT, 'w'), ensure_ascii=False); print('done', n, flush=True)
