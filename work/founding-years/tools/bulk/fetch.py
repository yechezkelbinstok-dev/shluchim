# Each listing's chabad.org record (its website 'url'), then the earliest Internet Archive capture of that site and,
# for gTLD domains, its registration date (RDAP). Cached in api/, wb/, rdap/.
import json, os, re, sys, time, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
UA = {'User-Agent': 'shetachim-map-build/1.0'}
ids = json.load(open('ids.json'))
for d in ('api', 'wb', 'rdap'): os.makedirs(d, exist_ok=True)
def get(url, timeout=60):
    for t in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout).read()
        except Exception as e:
            if '404' in str(e): return b''
            time.sleep(3 * (t + 1))
    return None
def api(i):
    f = f'api/{i}.json'
    if os.path.exists(f): return
    b = get(f'https://www.chabad.org/api/v2/chabadorg/centers/{i}')
    if b is not None: open(f, 'wb').write(b)
with ThreadPoolExecutor(4) as ex: list(ex.map(api, ids))
def dom(u):
    u = (u or '').strip().lower()
    if not u: return None
    u = re.sub(r'^https?://', '', u).split('/')[0]
    return re.sub(r'^www\.', '', u) or None
doms = {}
for i in ids:
    try: d = json.load(open(f'api/{i}.json'))
    except Exception: continue
    x = dom(d.get('url'))
    if x: doms.setdefault(x, []).append(i)
json.dump(doms, open('domains.json', 'w'), indent=0)
def wb(x):
    f = f'wb/{x}.json'
    if os.path.exists(f): return
    b = get('https://archive.org/wayback/available?' + urllib.parse.urlencode({'url': x, 'timestamp': '19960101'}))
    if b is not None: open(f, 'wb').write(b)
def rd(x):
    f = f'rdap/{x}.json'
    if os.path.exists(f) or not re.search(r'\.(com|org|net|info|us|biz)$', x): return
    b = get(f'https://rdap.org/domain/{x}')
    if b is not None: open(f, 'wb').write(b)
with ThreadPoolExecutor(4) as ex: list(ex.map(wb, doms))
with ThreadPoolExecutor(3) as ex: list(ex.map(rd, doms))
print(len(ids), 'listings;', len(doms), 'domains')
