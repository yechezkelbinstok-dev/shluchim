# COL (col.org.il, Chabad's Hebrew news site) searched for each undated Israeli listing by the distinctive part of its
# Hebrew name; every result kept with its title, snippet and the year-month in its image path (the upload month, which
# is the article's). Plain HTTP; col.org.il answers it.
#   python3 col_search.py <listings.json> <out.json>
import json, re, sys, time, html, subprocess, urllib.parse, os
L = json.load(open(sys.argv[1])); OUT = sys.argv[2]
done = json.load(open(OUT)) if os.path.exists(OUT) else {}
GEN = re.compile(r'בית|חב["\'״]{0,2}ד|חבד|ליובאוויטש|שכונת|שכונה|סניף|הותיקה|ארה["\'״]{0,2}ק|אזורי|מרכז|פעילות|קיבוץ|מושב|ישובי|יישובי|[,–\-()]')
def phrase(he):
    p = GEN.sub(' ', he); return re.sub(r'\s+', ' ', p).strip()
def search(q):
    u = 'https://col.org.il/search/news?q=' + urllib.parse.quote(q)
    r = subprocess.run(['curl', '-sS', '-L', '-A', 'Mozilla/5.0', '--max-time', '30', u], capture_output=True)
    t = r.stdout.decode('utf-8', 'ignore')
    items = []
    for m in re.finditer(r'<article class="item_with_share.*?</article>', t, re.S):
        a = m.group(0)
        idm = re.search(r'href="/news/(\d+)"', a); tm = re.search(r'<h3>.*?title="([^"]*)"', a, re.S)
        sm = re.search(r'<p class="articleText">(.*?)<a class="readmore"', a, re.S)
        ym = re.search(r'/uploads/(?:crop/)?(\d{4})/(\d{2})/', a)
        if idm:
            items.append({'id': idm.group(1), 'title': html.unescape(tm.group(1)) if tm else '',
                          'snippet': html.unescape(re.sub(r'<[^>]+>', '', sm.group(1))).strip() if sm else '',
                          'ym': f'{ym.group(1)}-{ym.group(2)}' if ym else None})
    return items
for x in L:
    if x['id'] in done or not x.get('he'): continue
    q = phrase(x['he'])
    if len(q) < 2: continue
    res = search(q)
    done[x['id']] = {'q': q, 'he': x['he'], 'name': x['name'], 'city': x['city'], 'listed': x['listed'], 'res': res}
    json.dump(done, open(OUT, 'w'), ensure_ascii=False)
    time.sleep(0.7)
print(len(done), 'searched')
