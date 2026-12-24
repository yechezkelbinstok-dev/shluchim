# How many shluchim were sent each year, for the growth map's count (owner, Dec 24: "there should be some way of seeing
# how many shluchim were sent that year"). A couple is counted once, in the year they were first sent, at that place.
#   node work/founding-years/therebbesimpact-capture.mjs .cache/therebbesimpact   (once: the site's own records)
#   python3 -I work/founding-years/shluchim_sent.py   -> data/shluchim-sent.json
# From three lists, matched by surname, first name and place:
#   m: therebbesimpact.com's 'Shliach / Emissary' records (a couple, a place, a year; the site names Merkos L'Inyonei
#      Chinuch as their source, and the owner takes it as Merkos's where nothing better is found, Dec 7). It has few of
#      the early ones (one couple in 1950), mostly those still there.
#   f: the founders and first heads that data/founding-years.json names with the year they came ('people', 'from').
#   h: the shluchim of the history (data/history-records.json, kind shlichus) and the Chabad houses that are gone
#      (data/growth-closed.json), the Rebbeim's early shluchim among them.
import json, math, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CACHE = os.path.join(ROOT, '.cache/therebbesimpact')
OUT = os.path.join(ROOT, 'data/shluchim-sent.json')
ROLES = {'founder', 'co-founder', 'director', 'first director', 'co-director', 'rabbi', 'first rabbi', 'shliach', 'head',
         'first head', 'chief rabbi', 'rosh kollel', 'rebbetzin'}
TITLES = {'rabbi', 'mrs', 'rebbetzin', 'dr', 'mr', 'reb', 'harav', 'rav', 'r', 'the', 'late', 'mrs.', 'ms', 'miss'}


def norm(s):
    s = re.sub(r'[^a-z]', '', s.lower())
    for a, b in (('tz', 'ts'), ('w', 'v'), ('ck', 'k'), ('ch', 'h'), ('kh', 'h'), ('ph', 'f'), ('y', 'i'), ('oo', 'u')):
        s = s.replace(a, b)
    return re.sub(r'(.)\1+', r'\1', s)


def toks(name):
    n = re.sub(r'\([^)]*\)', ' ', name or '')
    n = re.sub(r'[“”"\'’.,]', ' ', n)
    return [w for w in n.split() if w.lower() not in TITLES]


def km(a, b):
    return math.hypot((a[1] - b[1]) * 111, (a[0] - b[0]) * 111 * math.cos(math.radians((a[1] + b[1]) / 2)))


def year_of(s):
    m = re.match(r'(\d{4})', str(s or ''))
    return int(m.group(1)) if m else None


def merkos():
    def inner(n):
        o = json.load(open(f'{CACHE}/resp-{n}.txt'))
        s = o['p']['v'][0]['p']['v'][0]['s']
        try:
            return json.loads(s)
        except Exception:
            return json.loads(json.loads('"' + s + '"'))
    sizes = sorted((os.path.getsize(f'{CACHE}/{f}'), f) for f in os.listdir(CACHE) if f.startswith('resp-'))
    small, mid, big = [int(f[5:-4]) for _, f in sizes[-3:]]
    o = json.load(open(f'{CACHE}/resp-{small}.txt'))
    catname = {x['p']['v'][0]['s']: x['p']['v'][1]['s'] for x in o['p']['v'][0]['a']}
    d2, d3 = inner(mid), inner(big)
    cats = [catname.get(c, '?') for c in d2['categories']]
    out = []
    for i, p in enumerate(d2['rplace']):
        if d2['rcat'][i] < 0 or cats[d2['rcat'][i]] != 'Shliach / Emissary' or not d2['ryear'][i]:
            continue
        title = d3['titles'][d3['rtitle'][i]].replace('\u200e', '').strip()
        man, _, rest = title.partition('&')
        t = toks(rest or man)
        first = toks(man)
        if not t or not first:
            continue
        out.append({'src': 'm', 'y': int(d2['ryear'][i]), 'pt': (d2['plng'][p], d2['plat'][p]), 'sur': norm(t[-1]),
                    'first': norm(first[0]), 'name': f'{" ".join(first if rest else first[:-1])} {t[-1]}'.strip()})
    return out


def founders():
    fy = json.load(open(os.path.join(ROOT, 'data/founding-years.json'), encoding='utf-8'))['centers']
    geo = json.load(open(os.path.join(ROOT, 'web/data/centers.geojson'), encoding='utf-8'))
    pt = {str(c['id']): tuple(f['geometry']['coordinates'][:2]) for f in geo['features'] for c in f['properties'].get('centers') or []}
    out = []
    for cid, e in fy.items():
        if cid not in pt:
            continue
        groups = {}
        for q in e.get('people') or []:
            y = year_of(q.get('from'))
            if not y or (q.get('role') or '').lower() not in ROLES:
                continue
            t = toks(q.get('name'))
            if len(t) < 2:
                continue
            g = groups.setdefault(norm(t[-1]), {'y': y, 'first': None, 'name': ' '.join(t)})
            g['y'] = min(g['y'], y)
            if (q.get('name') or '').startswith('Rabbi') and not g['first']:
                g['first'], g['name'] = norm(t[0]), ' '.join(t)
        for sur, g in groups.items():
            out.append({'src': 'f', 'y': g['y'], 'pt': pt[cid], 'sur': sur, 'first': g['first'], 'name': g['name']})
    return out


