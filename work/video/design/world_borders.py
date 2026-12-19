# The world map g1947 (Mercator lon_0=0, the whole world) for the film from Yud Shevat on: its borders changing on their own
# days from 16 June 1947 to today, a colour for every country, its US state lines, and every country's name, each set at a size
# that fits inside the country (the owner, Dec 19, on UNITED KINGDOM spread over the North Sea and YUGOSLAVIA running into its
# neighbours: "Can't you just make it properly nice?").
#   python3 -I world_borders.py SETS_DIR NE_ADMIN1 FONT TINTS    (in WORK/design)
#     SETS_DIR   one border set per change day (work/history/world_sets.py: DAY.json with 'f' [{n, r}] and 'b' lines, lon/lat)
#     NE_ADMIN1  Natural Earth 10m admin-1 (states and provinces), for the US state lines
#     FONT       IBM Plex Sans Medium (the names' font), to measure the names
#     TINTS      {name: colour} of the pieces before (the colours the film has used so far)
# Writes into out/g1947.json
#   'events': [{d, from, to, base, p}]  each piece of land that changes hands on day d, in map px (journey.html paints it in the
#                                       new holder's colour from that day); only where the colour changes
#   'bpool', 'bver': [{d, b}]           the border lines (an index list into bpool) from each day there is a change
#   'states'                            the US state lines
# and out/g1947_world.json
#   'tint': {name: colour}              every country's colour (one colour per country across renames; colonies in their
#                                       empire's colour until they are free; no two neighbours alike)
#   'labels': [[text, lon, lat, from, moves, until, {size, ls, zmin}], ...]   for the clip's 'labels_add'
import os, sys, json, math, hashlib, warnings, numpy as np
warnings.filterwarnings('ignore')
from pyproj import Transformer
from shapely.geometry import Polygon, MultiPolygon, LineString, MultiLineString, Point, box as sbox, shape
from shapely.ops import unary_union, polylabel
from shapely.prepared import prep
from PIL import ImageFont

SETS, NE, FONT, TINTS = sys.argv[1:5]
NAME = 'g1947'
SP = {s['name']: s for s in json.load(open('frames.json'))}[NAME]
T = Transformer.from_crs('EPSG:4326', SP['proj'], always_xy=True); I = Transformer.from_crs(SP['proj'], 'EPSG:4326', always_xy=True)
xc, yc = T.transform(*SP['center']); K = SP['k'] / 1000; W, H = SP['W'], SP['H']
def pxa(a):
    a = np.asarray(a, float); x, y = T.transform(a[:, 0], np.clip(a[:, 1], -85, 85)); return np.c_[W / 2 + (x - xc) * K, H / 2 - (y - yc) * K]
def lonlat(x, y): return I.transform((x - W / 2) / K + xc, yc - (y - H / 2) / K)
R1 = lambda v: round(float(v), 1)

DAYS = sorted(f[:-5] for f in os.listdir(SETS) if f.endswith('.json'))

# ---- the units of each day, in map px (a unit whose rings are as the day before keeps that day's shape)
CACHE = {}
def units(day):
    D = json.load(open(f'{SETS}/{day}.json')); out = {}
    for f in D['f']:
        h = hashlib.md5(json.dumps(f['r']).encode()).hexdigest()
        if h not in CACHE:
            ps = []
            for r in f['r']:
                try: ps.append(Polygon(pxa(r[0]), [pxa(q) for q in r[1:] if len(q) > 2]).buffer(0))
                except Exception: pass
            g = unary_union(ps).simplify(0.25).buffer(0)
            CACHE[h] = g
        out[f['n']] = (h, CACHE[h])
    return out, D['b']

