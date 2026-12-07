# Match therebbesimpact.com's 'Chabad Center' and 'Shliach / Emissary' records to founding-years listings that have no
# better source (open, fallback, LOW from the listing date or IRS, the interim TRI LOWs, ranges). Writes candidates.json.
import json, math, re, sys
R = '/home/user/shetachim/'; C = R + '.cache/therebbesimpact'
OUT = sys.argv[1]
def inner(n):
    o = json.load(open(f'{C}/resp-{n}.txt')); s = o['p']['v'][0]['p']['v'][0]['s']
    try: return json.loads(s)
    except Exception: return json.loads(json.loads('"' + s + '"'))
o = json.load(open(f'{C}/resp-1.txt')); catname = {x['p']['v'][0]['s']: x['p']['v'][1]['s'] for x in o['p']['v'][0]['a']}
d2, d3 = inner(2), inner(3); cats = [catname.get(c, '?') for c in d2['categories']]
recs = []
for i, p in enumerate(d2['rplace']):
    if d2['rcat'][i] < 0: continue
    cat = cats[d2['rcat'][i]]
    if cat not in ('Chabad Center', 'Shliach / Emissary') or not d2['ryear'][i]: continue
    h = d3['ids'][i]; uid = f'{h[:8]}-{h[8:12]}-{h[12:16]}-{h[16:20]}-{h[20:]}'
    recs.append(dict(id=uid, lat=d2['plat'][p], lon=d2['plng'][p], year=d2['ryear'][i], cat=cat, title=d3['titles'][d3['rtitle'][i]]))
fy = json.load(open(R + 'data/founding-years.json'))['centers']
def target(v):
    c, h = v.get('confidence'), v.get('how')
    if c in ('open', 'fallback', 'range'): return c
    if c == 'low' and h == 'directory': return 'low-directory'
    if c == 'low' and h == 'list' and 'therebbesimpact' in (v.get('note') or ''): return 'low-tri'
    return None
geo = {}
for f in json.load(open(R + 'web/data/centers.geojson'))['features']:
    lon, lat = f['geometry']['coordinates'][:2]
    for c in f['properties'].get('centers') or []: geo[str(c['id'])] = (lat, lon, c)
stop = set('chabad the jewish center centre house lubavitch and for rabbi of at in on a an inc community synagogue shul congregation new'.split())
words = lambda s: set(w for w in re.findall(r'[a-z]{3,}', (s or '').lower()) if w not in stop)
HOUSE = {'Chabad House', 'Synagogue', 'Campus Chabad House', 'Israeli Center', 'Russian Center', 'Young Professionals'}
out = {}
for k, v in fy.items():
    t = target(v)
    if not t or k not in geo: continue
    lat, lon, c = geo[k]
    dirs = [x for x in (c.get('personnel') or []) if x.get('lastName') and (x.get('isDirector') or x.get('title') == 'Rabbi')]
    last = {x['lastName'].lower() for x in dirs}
    w = words(c.get('name'))
    cands = []
    for r in recs:
        dk = math.hypot((lat - r['lat']) * 111, (lon - r['lon']) * 111 * math.cos(math.radians(lat)))
        if dk > 25: continue
        tw = words(r['title'])
        if r['cat'] == 'Chabad Center':
            share = w & tw
            sur = any(l in r['title'].lower() for l in last)
            # strong: the distinctive words agree (all of the smaller set, at least one), or a director's surname in it
            strong = (share and (share == w or share == tw) and dk < 12) or (sur and dk < 12)
            if strong: cands.append(dict(r, km=round(dk, 1), kind='center', share=sorted(share), sur=sur))
        else:
            if c.get('type') in HOUSE and any(re.search(r'\b' + re.escape(l) + r'\b', r['title'].lower()) for l in last) and dk < 15:
                cands.append(dict(r, km=round(dk, 1), kind='shliach'))
    out[k] = dict(name=c.get('name'), type=c.get('type'), city=v.get('city'), target=t, ours=v.get('year'), conf=v.get('confidence'),
                  how=v.get('how'), dirs=[(x.get('firstName'), x.get('lastName')) for x in dirs], cands=cands)
json.dump(out, open(OUT, 'w'), indent=0, ensure_ascii=False)
from collections import Counter
print(len(out), 'targets;', sum(1 for x in out.values() if x['cands']), 'with a candidate')
print(Counter(x['target'] for x in out.values()), Counter(x['target'] for x in out.values() if x['cands']))
print(sum(len(x['cands']) for x in out.values()), 'candidate records')
