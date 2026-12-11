# How each history record would show in the video (work/history/DESIGN.md): type, show, tier, and proper places.
# Called at the end of build_records.py: recs = finish(recs, V).
import re

REBBEIM = {'per025': 'the Alter Rebbe', 'per024': 'the Mitteler Rebbe', 'per023': 'the Tzemach Tzedek',
           'per022': 'the Rebbe Maharash', 'per011': 'the Rebbe Rashab', 'per001': 'the Frierdiker Rebbe',
           'per007': 'the Rebbe'}
# Places veyadata's own place list does not match (Yiddish spellings, Western cities, regions). (name, lat, lon, region)
ALIAS = {
    'פטרבורג': ('Saint Petersburg', 59.9343, 30.3351, 0), 'פטרבורג (לנינגראד)': ('Saint Petersburg', 59.9343, 30.3351, 0),
    'פטרוגרד': ('Saint Petersburg', 59.9343, 30.3351, 0), 'פטרוגרד (לנינגראד)': ('Saint Petersburg', 59.9343, 30.3351, 0),
    'לנינגראד': ('Saint Petersburg', 59.9343, 30.3351, 0), 'צארסקויה סלו': ('Pushkin (Tsarskoye Selo)', 59.7146, 30.3966, 0),
    'ברוקלין': ('Brooklyn', 40.6690, -73.9425, 0), 'ברוקלין (ניו יורק)': ('Brooklyn', 40.6690, -73.9425, 0),
    'ניו יורק (ברוקלין': ('Brooklyn', 40.6690, -73.9425, 0), 'נוארק': ('Newark, NJ', 40.7357, -74.1724, 0),
    'באלטימור': ('Baltimore', 39.2904, -76.6122, 0), 'רוטשסטר': ('Rochester, NY', 43.1566, -77.6088, 0),
    'מוריסטאון': ('Morristown, NJ', 40.7968, -74.4815, 0), 'וורססטר': ('Worcester, MA', 42.2626, -71.8023, 0),
    'פאלטאווא': ('Poltava', 49.5883, 34.5514, 0), 'וויסבאדן': ('Wiesbaden', 50.0782, 8.2398, 0),
    'סאראטוב': ('Saratov', 51.5331, 46.0342, 0), 'דובראוונא': ('Dubrovna', 54.5716, 30.6810, 0),
    'קרעמענצוג': ('Kremenchuk', 49.0670, 33.4204, 0), 'מוהילוב (מאהליב)': ('Mogilev', 53.9006, 30.3313, 0),
    'סלונים': ('Slonim', 53.0869, 25.3163, 0), 'לודז': ('Łódź', 51.7592, 19.4560, 0),
    'ראסטאוו': ('Rostov-on-Don', 47.2357, 39.7015, 0), 'ראמען (רומני)': ('Romny', 50.7515, 33.4746, 0),
    'סאמארא': ('Samara', 53.1959, 50.1002, 0), 'פענזא': ('Penza', 53.1959, 45.0183, 0),
    'באלאשוב': ('Balashov', 51.5502, 43.1667, 0), 'זיטאמיר': ('Zhytomyr', 50.2547, 28.6587, 0), "ז'יטומיר": ('Zhytomyr', 50.2547, 28.6587, 0),
    'מעזריטש': ('Mezhyrichi (Mezritch)', 50.6667, 26.8667, 0), 'האדיאטש': ('Hadiach (Haditch)', 50.3700, 33.9900, 0),
    'בירז': ('Biržai', 56.2000, 24.7500, 0), 'קארלסבאד': ('Karlovy Vary (Carlsbad)', 50.2310, 12.8710, 0),
    'מאריענבאד': ('Mariánské Lázně (Marienbad)', 49.9646, 12.7012, 0), 'הסורבון': ('Paris (the Sorbonne)', 48.8467, 2.3430, 0),
    # regions: a point only so the record sits somewhere; never a caption there
    'ארץ ישראל': ('Eretz Yisroel', 31.7683, 35.2137, 1), 'רוסיה': ('Russia', 55.7558, 37.6173, 1),
    'ארה"ב': ('USA', 40.7128, -74.0060, 1), 'ארצות הברית': ('USA', 40.7128, -74.0060, 1),
    'פולין': ('Poland', 52.2297, 21.0122, 1), 'צרפת': ('France', 48.8566, 2.3522, 1), 'לטביה': ('Latvia', 56.9496, 24.1052, 1),
    'ברזיל': ('Brazil', -23.5505, -46.6333, 1), 'אוסטרליה': ('Australia', -37.8136, 144.9631, 1),
    'סיביר': ('Siberia', 55.0084, 82.9357, 1),
    # looked up in OpenStreetMap (Nominatim), Dec 11
    'ראוונא': ('Rivne (Rovno)', 50.6196, 26.2513, 0), 'קובליץ': ('Kublichy', 55.1575, 28.3394, 0),
    'יאלטא': ('Yalta', 44.4988, 34.1689, 0), 'יעלניא': ('Yelnya', 54.5765, 33.1892, 0),
    'אנופול': ('Hannopil (Anipoli)', 50.4526, 26.8975, 0), 'מנטון': ('Menton', 43.7753, 7.5029, 0),
    'שולס': ('Scuol', 46.7976, 10.2996, 0), 'האמיל': ('Gomel', 52.4239, 31.0132, 0),
    'מלאחובקה': ('Malakhovka', 55.6453, 38.0042, 0), 'מוזייסק': ('Mozhaysk', 55.5065, 36.0213, 0),
    'מאזשאיסק': ('Mozhaysk', 55.5065, 36.0213, 0), 'חאבארובסק': ('Khabarovsk', 48.4813, 135.0763, 0),
    'פושקינו': ('Pushkino', 56.0104, 37.8462, 0), 'קזיל-אורדא': ('Kyzylorda', 44.8427, 65.5036, 0),
    'וולאדיוואסטאק': ('Vladivostok', 43.1151, 131.8856, 0), 'צורוגה': ('Tsuruga', 35.6445, 136.0735, 0),
    "וואראניז'": ('Voronezh', 51.6800, 39.1837, 0), 'אראל': ('Oryol', 52.9709, 36.0642, 0),
    'פערכטאלדסדורף': ('Perchtoldsdorf', 48.1191, 16.2652, 0), "מנצ'סטר": ('Manchester', 53.4425, -2.2325, 0),
    'טריאסט': ('Trieste', 45.6496, 13.7773, 0), 'ניקולאייב': ('Mykolaiv', 46.9750, 31.9946, 0),
    'בלטימור': ('Baltimore', 39.2904, -76.6122, 0), 'לונדון': ('London', 51.5074, -0.1278, 0),
    'ליטא': ('Lithuania', 54.6872, 25.2797, 1), 'בריה"מ': ('USSR', 55.7558, 37.6173, 1), 'ברית המועצות': ('USSR', 55.7558, 37.6173, 1),
    'קזחסטן': ('Kazakhstan', 43.2389, 76.8897, 1), 'קרים': ('Crimea', 44.9521, 34.1024, 1), 'אנגליה': ('England', 51.5074, -0.1278, 1),
    'גאורגיה': ('Georgia', 41.7151, 44.8271, 1), 'גרוזיה': ('Georgia', 41.7151, 44.8271, 1), 'אוקראינה': ('Ukraine', 50.4501, 30.5234, 1),
    'אשכנז': ('Germany', 52.5200, 13.4050, 1), 'גרמניה': ('Germany', 52.5200, 13.4050, 1), 'אמריקה': ('USA', 40.7128, -74.0060, 1),
}
# the names Chabad uses (owner: "Dnepr", not "Dnipro"), as `label` for captions
CHABAD = {'Lyubavichi': 'Lubavitch', 'Mykolaiv': 'Nikolaev', 'Nizhyn': 'Nezhin', 'Rostov-on-Don': 'Rostov',
          'Pena, Kursk Oblast, Russia': 'Pena', 'Saint Petersburg': 'Petersburg', 'Liozna': 'Liozna', 'Dnipro': 'Yekaterinoslav',
          'Hadiach': 'Haditch', 'Kremenchuk': 'Kremenchug', 'Vitebsk': 'Vitebsk', 'Shchadryn': 'Shchedrin', 'Homel': 'Homel',
          'Babruysk': 'Bobruisk', 'Mogilev': 'Mohilev', 'Vilnius': 'Vilna', 'Kyiv': 'Kiev', 'Kharkiv': 'Kharkov',
          'Babinavichy (Liozna District)': 'Babinovitch', 'Warsaw': 'Warsaw', 'Otwock': 'Otwock', 'Riga': 'Riga'}


