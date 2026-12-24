# python3 -I work/tanya/geocode.py [capture dir] [geonames dir]  ->  data/tanya-printings.json
# The Tanya printings of therebbesimpact.com (its "Tanya Printing" records, as its own /_serverFn/ endpoints send them to
# the page: work/founding-years/therebbesimpact-capture.mjs, by default in .cache/therebbesimpact), each with a point
# that was checked. The site's own points are kept where they are in the country it names; about 2,000 of its records
# sit on a country's middle or on one point for many places (1,350 Israeli places on one point near Chevron, American
# towns on Kansas, the US state of Georgia's towns in the country of Georgia): those are placed by their names in
# GeoNames (download.geonames.org/export/dump: cities500, countryInfo and the files of IL, PS, LB and SY, by default in
# .cache/geonames; CC BY 4.0) and our own centers' towns, only where the name leaves no doubt. The rest have no point
# and are counted in their country. A few points are set by hand (FIX).
import json, re, unicodedata, collections, math, os, sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CAP = sys.argv[1] if len(sys.argv) > 1 else os.path.join(REPO, '.cache/therebbesimpact')
GN = sys.argv[2] if len(sys.argv) > 2 else os.path.join(REPO, '.cache/geonames')
OUT = os.path.join(REPO, 'data/tanya-printings.json')


def load(f):
    o = json.loads(open(os.path.join(CAP, f), encoding='utf-8').read())
    s = o['p']['v'][0]['p']['v'][0]['s']
    while isinstance(s, str) and s[:2] == '{\\':
        s = json.loads('"' + s + '"')
    return json.loads(s)


def records():
    """The site's Tanya printings: its compact list (places, categories, years) and its titles, by record."""
    a, b = load('resp-2.txt'), load('resp-3.txt')
    cats = json.loads(open(os.path.join(CAP, 'resp-1.txt'), encoding='utf-8').read())
    tid = next(v['p']['v'][0]['s'] for v in cats['p']['v'][0]['a'] if v['p']['v'][2]['s'] == 'tanya')
    ci_ = a['categories'].index(tid)
    S_ = a['strings']
    st = lambda i: S_[i] if i is not None and i >= 0 else None
    out = []
    for r in range(len(a['rcat'])):
        if a['rcat'][r] != ci_:
            continue
        p = a['rplace'][r]
        out.append({'id': b['ids'][r], 'title': b['titles'][b['rtitle'][r]], 'year': a['ryear'][r], 'lat': a['plat'][p], 'lon': a['plng'][p],
                    'loc': st(a['ploc'][p]), 'country': st(a['pcountry'][p])})
    return out


recs = records()

ci = {}
for line in open(os.path.join(GN, 'countryInfo.txt'), encoding='utf-8'):
    if line.startswith('#'):
        continue
    f = line.rstrip('\n').split('\t')
    ci[f[4].lower()] = (f[0], f[1])
ci['netherlands'] = ('NL', 'NLD'); ci['czech republic'] = ('CZ', 'CZE'); ci['timor-leste'] = ('TL', 'TLS')
ISO3 = {v[0]: v[1] for v in ci.values()}


def ascii_(s):
    s = unicodedata.normalize('NFKD', s or '')
    return ''.join(c for c in s if not unicodedata.combining(c)).lower()


def norm(s):
    s = ascii_(s).replace('’', "'").replace('‘', "'")
    s = re.sub(r"['`ʻʼ\.]", '', s)
    s = re.sub(r'[^a-z0-9]+', ' ', s)
    return s.strip()


