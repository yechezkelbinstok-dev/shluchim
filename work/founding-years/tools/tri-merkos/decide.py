# Decide, per target listing, the therebbesimpact.com (Merkos-sourced) year to use, from cands.json + details.json
import json, re, sys
from collections import Counter
D = '/tmp/claude-0/s/938014850218/scratchpad/tri/'
cands = json.load(open(D + 'cands.json')); det = json.load(open(D + 'details.json'))
fy = json.load(open('/home/user/shetachim/data/founding-years.json'))['centers']
stop = set('chabad the jewish center centre house lubavitch and for rabbi of at in on a an inc community synagogue shul congregation new'.split())
words = lambda s: set(w for w in re.findall(r'[a-z]{3,}', (s or '').lower()) if w not in stop)
# how many house-type listings each director (first+last) has, to keep a couple's year to their only center
dircount = Counter()
for k, v in cands.items():
    for fn, ln in v['dirs']: dircount[(fn or '').lower(), (ln or '').lower()] += 0
geo_dirs = Counter()
import math
for f in json.load(open('/home/user/shetachim/web/data/centers.geojson'))['features']:
    for c in f['properties'].get('centers') or []:
        if c.get('mushroom') or c.get('formerly'): continue
        for x in c.get('personnel') or []:
            if x.get('lastName') and (x.get('isDirector') or x.get('title') == 'Rabbi'):
                geo_dirs[(x.get('firstName') or '').lower(), x['lastName'].lower()] += 1
def ok(r):
    d = det.get(r['id']) or {}
    if not d or d.get('error'): return False, 'no detail'
    if (d.get('datasets') or {}).get('name') == 'Chabad RARA': return False, 'RARA'
    if (d.get('confidence') or '').lower() != 'high': return False, 'confidence ' + str(d.get('confidence'))
    return True, ''
res = {}
for k, v in cands.items():
    if not v['cands']: continue
    w = words(v['name'])
    pick, why = None, ''
    TYPE = set('shul synagogue congregation cong beit bais beth mikvah mikveh camp school academy preschool yeshiva yeshivas mesivta kollel kolel colel teen cteen friendship student campus israeli russian'.split())
    tw_ = lambda s: set(re.findall(r'[a-z]{3,}', (s or '').lower())) & TYPE
    centers = [c for c in v['cands'] if c['kind'] == 'center' and words(c['title']) == w and w and (len(w) >= 2 or c['km'] < 3)
               and tw_(c['title']) == tw_(v['name'])]
    centers = [c for c in centers if ok(c)[0]]
    if centers:
        ys = sorted({c['year'] for c in centers})
        if len(ys) == 1: pick, why = centers[0], 'center'
        else: why = 'center years disagree ' + str(ys)
    if not pick and not why:
        sh = []
        for c in v['cands']:
            if c['kind'] != 'shliach': continue
            t = c['title'].lower()
            for fn, ln in v['dirs']:
                if fn and ln and re.search(r'\b' + re.escape(ln.lower()) + r'\b', t) and t.startswith(fn.lower().split()[0]) \
                        and geo_dirs[(fn.lower(), ln.lower())] == 1:
                    sh.append(c)
        sh = [c for c in sh if ok(c)[0]]
        ys = sorted({c['year'] for c in sh})
        if len(ys) == 1: pick, why = sh[0], 'shliach'
        elif ys: why = 'couple years disagree ' + str(ys)
    if not pick:
        res[k] = dict(v, decision='skip', why=why or 'no exact match'); continue
    y = pick['year']; e = fy[k]; t = v['target']
    if why == 'shliach' and e.get('year') and e['year'] >= 2005 and y < e['year'] - 5:
        res[k] = dict(v, decision='skip', why=f'couple year {y} long before the listing ({e["year"]}): may be their earlier post', rec=pick); continue
    if t == 'low-directory' and e.get('year') and y > e['year']:
        res[k] = dict(v, decision='conflict', why=f'TRI {y} after ours {e["year"]} (listing/IRS: existed by then)', rec=pick); continue
    if t == 'range':
        a = e.get('after'); b = e.get('by')
        ay = int(str(a)[:4]) if a else None; by = int(str(b)[:4]) if b else None
        if (ay and y < ay) or (by and y > by):
            res[k] = dict(v, decision='conflict', why=f'TRI {y} outside range {a}..{b}', rec=pick); continue
    if t == 'low-tri' and e.get('year') != y:
        res[k] = dict(v, decision='conflict', why=f'TRI {y} vs ours {e.get("year")}', rec=pick); continue
    res[k] = dict(v, decision='use', why=why, rec=pick, year=y)
json.dump(res, open(D + 'decided.json', 'w'), indent=0, ensure_ascii=False)
print(Counter(x['decision'] for x in res.values()))
print(Counter((x['target'], x['decision']) for x in res.values()))
print(Counter(x['why'].split(' ')[0] for x in res.values() if x['decision'] == 'skip'))