def label(p):
    if p and p.get('name') and 'label' not in p:
        n = p['name']
        if n in CHABAD:
            p['label'] = CHABAD[n]
        elif n.startswith('Lyady'):
            p['label'] = 'Liadi'
    return p


# veyadata coordinates checked and corrected (veyadata place id: lat, lon, how)
COORD_FIX = {'p5172': (51.0724, 35.9146, 'OpenStreetMap: Пены, Беловский район, Курская область (veyadata had 51.07, 36.3, "not checked on a map")')}
# places missing from a Rebbe's birth or passing in veyadata's events (event id: veyadata place id, source)
EVENT_PLACE = {'vey-e3896': ('ליאזנא', 'Chabadpedia, "אדמו\"ר האמצעי": "נולד בט\' בכסלו תקל\"ד בעיר ליאזנא"')}
PIDS_PLACE = {}  # set by finish(): veyadata person id -> (born place, died place)
NOPLACE = ('לא צוין', 'לא נקוב', 'לא נזכר', 'לא נמסר', 'היקש)')
ROLE = re.compile(r'\s*\((?:ה?כותב|ה?נמע(?:ן|נים|נת)|ה?שולח|ה?מקבל)[^)]*\)')
SEA = re.compile(r'אוני|אניה|באניה|^בים |בדרך מ|^רכבת')
_KEYS = []


