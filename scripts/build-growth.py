#!/usr/bin/env python3
"""Builds the data of web/growth.html, the growth of Chabad year by year:

  web/data/growth.json        the US and Canada (growth.html)
  web/data/growth-world.json  the whole world (growth.html?scope=world)

The dots: every blue dot of the main map (web/data/centers.geojson) with a founding year in data/founding-years.json;
a dot appears in the earliest year of its listings. Left out, as in the founding-years counts
(work/founding-years/progress.py): mushrooms, mikvahs, the Crown Heights listings not researched, and the dots with no
year yet (owner, Nov 12: "the 16 don't show up for now at all").

When a state, province or country is reached (owner, Dec 23: "states not being shaded when the first shliach came"): the
first of its marks, not only its first center listed today: the history's flagships and first places
(data/shetach-history.json: Nashville's Sherith Israel 1949, Chicago's Anshei Lubavitch 1942), the history records of
shluchim, yeshivas and schools (data/history-records.json, those shown as dots: Chicago's yeshiva of Dec 1940, the
Achei Tmimim of the 1940s), the year the roll call of the Kinus gives a country (web/data/roll-call.json) and the
Rebbeim's seats (data/history-lives.json). 'first' in each file: the earliest of those per region; the page takes the
earlier of it and its first dot.

The world file also has the history's places that are there for a while (`show: dot` in data/history-records.json),
each from its start to its end, so they appear and disappear (the Morocco schools; owner, Dec 11: "obviously the network
needs to be shown in some sort of way"), with the record that ran each (`sentByRecord`) for the network's lines; and
where each Rebbe sat. Its shapes are web/data/growth-world-geo.json (scripts/build-growth-geo.mjs).
Run from the repository root:  python3 -I scripts/build-growth.py
"""
import json, math, os, re, sys

ROOT = os.getcwd()
CENTERS = os.path.join(ROOT, 'web/data/centers.geojson')
YEARS = os.path.join(ROOT, 'data/founding-years.json')
SHAPES = os.path.join(ROOT, 'data/world-all.json')
RECORDS = os.path.join(ROOT, 'data/history-records.json')
HIST = os.path.join(ROOT, 'data/shetach-history.json')
LIVES = os.path.join(ROOT, 'data/history-lives.json')
CARDS = os.path.join(ROOT, 'data/history-cards.json')
ROLL = os.path.join(ROOT, 'web/data/roll-call.json')
OUT = os.path.join(ROOT, 'web/data/growth.json')
OUT_WORLD = os.path.join(ROOT, 'web/data/growth-world.json')
TODAY_GEO = os.path.join(ROOT, 'web/data/growth-world-geo.json')
PAST_GEO = os.path.join(ROOT, 'web/data/growth-world-past.json')
PAST_NAMES = os.path.join(ROOT, 'data/growth-past-names.json')
# the countries year by year (scripts/build-growth-past.py) until today's map, which takes over on the last change: the
# day Russia signed the annexation decrees for Donetsk, Luhansk, Zaporizhzhia and Kherson (owner, Dec 23: "you have to
# factor in when the Ukraine situation happened, so the year that Russia signed the annexation decrees"); and on today's
# map, the days Israel took the ground it holds in Lebanon (its ground operation) and Syria (the buffer zone)
PAST_END = '2022-09-30'
HELD_FROM = {'HELD-LBN': '2024-10-01', 'HELD-SYR': '2024-12-08'}
PAST_NEAR = 0.3
# (CShapes' borders are a few km off here and there: from the end of the Soviet Union, when the borders were today's but
# for Crimea and the decrees, a place within this many degrees of a border is in the country it is in today: Liadi in
# Belarus, not Russia)
PAST_BORDER = 0.08
PAST_TODAY_FROM = '1991-01-01'
# a place CShapes puts on the wrong side of a border then: its id, the country it is not in (Gleditsch-Ward code), the
# one it is in
PAST_SIDE = {
    # (Kublichy was on the Soviet side of the 1921 border: the Soviet census of 1926 counted its Jews, 546)
    'vey-ysh093': (290, 365),
}  # degrees: a point on a coast the past's outline misses takes the unit nearest it
CONF = {'high': 'h', 'medium': 'm', 'low': 'l'}
START_US = 1940  # the US page's first year (the Frierdiker Rebbe came to America); its older dots show from it