# ---- colours. One per country across its renames; a colony in its empire's colour (journey.html tintOf: 'Empire|Unit' falls
# back to 'Empire') until it is free; then a colour of its own, never a neighbour's
SAME = [  # names of one country (its colour carries over)
    ['French Fourth Republic', 'French Fifth Republic'], ['Union of Soviet Socialist Republics', 'Russian Federation'],
    ['Kingdom of Egypt', 'Egypt'], ['Kingdom of Greece', 'Hellenic Republic'], ['Kingdom of Iraq', 'Iraq'],
    ['Francoist Spain', 'Kingdom of Spain'], ['Estado Novo', 'Portuguese Republic'], ['Pahlavi Dynasty', 'Islamic Republic of Iran'],
    ['Allied-occupied Germany|West', 'German Federal Republic', 'Germany'], ['Allied-occupied Germany|East', 'German Democratic Republic'],
    ['British Raj', 'India', 'Jammu and Kashmir'], ['Kashmir (North, Azad)', 'Pakistan'], ["People's Republic of Bulgaria", 'Bulgaria'],
    ['Kingdom of Afghanistan', 'Afghanistan'], ['Ethiopian Empire', 'Ethiopia'],
    ['Socialist Federal Republic of Yugoslavia', 'Federal Republic of Yugoslavia', 'Kingdom of Serbia'],
    ['Emirate of Kuwait', 'Kuwait'], ['Sultanate of Muscat and Oman', 'Oman'], ['Kingdom of Yemen', 'Yemen Arab Republic', 'Yemen'],
    ['Czechoslovakia', 'Czech Republic'], ['Kingdom of Romania', 'Romania'], ['Éire', 'Ireland'], ['Trucial States', 'British Africa|United Arab Emirates'],
    ['West Irian (Dutch New Guinea)', 'Indonesia'], ['British Somaliland (Somaliland Republic)', 'Somalia'], ['Tibet', 'China'],
    ['Zanzibar', 'Tanzania (Tanganyika)'], ['Vietnam, Democratic Republic of'], ['Gaza', 'Egypt'], ['West Bank', 'Kingdom of Jordan'],
    ['British Gold Coast', 'British Africa'], ['British Colonial Empire', 'British Africa'],
]
ALIAS = {}
for grp in SAME:
    for n in grp: ALIAS[n] = grp[0]
canon = lambda n: ALIAS.get(n, n)
T0 = json.load(open(TINTS))
PALETTE = sorted(set(T0.values()))

# ---- read every day
print(f'{len(DAYS)} days', file=sys.stderr)
DAYU, DAYB = [], []
for d in DAYS:
    u, b = units(d); DAYU.append(u); DAYB.append(b)
    print(' ', d, len(u), file=sys.stderr, end='\r')
print(file=sys.stderr)

# neighbours (by country), from a few days spread over the years
nb = {}
for i in range(0, len(DAYS), 12):
    U = [(canon(n), g) for n, (h, g) in DAYU[i].items() if '|' not in n or canon(n) != n]
    for a in range(len(U)):
        ga = U[a][1].buffer(1.5)
        for b in range(a + 1, len(U)):
            if U[a][0] == U[b][0]: continue
            if ga.intersects(U[b][1]): nb.setdefault(U[a][0], set()).add(U[b][0]); nb.setdefault(U[b][0], set()).add(U[a][0])
area = {}
for u in DAYU:
    for n, (h, g) in u.items(): area[canon(n)] = max(area.get(canon(n), 0), g.area)
col = {}
for n, grp in ((canon(n), None) for n in T0):
    pass
# the colours already used: by the country's own name or any name of it (the earlier pieces chose them)
for n, c in T0.items():
    col.setdefault(canon(n), c)
use = {}
for c in col.values(): use[c] = use.get(c, 0) + 1
for n in sorted(area, key=lambda n: -area[n]):
    if n in col or '|' in n: continue
    taken = {col[m] for m in nb.get(n, ()) if m in col}
    free = [c for c in PALETTE if c not in taken] or PALETTE
    c = min(free, key=lambda c: (use.get(c, 0), PALETTE.index(c))); col[n] = c; use[c] = use.get(c, 0) + 1
TINT = {}
for u in DAYU:
    for n in u:
        if '|' in n and canon(n) == n: continue          # (a colony: its empire's colour, through tintOf)
        if canon(n) in col: TINT[n] = col[canon(n)]
for n, c in T0.items(): TINT.setdefault(n, c)
# (the United States and Canada as the clip before has them: no fill for the United States)
TINT.pop('United States of America', None)
def tint(n):
    if n in TINT: return TINT[n]
    if '|' in n: return tint(n.split('|')[0])
    return None