def _mk(pid, n, PIDX, place_fn, how='veyadata'):
    p = place_fn(PIDX[n] if pid is None else pid, n)
    fix = COORD_FIX.get(p.get('veyadata'))
    if fix:
        p['lat'], p['lon'], p['coordFix'] = fix
    if p.get('lat') is None:
        return None
    p['coordHow'] = how
    return p


def _alias(c, n, how='alias table (work/history/classify.py)'):
    en, lat, lon, reg = ALIAS[c]
    p = {'name': en, 'name_he': n, 'lat': lat, 'lon': lon, 'coordHow': how}
    if reg:
        p['region'] = True
    return p


def _place(name, PIDX, place_fn):
    n = ROLE.sub('', name or '').strip().rstrip(')').strip() if (name or '').count('(') < (name or '').count(')') + 1 else ROLE.sub('', name or '').strip()
    n = n.strip()
    if not n or n.startswith(NOPLACE):
        return None
    cands = [n, re.sub(r'\s*\(.*?\)', '', n).strip(), re.sub(r'\s*\(.*$', '', n).strip()] + \
            [x.strip() for x in re.split(r'[,–/]| - | ו(?=\S)', n)]
    for c in cands:
        if c in PIDX:
            p = _mk(None, c, PIDX, place_fn)
            if p:
                p['name_he'] = n
                return p
        if c in ALIAS:
            return _alias(c, n)
    if SEA.search(n):
        return {'name': n, 'name_he': n, 'atSea': True, 'coordHow': 'on the way (no point)'}
    # a known name inside a longer one ("בית הסוהר שפאלערקע, לנינגראד", "פערכטאלדסדורף ופריז")
    if not _KEYS:
        _KEYS.extend(sorted([(k, 'a') for k in ALIAS] + [(k, 'v') for k in PIDX if len(k) >= 4], key=lambda x: -len(x[0])))
    best = None
    for k, src in _KEYS:
        i = n.find(k)
        if i >= 0 and (best is None or i < best[0]):
            best = (i, k, src)
    if best:
        _, k, src = best
        p = _alias(k, n, 'alias table, a name inside a longer place') if src == 'a' else _mk(None, k, PIDX, place_fn, 'veyadata, a name inside a longer place')
        if p:
            p['name_he'] = n
            return p
    return {'name': n, 'name_he': n, 'coordHow': 'unplaced'}


PREP = re.compile(r'(?:^|\s)([במל])(?:-)?((?:ניו |סנט |ארץ |ארצות )?[\u05d0-\u05ea\'"]{3,})')


def _from_title(title, PIDX, place_fn):
    """a place named in the title with a preposition: "בפטרבורג", "לוויטבסק", "מליובאוויטש", "בניו יורק" """
    out = []
    for m in PREP.finditer(title or ''):
        prep, w = m.group(1), m.group(2).strip('"\'')
        for c in (w, w[1:] if w.startswith('ו') and prep == 'ל' else None):
            if c and (c in ALIAS or (c in PIDX and len(c) >= 4)):
                p = _alias(c, c, 'named in the title') if c in ALIAS else _mk(None, c, PIDX, place_fn, 'named in the title')
                if p:
                    out.append((prep, p))
                break
    return out


