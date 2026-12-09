# Per-listing full-text queries over the non-US old directories: director surnames and the distinctive words of the
# listing's name, each within 30 words of a Chabad word or the city. python3 -I sweep3.py <work.json> <out dir>
import json, sys, os, re, time
from concurrent.futures import ThreadPoolExecutor
T = '/home/user/shluchim/work/founding-years/tools/olddir'
sys.path.insert(0, T)
from fts import fts
from books import BOOKS
US_ONLY = ('oscarisraelowitz0000isra_t3n8','oscarisraelowitz0000isra_j8s1','completeunitedst0000isra','unitedstatesjewi0005osca',
 'unitedstatesjewi0000osca','oscarisraelowitz0000isra_m1e5','travelingjewishi0000bloo','travelingjewishi00cher',
 'americanjewishor0000hfre','isbn_9780968436240','kosherlacomplete0000dinn','jewishlosangeles0000vari')
IDS = 'identifier:(' + ' OR '.join(b for b in BOOKS if b not in US_ONLY) + ')'
W = ['Chabad', 'Lubavitch', 'Habad', 'Jabad', 'Loubavitch']
GEN = set('''chabad lubavitch habad jabad loubavitch lubavitcher of the and de du la le les des el los las da do dos das
jewish center centre centro centre community communaute communauté comunidad comunidade house beth beit beis bet beyt
synagogue synagogue sinagoga school ecole école escuela escola gan preschool kindergarten day kolel kollel yeshiva
mikvah mikve cheder talmud torah chabad-lubavitch shul in for at on a an st saint sainte jewish israel hebrew
educational education program programs youth centre center chaya mushka beth-habad beth-loubavitch & - city
association institut institute college university campus students student society foundation'''.split())
def toks(name, city):
    cw = set(re.findall(r"[a-zà-ÿ']+", city.lower()))
    ws = [w for w in re.findall(r"[A-Za-zÀ-ÿ']+", name) if w.lower() not in GEN and w.lower() not in cw and len(w) > 2]
    return ws[:3]
def q_for(word, city):
    w = word.replace('"', '')
    c = city.replace('"', '')
    parts = [f'"{w} {x}"~30' for x in W] + ([f'"{w} {c}"~30'] if c and c.lower() != w.lower() else [])
    return IDS + ' AND (' + ' OR '.join(parts) + ')'
def one(job):
    key, q = job
    fn = f'{OUT}/{key}.json'
    if os.path.exists(fn): return key, json.load(open(fn))
    try: hits = fts(q, 40)
    except Exception as e: return key, {'error': str(e)}
    r = [{'id': h['fields']['identifier'], 'lines': (h.get('highlight') or {}).get('text', [])} for h in hits]
    json.dump({'q': q, 'hits': r}, open(fn, 'w'), ensure_ascii=False); return key, {'q': q, 'hits': r}
work = json.load(open(sys.argv[1])); OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True)
jobs = []; seen = set()
for x in work:
    city = x['city'] or ''
    words = []
    for d in x.get('dirs') or []:
        ln = (d[1] or '').strip()
        if len(ln) > 2: words.append(('s', ln))
    for t in toks(x['name'], city): words.append(('n', t))
    for kind, wd in words:
        k = re.sub(r'[^A-Za-z0-9]+', '_', f'{wd}__{city}')[:120]
        if k in seen: continue
        seen.add(k); jobs.append((k, q_for(wd, city)))
print(len(jobs), 'queries', flush=True)
n = 0; t0 = time.time()
with ThreadPoolExecutor(6) as ex:
    for k, r in ex.map(one, jobs):
        n += 1
        if n % 50 == 0: print(n, round(time.time() - t0), flush=True)
print('done', n, flush=True)