def history():
    recs = json.load(open(os.path.join(ROOT, 'data/history-records.json'), encoding='utf-8'))['records']
    cards = json.load(open(os.path.join(ROOT, 'data/history-cards.json'), encoding='utf-8'))
    en = {he: e for e, he in cards['people'].items()}
    en.update({he: v[0] for he, v in (cards.get('peopleEn') or {}).items()})
    by_id = {r['id']: r for r in recs}
    out = []
    for r in recs:
        if r.get('kind') != 'shlichus' or not r.get('from'):
            continue
        pl = r.get('place') or {}
        if pl.get('lat') is None:
            continue
        par = by_id.get(r.get('sentByRecord') or '')
        # (a shliach moving on from his earlier posting is the same shliach, not one more sent)
        if par and par.get('kind') == 'shlichus' and (par.get('who') or [None])[0] == (r.get('who') or [None])[0]:
            continue
        for w in (r.get('who') or [])[:1]:
            name = en.get(w, w)
            t = toks(name)
            out.append({'src': 'h', 'y': year_of(r['from']), 'pt': (pl['lon'], pl['lat']), 'sur': norm(t[-1]) if t else w,
                        'first': norm(t[0]) if len(t) > 1 else None, 'name': ' '.join(t) or w})
    closed = json.load(open(os.path.join(ROOT, 'data/growth-closed.json'), encoding='utf-8'))
    for p in closed.get('places') or []:
        if p.get('kind') not in ('shlichus', 'chabad-house') or not p.get('from'):
            continue
        men = [q for q in p.get('people') or [] if q.startswith('Rabbi')][:1]
        for q in men:
            t = toks(q)
            out.append({'src': 'h', 'y': year_of(p['from']), 'pt': (p['place']['lon'], p['place']['lat']), 'sur': norm(t[-1]),
                        'first': norm(t[0]) if len(t) > 1 else None, 'name': ' '.join(t)})
    return out


def same(a, b):
    if a['sur'] != b['sur']:
        return False
    # (the same full name is the same shliach wherever he went, Rabbi Azriel Chaikin in Morocco and then Copenhagen; unless
    # Merkos's list itself has two couples of that name)
    # (a grandson named for his grandfather is not him: within 30 years only); the history's own records of one man, Rabbi
    # Bentzion Shemtov's journeys for the Frierdiker Rebbe, are one shliach
    if a['src'] == b['src'] == 'h' and a['name'] == b['name']:
        return True
    if a.get('full') and a.get('full') == b.get('full') and a['full'] not in TWICE and abs(a['y'] - b['y']) <= 30:
        return True
    if km(a['pt'], b['pt']) > 100:
        return False
    if a['first'] and b['first']:
        return a['first'][:3] == b['first'][:3] or a['first'].startswith(b['first']) or b['first'].startswith(a['first'])
    return True


TWICE = set()
REBBEIM = re.compile(r'Rebbe|Schneers|Schneurs|Rayatz|Rashab', re.I)


def main():
    units = [u for u in merkos() + founders() + history() if u['y'] and not REBBEIM.search(u['name'])]
    for u in units:
        t = toks(u['name'])
        u['full'] = ' '.join(norm(w) for w in t) if u['first'] and len(t) >= 2 else ''
    seen = {}
    for u in units:
        if u['src'] == 'm' and u['full']:
            seen[u['full']] = seen.get(u['full'], 0) + 1
    TWICE.update(k for k, v in seen.items() if v > 1)
    # (one couple: their records put together; the year they were first sent, the place of the first)
    couples = []
    by_sur = {}
    for u in sorted(units, key=lambda u: (u['y'], 'hfm'.index(u['src']))):
        hit = next((c for c in by_sur.get(u['sur'], []) if any(same(u, x) for x in c['u'])), None)
        if hit:
            hit['u'].append(u)
            if not hit['first'] and u['first']:
                hit['first'], hit['name'] = u['first'], u['name']
        else:
            c = {'u': [u], 'first': u['first'], 'name': u['name']}
            by_sur.setdefault(u['sur'], []).append(c)
            couples.append(c)
    rows = []
    for c in couples:
        u0 = c['u'][0]
        rows.append([u0['y'], round(u0['pt'][0], 3), round(u0['pt'][1], 3), c['name'], ''.join(sorted({u['src'] for u in c['u']}))])
    rows.sort()
    n = {s: sum(1 for u in units if u['src'] == s) for s in 'mfh'}
    out = {'about': 'Built by work/founding-years/shluchim_sent.py. Each couple of shluchim (or a shliach alone) once, in the '
                    'year they were first sent: [year, lon, lat, the shliach\'s name, the lists it is from: m therebbesimpact.com\'s '
                    '"Shliach / Emissary" records (from Merkos L\'Inyonei Chinuch, the site says), f the founders data/founding-years.json '
                    'names with the year they came, h the shluchim of data/history-records.json and the Chabad houses of '
                    'data/growth-closed.json]. Records are one couple where the surname matches, the first names agree (or one is not '
                    'known) and they are within 100 km. The growth map counts them by year as "shluchim sent".',
           'couples': rows}
    with open(OUT, 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(out, ensure_ascii=False, indent=0) + '\n')
    print(f'{len(units)} records (m {n["m"]}, f {n["f"]}, h {n["h"]}) -> {len(rows)} couples', file=sys.stderr)


if __name__ == '__main__':
    main()