def tn(s):
    """A spelling key that keeps the vowels: Chaifa and Haifa, Chatzerim and Hazerim, Kfar and Kefar are one."""
    s = ' ' + norm(s) + ' '
    for a, b in ((' kefar ', ' kfar '), (' beth ', ' bet '), (' beit ', ' bet '), (' sede ', ' sde '), (' ein ', ' en '),
                 (' kiryat ', ' qiryat '), (' kiriat ', ' qiryat '), (' givat ', ' giv at '), (' ha ', ' ha')):
        s = s.replace(a, b)
    s = s.replace(' ', '')
    for a, b in (('sch', 'sh'), ('tch', 'ch'), ('kh', 'h'), ('ch', 'h'), ('tz', 'z'), ('ts', 'z'), ('ph', 'f'), ('ck', 'k'),
                 ('q', 'k'), ('c', 'k'), ('w', 'v'), ('ee', 'i'), ('oo', 'u'), ('y', 'i')):
        s = s.replace(a, b)
    s = re.sub(r'(.)\1+', r'\1', s)
    return re.sub(r'h$', '', s)


def skel(s):
    s = norm(s).replace(' ', '')
    for a, b in (('sch', 'sh'), ('tch', 'ch'), ('kh', 'h'), ('ch', 'h'), ('tz', 'z'), ('ts', 'z'), ('ph', 'f'), ('ck', 'k'),
                 ('q', 'k'), ('c', 'k'), ('w', 'v'), ('j', 'y'), ('x', 'ks')):
        s = s.replace(a, b)
    s = re.sub(r'[aeiouy]', '', s)
    return re.sub(r'(.)\1+', r'\1', s)


GENERIC = r'^(kibbutz|kibutz|moshav shitufi|moshav|moshava|kvutzat|kevutzat|yishuv|the|city of|town of)\s+'


def variants(name):
    """The name's forms to look up: itself, its parts in parentheses, without Kibbutz/Moshav."""
    out = []
    raw = re.sub(r'\(today\s+', '(', name or '')
    for part in re.split(r'[()]', raw):
        p = norm(part)
        if p and p not in out:
            out.append(p)
        q = re.sub(GENERIC, '', p)
        if q and q != p and q not in out:
            out.append(q)
    return out


# ---------- the gazetteer ----------
G = collections.defaultdict(list)   # (iso2, normalized name) -> [place]
S = collections.defaultdict(list)   # (iso2, skeleton) -> [place]
seen = set()


def add(f, full):
    gid, name, asc, alts, lat, lon, fcl, fco, cc, a1, pop = f[0], f[1], f[2], f[3], float(f[4]), float(f[5]), f[6], f[7], f[8], f[10], int(f[14] or 0)
    if gid in seen:
        return
    if fcl not in ('P', 'S', 'L', 'T', 'A') or (fcl == 'A' and fco not in ('ADM2', 'ADM3')):
        return
    seen.add(gid)
    pl = {'id': gid, 'name': name, 'lat': lat, 'lon': lon, 'cc': cc, 'a1': a1, 'pop': pop, 'fcl': fcl, 'fco': fco,
          'own': {norm(name), norm(asc)}, 'ownk': {tn(name), tn(asc)}}
    names = {name, asc} | ({a for a in alts.split(',') if a and re.search('[A-Za-z]', a)} if alts else set())
    for n in names:
        k = norm(n)
        if k:
            G[(cc, k)].append(pl)
            t = tn(n)
            if len(t) >= 3:
                S[(cc, t)].append(pl)


for fn in ('IL.txt', 'PS.txt', 'LB.txt', 'SY.txt', 'cities500.txt'):
    for line in open(os.path.join(GN, fn), encoding='utf-8'):
        f = line.rstrip('\n').split('\t')
        if len(f) >= 15:
            add(f, fn != 'cities500.txt')

from rapidfuzz import process
from rapidfuzz.distance import Levenshtein
KEYS = collections.defaultdict(list)
for (c2, k) in S:
    KEYS[c2].append(k)

# our own centers' towns (a printing was most often by a shliach there)
OURS = collections.defaultdict(list)
for ft in json.load(open(os.path.join(REPO, 'web/data/centers.geojson'), encoding='utf-8'))['features']:
    lon, lat = ft['geometry']['coordinates'][:2]
    for c in ft['properties'].get('centers') or []:
        if c.get('city'):
            OURS[(ft['properties'].get('country'), norm(c['city']))].append((lat, lon))


def km(a, b, c, d):
    r = math.pi / 180
    x = (d - b) * r * math.cos((a + c) / 2 * r)
    return 6371 * math.hypot(x, (c - a) * r)


