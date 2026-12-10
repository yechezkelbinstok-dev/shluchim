# From Google results (site:facebook.com <name> <city>) and each center's own website, pick the Facebook page that is
# the center's: page URL normalized (a post/photo link gives its page), its title must share the center's distinctive
# name words (or its Hebrew name's words).  python3 -I pick_pages.py <targets.json> <google.json> <queries.json> <out.json>
import json, re, sys, unicodedata
T = json.load(open(sys.argv[1])); G = json.load(open(sys.argv[2])); Q = json.load(open(sys.argv[3]))
asc = lambda s: unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
STOP = set('chabad habad jabad beth beit bet beis bais of the and de la le du des di lubavitch loubavitch center centre jewish '
           'community house synagogue school city site facebook com chabad.org'.split())
HSTOP = set('בית חבד חב"ד ליובאוויטש של ה'.split())
def words(s): return {w for w in re.findall(r'[a-z0-9]{3,}', asc(s)) if w not in STOP}
def hwords(s): return {w for w in re.findall(r'[א-ת]{2,}', re.sub(r'["״\'׳]', '', s or '')) if w not in HSTOP}
def norm(u):
    u = re.sub(r'^https?://(?:[a-z\-]+\.)?facebook\.com', 'https://www.facebook.com', u)
    m = re.match(r'https://www\.facebook\.com/(profile\.php\?id=\d+)', u)
    if m: return 'https://www.facebook.com/' + m.group(1)
    m = re.match(r'https://www\.facebook\.com/(people/[^/]+/\d+)', u)
    if m: return 'https://www.facebook.com/' + m.group(1)
    m = re.match(r'https://www\.facebook\.com/([A-Za-z0-9.\-_]+)', u)
    if not m or m.group(1).lower() in ('groups', 'events', 'watch', 'public', 'pages', 'story.php', 'photo.php', 'permalink.php',
                                       'login', 'reel', 'hashtag', 'marketplace', 'share', 'p'):
        return None
    return 'https://www.facebook.com/' + m.group(1)
res = {}
byq = {}
for item in G:
    byq.setdefault(item['searchQuery']['term'], []).extend(item.get('organicResults') or [])
for t in T:
    nw = words(t['name']) | words(t['city'] or '') ; hw = hwords(t.get('he'))
    core = words(t['name'])
    cands = []
    for u in t.get('fbsite') or []:
        n = norm(u)
        if n: cands.append({'url': n, 'title': '(its own website links it)', 'from': 'site', 'score': 9})
    for q in Q.get(t['id'], []):
        for r in byq.get(q, []):
            n = norm(r.get('url', ''))
            if not n: continue
            tt = (r.get('title') or '') + ' ' + (r.get('description') or '')
            s = len(core & words(tt)) * 2 + len((nw - core) & words(tt)) + len(hw & hwords(tt)) * 2
            if s >= 3: cands.append({'url': n, 'title': r.get('title'), 'from': 'google', 'score': s})
    best = {}
    for c in cands:
        if c['url'] not in best or c['score'] > best[c['url']]['score']: best[c['url']] = c
    res[t['id']] = sorted(best.values(), key=lambda c: -c['score'])[:3]
json.dump(res, open(sys.argv[4], 'w'), ensure_ascii=False, indent=0)
print(len(res), 'targets;', sum(1 for v in res.values() if v), 'with a candidate page')
