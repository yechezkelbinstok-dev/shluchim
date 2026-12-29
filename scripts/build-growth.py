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
import collections, json, math, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chassidish_names import chassidish  # (owner, Dec 29: "use chassidish spellings like otvotsk")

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
# (the full-detail file: which country a place was in is found on the real border, not on the page's light lines)
PAST_GEO = os.path.join(ROOT, 'web/data/growth-world-past-hi.json')
PAST_NAMES = os.path.join(ROOT, 'data/growth-past-names.json')
FIRSTS = os.path.join(ROOT, 'data/growth-firsts.json')
CLOSED = os.path.join(ROOT, 'data/growth-closed.json')
SENT = os.path.join(ROOT, 'data/shluchim-sent.json')
# a past country where a country's places of today do not count: Jordan's Judea and Samaria and East Jerusalem, 1948 to
# 1967 (its Gleditsch-Ward code; 663 once it is drawn as part of Jordan), had no Jews: the Old City's were driven out in
# 1948, and its shul of the Tzemach Tzedek stood empty
NOT_THERE = {6631: {'ISR'}, 663: {'ISR'}}
# and a place of today's there is not on the map in those years (owner, Dec 24: "stuff that were in the Old City or East
# Jerusalem should not be existing during the Jordanian rule? Because they clearly didn't exist then. They had to
# evacuate"): data.past.gone, by the past country's own outline. CShapes' line through Jerusalem runs about a km west of
# the real one, so a listing whose place is on Israel's side of the real line is kept here
NOT_THERE_KEEP = {
    '119341': "Yeshivat Torat Emet: its place is today's address, in West Jerusalem",
    '119357': 'Cheder Chabad, at the same address',
}
# the countries year by year (scripts/build-growth-borders.py) until today's map, which takes over on the last change: the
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
# a place of the history that is a center of today the distance rule misses, or takes for another (its listing id)
HD_BY_HAND = {
    'vey-ysh086': '117808',  # (Tomchei Tmimim Montreal of 1941: the Rabbinical College of Canada, not the zal's listing)
    'vey-ysh100': '117633',  # (Achei Tmimim Worcester: 22 Newton Ave., today's Chabad of Central Massachusetts and its day school)
    'vey-ysh088': '119341',  # (Toras Emes in Jerusalem from Teves 5682: today's Yeshivat Torat Emet, Rabbi Yehoshua Yusewitz's)
}
# a listing whose start the shetach history has from before data/founding-years.json's year (the same institution at an
# earlier place, or by an earlier name): its date, confidence and why (to be carried into founding-years.json)
FOUNDED_BY_HAND = {
    '117962': ('1980-10', 'medium', "Chabad of New Mexico: founding-years has its earlier place, the Chabad House at 1801 "
               "Sigma Chi Road (1984 directory); the Daily Lobo (UNM, Oct 1980) has Rabbi Drizin's Chabad Jewish Student "
               "Center opening there (data/shetach-history.json, flagships, new-mexico)",
               # (who ran it then: Drizin, in the student paper to Nov 1983; the Schmuklers from 1992, its About page)
               [{'name': 'Rabbi Chaim Itche Drizin', 'role': 'director', 'from': '1980-10', 'seen': '1983-11'},
                {'name': 'Rabbi Chaim Schmukler', 'role': 'director', 'from': '1992'},
                {'name': 'Devorah Leah Schmukler', 'role': 'director', 'from': '1992'}]),
    '117966': ('1979-12', 'medium', "American Friends of Lubavitch, Washington: Rabbi Avremel Shemtov's, known there from "
               "the first National Menorah, Dec 1979 (data/shetach-history.json, heads, washington-dc); founding-years' "
               "1992 is Rabbi Levi Shemtov's start"),
    '119341': ('1922-01-06', 'high', "Yeshivat Torat Emet, Jerusalem: The Rebbe's Impact's 1896 cannot be (owner, Dec 24, "
               "of a year like it: 'You really have to get your fucking act together'). The Rebbe Rashab's Toras Emes began in "
               "Hebron in 5672 and closed in the First World War; it opened again in Jerusalem when Rabbi Shlomo Zalman Havlin "
               "came, Erev Shabbos 6 Teves 5682 (data/history-records.json, vey-ysh088: Toldos Chabad b'Eretz HaKodesh, ch. "
               "31; Igros Kodesh of the Frierdiker Rebbe, vol. 1; Chabadpedia, 'ישיבה גדולה תורת אמת')"),
}
# a listing whose year from The Rebbe's Impact cannot be, with no year found in its place: no dot, counted between the
# years it can have begun (after, by)
UNDATED_BY_HAND = {
    '119092': ('1980-05', '2004-07-22', "Eshel at the Western Wall by Colel Chabad: The Rebbe's Impact's 1889 cannot be; "
               "Colel Chabad's Eshel began as 'Eshel Yerushalayim', a soup kitchen it decided on in Iyar 5740 (Chabadpedia, "
               "'כולל חב\"ד בארץ הקודש', from Kfar Chabad weekly no. 37, p. 36); the stand at the Kotel's own year not "
               "found; on chabad.org by 22 July 2004"),
}
# a listing whose founding is another's (the same institution, listed twice): no year of its own on the growth map
SAME_FOUNDING = {
    '262675': "the Rabbinical College of Quebec, Montreal's zal: its 1941 is Tomchei Tmimim Montreal's (117808), and its "
              "'77 years' in 2020 the yeshiva's building of 5703; when the zal had a place of its own is not found",
}
# the history's institutions and networks that are chinuch (yeshivas and the network's schools always are): purple
CHINUCH = {'mor-network', 'sam-shakarov', 'mor-midelt', 'mor-agadir-beisrivkah', 'tn-tunis-beis-rivkah'}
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
    listings, dots, hidden, undated = [], [], 0, []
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
            e = {} if str(c['id']) in SAME_FOUNDING else fy.get(str(c['id'])) or {}
            y = e.get('year')
            rows.append((y if y else 9999, str(c['id']), c, e))
        rows.sort(key=lambda r: (r[0], r[2].get('name') or ''))
        if rows[0][0] == 9999:
            hidden += 1
            # (no listing there has a year: no dot, but the count has it between the years it can have started, owner,
            # Dec 24, "is there a way of somehow factoring that in without actually putting fake dots on the map":
            # after its 'after', by its 'by' or its chabad.org listing date, else by today)
            his = [year_of(str(e.get('by'))) for _, _, _, e in rows if e.get('by')] + [year_of(str(e.get('listed'))) for _, _, _, e in rows if e.get('listed')]
            los = [year_of(str(e.get('after'))) for _, _, _, e in rows if e.get('after')]
            lon, lat = f['geometry']['coordinates'][:2]
            undated.append([round(lon, 4), round(lat, 4), region_of(p), max(los) if los else 0, min(his) if his else 0])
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
    return dots, listings, hidden, undated