def fix_places(r, PIDX, place_fn):
    p = r.get('place')
    if p and p.get('lat') is not None:
        fix = COORD_FIX.get(p.get('veyadata'))
        if fix:
            p['lat'], p['lon'], p['coordFix'] = fix
        p.setdefault('coordHow', 'veyadata' if p.get('veyadata') else 'ours')
        if r.get('kind') != 'route':
            return
    if r.get('kind') == 'route':
        for st in r.get('stops') or []:
            q = st.get('place') or {}
            if q.get('lat') is None and q.get('name_he'):
                st['place'] = _place(q['name_he'], PIDX, place_fn) or q
            elif q.get('veyadata') in COORD_FIX:
                q['lat'], q['lon'], q['coordFix'] = COORD_FIX[q['veyadata']]
        return
    raw = (p or {}).get('name_he') or (p or {}).get('name') or ''
    if r['id'] in EVENT_PLACE:
        n, src = EVENT_PLACE[r['id']]
        r['place'] = _place(n, PIDX, place_fn)
        r['place']['coordHow'] = 'our research: ' + src
        return
    if not raw:
        r['place'] = None
        pid = (r.get('pids') or [None])[0]
        t = r.get('title') or ''
        if pid in PIDS_PLACE and re.match(r'(?:הולדת|הסתלקות|פטירת) ', t):
            n = PIDS_PLACE[pid][0 if t.startswith('הולדת') else 1]
            if n:
                r['place'] = _place(n, PIDX, place_fn)
                if r['place']:
                    r['place']['coordHow'] = "veyadata's record of the person (born / died)"
                return
        found = _from_title(t, PIDX, place_fn)
        if found:
            r['place'] = next((q for pr, q in found if pr != 'ל'), found[0][1])
            to = [q for pr, q in found if pr == 'ל' and q is not r['place']]
            if to:
                r['to'] = to[-1]
        return
    arrows = '→' in raw or '←' in raw
    parts = [x for x in re.split(r';|→|←', raw) if x.strip()]
    if '←' in raw and '→' not in raw:
        parts = parts[::-1]
    if len(parts) >= 2:
        pl = [_place(x, PIDX, place_fn) for x in parts]
        r['placeText'] = raw
        if arrows:
            r['place'], r['to'] = pl[0], pl[-1]
            if len(pl) > 2:
                r['viaPlaces'] = [x for x in pl[1:-1] if x]
            r['_journey'] = True
        elif ROLE.search(raw) and re.search(r'נמע', raw):
            w = [i for i, x in enumerate(parts) if re.search(r'כותב|שולח', x)]
            i = w[0] if w else 0
            r['place'] = pl[i]
            r['to'] = next((pl[j] for j, x in enumerate(parts) if re.search(r'נמע|מקבל', x)), None)
            r['_letter'] = True
        else:
            r['place'] = pl[0]
            r['alsoAt'] = [x for x in pl[1:] if x]
        for k in ('to', 'alsoAt', 'viaPlaces'):
            if not r.get(k):
                r.pop(k, None)
    else:
        r['place'] = _place(raw, PIDX, place_fn)
        if r['place'] is None:
            r['placeText'] = raw


REB_NAME = {'per025': r'(?:אדמו"ר הזקן|רבנו הזקן)', 'per024': r'אדמו"ר האמצעי', 'per023': r'(?:אדמו"ר )?הצמח צדק',
            'per022': r'(?:הרבי |אדמו"ר )?המהר"ש', 'per011': r'(?:הרבי |אדמו"ר )?הרש"ב', 'per001': r'(?:הרבי |אדמו"ר )?הריי"צ',
            'per007': r'(?:הרבי(?! ה)|הרמ"מ)'}
# the title's opening words decide the type; the first match wins
KW = [('birth', r'^הולדת |\sנולדה?\s'), ('death', r'^(?:הסתלקות|פטירת) |\sנפטרה?\b|\sנסתלק'),
      ('marriage', r'^(?:חתונת|נישואי) '), ('leadership', r'נשיאות(?! ארה)'), ('release', r'^(?:שחרור|גאולת) |משתחרר|שוחרר'),
      ('arrest', r'נאסר|מאסר|מעצר|נעצר|נחקר|חקירת'), ('exile', r'הוגלה|מוגלה|מוגלים|לגלות'),
      ('closing', r'נסגר|סגירת'), ('founding', r'^(?:ייסוד|יסוד|הקמת|פתיחת) |מייסד|ייסד|נוסד|הוקם|מקים|נפתח'),
      ('sending', r'שולח את|נשלח|נשלחים|יוצא בשליחות|לשליחות|שד"ר'),
      ('journey', r'נוסע|נסיעת|הנסיעה|מגיע ל|יוצא ל|עולה לארץ|ביקור|מבקר ב'),
      ('move', r'עובר לגור|מעתיק את מושבו|העתקת|עוקר|מתיישב|התיישבות|בורח|בריחת'),
      ('publication', r'מדפיס|הדפסת|נדפס|יוצא לאור|הוצאת|קובץ'),
      ('letter', r'^(?:מכתב|אגרת|מברק|תנחומין)|כותב|משיב|מודיע|מברק')]