# ---- the border changes, piece by piece, where the colour changes
base = DAYU[0]
def base_of(g):
    best, ba = None, 0
    for n, (h, gb) in base.items():
        if not g.envelope.intersects(gb.envelope): continue
        a = g.intersection(gb).area
        if a > ba: best, ba = n, a
    return best
def rings(g):
    ps = list(getattr(g, 'geoms', [g])); out = []
    for p in ps:
        if p.geom_type != 'Polygon' or p.area < 0.6: continue
        out.append([[[R1(x), R1(y)] for x, y in p.exterior.coords]] + [[[R1(x), R1(y)] for x, y in r.coords] for r in p.interiors])
    return out
EV = []
for i in range(1, len(DAYS)):
    prev, cur = DAYU[i - 1], DAYU[i]
    for n, (h, g) in cur.items():
        if n in prev and prev[n][0] == h: continue
        for p, (hp, gp) in prev.items():
            if p == n or tint(p) == tint(n) or not g.envelope.intersects(gp.envelope): continue
            x = g.intersection(gp)
            x = unary_union([q for q in getattr(x, 'geoms', [x]) if q.geom_type == 'Polygon' and q.area > 0.6]) if not x.is_empty else x
            if x.is_empty or x.area < 1.0: continue
            r = rings(x)
            if r: EV.append({'d': DAYS[i], 'from': p, 'to': n, 'base': base_of(x), 'p': r})
print(f'{len(EV)} pieces change colour', file=sys.stderr)

# ---- the border lines of each day (pooled: a line in many days is stored once)
POOL, PIX = [], {}
def line_ids(B):
    ids = []
    for l in B:
        if len(l) < 2: continue
        q = LineString(pxa(l)).simplify(0.3); c = [[R1(x), R1(y)] for x, y in q.coords]
        if len(c) < 2: continue
        k = json.dumps(c)
        if k not in PIX: PIX[k] = len(POOL); POOL.append(c)
        ids.append(PIX[k])
    return sorted(set(ids))
BV = [{'d': '', 'b': line_ids(DAYB[0])}]
for i in range(1, len(DAYS)):
    ids = line_ids(DAYB[i])
    if ids != BV[-1]['b']: BV.append({'d': DAYS[i], 'b': ids})
print(f'{len(BV)} border versions, {len(POOL)} lines', file=sys.stderr)

# ---- the US state lines (between states; not along the coast or the country's border)
NEJ = json.load(open(NE))
st = [shape(f['geometry']).buffer(0) for f in NEJ['features'] if f['properties'].get('adm0_a3') == 'USA' and f['properties'].get('name') not in ('Alaska', 'Hawaii')]
us = unary_union(st)
inner = unary_union([s.boundary for s in st]).difference(us.boundary.buffer(0.03))
STATES = []
for l in getattr(inner, 'geoms', [inner]):
    if l.length < 0.05: continue
    q = LineString(pxa(np.array(l.coords))).simplify(0.3); c = [[R1(x), R1(y)] for x, y in q.coords]
    if len(c) > 1: STATES.append(c)
print(f'{len(STATES)} state lines', file=sys.stderr)

M = json.load(open(f'out/{NAME}.json')) if not os.environ.get('NAMES_ONLY') else None
if M is not None:
    M['events'] = EV; M['bpool'] = POOL; M['bver'] = BV; M['states'] = STATES
    json.dump(M, open(f'out/{NAME}.json', 'w'), separators=(',', ':'))