# A listing whose year is a congregation's own founding, from before Chabad came to its country (it joined Chabad later):
# on the map from the year of the country's first other mark, and never its first (the world page starts in 1890).
JOINED_LATER = {
    '5680747': "Mahané Israel, Yerres: 1884 is the shul's own year, 'a shul that later joined Chabad' (its note in "
               "data/founding-years.json); France's first shliach came after the war",
    '1418905': "Anshei Lubavitch, Fair Lawn: 1909 is the congregation's founding in Paterson; 'when it came under a Chabad "
               "rabbi is not found' (its note); the Neuborts were appointed shluchim to Fair Lawn in 2011",
}

# History records shown as dots that are not a place a shliach was sent to (his arrest, prison, exile, an escape, a
# visit): left off the map and out of the regions' first years
NOT_A_PLACE = {
    'vey-shluchim-7': 'his arrest and three years of exile',
    'vey-shluchim-13': 'his arrest, and exile to Poltava',
    'vey-shluchim-20': 'his escape from Kutaisi through Batumi',
    'vey-shluchim-25': "a stay with the Frierdiker Rebbe in Kislovodsk (looking for a shochet)",
    'vey-shluchim-41': 'his arrest in Ovruch',
    'vey-shluchim-42': 'prison in Kharkiv',
    'vey-shluchim-44': 'exile in Siberia',
    'vey-shluchim-47': 'his arrest, and exile to Kotlas',
    # (owner, Dec 23, of #5: "חזרה דרך קראסנאיע לאורשה ולוויטבסק that's a like shliach or whatever??": veyadata's route of
    # the Frierdiker Rebbe's shluchim is captions of each man's story; only where he was placed is a place here)
    'vey-shluchim-1': "Reb Eli' Ever's journey of 5681, a few weeks: its start in Haradok",
    'vey-shluchim-2': "Reb Eli' Ever's journey of 5681: Vitebsk",
    'vey-shluchim-3': "Reb Eli' Ever's journey of 5681: Liozna, Rudnya, a Sunday in Lubavitch",
    'vey-shluchim-4': "Reb Eli' Ever's journey of 5681: Smolensk",
    'vey-shluchim-5': "Reb Eli' Ever's journey of 5681: the way back through Krasnoye to Orsha and Vitebsk (its end a placeholder, his death)",
    'vey-shluchim-26': 'a stop in Rostov at the shochet Vilshansky',
    'vey-shluchim-27': 'travels under another name through Novorossiysk, Stavropol, Armavir, Maykop and more',
    'vey-shluchim-28': 'his leaving Batumi for Kharkiv (its end a placeholder, his death)',
    'vey-shluchim-35': 'five months going round the colonies of Crimea',
    'vey-shluchim-40': 'a visit to Rabbi Kipnis in Korosten',
    'vey-shluchim-52': 'a farbrengen with the students in Montreal: an event, not a posting (its end a placeholder, his death)',
}

MONTHS = {m: i + 1 for i, m in enumerate(['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'])}


def iso_date(s):
    """A founding date as 'YYYY-MM' or 'YYYY-MM-DD' for the page's Hebrew years. Most are already; a few are written out
    ('Aug 2007', '10 May 1972', 'Sept 2008 (Elul 5768)'): those with a month are read, the vaguer ones ('end of 2016') left
    out, so the year alone counts."""
    s = str(s or '').strip()
    if re.match(r'^\d{4}(-\d{2}){0,2}$', s):
        return s if len(s) > 4 else ''
    m = re.match(r'^(?:(\d{1,2})\s+)?([A-Za-z]{3,9})\.?\s+(\d{4})\b', s)
    if m and m.group(2)[:3].lower() in MONTHS:
        mo = MONTHS[m.group(2)[:3].lower()]
        return f'{m.group(3)}-{mo:02d}' + (f'-{int(m.group(1)):02d}' if m.group(1) else '')
    return ''


def hebrew_year(e):
    """The Hebrew year of the founding where the source gives one ('hebrewYear', e.g. 5760 for תש"ס; owner, Nov 15: "log
    Hebrew year in data as well if that's what the source said"), else 0. Its 'year' is the Hebrew year less 3760 (most
    of 5760 was in 2000), so the page's Hebrew years show the source's own year."""
    h = e.get('hebrewYear')
    if h is None:
        return 0
    if not (isinstance(h, int) and 5600 <= h <= 5900):
        sys.exit(f"bad hebrewYear {h!r} for {e.get('name')}")
    return h


def people(c):
    """Its personnel as the main map has them (chabad.org's listing): [title, first name, last name, position, flags], flags
    'd' director, 'x' deceased, 'h' HY"D (owner, Nov 12: "WHY ISNT THERE PERSONELL WHERE AVAILABLE")."""
    out = []
    for q in c.get('personnel') or []:
        flags = ('d' if q.get('isDirector') else '') + ('x' if q.get('isDeceased') else '') + ('h' if q.get('hyd') else '')
        out.append([q.get('title') or '', q.get('firstName') or '', q.get('lastName') or '', q.get('position') or '', flags])
    return out