ALSO = {'IL': ['IL', 'PS', 'SY', 'LB'], 'PS': ['PS', 'IL'], 'GE': ['GE', 'US'], 'GB': ['GB', 'GI', 'IE', 'IM', 'JE', 'GG']}


def candidates(name, cc):
    """[(how, place)]: exact forms first, then by skeleton, in the country (and those its records mix up with it)."""
    out = []
    for c2 in ALSO.get(cc, [cc]):
        for v in variants(name):
            for p in G.get((c2, v), []):
                if c2 in ('LB', 'SY') and cc not in ('LB', 'SY') and v not in p['own']:
                    continue
                out.append(('exact' if v in p['own'] else 'alt', p))
    if not out:
        # (the same spelling key; else one letter off, two in a long name: the nearest only)
        for c2 in [c for c in ALSO.get(cc, [cc]) if c not in ('LB', 'SY') or cc in ('LB', 'SY')]:
            for v in variants(name):
                for p in S.get((c2, tn(v)), []):
                    out.append(('key' if tn(v) in p['ownk'] else 'altkey', p))
    if not out:
        best = []
        for c2 in [c for c in ALSO.get(cc, [cc]) if c not in ('LB', 'SY') or cc in ('LB', 'SY')]:
            keys = KEYS.get(c2)
            if keys is None:
                continue
            for v in variants(name):
                q = tn(v)
                if len(q) < 6 or len(v.split()) > 3:
                    continue
                lim = 2 if len(q) >= 10 else 1
                for k, d, _ in process.extract(q, keys, scorer=Levenshtein.distance, score_cutoff=lim, limit=20):
                    best.append((d, c2, k))
        if best:
            m = min(d for d, _, _ in best)
            for d, c2, k in best:
                if d == m:
                    for p in S.get((c2, k), []):
                        out.append((f'fuzzy{d}', p))
    uniq, ids = [], set()
    for h, p in out:
        if p['id'] not in ids:
            ids.add(p['id']); uniq.append((h, p))
    return uniq


RANK = {'P': 0, 'A': 1, 'S': 2, 'L': 3, 'T': 4}


ORDER = {'exact': 0, 'alt': 1, 'key': 2, 'altkey': 3, 'fuzzy0': 4, 'fuzzy1': 5, 'fuzzy2': 6}


A1 = [None]


def choose(name, cc, iso3, fuzzy=True):
    cs = candidates(name, cc)
    if A1[0]:
        cs = [x for x in cs if x[1]['cc'] == 'US' and x[1]['a1'] == A1[0]]
    if not fuzzy:
        cs = [x for x in cs if not x[0].startswith('fuzzy')]
    if not cs:
        return None
    # the country it is said to be in first (Georgia's Athens is the US's only if Georgia has none)
    own = [x for x in cs if x[1]['cc'] == cc or (cc == 'IL' and x[1]['cc'] in ('PS', 'IL'))]
    cs = own or cs
    ours = [pt for v in variants(name) for pt in OURS.get((iso3, v), [])]
    def key(x):
        h, p = x
        near = min((km(p['lat'], p['lon'], a, b) for a, b in ours), default=9e9)
        return (ORDER[h], near > 30, RANK.get(p['fcl'], 5), -p['pop'])
    cs.sort(key=key)
    h, p = cs[0]
    far = [q for _, q in cs[1:] if km(p['lat'], p['lon'], q['lat'], q['lon']) > 40 and RANK.get(q['fcl'], 5) <= RANK.get(p['fcl'], 5)]
    near_ours = bool(ours) and len(cs) <= 4 and min(km(p['lat'], p['lon'], a, b) for a, b in ours) <= 30
    sure = (h in ('exact', 'alt', 'key', 'altkey') and (not far or p['pop'] > 5 * max(q['pop'] for q in far) or near_ours)) or \
           (h in ('fuzzy0', 'fuzzy1') and not far) or (h == 'fuzzy2' and not far and near_ours)
    return {'lat': p['lat'], 'lon': p['lon'], 'gn': p['id'], 'gname': p['name'], 'cc': p['cc'], 'a1': p['a1'], 'how': h,
            'sure': sure, 'n': len(cs)}


