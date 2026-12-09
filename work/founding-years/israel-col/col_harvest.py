# Harvest COL's search results (every page) for the phrases that announce new shluchim, into one list of articles:
# id, year-month (from the image path), title, snippet. Plain HTTP; col.org.il answers it.
#   python3 col_harvest.py <out.json>
import json, re, sys, time, html, subprocess, urllib.parse, os
OUT = sys.argv[1]
arts = json.load(open(OUT)) if os.path.exists(OUT) else {}
Q = ['שלוחים חדשים', 'לשליחות', 'יוצאים לשליחות', 'יוצאת לשליחות', 'מצטרפים לשלוחים', 'מצטרפת לשלוחים',
     'בית חב"ד חדש', 'נחנך בית חב"ד', 'זוג שלוחים', 'שליחות חדשה', 'שלוחים חדשים לישראלים', 'נפתח בית חב"ד']
def page(q, p):
    u = 'https://col.org.il/search/news?q=' + urllib.parse.quote(q) + f'&page={p}'
    r = subprocess.run(['curl', '-sS', '-L', '-A', 'Mozilla/5.0', '--max-time', '30', u], capture_output=True)
    t = r.stdout.decode('utf-8', 'ignore'); n = 0
    for m in re.finditer(r'<article class="item_with_share.*?</article>', t, re.S):
        a = m.group(0)
        idm = re.search(r'href="/news/(\d+)"', a); tm = re.search(r'<h3>.*?title="([^"]*)"', a, re.S)
        sm = re.search(r'<p class="articleText">(.*?)<a class="readmore"', a, re.S)
        ym = re.search(r'/uploads/(?:crop/)?(\d{4})/(\d{2})/', a)
        if not idm: continue
        n += 1
        arts.setdefault(idm.group(1), {'title': html.unescape(tm.group(1)) if tm else '',
                                       'snippet': html.unescape(re.sub(r'<[^>]+>', '', sm.group(1))).strip() if sm else '',
                                       'ym': f'{ym.group(1)}-{ym.group(2)}' if ym else None, 'q': q})
    return n
for q in Q:
    seen_before = len(arts)
    for p in range(1, 120):
        n = page(q, p)
        if n == 0: break
        time.sleep(0.5)
    json.dump(arts, open(OUT, 'w'), ensure_ascii=False)
    print(q, 'pages', p - 1, 'new', len(arts) - seen_before, 'total', len(arts), flush=True)