# ---- the names
# what each unit is called on the map (None: not named). No PALESTINE, GAZA or WEST BANK ever: the land is ERETZ YISROEL
DISPLAY = {
    'United States of America': 'UNITED STATES', 'Canada': None, 'Union of Soviet Socialist Republics': 'SOVIET UNION', 'Russian Federation': 'RUSSIA',
    'Israel': 'ISRAEL', 'British Africa|Palestine': 'BRITISH MANDATE',   # (not ERETZ YISROEL turning into ISRAEL in 1948, as if the state replaced it: the owner, Dec 19, "Maybe just British Mandate")   # (the state as ISRAEL: the owner, Dec 19, "You can use Israel for modern day Israel") 'Gaza': None, 'West Bank': None,
    'French Fourth Republic': 'FRANCE', 'French Fifth Republic': 'FRANCE', 'Francoist Spain': 'SPAIN', 'Kingdom of Spain': 'SPAIN',
    'Estado Novo': 'PORTUGAL', 'Portuguese Republic': 'PORTUGAL', 'Allied-occupied Germany|West': 'GERMANY', 'Allied-occupied Germany|East': None,
    'German Federal Republic': 'WEST GERMANY', 'German Democratic Republic': 'EAST GERMANY', 'Germany': 'GERMANY',
    'Second Republic of Austria': 'AUSTRIA', 'Swiss Confederation': 'SWITZERLAND', 'Kingdom of Belgium': 'BELGIUM', 'Republic of Italy': 'ITALY',
    'Socialist Federal Republic of Yugoslavia': 'YUGOSLAVIA', 'Federal Republic of Yugoslavia': 'YUGOSLAVIA', 'Kingdom of Serbia': 'SERBIA',
    'Kingdom of Montenegro': 'MONTENEGRO', 'Kingdom of Greece': 'GREECE', 'Hellenic Republic': 'GREECE', "People's Republic of Bulgaria": 'BULGARIA',
    'Republic of Turkey': 'TURKEY', 'Kingdom of Egypt': 'EGYPT', 'Kingdom of Iraq': 'IRAQ', 'Kingdom of Jordan': 'JORDAN', 'Kingdom of Saudi Arabia': 'SAUDI ARABIA',
    'Kingdom of Yemen': 'YEMEN', 'Yemen Arab Republic': 'YEMEN', "Yemen, People's Republic of": 'SOUTH YEMEN', 'Pahlavi Dynasty': 'IRAN',
    'Islamic Republic of Iran': 'IRAN', 'Kingdom of Afghanistan': 'AFGHANISTAN', 'British Raj': 'INDIA', 'Jammu and Kashmir': None, 'Kashmir (North, Azad)': None,
    'Republic of Finland': 'FINLAND', 'Kingdom of Sweden': 'SWEDEN', 'Kingdom of Norway': 'NORWAY', 'Republic of Iceland': 'ICELAND',
    'Republic of Latvia': 'LATVIA', 'Republic of Lithuania': 'LITHUANIA', 'Belarus (Byelorussia)': 'BELARUS', 'Macedonia (FYROM/North Macedonia)': 'MACEDONIA',
    'Bosnia-Herzegovina': 'BOSNIA', 'Kyrgyz Republic': 'KYRGYZSTAN', 'Republic of Colombia': 'COLOMBIA', 'Republic of Costa Rica': 'COSTA RICA',
    'Republic of Cuba': 'CUBA', 'Republic of El Salvador': 'EL SALVADOR', 'Republic of Haiti': 'HAITI', 'Republic of Nicaragua': 'NICARAGUA',
    'Ethiopian Empire': 'ETHIOPIA', 'Emirate of Kuwait': 'KUWAIT', 'Sultanate of Muscat and Oman': 'OMAN', 'Trucial States': 'UAE',
    'Congo, Democratic Republic of (Zaire)': 'CONGO', 'Belgian Colonial Empire|Congo, Democratic Republic of (Zaire)': 'BELGIAN CONGO',
    'Korea, Republic of': 'SOUTH KOREA', "Korea, People's Republic of": 'NORTH KOREA', 'Vietnam, Democratic Republic of': 'VIETNAM',
    'Vietnam, Republic of': 'SOUTH VIETNAM', 'French Colonial Empire|Vietnam (Annam/Cochin China/Tonkin)': 'INDOCHINA',
    'Cambodia (Kampuchea)': 'CAMBODIA', 'Myanmar (Burma)': 'BURMA', 'Sri Lanka (Ceylon)': 'CEYLON', 'Madagascar (Malagasy)': 'MADAGASCAR',
    'Burkina Faso (Upper Volta)': 'UPPER VOLTA', 'Zimbabwe (Rhodesia)': 'RHODESIA', 'Tanzania (Tanganyika)': 'TANZANIA', 'Swaziland (Eswatini)': None,
    "Cote D'Ivoire": 'IVORY COAST', 'Central African Republic': 'CENTRAL AFRICAN REP.', 'Dutch Colonial Empire|Indonesia': 'DUTCH EAST INDIES',
    'Dutch Colonial Empire|Surinam': 'SURINAM', 'South Africa|Namibia': 'SOUTH WEST AFRICA', 'Italian Africa|Libya': 'LIBYA',
    'British Colonial Empire|Federation of Rhodesia and Nyasaland': 'RHODESIA', 'British Africa|Zimbabwe (Rhodesia)': 'RHODESIA',
    'British Africa|Ghana': 'GOLD COAST', 'British Gold Coast': 'GOLD COAST', 'British Africa|Tanzania (Tanganyika)': 'TANGANYIKA',
    'Francoist Spain|Spanish West Africa': 'SPANISH SAHARA', 'Francoist Spain|Spanish Sahara': 'SPANISH SAHARA', 'Francoist Spain|Spanish Morocco': None,
    'Francoist Spain|Southern zone of Spanish Morocco': None, 'Tangier International Zone': None, 'British Colonial Empire': None, 'Tibet': 'TIBET',
    'British Colonial Empire|Malaysia': 'MALAYA', 'Australia|Papua': None, 'Australia|New Guinea (German New Guinea) (Kaiser Wilhelmsland)': 'NEW GUINEA',
    'Australia|Papua New Guinea': 'NEW GUINEA', 'Dutch Colonial Empire|West Irian (Dutch New Guinea)': None, 'West Irian (Dutch New Guinea)': None,
    'British Africa|British Somaliland (Somaliland Republic)': None, 'British Somaliland (Somaliland Republic)': None, 'Italian Africa|Italian Somaliland': 'SOMALIA',
    'Estado Novo|Angola': 'ANGOLA', 'Estado Novo|Mozambique': 'MOZAMBIQUE', 'Portuguese Republic|Angola': 'ANGOLA', 'Portuguese Republic|Mozambique': 'MOZAMBIQUE',
    'Slovakia': 'SLOVAKIA', 'Czech Republic': 'CZECH REPUBLIC', 'Trinidad and Tobago': None, 'East Timor': None, 'Brunei': None,
}
def display(n):
    if n in DISPLAY: return DISPLAY[n]
    u = n.split('|')[-1]
    if u in DISPLAY: return DISPLAY[u]               # (a colony by the name it has when free: IVORY COAST, UPPER VOLTA)
    u = u.split(' (')[0]
    return u.upper()
