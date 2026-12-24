# docs/PART3_DOTS.md: the owner's list of Part 3's dots up to 1970, and what moved.  python3 -I world_dots_list.py NEW.json OLD.json DOTS.pkl OUT.md HISTORY-RECORDS.json
import json, sys, collections, pickle
A = json.load(open(sys.argv[1]))['all']; O = json.load(open(sys.argv[2]))['dots']; M = pickle.load(open(sys.argv[3], 'rb'))['morocco']; N = {(r['x'], r['y']): r for r in A}
C = {'Jerusalem': 'Yerushalayim', 'Safed': 'Tzfas', 'S. Paulo': 'São Paulo', 'Capital Federal': 'Buenos Aires', 'East St. Kilda': 'Melbourne', 'Bondi Beach': 'Sydney', 'Petrópolis': 'Petrópolis'}
P = {'ISR': 'Eretz Yisroel', 'USA': 'America', 'CAN': 'Canada', 'FRA': 'Europe', 'GBR': 'Europe', 'ITA': 'Europe', 'NLD': 'Europe', 'DNK': 'Europe', 'BEL': 'Europe', 'ROU': 'Europe', 'AUS': 'Australia', 'TUN': 'Tunisia', 'BRA': 'South America', 'ARG': 'South America', 'MAR': 'Morocco'}
c = lambda r: C.get(r['city'], r['city']); y = lambda d: d[:4]; w = []; p = w.append; LB = {q['name']: q.get('label') or q['name'] for q in (r.get('place') or {} for r in json.load(open(sys.argv[5]))['records'] if r['id'].startswith('mor-')) if q.get('name')}
n = lambda Y: sum(r['d'] < Y for r in A)
p('# Part 3: the dots\n\nThis is only for the film. Nothing on the website changes.\n\n## What is different\n')
p('- The dots now come from the same years as the map of the growth on the website, with everything that was corrected there.')
p('- **Nothing in East Yerushalayim, or anywhere else Jordan, Syria or Egypt held, before the Six-Day War.** The Tzemach Tzedek shul comes in the summer of 1967. And nothing in a town before the town was there.')
p('- **No made-up years before 1970.** For 330 places no source gives a year. Each one still comes in at a sensible time for its area, but never before 1970, and never before the first mosad in its town and country that does have a year.')
p('- **Soviet Union:** nothing before the end of the 1980s. Moscow is from 1990.')
p('- Not shown, as on the website: mikvaos (71), places that are not official Chabad houses (96), and the offices in Crown Heights (18).')
p('- Added: shluchim who were in a place before today\'s mosad there. London from 1948, Nashville from 1949, São Paulo from 1953, Copenhagen from 1958 to 1968, Brussels from 1968.')
p('- The small map of New York comes in only at the end, from 1994. You were right about it: in the whole New York area there were 4 places in 1965 and 55 in 1994.\n')
p('How many dots: ' + ', '.join(f'{Y}: {n(str(Y + 1))}' for Y in (1950, 1960, 1970, 1980, 1990, 2000, 2010, 2026)) + '. Morocco\'s schools of the 1950s are not in these numbers.\n')
p('## Every dot up to 1970\n\n“Not sure” means only one list gives the year, with nothing else to back it up. The yeshivas of 1940 to 1945 (Newark, Buffalo, Rochester, Philadelphia, Bridgeport, Chicago, Providence and the others) come in at the start of the film as before.\n')
G = collections.defaultdict(list)
for r in A:
    if r['d'] < '1971' and r['k'] != 'guess': G[P.get(r['co'], r['co'])].append(r)
for k in ('Eretz Yisroel', 'America', 'Canada', 'Europe', 'Australia', 'South America', 'Tunisia'):
    p(f'**{k}**\n'); seen = set()
    for r in G.pop(k, []):
        T = "a shliach there before today's mosad: "; old = r.get('why', '').startswith(T); nm = (r['why'][len(T):] if old else r['name'] or '').strip().split(", the Rebbe Rayatz's")[0].split(', sent by the')[0]; yy = 'from the start' if r['d'] < '1947-06' else y(r['d']); q = (yy, c(r), nm)
        if q in seen: continue
        seen.add(q); p(f"- {yy}: {c(r)}, {nm}" + (f", until {y(r['out'])}" if r.get('out') else '') + (' (not sure)' if r['k'] == 'low' and not old and r['d'] >= '1947-06' else ''))
    p('')
p('**Morocco**\n\nThe ' + str(len(M)) + ' towns with schools, from the Joint\'s own lists: ' + ', '.join(f'{LB.get(m[4], m[4])} {y(m[2])}' + (f'–{y(m[3])}' if m[3] else '') for m in sorted(M, key=lambda m: m[2])) + '.\n')
D = []
for x, yy, d, s in O:
    r = N.get((x, yy))
    if r and abs(int(y(r['d'])) - int(y(d))) >= 2 and d < '1970': D.append((d, r))
p('## The early ones that moved\n\nThe year in the first draft, then the year now.\n')
for d, r in sorted(D, key=lambda q: q[0]): p(f"- {c(r)}, {(r['name'] or '').strip()}: {y(d)} → {y(r['d'])}" + (' (no source gives its year)' if r['k'] == 'guess' else ''))
open(sys.argv[4], 'w').write('\n'.join(w) + '\n'); print({k: len(v) for k, v in G.items()}, len(D), len(w))