def is_mikvah(c):
    return (c.get('type') or '').lower().startswith('mik') or 'mikv' in (c.get('name') or '').lower()


def year_of(iso):
    return int(str(iso)[:4]) if iso and re.match(r'^\d{4}', str(iso)) else None


def km(lon1, lat1, lon2, lat2):
    p = math.pi / 180
    a = math.sin((lat2 - lat1) * p / 2) ** 2 + math.cos(lat1 * p) * math.cos(lat2 * p) * math.sin((lon2 - lon1) * p / 2) ** 2
    return 12742 * math.asin(math.sqrt(a))


# ---------- where a point is: its state (the US and Canada) or country, by the main map's world (data/world-all.json) ----------
class Shapes:
    def __init__(self, path):
        t = json.load(open(path, encoding='utf-8'))
        (kx, ky), (dx, dy) = t['transform']['scale'], t['transform']['translate']
        arcs = []
        for a in t['arcs']:
            x = y = 0
            pts = []
            for p in a:
                x += p[0]; y += p[1]
                pts.append((x * kx + dx, y * ky + dy))
            arcs.append(pts)

        def ring(r):
            pts = []
            for i in r:
                a = arcs[i] if i >= 0 else arcs[~i][::-1]
                pts.extend(a if not pts else a[1:])
            return pts
        self.polys = []
        for g in t['objects']['areas']['geometries']:
            if g['type'] not in ('Polygon', 'MultiPolygon'):
                continue
            p = g['properties']
            # (occupied Ukraine is Russia's, as on the main map's Countries map: `as`)
            key = p['state'] if p.get('country') in ('US', 'CA') else (p.get('as') or p.get('country'))
            for poly in (g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']]):
                rings = [ring(r) for r in poly]
                xs, ys = [q[0] for q in rings[0]], [q[1] for q in rings[0]]
                self.polys.append((key, rings, (min(xs), min(ys), max(xs), max(ys))))

    @staticmethod
    def inside(x, y, ring):
        c, j = False, len(ring) - 1
        for i in range(len(ring)):
            x1, y1 = ring[i]
            x2, y2 = ring[j]
            if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
                c = not c
            j = i
        return c

    def at(self, lon, lat):
        for key, rings, (a, b, c, d) in self.polys:
            if a <= lon <= c and b <= lat <= d and self.inside(lon, lat, rings[0]) and not any(self.inside(lon, lat, h) for h in rings[1:]):
                return key
        return None

    def region(self, lon, lat):
        """The state or country; a point on a coast the outline misses takes the land nearest it (up to ~50 km)."""
        k, step = self.at(lon, lat), 0.02
        while k is None and step < 0.6:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
                k = self.at(lon + dx * step, lat + dy * step)
                if k:
                    break
            step *= 2
        return k


# ---------- Hebrew dates of the history records that have only those ('fromHe': 'כ"ב סיון תש"ב') ----------
HEB = {'א': 1, 'ב': 2, 'ג': 3, 'ד': 4, 'ה': 5, 'ו': 6, 'ז': 7, 'ח': 8, 'ט': 9, 'י': 10, 'כ': 20, 'ך': 20, 'ל': 30, 'מ': 40,
       'ם': 40, 'נ': 50, 'ן': 50, 'ס': 60, 'ע': 70, 'פ': 80, 'ף': 80, 'צ': 90, 'ץ': 90, 'ק': 100, 'ר': 200, 'ש': 300, 'ת': 400}
# (a month, or the season a source names, and how its Gregorian year stands to the Hebrew year less 3760)
HMONTH = [('מנחם אב', 8, 0), ('מרחשון', 11, -1), ('חשון', 11, -1), ('תשרי', 10, -1), ('כסלו', 12, -1), ('טבת', 1, 0),
          ('שבט', 2, 0), ('אדר', 3, 0), ('ניסן', 4, 0), ('אייר', 5, 0), ('סיוון', 6, 0), ('סיון', 6, 0), ('תמוז', 7, 0),
          ('אב', 8, 0), ('אלול', 9, 0), ('אחרי סוכות', 10, -1), ('תחילת', 10, -1), ('אחרי שבועות', 6, 0),
          ('אמצע קיץ', 7, 0), ('חורף', 1, 0)]
YEAR_TOKEN = re.compile(r'(?<![א-ת])([א-ת]{1,3}["״][א-ת])(?![א-ת])')


def heb_years(s):
    """The Hebrew years written in a text (5600-5999), with where each stands."""
    out = []
    for m in YEAR_TOKEN.finditer(s or ''):
        v = sum(HEB.get(ch, 0) for ch in m.group(1))
        if 600 <= v <= 999:
            out.append((5000 + v, m.start()))
    return out


def from_hebrew(s):
    """'כ"ב סיון תש"ב' -> ('1942-06', 5702); a year alone -> ('1908', 5668)."""
    ys = heb_years(s)
    if not ys:
        return None, 0
    h, at = ys[0]
    before = s[:at]
    best = None
    for name, mo, off in HMONTH:
        for m in re.finditer(rf'(?<![א-ת]){name}(?![א-ת])', before):
            if best is None or m.start() > best[0]:
                best = (m.start(), mo, off)
    if not best:
        return str(h - 3760), h
    return f'{h - 3760 + best[2]}-{best[1]:02d}', h


def title_end(title):
    """The end of a range of Hebrew years in a title ('(תרס"א–תרס"ב)'), where a record has no end of its own."""
    m = re.search(r'([א-ת]{1,3}["״][א-ת])\s*[–-]\s*([א-ת]{1,3}["״][א-ת])', title or '')
    if not m:
        return None, 0
    v = sum(HEB.get(ch, 0) for ch in m.group(2))
    return (str(5000 + v - 3760), 5000 + v) if 600 <= v <= 999 else (None, 0)


# ---------- the dots ----------
def dots_of(geo, fy, keep, region_of):
    """Each kept dot of the main map with a year: [lon, lat, year, conf, region, piece, listing indexes, date, piece id,
    Hebrew year, appears-after date, joined later], and its listings."""
    listings, dots, hidden = [], [], 0
    for f in geo['features']:
        p = f['properties']
        if not keep(p):
            continue
        piece = (p.get('piece') or ':none').split(':')[-1]
        cs = [c for c in p.get('centers') or [] if not c.get('mushroom') and not c.get('formerly') and not is_mikvah(c)
              and not (piece == 'crown-heights' and str(c['id']) not in fy)]
        if not cs:
            continue
        rows = []
        for c in cs:
            e = fy.get(str(c['id'])) or {}
            y = e.get('year')
            rows.append((y if y else 9999, str(c['id']), c, e))
        rows.sort(key=lambda r: (r[0], r[2].get('name') or ''))
        if rows[0][0] == 9999:
            hidden += 1
            continue
        year, cid0, _, e0 = rows[0]
        idx = []
        for y, cid, c, e in rows:
            idx.append(len(listings))
            # (no sources on the page: owner, Nov 12, "absolutely not a link to the data source")
            listings.append([cid, c.get('name') or '', c.get('type') or '', c.get('city') or '',
                             e.get('year') or None, CONF.get(e.get('confidence'), ''), iso_date(e.get('date')), people(c),
                             # (who founded or ran it, as the founding sources name them: work/founding-years/add_people.py)
                             [[q.get('name') or '', q.get('role') or '', str(q.get('from') or ''), str(q.get('seen') or ''), str(q.get('to') or '')] for q in e.get('people') or []],
                             # (the Hebrew year where the source gives one: the page's Hebrew years count it there, owner, Nov 15)
                             hebrew_year(e)])
        lon, lat = f['geometry']['coordinates'][:2]
        # (its date where one is known, 'YYYY-MM' or 'YYYY-MM-DD': the page counts it in the Hebrew year it fell in)
        dots.append([round(lon, 4), round(lat, 4), year, CONF.get(e0.get('confidence'), ''), region_of(p), piece, idx,
                     iso_date(e0.get('date')), p.get('piece') or '', hebrew_year(e0), '', 1 if cid0 in JOINED_LATER else 0])
    dots.sort(key=lambda d: (d[2], d[1]))
    return dots, listings, hidden


# ---------- the history's marks ----------
def flagships(hist):
    """The shetachim's flagships and first places with a place and a start: (sid, start, lon, lat, name, city, kind)."""
    out = []
    for sid, lst in (hist.get('flagships') or {}).items():
        for f in lst:
            b = f.get('fromBound') or {}
            start = f.get('from') or b.get('by') or b.get('after')
            if f.get('lon') is None or not start:
                continue
            out.append((sid, str(start), f['lon'], f['lat'], f.get('name') or f.get('where') or '', f.get('city') or '', f.get('kind') or ''))
    return out


def history(records, shapes):
    """The history's places that are there for a while, each a mark from its start to its end (or, with no end known,
    for a few years: the page fades it). Unplaced ones (no point) are kept for their network's counts."""
    by_id = {r['id']: r for r in records}
    cards = json.load(open(CARDS, encoding='utf-8'))['cards']  # (each's card as written by hand, where there is one)
    out = []
    for r in records:
        if r.get('show') != 'dot' or r['id'] in NOT_A_PLACE:
            continue
        start, sh = (str(r['from']), 0) if r.get('from') else from_hebrew(r.get('fromHe') or '')
        if not start:
            continue
        pl = r.get('place') or {}
        end, eh = (str(r['end']), 0) if r.get('end') else title_end(r.get('title'))
        flags = ('p' if r.get('endIsPlaceholder') else '') + ('o' if r.get('ongoing') else '') + ('' if end or r.get('ongoing') else 'u') + \
                ('r' if pl.get('region') else '') + ('q' if pl.get('lat') is None else '')
        k = r['kind']
        par = by_id.get(r.get('sentByRecord') or '')
        kind = {'shlichus': 's', 'yeshiva': 'y', 'org': 'o', 'community': 'c', 'network': 'w'}.get(k) or \
            ('n' if k == 'institution' and not r.get('sentBy') and par and par.get('kind') == 'network' else 'i')
        lon, lat = pl.get('lon'), pl.get('lat')
        reg = shapes.region(lon, lat) if lat is not None else None
        out.append({'id': r['id'], 'lon': lon, 'lat': lat, 's': start, 'sh': sh, 'e': end or '', 'eh': eh, 'ea': str(r.get('endAfter') or ''),
                    # (less a note of the research's own: '(closed; when, from the Joint's files, is in endHow)')
                    'f': flags, 'k': kind, 't': re.sub(r'\s*\([^()]*endHow[^()]*\)', '', r.get('title') or ''), 'w': r.get('who') or [], 'sb': r.get('sentBy') or '',
                    'p': r.get('sentByRecord') or '', 'pl': pl.get('label') or pl.get('name') or '', 'plh': pl.get('name_he') or '',
                    'n': r.get('network') or '', 'r': reg, 'v': 1 if str(r.get('via') or '').startswith('veyadata') else 0,
                    'c': cards.get(r['id']) or 0})
    ids = {m['id']: m for m in out}
    for m in out:  # (no point: its network's country)
        if m['r'] is None and m['p'] in ids:
            m['r'] = ids[m['p']]['r']
    return out


# a seat on a border, its country by hand: Liadi is in Belarus, on the Mereya, the border with Russia, and the map's
# border runs west of veyadata's point for it
SEAT_REGION = {'Liadi': 'BLR'}


def seats(lives, shapes):
    """Where each Rebbe sat while he led: (from, to, name, name in Hebrew, lon, lat, who, region)."""
    out = []
    for r in lives['lives']:
        lead, died = (r.get('leader') or {}).get('start'), (r.get('died') or {}).get('date')
        if not lead:
            continue
        for s in r.get('seats') or []:
            a, b = max(str(s['from']), lead), min(str(s.get('to') or died or '9999'), died or '9999')
            if a >= b:
                continue
            pl = s['place']
            name = pl.get('label') or ('770 Eastern Parkway' if '770' in (pl.get('name') or '') else pl.get('name'))
            out.append([a, '' if r['id'] == 'the-rebbe' else b, name, pl.get('name_he') or '', pl['lon'], pl['lat'], r['id'], SEAT_REGION.get(name) or shapes.region(pl['lon'], pl['lat'])])
    out.sort()
    return out


def joined_later(dots, firsts):
    """A listing that joined Chabad later (JOINED_LATER) appears with its region's first other mark or center: its
    date in d[10]; it is never its region's first."""
    for d in dots:
        if d[11]:
            other = min([str(x[2]) for x in dots if x[4] == d[4] and not x[11]] + ([firsts[d[4]][0]] if d[4] in firsts else []), default='')
            d[10] = other if other and year_of(other) > d[2] else ''


def earliest(firsts, region, iso, heb, kind, ref, label):
    if region and iso and (region not in firsts or iso < firsts[region][0]):
        firsts[region] = [iso, heb, kind, ref, label]


HISTORY_KEYS = ['id', 'lon', 'lat', 's', 'sh', 'e', 'eh', 'ea', 'f', 'k', 't', 'w', 'sb', 'p', 'pl', 'plh', 'n', 'r', 'hd', 'hf', 'v', 'c']


def marks_for(marks, dots, flags):
    """The history's marks as rows of HISTORY_KEYS; 'hd': the dot (its index) a mark is drawn as, where it is at a
    center already there or founded with it (within 1.5 km and by two years after it, or 15 km and two years either
    way), and 'hf' the date of the flagship of the history that marks it (15 km, two years), from which it is that
    flagship: not drawn twice."""
    rows = []
    for m in marks:
        m = dict(m, hd=-1, hf='')
        if m['lat'] is not None:
            y0, best = year_of(m['s']), None
            for i, d in enumerate(dots):
                dist = km(m['lon'], m['lat'], d[0], d[1])
                if (dist < 1.5 and d[2] <= y0 + 2) or (dist < 15 and abs(d[2] - y0) <= 2):
                    if best is None or d[2] < dots[best][2]:
                        best = i
            if best is not None:
                m['hd'] = best
            near = [start for sid, start, lon, lat, n, c, k in flags if km(m['lon'], m['lat'], lon, lat) < 15 and abs(year_of(start) - y0) <= 2]
            if near:
                m['hf'] = min(near)
        rows.append([m[k] for k in HISTORY_KEYS])
    return rows


def topo_shapes(path, obj):
    """A TopoJSON object's geometries as (properties, shapely geometry)."""
    from shapely.geometry import Polygon, MultiPolygon
    t = json.load(open(path, encoding='utf-8'))
    tr, arcs = t.get('transform'), []
    for a in t['arcs']:
        x = y = 0
        pts = []
        for p in a:
            x += p[0]; y += p[1]
            pts.append((x * tr['scale'][0] + tr['translate'][0], y * tr['scale'][1] + tr['translate'][1]))
        arcs.append(pts)

    def ring(r):
        out = []
        for i in r:
            a = arcs[i] if i >= 0 else arcs[~i][::-1]
            out.extend(a if not out else a[1:])
        return out
    out = []
    for g in t['objects'][obj]['geometries']:
        if g['type'] == 'Polygon':
            s = Polygon(ring(g['arcs'][0]), [ring(r) for r in g['arcs'][1:]])
        elif g['type'] == 'MultiPolygon':
            s = MultiPolygon([Polygon(ring(p[0]), [ring(r) for r in p[1:]]) for p in g['arcs']])
        else:
            s = None
        out.append((g.get('properties') or {}, s.buffer(0) if s is not None else None))
    return out


def past_units(dots, flags, marks, seat, roll, shapes):
    """What reached each of the past's countries (web/data/growth-world-past.json, in its order), as 'first' does today's:
    [the dots in it (all of them, those that joined later too), the dots of an area drawn as it was until a day, Hong
    Kong's in China, each [dot, that day], its first mark that is not a dot ([date, Hebrew year, kind, its id, its name],
    or 0)]. A point in it; one on a coast its outline misses, in each span of years the unit nearest it then (PAST_NEAR).
    Today's areas drawn as they are (Monaco, Greenland...) and the US's and Canada's are their own, as today."""
    import datetime
    from shapely.geometry import Point
    from shapely.prepared import prep
    from shapely.strtree import STRtree
    units = topo_shapes(PAST_GEO, 'past')
    old = {g['properties']['r']: g['properties']['old'] for g in json.load(open(TODAY_GEO, encoding='utf-8'))['objects']['regions']['geometries'] if g['properties'].get('old')}
    geoms = [g for p, g in units]
    tree, preps = STRtree(geoms), [prep(g) for g in geoms]
    span = [(p['a'], p.get('b') or '9999-12-31') for p, g in units]
    gw = [p['g'] for p, g in units]
    g_of = {p['iso']: p['g'] for p, g in units if p.get('iso') and not p.get('b') and p['g']}
    after = lambda d: (datetime.date.fromisoformat(d) + datetime.timedelta(days=1)).isoformat()

    def side(i, pt, r, ref, dist):
        # the unit it is in, or the one across the border it is in instead
        if ref in PAST_SIDE and gw[i] == PAST_SIDE[ref][0]:
            j = [j for j in dist if gw[j] == PAST_SIDE[ref][1] and span[j][0] <= span[i][1] and span[i][0] <= span[j][1]]
            return j or [i]
        g = g_of.get(r)
        if g and gw[i] != g and span[i][0] >= PAST_TODAY_FROM:
            for j in dist:
                if gw[j] == g and dist[j] <= PAST_BORDER and span[j][0] <= span[i][0] and span[i][1] <= span[j][1] \
                        and geoms[i].boundary.intersection(geoms[j].buffer(0.005)).distance(pt) <= PAST_BORDER:
                    return [j]
        return [i]

    def where(lon, lat, r, ref=None):
        if lon is None or not r or r[:3] in ('US-', 'CA-') or old.get(r) == 1:
            return []
        pt = Point(lon, lat)
        dist = {}
        for i in tree.query(pt.buffer(PAST_NEAR)):
            d = 0 if preps[i].contains(pt) else geoms[i].distance(pt)
            if d <= PAST_NEAR:
                dist[int(i)] = d
        # (in a unit, it is that unit's; on no unit's land at any time, it is the nearest's; land that is no unit's for
        # a while, between two of CShapes' units, is no one's then)
        inside = [i for i in dist if dist[i] == 0]
        if inside:
            return sorted({j for i in inside for j in side(i, pt, r, ref, dist)})
        edges = sorted({span[i][0] for i in dist} | {after(span[i][1]) for i in dist if span[i][1] < '9999'})
        out = set()
        for t in edges:
            alive = [i for i in dist if span[i][0] <= t <= span[i][1]]
            if alive:
                out.add(min(alive, key=lambda i: (dist[i], i)))
        return sorted(out)

    rows = [[[], [], 0] for _ in units]
    for i, d in enumerate(dots):
        until = old.get(d[4]) if isinstance(old.get(d[4]), str) else None
        for u in where(d[0], d[1], d[4]):
            (rows[u][1].append([i, until]) if until else rows[u][0].append(i))
    first = {}

    def add(lon, lat, r, iso, heb, kind, ref, label, id=None):
        until = old.get(r)
        if isinstance(until, str) and iso < until:
            iso, heb = until, 0
        for u in where(lon, lat, r, id):
            if iso <= span[u][1]:  # (not what came after it was gone: Potsdam's of 1996 is not East Germany's)
                earliest(first, u, iso, heb, kind, ref, label)
    for sid, start, lon, lat, name, city, kind in flags:
        add(lon, lat, shapes.region(lon, lat), start, 0, 'f', sid, ', '.join(x for x in (name, city) if x))
    for m in sorted(marks, key=lambda m: m['k'] != 's'):
        add(m['lon'], m['lat'], m['r'], m['s'], m['sh'], 'h', m['id'], m['pl'], m['id'])
    for a, b, name, nhe, lon, lat, who, reg in seat:
        add(lon, lat, reg, a, 0, 'b', who, name)
    for c, since, name in roll:
        at = min((d for d in dots if d[4] == c and not d[11]), key=lambda d: d[2], default=None)
        if at:
            add(at[0], at[1], c, since, 0, 'r', '', name)
    for u, f in first.items():
        rows[u][2] = f
    return rows


def main():
    geo = json.load(open(CENTERS, encoding='utf-8'))
    fy = json.load(open(YEARS, encoding='utf-8'))['centers']
    hist = json.load(open(HIST, encoding='utf-8'))
    records = json.load(open(RECORDS, encoding='utf-8'))['records']
    shapes = Shapes(SHAPES)
    marks = history(records, shapes)
    flags = flagships(hist)
    usca = lambda r: bool(r) and r[:3] in ('US-', 'CA-')

    # ---------- the US and Canada ----------
    dots, listings, hidden = dots_of(geo, fy, lambda p: p.get('country') in ('US', 'CA'), lambda p: p.get('region') or '')
    # (what came before a state's first center: its first flagship or first place, or a record of the history there)
    first = {}
    for sid, start, lon, lat, name, city, kind in flags:
        reg = shapes.region(lon, lat)
        if usca(reg):
            earliest(first, reg, start, 0, 'f', sid, ', '.join(x for x in (name, city) if x))
    us_marks = [m for m in marks if usca(m['r'])]
    for m in sorted(us_marks, key=lambda m: m['k'] != 's'):  # (on a tie, the shliach is the first)
        earliest(first, m['r'], m['s'], m['sh'], 'h', m['id'], m['pl'])
    joined_later(dots, first)
    by_dot = {}
    for d in dots:
        y = year_of(d[10]) if d[10] else d[2]
        if d[4] and not d[11] and (d[4] not in by_dot or y < by_dot[d[4]]):
            by_dot[d[4]] = y
    out = {'about': 'Built by scripts/build-growth.py from web/data/centers.geojson and data/founding-years.json (dots, '
                    'listings); first: each state\'s or province\'s first mark that is not a dot (data/shetach-history.json\'s '
                    'flagships, data/history-records.json), [date, Hebrew year, kind (f flagship, h history), its id, its '
                    'name]; history: data/history-records.json (credit veyadata.org for its records), rows of historyKeys.',
           'dots': dots, 'listings': listings, 'first': dict(sorted(first.items())), 'historyKeys': HISTORY_KEYS, 'peopleHe': json.load(open(CARDS, encoding='utf-8'))['people'],
           'history': marks_for(us_marks, dots, flags), 'seats': []}
    with open(OUT, 'w', encoding='utf-8') as fh:
        json.dump(out, fh, ensure_ascii=False, separators=(',', ':'))
    earlier = sorted((r, by_dot.get(r), v[0][:4], v[4]) for r, v in first.items() if r not in by_dot or year_of(v[0]) < by_dot[r])
    print(f'{len(dots)} dots, {len(listings)} listings, {len(by_dot)} states and provinces with a dot; {hidden} dots with no year '
          f'left out; {len(us_marks)} history places; {os.path.getsize(OUT) // 1024} KB', file=sys.stderr)
    print(f'  reached before their first center: {len(earlier)}: ' + '; '.join(f'{r} {a or "never"} -> {b} ({c})' for r, a, b, c in earlier), file=sys.stderr)

    # ---------- the world ----------
    wkey = lambda p: (p.get('region') or '') if p.get('country') in ('US', 'CA') else (p.get('country') or '')
    wdots, wlist, whidden = dots_of(geo, fy, lambda p: True, wkey)
    firsts = {}
    for sid, start, lon, lat, name, city, kind in flags:
        earliest(firsts, shapes.region(lon, lat), start, 0, 'f', sid, ', '.join(x for x in (name, city) if x))
    for m in sorted(marks, key=lambda m: m['k'] != 's'):  # (on a tie, the shliach: Morocco's is Rabbi Lipsker, 5710)
        earliest(firsts, m['r'], m['s'], m['sh'], 'h', m['id'], m['pl'])
    seat = seats(json.load(open(LIVES, encoding='utf-8')), shapes)
    for a, b, name, nhe, lon, lat, who, reg in seat:
        earliest(firsts, reg, a, 0, 'b', who, name)
    # (the roll call's year a country's shlichus was established: one that names several, China with Hong Kong and
    # Macau, goes to the one whose center is oldest)
    roll = json.load(open(ROLL, encoding='utf-8'))
    rolls = []
    oldest = {}
    for d in wdots:
        if not d[11]:
            oldest[d[4]] = min(oldest.get(d[4], 9999), d[2])
    for e in roll['entries']:
        codes = [c for c in e['codes'] if c not in ('US', 'CA')]
        if e.get('since') and codes:
            c = min(codes, key=lambda c: oldest.get(c, 9999))
            earliest(firsts, c, str(e['since']), 0, 'r', '', e['name'])
            rolls.append((c, str(e['since']), e['name']))
    joined_later(wdots, firsts)
    # (the US's and Canada's pieces, for the shetach each center was in that year: the history's, as on the US page)
    pieces = [g['properties'] for g in json.load(open(os.path.join(ROOT, 'web/data/history-geo.json'), encoding='utf-8'))['objects']['areas']['geometries']]
    wout = {'about': 'Built by scripts/build-growth.py: dots and listings as in growth.json, worldwide; first: each region\'s first '
                     'mark that is not a dot, as in growth.json, with b (a Rebbe\'s seat, data/history-lives.json) and r (the '
                     'Kinus roll call\'s year established, web/data/roll-call.json); history as in growth.json, worldwide; '
                     'seats: where each Rebbe sat while he led [from, to, place, its Hebrew name, lon, lat, who]; pieces: the '
                     'US\'s and Canada\'s pieces (web/data/history-geo.json) for their shetachim by year.',
            'dots': wdots, 'listings': wlist, 'first': dict(sorted(firsts.items())), 'historyKeys': HISTORY_KEYS, 'peopleHe': json.load(open(CARDS, encoding='utf-8'))['people'],
            'history': marks_for(marks, wdots, flags), 'seats': [s[:7] for s in seat], 'pieces': pieces,
            'past': {'end': PAST_END, 'held': HELD_FROM, 'names': json.load(open(PAST_NAMES, encoding='utf-8'))['units'],
                     'rows': past_units(wdots, flags, marks, seat, rolls, shapes)}}
    with open(OUT_WORLD, 'w', encoding='utf-8') as fh:
        json.dump(wout, fh, ensure_ascii=False, separators=(',', ':'))
    rows = [dict(zip(HISTORY_KEYS, h)) for h in wout['history']]
    print(f'world: {len(wdots)} dots, {len(wlist)} listings, {len({d[4] for d in wdots})} regions with dots; {whidden} dots with no '
          f'year left out; {len(rows)} history places ({sum(1 for m in rows if m["lat"] is not None)} with a point, '
          f'{sum(1 for m in rows if m["hf"])} drawn as a flagship, {sum(1 for m in rows if m["hd"] >= 0)} at a center); '
          f'{len(seat)} seats; {len(firsts)} regions with a first that is not a dot; {os.path.getsize(OUT_WORLD) // 1024} KB', file=sys.stderr)
    missing = sorted({m['id'] for m in marks if m['r'] is None})
    if missing:
        print(f'  no region for: {", ".join(missing)}', file=sys.stderr)


if __name__ == '__main__':
    main()