F = ImageFont.truetype(FONT, 100)
STYLES = [(25, 10), (22, 8), (19, 6), (16, 4), (14, 3)]        # (size, letter spacing), screen px
MARGIN = 3                                                       # screen px kept clear inside the border
ZWORLD = 1920 / W                                                # the whole world on the picture
ZATL = 0.67                                                      # the view from America to Eretz Yisroel
ZCLOSE = 1.5                                                     # a close view (Europe, the United States)
ZEY = 1.35                                                       # the view of Eretz Yisroel (world.py 'ey', 1.4)
ZMAXN = {None: 2.2, 'BRITISH MANDATE': 6.0, 'ISRAEL': 6.0}                        # a name that fits only closer than this: not named
def box_wh(lines, size, ls):
    w = max(F.getlength(t) * size / 100 + ls * (len(t) - 1) for t in lines)
    h = size * (0.72 + 1.3 * (len(lines) - 1))                     # (capitals: 0.72 em; two lines 1.3 em apart)
    return w, h
def splits(t):
    ws = t.split(' ')
    out = [[t]]
    if len(ws) > 1:
        best = min(range(1, len(ws)), key=lambda k: abs(len(' '.join(ws[:k])) - len(' '.join(ws[k:]))))
        out.append([' '.join(ws[:best]), ' '.join(ws[best:])])
    return out