# ---------- today's countries (the growth map's, at full detail), to see that a point is in the country it is said to be in
from shapely.geometry import Point, Polygon, MultiPolygon
from shapely.strtree import STRtree


def topo_regions(path):
    t = json.load(open(path, encoding='utf-8'))
    tr, arcs = t.get('transform'), []
    for a in t['arcs']:
        x = y = 0; pts_ = []
        for p in a:
            x += p[0]; y += p[1]
            pts_.append((x * tr['scale'][0] + tr['translate'][0], y * tr['scale'][1] + tr['translate'][1]) if tr else (p[0], p[1]))
        arcs.append(pts_)
    def ring(r):
        o = []
        for i in r:
            a = arcs[i] if i >= 0 else arcs[~i][::-1]
            o.extend(a if not o else a[1:])
        return o
    out = []
    for g in t['objects']['regions']['geometries']:
        if g['type'] == 'Polygon':
            sh = Polygon(ring(g['arcs'][0]), [ring(r) for r in g['arcs'][1:]])
        elif g['type'] == 'MultiPolygon':
            sh = MultiPolygon([Polygon(ring(p[0]), [ring(r) for r in p[1:]]) for p in g['arcs']])
        else:
            continue
        out.append((g['properties'], sh.buffer(0)))
    return out


REGIONS = topo_regions(os.path.join(REPO, 'web/data/growth-world-geo-hi.json'))
RTREE = STRtree([g for _, g in REGIONS])


def region_at(lat, lon, tol=0.25):
    pt = Point(lon, lat)
    best = None
    for i in RTREE.query(pt.buffer(tol)):
        p, g = REGIONS[int(i)]
        d = 0 if g.contains(pt) else g.distance(pt)
        if d <= tol and (best is None or d < best[0]):
            best = (d, p['r'])
    return best[1] if best else None


def same_country(r, iso3):
    if not r or not iso3:
        return False
    if iso3 == 'USA':
        return r.startswith('US-')
    if iso3 == 'CAN':
        return r.startswith('CA-')
    if iso3 == 'ISR':
        return r in ('ISR', 'GAZA')
    return r == iso3


# ---------- each record ----------
pts = collections.defaultdict(set)
for x in recs:
    pts[(x['lat'], x['lon'])].add(norm(x['loc'] or x['title']))
FALLBACK = {p for p, n in pts.items() if len(n) >= 3 or (float(p[0]).is_integer() and float(p[1]).is_integer())}


def place(loc, cc, iso3):
    parts = [p.strip() for p in loc.split(',') if p.strip()]
    # (each part by its spelling first, the most specific first; only then one letter off)
    for fz in (False, True):
        for part in (list(reversed(parts)) if len(parts) > 1 else parts):
            got = choose(part, cc, iso3, fz)
            if got:
                got['part'] = part
                return got
    return None


NOISE = re.compile(r"\b(army base|air ?base|naval base|base|israeli outpost|outpost|military|idf|tzahal|basis|post|junction|tzomet|"
                   r"crossing|checkpoint|machne|camp|alef|aleph|bet|gimmel|gimel|dalet|hey)\b", re.I)


def city_in(text, cc):
    # (a town of the country named inside it, the longest: "Aderet Netanya" is Netanya, "Ramat Beit Shemesh Gimmel" Beit Shemesh)
    w = norm(text).split()
    for n in range(min(4, len(w)), 0, -1):
        for i in range(len(w) - n + 1):
            k = ' '.join(w[i:i + n])
            ps = [p for c2 in ALSO.get(cc, [cc]) for p in G.get((c2, k), []) if p['fcl'] == 'P' and p['pop'] >= 10000 and k in p['own']]
            if ps and (cc == 'IL' or n >= 2) and not re.search(r'\b(afb|air force)\b', norm(text)):
                ps = sorted({q['id']: q for q in ps}.values(), key=lambda p: -p['pop'])
                p = ps[0]
                return {'lat': p['lat'], 'lon': p['lon'], 'gn': p['id'], 'gname': p['name'], 'cc': p['cc'], 'a1': p['a1'],
                        'how': 'town-in-name', 'sure': len(ps) == 1 or p['pop'] > 5 * ps[1]['pop'], 'n': len(ps), 'part': k}
    return None


