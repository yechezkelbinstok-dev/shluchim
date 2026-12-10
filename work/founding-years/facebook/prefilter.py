# Keep only candidate pages whose Google title already carries the listing's distinctive name words (or most of its
# Hebrew name's words), or that the center's own website links. Output: the URLs to read with the pages scraper.
#   python3 -I prefilter.py <targets.json> <picks.json> <out-urls.json>
import json, re, sys, unicodedata
T = {t['id']: t for t in json.load(open(sys.argv[1]))}; P = json.load(open(sys.argv[2]))
asc = lambda s: unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
STOP = set('chabad habad jabad beth beit bet beis bais of the and de la le du des di lubavitch loubavitch center centre '
           'jewish community house synagogue school city on in at for'.split())
HSTOP = set('בית חבד ליובאוויטש של'.split())
def w(s): return {x for x in re.findall(r'[a-z0-9]{3,}', asc(s)) if x not in STOP}
def hw(s): return {x for x in re.findall(r'[א-ת]{2,}', re.sub(r'["״\'׳]', '', s or '')) if x not in HSTOP}
keep = {}
for i, cands in P.items():
    t = T[i]; core = w(t['name']) - w(t['city'] or ''); hcore = hw(t.get('he'))
    for c in cands[:3]:
        tt = (c.get('title') or '') + ' ' + c['url']
        if c['from'] == 'site' or (core and core <= w(tt)) or (hcore and len(hcore & hw(tt)) >= max(1, len(hcore) - 1)):
            keep.setdefault(c['url'], []).append(i)
json.dump(sorted(keep), open(sys.argv[3], 'w')); print(len(keep), 'pages for', len({i for v in keep.values() for i in v}), 'listings')