OVER, RX = 0.33, 0
def fit_scale(poly, w, h, m, zmax_n, own=None):
    """the largest scale s at which a w x h box (and m all round) fits inside poly near its middle: the name at zoom 1/s. With
    'own' (the country) poly is where the name may stand (the country and the sea beside it): the box then also covers own
    for at least a third of it, around own's middle"""
    pp = prep(poly); base_ = own if own is not None else poly; c = polylabel(base_, tolerance=1.0)
    # (the middle to the eye, the centroid, where it is well inside: polylabel alone put WEST GERMANY down in Bavaria's bulge)
    ce = base_.centroid
    if base_.contains(ce) and base_.exterior.distance(ce) >= 0.4 * base_.exterior.distance(c): c = ce
    def fits(s):
        bw, bh = (w + 2 * m) * s / 2, (h + 2 * m) * s / 2
        # (the middle first, then spots around it, never more than about a third of the country's size away)
        R = 0.3 * math.sqrt(base_.area) + (bh if own is not None else 0) + RX; st = max(bh / 2, 1.0)
        for r in [0] + [st * k for k in range(1, 24) if st * k <= R]:
            for a in ([0] if r == 0 else np.linspace(0, 2 * math.pi, 16, endpoint=False)):
                x, y = c.x + r * math.cos(a), c.y + r * math.sin(a); b = sbox(x - bw, y - bh, x + bw, y + bh)
                if pp.contains(b) and (own is None or b.intersection(own).area >= OVER * b.area): return (x, y)
        return None
    lo, hi = 0.0, 1.0 / 0.05
    if not fits(1 / zmax_n): return None, None
    lo = 1 / zmax_n
    for _ in range(16):
        mid = (lo + hi) / 2
        if fits(mid): lo = mid
        else: hi = mid
    return lo, fits(lo)
SEA = 16                                                         # screen px of sea beside its coast a name may stand over
# (ERETZ YISROEL, far too narrow for its name at any but the closest zoom: over the sea off its coast, touching its land)
SEA_N = {'BRITISH MANDATE': (300, 0.04, 160), 'ISRAEL': (300, 0.04, 160)}       # (sea px, least share over its land, how far from its middle, map px)
def sea_room(t, v):
    """where the name may stand at ZATL when it does not fit inside its country there: the country and the sea within SEA px of
    it, not another country's land (UNITED KINGDOM over Britain and a little of the sea round it, never over Ireland or France)"""
    g = v[2]; big = max(getattr(g, 'geoms', [g]), key=lambda q: q.area); reach = big.buffer(SEA_N.get(t, (SEA,))[0] / ZATL)
    # (the West Bank and Gaza are no other country's land for ERETZ YISROEL's name: there is no Palestine)
    also = {'Gaza', 'West Bank'} if t in ('BRITISH MANDATE', 'ISRAEL') else set()
    others = [q for n, (h, q) in DAYU[v[0]].items() if display(n) != t and n not in also and q.envelope.intersects(reach.envelope)]
    room = reach.difference(unary_union(others).buffer(MARGIN / ZATL)) if others else reach
    return big, room
# each name's shapes over time
ver = {}                    # text -> list of [day index from, day index until, geometry]
for i, u in enumerate(DAYU):
    by = {}
    for n, (h, g) in u.items():
        t = display(n)
        if t == 'DENMARK': g = unary_union([q for q in getattr(g, 'geoms', [g]) if q.centroid.x > W / 2 - 400])   # (not Greenland)
        if t: by.setdefault(t, []).append((h, g))
    for t, hs in by.items():
        key = tuple(sorted(h for h, _ in hs)); g = unary_union([g for _, g in hs]) if len(hs) > 1 else hs[0][1]
        L = ver.setdefault(t, [])
        if L and L[-1][1] == i and L[-1][3] == key: L[-1][1] = i + 1
        else: L.append([i, i + 1, g, key])
