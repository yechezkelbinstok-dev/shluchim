# Judge scraped Facebook pages against the listings they were found for: the page title must carry the listing's own
# distinctive name words (not only its city or "Chabad"), and a page claimed by two or more listings is a parent's page
# (owner: no parent's year for a department) unless its title fits one of them alone. Prints the page creation date
# beside the chabad.org listing date.  python3 -I judge.py <targets.json> <picks.json> <pages.json> <out.json>
import json, re, sys, unicodedata, collections
T = {t['id']: t for t in json.load(open(sys.argv[1]))}; P = json.load(open(sys.argv[2])); PG = json.load(open(sys.argv[3]))
asc = lambda s: unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
STOP = set('chabad habad jabad beth beit bet beis bais of the and de la le du des di lubavitch loubavitch center centre '
           'jewish community house synagogue school city on in at for'.split())
HSTOP = set('בית חבד ליובאוויטש של'.split())
def w(s): return {x for x in re.findall(r'[a-z0-9]{3,}', asc(s)) if x not in STOP}
def hw(s): return {x for x in re.findall(r'[א-ת]{2,}', re.sub(r'["״\'׳]', '', s or '')) if x not in HSTOP}
def key(u): return re.sub(r'^https?://(www\.)?facebook\.com/', '', (u or '').rstrip('/')).lower()
pages = {}
for p in PG:
    if p.get('creation_date'):
        for u in (p.get('facebookUrl'), p.get('pageUrl')): pages[key(u)] = p
claims = collections.Counter(key(c['url']) for v in P.values() for c in v[:2])
out = {}
for i, cands in P.items():
    t = T[i]; core = w(t['name']) - w(t['city'] or ''); hcore = hw(t.get('he'))
    for c in cands[:2]:
        p = pages.get(key(c['url']))
        if not p: continue
        title = (p.get('title') or '') + ' ' + ' '.join(p.get('info') or [])[:200]
        ok = (core and core <= w(title) | w(p.get('pageName') or '')) or (hcore and len(hcore & hw(title)) >= max(1, len(hcore) - 1))
        if claims[key(c['url'])] > 1 and not (core and core <= w(p.get('title'))): ok = False
        if ok:
            out[i] = {'page': p.get('facebookUrl'), 'title': p.get('title'), 'created': p['creation_date'],
                      'listed': t.get('listed'), 'conf': t['conf'], 'name': t['name'], 'city': t['city']}
            break
json.dump(out, open(sys.argv[4], 'w'), ensure_ascii=False, indent=0)
for i, r in sorted(out.items(), key=lambda kv: kv[1]['conf']):
    print(f"{i} {r['conf']} L{r['listed']} FB {r['created']} | {r['name'][:40]} | {r['city']} | page: {(r['title'] or '')[:50]}")
print(len(out), 'matched')
