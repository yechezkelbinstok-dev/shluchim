# For each listing: the posts naming its city (from hits2), oldest first; fetch the text of those that look like an
# opening/arrival (and the oldest one), keep sentences naming its rabbi's last name or city with a dating word.
# Output review.txt; article texts cached in texts/.
import json, os, re, sys, html, hashlib, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
todo = {o['id']: o for o in json.load(open('todo.json'))}
KEY = re.compile(r"new shlu|shluchim to|shluchim in|will (?:be )?mov|moving to|arriv|appointed|establish|to open|opens|opened|opening|new chabad|first chabad|new center|new mesivta|new school|dedicat|inaugur|launch|founded|new home", re.I)
DATEW = re.compile(r"open|establish|arriv|moved|move to|moving|appointed|founded|found |new shluchim|years? ago|since|launch|began|started|first|inaugur|dedicat", re.I)
os.makedirs('texts', exist_ok=True)
def text(link):
    f = 'texts/' + hashlib.md5(link.encode()).hexdigest() + '.txt'
    if os.path.exists(f): return open(f).read()
    host = urllib.parse.urlparse(link).netloc; slug = [x for x in link.rstrip('/').split('/') if x][-1]
    url = f'https://{host}/wp-json/wp/v2/posts?' + urllib.parse.urlencode({'slug': slug, '_fields': 'content'})
    try:
        d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'shetachim-map-build/1.0'}), timeout=90))
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', d[0]['content']['rendered']))) if d else ''
    except Exception as e:
        return ''
    open(f, 'w').write(t); return t
def cityw(o): return [w for w in [(o['city'] or '').split(',')[0].strip()] if len(w) > 2]
jobs = []
for i, o in todo.items():
    posts = {}
    for h in os.listdir('hits2'):
        f = f'hits2/{h}/{i}.json'
        if os.path.exists(f):
            for v in json.load(open(f)).values():
                if isinstance(v, list):
                    for p in v: posts[p['l']] = p
    cw = cityw(o)
    rel = sorted([p for p in posts.values() if any(w.lower() in (p['t'] + ' ' + p['x']).lower() for w in cw)], key=lambda p: p['d'])
    if not rel: continue
    pick = [rel[0]] + [p for p in rel if KEY.search(p['t'] + ' ' + p['x'])][:4]
    seen = set(); pick = [p for p in pick if not (p['l'] in seen or seen.add(p['l']))]
    jobs.append((o, pick))
links = sorted({p['l'] for o, ps in jobs for p in ps})
with ThreadPoolExecutor(6) as ex: list(ex.map(text, links))
out = []
for o, ps in sorted(jobs, key=lambda j: (j[0]['shetach'] or '', j[0]['name'] or '')):
    last = (o['rabbi'] or '').split()[-1] if o['rabbi'] else None
    cw = cityw(o)
    lines = []
    for p in ps:
        t = text(p['l'])
        if last and last not in t: continue
        sents = [s.strip() for s in re.split(r'(?<=[.!?])\s+', t) if (last and last in s or any(w in s for w in cw)) and DATEW.search(s)]
        if sents: lines.append(f"   {p['d']} {p['t'][:80]} {p['l']}\n      " + '\n      '.join(x[:330] for x in sents[:4]))
    if lines:
        out.append(f"{o['id']} | {o['shetach']} | {o['name']} | {o['city']} | now {o['year']} {o['conf']} ({o['how']}) | {o['rabbi']}\n" + '\n'.join(lines))
open('review.txt', 'w').write('\n\n'.join(out) + '\n')
print(len(out), 'listings with evidence lines;', len(links), 'articles')