# ---------- the history's marks ----------
def flagships(hist):
    """The shetachim's flagships and first places with a place and a start: (sid, start, lon, lat, name, city, kind)."""
    out = []
    for sid, lst in (hist.get('flagships') or {}).items():
        for f in lst:
            if f.get('mark'):  # (a place of the history of its own, Posner's posting at Sherith Israel: it is in the history)
                continue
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
        # (chinuch, purple: a yeshiva, a school, a Talmud Torah, a network of schools; the rest blue, as the centers:
        # owner, Dec 24, "Why are non chinuch places in Morocco not blue")
        if kind in 'yn' or r['id'] in CHINUCH:
            flags += 'e'
        lon, lat = pl.get('lon'), pl.get('lat')
        reg = shapes.region(lon, lat) if lat is not None else None
        out.append({'id': r['id'], 'lon': lon, 'lat': lat, 's': start, 'sh': sh, 'e': end or '', 'eh': eh, 'ea': str(r.get('endAfter') or ''),
                    # (less a note of the research's own: '(closed; when, from the Joint's files, is in endHow)')
                    'f': flags, 'k': kind, 't': re.sub(r'\s*\([^()]*endHow[^()]*\)', '', r.get('title') or ''), 'w': r.get('who') or [], 'sb': r.get('sentBy') or '',
                    'p': r.get('sentByRecord') or '', 'pl': chassidish(pl.get('label') or pl.get('name') or ''), 'plh': pl.get('name_he') or '',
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
            out.append([a, '' if r['id'] == 'the-rebbe' else b, chassidish(name), pl.get('name_he') or '', pl['lon'], pl['lat'], r['id'], SEAT_REGION.get(name) or shapes.region(pl['lon'], pl['lat'])])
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


# ---------- each country's first, by hand; the places that are gone; the years a country had Chabad ----------
def lo(iso):
    """A start date's (year, month, day): a year alone is its first day."""
    p = [int(x) for x in str(iso).split('-')]
    return tuple(p + [1] * (3 - len(p)))


def hi(iso):
    """An end date's (year, month, day): a year alone is its last day; none, open."""
    if not iso:
        return (9999, 12, 31)
    p = [int(x) for x in str(iso).split('-')]
    return tuple(p + [12, 31][len(p) - 1:]) if len(p) < 3 else tuple(p)


def merged(spans):
    """Spans [from, to ('' open)] put together where they meet."""
    out = []
    for a, b in sorted(spans, key=lambda s: lo(s[0])):
        if out and lo(a) <= hi(out[-1][1]):
            if hi(b) > hi(out[-1][1]):
                out[-1][1] = b
        else:
            out.append([a, b])
    return out


OWN_AREAS = {'MTQ', 'GLP', 'REU', 'GUF', 'MYT', 'NCL', 'PYF', 'BLM', 'MAF', 'SPM', 'WLF', 'ABW', 'CUW', 'SXM', 'BES', 'BMU', 'CYM',
             'TCA', 'VGB', 'GIB', 'IMN', 'JEY', 'GGY', 'FLK', 'AIA', 'MSR', 'PRI', 'VIR', 'GUM', 'ASM', 'MNP', 'HKG', 'MAC', 'GRL', 'FRO'}
LEARNING = re.compile(r'School|Yeshiv|Mesivta|Beis Medrash|Cheder|Seminary|Semichah|Hebrew High|Kollel')
SENT_BY = {'the Rebbe', 'the Rebbe Rayatz', 'the Rebbe Rashab'}  # (the senders the page names; any other is left off)
GONE_KIND = {'shlichus': 's', 'yeshiva': 'y', 'school': 'i', 'chabad-house': 'h'}


def a_mark(id, pl, plh, lon, lat, s, sh, e, k, en, he, people, sb, r, flags=''):
    """A place of the map's own (not from the history's records) as a mark of the history, with its card written here:
    its name in English and Hebrew; a shliach's card is about him, his name the title."""
    if k == 's':
        who = [['Shluchim:', 'השלוחים:', people]] if len(people) > 1 else []
    elif k in 'yin' and sb not in SENT_BY:  # (a yeshiva or school no Rebbe sent anyone to: those who ran it)
        who = [['Staff:', 'הצוות:', people]] if people else []
    else:
        who = [['Shluchim:' if len(people) > 1 else 'Shliach:', 'השלוחים:' if len(people) > 1 else 'השליח:', people]] if people else []
    card = {'n': [en, he], 'plh': plh, 'who': who, 'sb': sb if sb in SENT_BY else ''}
    return {'id': id, 'lon': lon, 'lat': lat, 's': s, 'sh': sh, 'e': e or '', 'eh': 0, 'ea': '', 'f': flags + ('' if e or 'o' in flags else 'u'),
            'k': k, 't': en, 'w': people, 'sb': card['sb'], 'p': '', 'pl': chassidish(pl), 'plh': plh, 'n': '', 'r': r, 'v': 0, 'c': card}


def gone_marks(closed, fy, shapes):
    """The places that are gone (data/growth-closed.json), and where a listing of today was before it moved, as marks."""
    out = []
    for p in closed['places']:
        pl, people = p['place'], p.get('people') or []
        k = GONE_KIND[p['kind']]
        en, he = (people[0], closed['peopleHe'].get(people[0], people[0])) if k == 's' else (p['name'], p.get('nameHe') or p['name'])
        out.append(a_mark(p['id'], pl['name'], pl.get('nameHe') or '', pl['lon'], pl['lat'], p['from'], 0, p.get('to') or '', k, en, he,
                          people if k != 's' else people, p.get('sentBy') or '', shapes.region(pl['lon'], pl['lat'])))
        # (its end not known, but open still on a day: there until then, and faded five years from it)
        if not p.get('to') and p.get('lastSeen'):
            out[-1]['ea'] = p['lastSeen']
    # (a shliach's posting before this one, his own: Rabbi Chaikin's Copenhagen before Brussels)
    for m in out:
        if m['k'] == 's':
            m['p'] = next((q['id'] for q in out if q is not m and q['k'] == 's' and q['w'][:1] == m['w'][:1] and q['e'] and q['e'][:4] == m['s'][:4]), '')
    for p in closed.get('notListed') or []:  # (open today, not in the directory: Luang Prabang's, the Tunis yeshiva)
        pl, people = p['place'], p.get('people') or []
        out.append(a_mark(p['id'], pl['name'], pl.get('nameHe') or '', pl['lon'], pl['lat'], p['from'], 0, '', GONE_KIND[p['kind']], p['name'],
                          p.get('nameHe') or p['name'], people, p.get('sentBy') or '', shapes.region(pl['lon'], pl['lat']), 'o'))
    for mv in closed.get('moves') or []:
        s = str((fy.get(mv['listing']) or {}).get('year') or '')
        for i, b in enumerate(mv['before']):
            pl = b['place']
            out.append(a_mark(f"moved-{mv['listing']}-{i}", pl['name'], pl.get('nameHe') or '', pl['lon'], pl['lat'], s, 0, b['to'], 'h',
                              mv['name'], mv.get('nameHe') or mv['name'], mv.get('people') or [], mv.get('sentBy') or '', shapes.region(pl['lon'], pl['lat'])))
            s = b['to']
    for m in out:
        m['hd'] = -1  # (drawn as themselves: none is a center of today)
    return out


FIRST_NEAR = 25  # km: a first is a dot or a place of the history already there within this, and a year of it
MARK_KIND = {'s': 's', 'y': 'y', 'h': 'h', 'i': 'i'}


def first_marks(tab, marks, dots):
    """Each country's first (data/growth-firsts.json): the place of the history or the dot it is, or else a place of the
    map's own, drawn until a center of today in its town takes over (a first that closed: until it closed). Returns the
    new marks, and each country's first with the id of its mark (or none: a dot)."""
    new, out = [], {}
    for r, f in sorted(tab.items()):
        y = year_of(f['date'])
        rec = {k: f[k] for k in ('k', 'en', 'he', 'place', 'placeHe', 'date', 'heb', 'to') if f.get(k)}
        near = lambda lon, lat: lon is not None and km(f['lon'], f['lat'], lon, lat) < FIRST_NEAR
        # (the same kind of place; a shliach's first is also the Chabad house he opened, Christchurch's)
        ok = lambda m: m['k'] == f['k'] or (f['k'] in 'hi' and m['k'] in 'hioncw') or (f['k'] == 's' and m['k'] == 'h')
        ms = [m for m in marks if near(m['lon'], m['lat']) and abs(year_of(m['s']) - y) <= 1 and ok(m)]
        if ms:
            m = min(ms, key=lambda m: km(f['lon'], f['lat'], m['lon'], m['lat']))
            rec['mark'] = m['id']
            if f.get('to') and not m['e']:  # (its end, where the first's research found it: Pocking's camp closed in 1949)
                m['e'], m['f'] = f['to'], m['f'].replace('u', '')
        elif not any(near(d[0], d[1]) and abs(d[2] - y) <= 1 and not d[11] for d in dots):
            later = [i for i, d in enumerate(dots) if d[4] == r and near(d[0], d[1]) and d[2] > y and not d[11]]
            m = a_mark(f'first-{r}', f['place'], f['placeHe'], f['lon'], f['lat'], f['date'], f.get('heb') or 0, f.get('to') or '',
                       MARK_KIND[f['k']], f['en'], f['he'], [f['en']] if f['k'] == 's' else [], '', r,
                       'o' if later and not f.get('to') else '')
            if later and not f.get('to'):
                m['hd'] = min(later, key=lambda i: dots[i][2])
            new.append(m)
            rec['mark'] = m['id']
        out[r] = rec
    return new, out


def mark_end(m):
    """The last day a place of the history is on the map: its end; none known, the ten years the page shows it."""
    return m['e'] or ('' if 'o' in (m['f'] or '') else str(year_of(m['s']) + 10))


def spans_of(dots, marks, tab, firsts=None):
    """What a country had, each [lon, lat, from, to ('' open), its country of today]: its first, its centers, the places
    of the history (one with no end known, the ten years the page shows it), none from before its first. A first that is
    a place of the history is there as long as it is (Belarus's, Zembin's Tomchei Tmimim of 1897, not for good)."""
    out = []
    by_id = {m['id']: m for m in marks}
    for r, f in tab.items():
        m = by_id.get(((firsts or {}).get(r) or {}).get('mark'))
        out.append([f['lon'], f['lat'], f['date'], f.get('to') or (mark_end(m) if m else ''), r])
    for d in dots:
        out.append([d[0], d[1], d[10] or d[7] or str(d[2]), '', d[4]])
    for m in marks:
        if m['lat'] is None or m['r'] is None:
            continue
        out.append([m['lon'], m['lat'], m['s'], mark_end(m), m['r']])
    keep = []
    for lon, lat, a, b, r in out:
        if r in tab:
            a = max(a, tab[r]['date'], key=lo)
            if not b or lo(a) <= hi(b):
                keep.append([lon, lat, a, b, r])
    return keep


# (the Nazi occupation on Stanford's month maps: the General Government, the Reichskommissariats, the occupied countries;
# scripts/build-growth-borders.py's codes 9001 on and 20000 on)
OCCUPATION = lambda g: 9001 <= g < 9100 or g >= 20000
# The history's kinds that are institutions, counted with the centers in the years they were open: yeshivas, schools and
# other institutions, a network's schools, Chabad houses, organizations (not a shliach's posting, a community or a
# network as a whole)
INSTITUTION = 'yihno'
# The day the German army took each town of the Soviet Union of 1941 that has a place of the history (Odessa: the
# Romanian army). Stanford's maps begin there on 30 Sept 1941, and have no zone for the land the army held itself (Nevel,
# Kharkov). A place within CAPTURED_KM of one is taken as reached that day. (Each town's Wikipedia article.)
CAPTURED = [
    ('Vilnius', 25.28, 54.69, '1941-06-24'), ('Kaunas', 23.90, 54.90, '1941-06-24'), ('Riga', 24.11, 56.95, '1941-07-01'),
    ('Daugavpils', 26.54, 55.87, '1941-06-26'), ('Minsk', 27.56, 53.90, '1941-06-28'), ('Bobruisk', 29.22, 53.14, '1941-06-28'),
    ('Vitebsk', 30.20, 55.19, '1941-07-11'), ('Polotsk', 28.78, 55.49, '1941-07-16'), ('Orsha', 30.43, 54.51, '1941-07-16'),
    ('Nevel', 29.93, 56.02, '1941-07-16'), ('Smolensk', 32.05, 54.78, '1941-07-16'), ('Mogilev', 30.34, 53.91, '1941-07-26'),
    ('Gomel', 31.01, 52.43, '1941-08-19'), ('Zhitomir', 28.66, 50.25, '1941-07-09'), ('Berdichev', 28.58, 49.90, '1941-07-07'),
    ('Kiev', 30.52, 50.45, '1941-09-19'), ('Dnepropetrovsk', 35.05, 48.46, '1941-08-25'), ('Odessa', 30.73, 46.48, '1941-10-16'),
    ('Kharkov', 36.23, 49.99, '1941-10-24'),
]
CAPTURED_KM = 25


def occupation_ends(marks):
    """A place of the history whose end is not known (or only a stand-in, his passing) that the Nazi occupation reached
    while it was there: there until the occupation at the latest (owner, Dec 23: "you absolutely screwed up during World
    War II, as all those places are eradicated by the Nazis"). One whose end is known keeps it: the Radom ghetto's Tomchei
    Tmimim, 1941 to 1942. Returns the ids changed."""
    from shapely.geometry import Point
    from shapely.prepared import prep
    units = [(p, prep(g)) for p, g in topo_shapes(PAST_GEO, 'past') if g is not None and OCCUPATION(p['g'])]
    out = []
    for m in marks:
        f = m['f'] or ''
        if m['lat'] is None or 'o' in f or not ('u' in f or 'p' in f):
            continue
        end = m['e'] or str(year_of(m['s']) + 10)
        pt = Point(m['lon'], m['lat'])
        at = [p['a'] for p, g in units if lo(p['a']) > lo(m['s']) and lo(p['a']) <= hi(end) and g.contains(pt)]
        at += [d for _, x, y, d in CAPTURED if km(m['lon'], m['lat'], x, y) <= CAPTURED_KM and lo(d) > lo(m['s']) and lo(d) <= hi(end)]
        if at:
            m['e'], m['eh'], m['ea'] = min(at, key=lo), 0, ''
            m['f'] = f.replace('u', '') + ('' if 'p' in f else 'p')
            out.append(m['id'])
    return out


def marks_for(marks, dots, flags, listings):
    """The history's marks as rows of HISTORY_KEYS; 'hd': the dot (its index) a mark is drawn as, where it is at a
    center already there or founded with it (within 1.5 km and by two years after it, or 15 km and two years either
    way, or by hand: HD_BY_HAND). 'hf' is no longer set: a place of the history is drawn as itself, and a flagship of the
    history is the institution it was, its own listing or place (owner, Dec 24: "you just have that one moised as one
    continuous thing even when they are completely separate things")."""
    rows = []
    at_listing = {listings[j][0]: i for i, d in enumerate(dots) for j in d[6]}
    for m in marks:
        if 'hd' in m:  # (one of the map's own firsts: the center it becomes, already found)
            rows.append([dict(m, hf='')[k] for k in HISTORY_KEYS])
            continue
        m = dict(m, hd=-1, hf='')
        if m['lat'] is not None:
            y0, best = year_of(m['s']), None
            for i, d in enumerate(dots):
                dist = km(m['lon'], m['lat'], d[0], d[1])
                if (dist < 1.5 and d[2] <= y0 + 2) or (dist < 15 and abs(d[2] - y0) <= 2):
                    if best is None or d[2] < dots[best][2]:
                        best = i
            # (a yeshiva or a school of the history is drawn as a center of today only if that center is one: then that
            # dot is purple, as the yeshiva was, to this day: owner, Dec 23, "if you're making schools in Morocco and
            # Tomchei Tamimim purple, why does that change today?"; Jerusalem's yeshivas of the 1920s are not Colel Chabad)
            if best is not None and m['k'] in 'ynwi' and not any(LEARNING.search(listings[j][2] or '') for j in dots[best][6]):
                best = None
            if m['id'] in HD_BY_HAND:
                best = at_listing.get(HD_BY_HAND[m['id']])
            if best is not None:
                m['hd'] = best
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


def gone_in_past(dots, listings):
    """The dots on land a past country held where that country's places of today were not (NOT_THERE): [the dot, that
    country's first day, its last]; the page hides them in those years."""
    from shapely.geometry import Point
    from shapely.prepared import prep
    out = []
    for p, g in topo_shapes(PAST_GEO, 'past'):
        if p['g'] not in NOT_THERE:
            continue
        inside, end = prep(g), int((p.get('b') or '9999')[:4])
        for i, d in enumerate(dots):
            if d[4] in NOT_THERE[p['g']] and d[2] <= end and inside.contains(Point(d[0], d[1])) \
                    and not any(str(listings[j][0]) in NOT_THERE_KEEP for j in d[6]):
                out.append([i, p['a'], p.get('b') or ''])
    return out


def past_units(dots, spans, tab, seat, shapes, marks=()):
    """What reached each of the past's countries (web/data/growth-world-past.json, in its order), as 'first' does today's:
    [the dots in it (all of them, those that joined later too), the dots of an area drawn as it was until a day, Hong
    Kong's in China, each [dot, that day], its first (the country of today whose first it is: the first of the country
    it became, if that is in it and from its time, the Russian Empire's Russia's; else the earliest first in it; or 0),
    its years with Chabad ([from, to ('' open)], each place's own years while it was there, a Rebbe's seat's too), the
    Rebbeim's seats in it (their indexes in 'seats'), the institutions of the history in it (their ids: its count of
    institutions takes them in the years they were open)]. A point in it; one on a coast its outline misses, in each span of years the unit nearest it then (PAST_NEAR).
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
    # (each of today's countries, the country of the past that is it: the most of its land; Israel's is Israel, not the
    # Gaza Strip, which is also on its land of today)
    g_of = {}
    for p, g in sorted(units, key=lambda u: u[1].area if u[1] is not None else 0):
        if p.get('iso') and not p.get('b') and p['g']:
            g_of[p['iso']] = p['g']
    after = lambda d: (datetime.date.fromisoformat(d) + datetime.timedelta(days=1)).isoformat()

    def near_border(i, j, pt):
        edge = geoms[i].boundary.intersection(geoms[j].buffer(0.005))
        return not edge.is_empty and edge.distance(pt) <= PAST_BORDER

    def side(i, pt, r, ref, dist, since):
        # the unit it is in, or the one across the border it is in instead
        if ref in PAST_SIDE and gw[i] == PAST_SIDE[ref][0]:
            j = [j for j in dist if gw[j] == PAST_SIDE[ref][1] and span[j][0] <= span[i][1] and span[i][0] <= span[j][1]]
            return j or [i]
        g = g_of.get(r)
        if g and gw[i] != g and span[i][0] >= PAST_TODAY_FROM:
            for j in dist:
                if gw[j] == g and dist[j] <= PAST_BORDER and span[j][0] <= span[i][0] and span[i][1] <= span[j][1] and near_border(i, j, pt):
                    return [j]
        # (a place of its time, a few km over CShapes' border into the next country while its own country was there all
        # along, every year from then: its own's; Kiryat Shmona and Metulla are Israel's, not Lebanon's)
        if g and gw[i] != g and since:
            t = max(since, span[i][0], key=lo)
            js = sorted((j for j in dist if gw[j] == g and dist[j] <= PAST_BORDER and lo(span[j][0]) <= hi(span[i][1])
                         and lo(t) <= hi(span[j][1]) and near_border(i, j, pt)), key=lambda j: lo(span[j][0]))
            for j in js:
                if lo(span[j][0]) > lo(t):
                    break
                t = '9999-12-31' if span[j][1] >= '9999' else max(t, after(span[j][1]), key=lo)
            else:
                if js and (t >= '9999' or lo(t) > hi(span[i][1])):
                    return js
        return [i]

    def where(lon, lat, r, ref=None, since=None):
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
            return sorted({j for i in inside for j in side(i, pt, r, ref, dist, since)})
        edges = sorted({span[i][0] for i in dist} | {after(span[i][1]) for i in dist if span[i][1] < '9999'})
        out = set()
        for t in edges:
            alive = [i for i in dist if span[i][0] <= t <= span[i][1]]
            if alive:
                out.add(min(alive, key=lambda i: (dist[i], i)))
        return sorted(out)

    rows = [[[], [], 0, [], [], []] for _ in units]
    for i, d in enumerate(dots):
        until = old.get(d[4]) if isinstance(old.get(d[4]), str) else None
        for u in where(d[0], d[1], d[4], since=d[10] or d[7] or str(d[2])):
            (rows[u][1].append([i, until]) if until else rows[u][0].append(i))
    # (its years with Chabad: each place in it while it was there and the country was, none of a country's own places of
    # today where that country's were not, NOT_THERE)
    alive = lambda u, a, b: lo(a) <= hi(span[u][1]) and lo(span[u][0]) <= hi(b)
    got = [[] for _ in units]
    for lon, lat, a, b, r in spans:
        until = old.get(r)
        if isinstance(until, str):
            a = max(a, until, key=lo)
            if b and lo(a) > hi(b):
                continue
        for u in where(lon, lat, r, since=a):
            if alive(u, a, b) and r not in NOT_THERE.get(gw[u], ()):
                got[u].append([max(a, span[u][0], key=lo), b if b and hi(b) < hi(span[u][1]) else ('' if span[u][1] >= '9999' else span[u][1])])
    for j, (a, b, name, nhe, lon, lat, who, reg) in enumerate(seat):
        for u in where(lon, lat, reg):
            if alive(u, a, b):
                got[u].append([max(a, span[u][0], key=lo), b if b and hi(b) < hi(span[u][1]) else ('' if span[u][1] >= '9999' else span[u][1])])
                rows[u][4].append(j)
    for u in range(len(units)):
        rows[u][3] = merged(got[u])
    for m in marks:
        if m['k'] in INSTITUTION and m['lat'] is not None and 'r' not in (m['f'] or ''):
            for u in where(m['lon'], m['lat'], m['r'], since=m['s']):
                if alive(u, m['s'], m['e'] or m['ea'] or str(year_of(m['s']) + 10)):
                    rows[u][5].append(m['id'])
    # (its first: the country's it became, Russia's in the Russian Empire; else the earliest in it then)
    inside = {}
    for r, f in tab.items():
        for u in where(f['lon'], f['lat'], r, since=f['date']):
            if lo(f['date']) <= hi(span[u][1]) and r not in NOT_THERE.get(gw[u], ()):
                inside.setdefault(u, []).append(r)
    for u, rs in inside.items():
        same = [r for r in rs if g_of.get(r) == gw[u]]
        rows[u][2] = same[0] if same else min(rs, key=lambda r: lo(tab[r]['date']))
    return rows


def main():
    geo = json.load(open(CENTERS, encoding='utf-8'))
    fy = json.load(open(YEARS, encoding='utf-8'))['centers']
    for cid, (date, conf, why, *who) in FOUNDED_BY_HAND.items():
        fy[cid] = {**(fy.get(cid) or {}), 'year': int(date[:4]), 'date': date, 'confidence': conf, 'hebrewYear': None}
        if who:
            fy[cid]['people'] = who[0]
    for cid, (after, by, why) in UNDATED_BY_HAND.items():
        fy[cid] = {**(fy.get(cid) or {}), 'year': None, 'date': None, 'after': after, 'by': by, 'hebrewYear': None}
    hist = json.load(open(HIST, encoding='utf-8'))
    records = json.load(open(RECORDS, encoding='utf-8'))['records']
    shapes = Shapes(SHAPES)
    marks = history(records, shapes)
    flags = flagships(hist)
    usca = lambda r: bool(r) and r[:3] in ('US-', 'CA-')

    # ---------- the US and Canada ----------
    dots, listings, hidden, undated = dots_of(geo, fy, lambda p: p.get('country') in ('US', 'CA'), lambda p: p.get('region') or '')
    # (the shluchim sent each year, a couple once, in the year they were first sent: work/founding-years/shluchim_sent.py)
    sent_rows = [(r[0], shapes.region(r[1], r[2])) for r in json.load(open(SENT, encoding='utf-8'))['couples']]
    def per_year(rows):
        # (the last years while their lists are far from full, this year's 19 against last year's 186: left out)
        n = sorted(collections.Counter(y for y, _ in rows).items())
        while len(n) > 1 and n[-1][1] < 0.4 * n[-2][1]:
            n.pop()
        return {str(y): k for y, k in n}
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
                    'name]; history: data/history-records.json (credit veyadata.org for its records), rows of historyKeys; '
                    'undated: the places none of whose listings has a year, no dot, [region, after, by] (0: not known), '
                    'which the page counts between those years as the dated places there started; sent: the shluchim '
                    'sent each year, a couple once (data/shluchim-sent.json), {year: couples}.',
           'dots': dots, 'listings': listings, 'first': dict(sorted(first.items())), 'historyKeys': HISTORY_KEYS, 'peopleHe': json.load(open(CARDS, encoding='utf-8'))['people'], 'peopleEn': json.load(open(CARDS, encoding='utf-8'))['peopleEn'],
           'history': marks_for(us_marks, dots, flags, listings), 'seats': [],
           'undated': [u[2:] for u in undated], 'sent': per_year([r for r in sent_rows if usca(r[1])])}
    with open(OUT, 'w', encoding='utf-8') as fh:
        json.dump(out, fh, ensure_ascii=False, separators=(',', ':'))
    earlier = sorted((r, by_dot.get(r), v[0][:4], v[4]) for r, v in first.items() if r not in by_dot or year_of(v[0]) < by_dot[r])
    print(f'{len(dots)} dots, {len(listings)} listings, {len(by_dot)} states and provinces with a dot; {hidden} dots with no year '
          f'left out ({len(undated)} counted between their bounds); {len(us_marks)} history places; {os.path.getsize(OUT) // 1024} KB', file=sys.stderr)
    print(f'  reached before their first center: {len(earlier)}: ' + '; '.join(f'{r} {a or "never"} -> {b} ({c})' for r, a, b, c in earlier), file=sys.stderr)

    # ---------- the world ----------
    wkey = lambda p: (p.get('region') or '') if p.get('country') in ('US', 'CA') else (p.get('country') or '')
    closed = json.load(open(CLOSED, encoding='utf-8'))
    tab = json.load(open(FIRSTS, encoding='utf-8'))['countries']
    # (a listing's year, as data/founding-years.json has it: the growth map's corrections are made there)
    wfy = fy
    wdots, wlist, whidden, wundated = dots_of(geo, wfy, lambda p: True, wkey)
    # (a country with no first is a country with no Chabad: a listing there is not a place of Chabad's, Saudi Arabia's
    # "Chabad center" with no shliach; one from before its country's first appears with it)
    # (an island that is drawn on its own, a listing there under its country's name, Martinique's under France: the
    # island's)
    for d in wdots:
        at = shapes.region(d[0], d[1])
        if at in OWN_AREAS and at != d[4]:
            d[4] = at
    for u in wundated:
        at = shapes.region(u[0], u[1])
        if at in OWN_AREAS and at != u[2]:
            u[2] = at
    wundated = [u for u in wundated if usca(u[2]) or u[2] in tab]
    gone_dots = [d for d in wdots if not usca(d[4]) and d[4] not in tab]
    wdots = [d for d in wdots if usca(d[4]) or d[4] in tab]
    early = []
    for d in wdots:
        f = tab.get(d[4])
        if f and lo(d[10] or d[7] or str(d[2])) < lo(f['date']):
            d[10] = f['date']
            early.append(f'{d[4]} {d[2]} {wlist[d[6][0]][1]}')
    # (a listing of today that was somewhere else before: there from when it moved, data/growth-closed.json's moves)
    for mv in closed.get('moves') or []:
        for d in wdots:
            if any(wlist[j][0] == mv['listing'] for j in d[6]):
                d[10] = max(d[10] or '', mv['before'][-1]['to'], key=lambda x: lo(x) if x else (0,))
    wmarks = marks + gone_marks(closed, wfy, shapes)
    new_marks, wfirst = first_marks(tab, wmarks, wdots)
    wmarks += new_marks
    ended = occupation_ends(wmarks)
    print(f'  ended by the Nazi occupation: {len(ended)}: {" ".join(ended)}')
    # (the US's states and Canada's provinces: as on the US map, their first flagship or place of the history)
    firsts = {}
    for sid, start, lon, lat, name, city, kind in flags:
        reg = shapes.region(lon, lat)
        if usca(reg):
            earliest(firsts, reg, start, 0, 'f', sid, ', '.join(x for x in (name, city) if x))
    for m in sorted(wmarks, key=lambda m: m['k'] != 's'):
        if usca(m['r']):
            earliest(firsts, m['r'], m['s'], m['sh'], 'h', m['id'], m['pl'])
    joined_later(wdots, {**firsts, **{r: [f['date']] for r, f in tab.items()}})
    seat = seats(json.load(open(LIVES, encoding='utf-8')), shapes)
    spans = spans_of(wdots, wmarks, tab, wfirst)
    presence = {}
    for lon, lat, a, b, r in spans:
        presence.setdefault(r, []).append([a, b])
    presence = {r: merged(v) for r, v in sorted(presence.items())}
    he_people = dict(json.load(open(CARDS, encoding='utf-8'))['people'])
    he_people.update(closed.get('peopleHe') or {})
    for f in tab.values():
        if f['k'] == 's':
            he_people.setdefault(f['en'], f['he'])
    # (the US's and Canada's pieces, for the shetach each center was in that year: the history's, as on the US page)
    pieces = [g['properties'] for g in json.load(open(os.path.join(ROOT, 'web/data/history-geo.json'), encoding='utf-8'))['objects']['areas']['geometries']]
    wout = {'about': 'Built by scripts/build-growth.py: dots and listings as in growth.json, worldwide; first: each US state\'s '
                     'and Canadian province\'s first mark that is not a dot, as in growth.json; firsts: each country\'s first, by '
                     'hand (data/growth-firsts.json, without its sources), with the place of the history it is (mark); '
                     'presence: the years each country had Chabad, [from, to (\'\' open)]; undated and sent as in growth.json, worldwide; history as in growth.json, '
                     'worldwide, with the places that are gone (data/growth-closed.json) and the firsts that are no center of '
                     'today; seats: where each Rebbe sat while he led [from, to, place, its Hebrew name, lon, lat, who, the '
                     'country of today]; pieces: the US\'s and Canada\'s pieces (web/data/history-geo.json) for their '
                     'shetachim by year.',
            'dots': wdots, 'listings': wlist, 'first': dict(sorted(firsts.items())), 'firsts': wfirst, 'presence': presence,
            'historyKeys': HISTORY_KEYS, 'peopleHe': he_people, 'peopleEn': json.load(open(CARDS, encoding='utf-8'))['peopleEn'],
            'history': marks_for(wmarks, wdots, flags, wlist), 'seats': [s[:8] for s in seat], 'pieces': pieces,
            'past': {'end': PAST_END, 'held': HELD_FROM, 'names': json.load(open(PAST_NAMES, encoding='utf-8'))['units'],
                     'rows': past_units(wdots, spans, tab, seat, shapes, wmarks), 'gone': gone_in_past(wdots, wlist)},
            'undated': [u[2:] for u in wundated], 'sent': per_year(sent_rows)}
    with open(OUT_WORLD, 'w', encoding='utf-8') as fh:
        json.dump(wout, fh, ensure_ascii=False, separators=(',', ':'))
    rows = [dict(zip(HISTORY_KEYS, h)) for h in wout['history']]
    print(f'world: {len(wdots)} dots, {len(wlist)} listings, {len({d[4] for d in wdots})} regions with dots; {whidden} dots with no '
          f'year left out ({len(wundated)} counted between their bounds); {sum(per_year(sent_rows).values())} shluchim sent; {len(rows)} history places ({sum(1 for m in rows if m["lat"] is not None)} with a point, '
          f'{sum(1 for m in rows if m["hf"])} drawn as a flagship, {sum(1 for m in rows if m["hd"] >= 0)} at a center); '
          f'{len(seat)} seats; {len(wfirst)} countries with a first ({len(new_marks)} of them places of the map\'s own); '
          f'{os.path.getsize(OUT_WORLD) // 1024} KB', file=sys.stderr)
    print('  not there while a past country held their land (NOT_THERE): ' + '; '.join(
        f'{wlist[wdots[i][6][0]][1]} {a[:4]}-{b[:4]}' for i, a, b in wout['past']['gone']), file=sys.stderr)
    print(f'  left off, no Chabad in their country: ' + '; '.join(f'{d[4]} {wlist[d[6][0]][1]}' for d in gone_dots), file=sys.stderr)
    print(f'  from before their country\'s first, shown from it: ' + '; '.join(early), file=sys.stderr)
    print(f'  firsts that are a place of the history: ' + ', '.join(f'{r} {f["mark"]}' for r, f in wfirst.items() if f.get('mark') and not f['mark'].startswith('first-')), file=sys.stderr)
    print(f'  firsts that are a center of today: ' + ', '.join(r for r, f in wfirst.items() if not f.get('mark')), file=sys.stderr)
    missing = sorted({m['id'] for m in marks if m['r'] is None})
    if missing:
        print(f'  no region for: {", ".join(missing)}', file=sys.stderr)


if __name__ == '__main__':
    main()
    # (and the main map's purple places, from the world file just written: scripts/build-chinuch.py)
    import runpy
    runpy.run_path(os.path.join(ROOT, 'scripts/build-chinuch.py'), run_name='__main__')