def place_any(x, cc, iso3):
    loc = x['loc'] or x['title']
    got = place(loc, cc, iso3)
    generic = re.search(r'\b(chabad|friendship circle|shul|synagogue|yeshiva|school|talmud torah|mikvah)\b', norm(x['title'] or ''))
    if not got and x['title'] and x['title'] != loc and not generic:
        got = place(x['title'], cc, iso3)
    for text in (loc, x['title']):
        if not got and text:
            clean = NOISE.sub(' ', text)
            if norm(clean) and norm(clean) != norm(text):
                got = place(clean, cc, iso3)
    for text in (loc, x['title']):
        if not got and text:
            got = city_in(text, cc)
    return got


# ---------- by hand: the site's points that are wrong, and places it could not place (owner's rule: Judea and Samaria
# is Israel's; a place is put where it was when the Tanya was printed there: Neve Dekalim in Gush Katif, not where its
# people went after 2005) ----------
FIX = {
    # (the first printings: the site has Königsberg in Siberia, Lemberg in central Poland, Iași at Bucharest)
    'Zolkva': (50.0546, 23.9714, 'Zhovkva (Żółkiew)'),
    'Shklov': (54.2139, 30.2878, None),
    'Konigsberg (today Kalinigrad)': (54.7104, 20.4522, None),
    'Yass': (47.1585, 27.6014, 'Iași (Jassy)'),
    'Lvov': (49.8397, 24.0297, 'Lviv (Lemberg)'),
    'Lemberg': (49.8397, 24.0297, 'Lviv (Lemberg)'),
    'Altona': (53.5503, 9.9350, None),
    'Munkacs': (48.4392, 22.7178, 'Mukachevo (Munkács)'),
    'Jerba': (33.8167, 10.8500, 'Djerba'),
    'Gibralter': (36.1408, -5.3536, 'Gibraltar'),
    'Tzfat': (32.9646, 35.4960, None),
    # (Gush Katif, until the evacuation of August 2005)
    'Neve Dekalim': (31.3337, 34.2829, None),
    'Gush Katif': (31.3337, 34.2829, None),
    'Kfar Darom': (31.3990, 34.3480, None),
    'Machsom Rafiach Yam, Gush Katif': (31.2980, 34.2420, None),
    'Talmud Torah Atzmuna, Gush Katif': (31.3180, 34.2990, None),
    'Shejaiya': (31.5035, 34.4795, None),
    'Katif': (31.3600, 34.3050, 'Katif, Gush Katif'), 'Tel Katifa': (31.3830, 34.3030, 'Tel Katifa, Gush Katif'),
    # (the Israeli side of the crossing; the site's point is on the line)
    'Taba Crossing, Eilat area, Egypt border': (29.4960, 34.9070, None),
    # (south of the Green Line: the site's point is on its north side)
    'Nicosia': (35.1600, 33.3650, None),
    # (the site's points far from the place it names: a county's, a province's or a country's middle, or a village of
    # the same name)
    'Vassilkov': (50.1802, 30.3119, 'Vasylkiv'), 'Talnoye': (48.8889, 30.6965, 'Talne'), 'Vinagradar': (50.5143, 30.4245, 'Vynohradar, Kyiv'),
    'Zaporozhie': (47.8388, 35.1396, None), 'Tulare': (36.2077, -119.3473, None), 'Tomsk': (56.4977, 84.9744, None),
    'Tyumen': (57.1522, 65.5272, None), 'Tver': (56.8584, 35.9006, None), 'Guarapari': (-20.6718, -40.5020, None),
    'Criciuma': (-28.6775, -49.3697, 'Criciúma'), 'Joinvile': (-26.3044, -48.8456, 'Joinville'), 'Bagneux': (48.7957, 2.3080, None),
    'Massy': (48.7269, 2.2830, None), 'Chelles': (48.8811, 2.5930, None), 'Ville-Franche-sur-Saone': (45.9897, 4.7196, 'Villefranche-sur-Saône'),
    'Belgrano': (-34.5627, -58.4583, 'Belgrano, Buenos Aires'), 'Tustin': (33.7459, -117.8262, None), 'Guayaquil': (-2.1962, -79.8862, None),
    'Hà Giang': (22.8233, 104.9836, None), 'Abba': (5.1066, 7.3667, 'Aba'), 'Tiete': (-23.1019, -47.7147, 'Tietê'),
}
FIX_SYDNEY = (46.1351, -60.1831)  # (Sydney, Nova Scotia: the site's is in New Brunswick)
# (no place: the site's point is in another country and the name is not one we can find)
NO_POINT = {'Tasna', 'Wallfesheim', 'US Armed Forces', 'Uruguay Square', 'Shore of Euphrates', 'Gaza',
            'Southern Gaza Research and Development Center'}