CAPTION_OPEN = r'^(?:הולדת|הסתלקות|פטירת|חתונת|נישואי|שחרור|גאולת|מאסר|מאסרו של|חקירת|חקירתו (?:הראשונה|השנייה) של) '
CAPTION_VERB = r'\s+(?:נעצר|נאסר|משתחרר|יוצא לחופשי|מוגלה|נולד|נסתלק|מקבל את הנשיאות|מתחיל לנהוג)'


def classify(r):
    k = r.get('kind')
    if k != 'event':
        t = {'route': 'journey', 'residence': 'residence', 'org': 'institution', 'episode': 'episode',
             'network': 'institution', 'community': 'community'}.get(k, k)
        r['type'] = t
        if k == 'episode':
            r['show'], r['tier'] = 'caption', 1
        elif k == 'route':
            r['show'], r['tier'] = 'line', 2
        elif k == 'residence':
            r['show'], r['tier'] = 'dot', 2
        else:
            r['show'], r['tier'] = 'dot', 2
        return
    title, cat = r.get('title') or '', r.get('category') or ''
    t = None
    for name, rx in KW:
        if re.search(rx, title):
            t = name
            break
    letter, journey = r.pop('_letter', False), r.pop('_journey', False)
    if t is None:
        t = 'letter' if letter else 'journey' if journey or cat == 'מסע' else \
            {'מגורים': 'move', 'ספרייה': 'publication', 'ישיבות ומוסדות': 'institution', 'ישיבות': 'institution',
             'משפחה': 'family', 'מזכירות': 'letter', 'סיוע לרוסיה': 'rescue', 'מאסר והצלה': 'rescue'}.get(cat, 'other')
    r['type'] = t
    pids = r.get('pids') or []
    named = [p for p, rx in REB_NAME.items() if p in pids and re.search(rx, title)]
    if named:
        r['rebbeim'] = [REBBEIM[p] for p in named]
    big = [p for p in named if re.search(CAPTION_OPEN + REB_NAME[p], title) or re.match(REB_NAME[p] + CAPTION_VERB, title)
           or (t == 'marriage' and re.search(r'^(?:חתונת|נישואי) [^,:]{0,30} עם ' + REB_NAME[p], title))
           or (t == 'leadership' and re.match(REB_NAME[p], title))]
    if r.pop('promote', False) and named:
        big = big or named
    if big:
        r['subject'] = REBBEIM[big[0]]
    placed = (r.get('place') or {}).get('lat') is not None and not (r.get('place') or {}).get('region')
    if big and placed:
        r['show'], r['tier'] = 'caption', 1
    elif t in ('journey', 'sending', 'move') and r.get('to') and (r['to'] or {}).get('lat') is not None and placed:
        r['show'], r['tier'] = 'line', 2
    elif placed and (t in ('founding', 'closing', 'institution', 'move', 'journey', 'sending', 'arrest', 'release', 'exile', 'rescue')
                     or big or (named and t not in ('letter', 'other', 'family'))):
        r['show'], r['tier'] = 'dot', 2
    else:
        r['show'], r['tier'] = 'none', 3


def finish(recs, PIDX, place_fn, people=()):
    for pe in people:
        b, d = pe.get('born'), pe.get('died')
        PIDS_PLACE[pe['id']] = ((b.get('place') if isinstance(b, dict) else '') or '', (d.get('place') if isinstance(d, dict) else '') or '')
    for r in recs:
        fix_places(r, PIDX, place_fn)
        for k in ('place', 'to'):
            label(r.get(k))
        for x in (r.get('viaPlaces') or []) + (r.get('alsoAt') or []) + [st.get('place') for st in r.get('stops') or []]:
            label(x)
        classify(r)
        for k in ('_letter', '_journey'):
            r.pop(k, None)
    return recs