LAB = []
for t, vs in ver.items():
    globals()['OVER'], globals()['RX'] = 0.33, 0
    # one size for the name all its life: the one that fits in all its shapes at the furthest-out zoom
    # (the biggest type that fits at the whole world's zoom; else the biggest that fits at the zoom of the view from America to
    #  Eretz Yisroel (ZATL), the name coming in as the camera goes in that far; else the biggest that fits at a close view
    #  (ZCLOSE); one line before two)
    zmax_n = ZMAXN.get(t, ZMAXN[None])
    opts = []
    for size, ls in STYLES:
        for lines in splits(t):
            w, h = box_wh(lines, size, ls); zs = []
            for v in vs:
                g = v[2]; big = max(getattr(g, 'geoms', [g]), key=lambda q: q.area)
                s, _ = fit_scale(big, w, h, MARGIN, zmax_n); zs.append(1 / s if s else math.inf)
            opts.append((max(zs), size, ls, lines))
    best = None; room = None
    for zl in (ZWORLD, ZATL):
        ok = [o for o in opts if o[0] * 1.04 <= zl]
        if ok: best = max(ok, key=lambda o: (o[1], -len(o[3]))); break
    if best is None:
        # (too small for its name inside it at ZATL: over the sea beside it, if that is free of other countries; an island country)
        rooms = [sea_room(t, v) for v in vs]; ok = []; globals()['OVER'] = SEA_N.get(t, (None, 0.33, 0))[1]; globals()['RX'] = SEA_N.get(t, (None, 0.33, 0))[2]
        for size, ls in STYLES:
            for lines in splits(t):
                w, h = box_wh(lines, size, ls); zs = []
                for big, rm in rooms:
                    s_, _ = fit_scale(rm, w, h, MARGIN, zmax_n, own=big); zs.append(1 / s_ if s_ else math.inf)
                ok.append((max(zs), size, ls, lines))
        # (at the view from America to Eretz Yisroel if it can; else, ISRAEL and the BRITISH MANDATE, at the close view of Eretz
        #  Yisroel (ZEY): the owner, Dec 19, on ISRAEL never named)
        for zl in ((ZATL, ZEY) if t in ('ISRAEL', 'BRITISH MANDATE') else (ZATL,)):
            ok_ = [o for o in ok if o[0] <= zl]
            if ok_: break
        ok = ok_
        if ok: best = max(ok, key=lambda o: (o[1], -len(o[3]))); room = rooms
        else: globals()['OVER'], globals()['RX'] = 0.33, 0
    if best is None:
        for zl in (ZCLOSE, zmax_n):
            ok = [o for o in opts if o[0] <= zl]
            if ok: best = max(ok, key=lambda o: (o[1], -len(o[3]))); break
    if best is None: print(f'  {t!r:28} not named (fits only closer than {zmax_n})', file=sys.stderr); continue
    z, size, ls, lines = best
    text = '\n'.join(lines)
    pts = []
    for iv, v in enumerate(vs):
        g = v[2]; big = max(getattr(g, 'geoms', [g]), key=lambda q: q.area)
        w, h = box_wh(lines, size, ls)
        s, at = fit_scale(room[iv][1], w, h, MARGIN, zmax_n, own=room[iv][0]) if room else fit_scale(big, w, h, MARGIN, zmax_n)
        if at is None: at = (polylabel(big, 1.0).x, polylabel(big, 1.0).y)
        pts.append((v[0], v[1], at))
    lo, la = lonlat(*pts[0][2]); moves = []
    for a, b, at in pts[1:]:
        px0 = pxa([[lo, la]])[0] if not moves else pxa([[moves[-1][1], moves[-1][2]]])[0]
        if math.hypot(at[0] - px0[0], at[1] - px0[1]) > 4: ml, mla = lonlat(*at); moves.append((DAYS[a] + 'T00:00', round(ml, 3), round(mla, 3)))
    until = DAYS[vs[-1][1]] + 'T00:00' if vs[-1][1] < len(DAYS) else None
    LAB.append([text, round(lo, 3), round(la, 3), DAYS[vs[0][0]] + 'T00:00', moves, until,
                {'size': size, 'ls': ls, 'zmin': round(z * 1.04, 3) if z > ZWORLD else 0}])
    print(f'  {text!r:28} {size}px {"%.2f" % z if z > ZWORLD else "all zooms"}{" (over the sea beside it)" if room else ""} {DAYS[vs[0][0]]}..{until or ""}', file=sys.stderr)
json.dump({'tint': TINT, 'labels': LAB}, open(f'out/{NAME}_world.json', 'w'), ensure_ascii=False, indent=0)
print(f'{len(LAB)} names', file=sys.stderr)