NO_POINT_KEEP = {('Gaza', 1985)}  # (an army base in Gaza in 1985: Gaza)

out, stat = [], collections.Counter()
for x in recs:
    cc, iso3 = ci.get((x['country'] or '').lower(), (None, None))
    loc = x['loc'] or x['title']
    fb = (x['lat'], x['lon']) in FALLBACK
    r = {'id': x['id'], 'year': x['year'], 'title': x['title'], 'place': loc, 'country': x['country'], 'lon': None, 'lat': None, 'point': None}
    ga = cc == 'GE' and fb  # (the site's Georgia on the country's middle: its towns are the US state's, Atlanta's, Savannah's)
    if ga:
        A1[0] = 'GA'; cc, iso3 = 'US', 'USA'; r['state'] = 'US-GA'
    if fb:
        got = place_any(x, cc, iso3)
        if got and got['sure']:
            r.update(lat=got['lat'], lon=got['lon'], point=f"geonames:{got['gn']}", how=got['how'])
            st = 'placed'
        else:
            st = 'unsure' if got else 'unplaced'
    else:
        reg = region_at(x['lat'], x['lon'])
        r.update(lat=x['lat'], lon=x['lon'], point='site')
        st = 'kept' if same_country(reg, iso3) else 'other-country'
    A1[0] = None
    fk = x['title'] if x['title'] in FIX else loc if loc in FIX else None
    if fk:
        la, lo_, nm = FIX[fk]
        r.update(lat=la, lon=lo_, point='hand')
        if nm:
            r['name'] = nm
        st = 'hand'
    elif loc == 'Sydney' and x['country'] == 'Canada':
        r.update(lat=FIX_SYDNEY[0], lon=FIX_SYDNEY[1], point='hand'); st = 'hand'
    if not fk and loc in NO_POINT and (loc, x['year']) not in NO_POINT_KEEP:
        r.update(lat=None, lon=None, point=None); st = 'no-point'
    if r['point'] is None:
        r['iso3'] = iso3
    stat[st] += 1
    out.append(r)

out.sort(key=lambda r: (r['year'], r['place'] or '', r['id']))
about = ('Built by work/tanya/geocode.py from therebbesimpact.com\'s "Tanya Printing" records (an independent site; it names no '
         'sources). Each: the site\'s id, year, title and place, the country it names; lon and lat where known; point: "site" (the '
         'site\'s own, in the country it names), "geonames:<id>" (the site\'s point was a country\'s middle or one shared by '
         'many places: placed by its name, GeoNames, CC BY 4.0), "hand" (set by hand), or null (not found: counted in iso3, '
         'or in state); name: the place\'s name where the site\'s is not plain.')
with open(OUT, 'w', encoding='utf-8') as fh:
    fh.write('{"about": ' + json.dumps(about, ensure_ascii=False) + ',\n"printings": [\n' + ',\n'.join(json.dumps(p, ensure_ascii=False) for p in out) + '\n]}\n')
print(stat, file=sys.stderr)
