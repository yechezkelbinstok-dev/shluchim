# World (outside the US and Canada): listings with no founding-years entry, and the therebbesimpact.com records near them
import json, math, re, sys, unicodedata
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
asc = lambda s: unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
stop = set(('chabad jabad habad the jewish judaica center centre centro house lubavitch lubavitz and for rabbi of at in on a an '
            'inc community synagogue shul congregation new beit bait beis bet beth bais casa maison del de la le les des du el '
            'los las di und der das').split())
words = lambda s: set(w for w in re.findall(r'[a-z]{3,}', asc(s)) if w not in stop)
HOUSE = {'Chabad House', 'Synagogue', 'Campus Chabad House', 'Israeli Center', 'Russian Center', 'Young Professionals'}
out = {}
for f in json.load(open(R + 'web/data/centers.geojson'))['features']:
    p = f['properties']
    if p['country'] in ('US', 'CA', 'USA', 'CAN'): continue
    lon, lat = f['geometry']['coordinates'][:2]
    for c in p.get('centers') or []:
        if c.get('mushroom') or c.get('formerly'): continue
        k = str(c['id'])
        if k in fy: continue
        dirs = [x for x in (c.get('personnel') or []) if x.get('lastName') and (x.get('isDirector') or x.get('title') == 'Rabbi')]
        last = {asc(x['lastName']) for x in dirs}
        w = words(c.get('name'))
        cands = []
        for r in recs:
            dk = math.hypot((lat - r['lat']) * 111, (lon - r['lon']) * 111 * math.cos(math.radians(lat)))
            if dk > 25: continue
            t = asc(r['title'])
            if r['cat'] == 'Chabad Center':
                share = w & words(r['title']); sur = any(l and l in t for l in last)
                if (share and dk < 12) or (sur and dk < 12): cands.append(dict(r, km=round(dk, 1), kind='center', share=sorted(share), sur=sur))
            elif c.get('type') in HOUSE and dk < 15 and any(l and re.search(r'\b' + re.escape(l) + r'\b', t) for l in last):
                cands.append(dict(r, km=round(dk, 1), kind='shliach'))
        out[k] = dict(name=c.get('name'), type=c.get('type'), city=c.get('city'), country=p['country'],
                      shetach=(p.get('piece') or ':').split(':')[1], target='none', ours=None, conf=None, how=None,
                      dirs=[(x.get('firstName'), x.get('lastName')) for x in dirs], cands=cands)
json.dump(out, open(OUT, 'w'), indent=0, ensure_ascii=False)
from collections import Counter
print(len(out), 'listings with no entry;', sum(1 for x in out.values() if x['cands']), 'with a candidate;',
      len({c['id'] for x in out.values() for c in x['cands']}), 'records')
print(Counter(x['country'] for x in out.values() if x['cands']).most_common(10))
