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
    'מילאנו': ('Milan', 45.4642, 9.1900, 0), 'קזבלנקה': ('Casablanca', 33.5731, -7.5898, 0),
    'ראוונא': ('Rivne (Rovno)', 50.6196, 26.2513, 0), 'סלאוויטא': ('Slavuta (Slavita)', 50.3014, 26.8650, 0),
    'ליוזנה': ('Liozna', 55.024, 30.797, 0), 'קובליץ': ('Kublichy', 55.1575, 28.3394, 0),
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
    'פורטוגל': ('Portugal', 38.7223, -9.1393, 1), 'מקנס': ('Meknes', 33.8935, -5.5473, 0),
    'קריית מלאכי': ('Kiryat Malachi', 31.7322, 34.7443, 0),
    'האוהל': ('the Ohel', 40.6960, -73.7375, 0), 'אסף הרופא': ('Assaf HaRofeh hospital', 31.9606, 34.8411, 0), 'סו פולס': ('Sioux Falls, South Dakota', 43.5446, -96.7311, 0), 'ביתו ברחוב פרזידנט': ('1304 President Street', 40.6681, -73.9441, 0), 'גאורגיה': ('Georgia', 41.7151, 44.8271, 1), 'גרוזיה': ('Georgia', 41.7151, 44.8271, 1), 'אוקראינה': ('Ukraine', 50.4501, 30.5234, 1),
    'אשכנז': ('Germany', 52.5200, 13.4050, 1), 'גרמניה': ('Germany', 52.5200, 13.4050, 1), 'אמריקה': ('USA', 40.7128, -74.0060, 1),
}
# the names Chabad uses (owner: "Dnepr", not "Dnipro"), as `label` for captions
CHABAD = {'Lyubavichi': 'Lubavitch', 'Mykolaiv': 'Nikolaev', 'Nizhyn': 'Nezhin', 'Rostov-on-Don': 'Rostov',
          'Pena, Kursk Oblast, Russia': 'Pena', 'Saint Petersburg': 'Petersburg', 'Liozna': 'Liozna', 'Dnipro': 'Yekaterinoslav',
          'Hadiach': 'Haditch', 'Kremenchuk': 'Kremenchug', 'Vitebsk': 'Vitebsk', 'Shchadryn': 'Shchedrin', 'Homel': 'Homel',
          'Babruysk': 'Bobruisk', 'Mogilev': 'Mohilev', 'Vilnius': 'Vilna', 'Kyiv': 'Kiev', 'Kharkiv': 'Kharkov',
          'Babinavichy (Liozna District)': 'Babinovitch', 'Warsaw': 'Warsaw', 'Otwock': 'Otwock', 'Riga': 'Riga'}


ERA = {'Saint Petersburg': [('1914-08', 'Petersburg'), ('1924-01-26', 'Petrograd'), ('1991-09-06', 'Leningrad'), ('9999', 'Petersburg')],
       'Dnipro': [('1926-07', 'Yekaterinoslav'), ('1991-08-24', 'Dnepropetrovsk'), ('9999', 'Dnepr')]}


def label(p, when=None):
    if p and p.get('name') in ERA and when:
        p['label'] = next(l for until, l in ERA[p['name']] if str(when) < until)
        return p
    if p and p.get('name') and 'label' not in p:
        n = p['name']
        if n in CHABAD:
            p['label'] = CHABAD[n]
        elif n.startswith('Lyady'):
            p['label'] = 'Liadi'
        elif n.startswith('Slavuta'):
            p['label'] = 'Slavita'
        elif n.startswith('Hannopil'):
            p['label'] = 'Anipoli'
        elif n.startswith('Haradok'):
            p['label'] = 'Horodok'
        elif n.startswith('Mohyliv-Podilskyi'):
            p['label'] = 'Mohilev on the Dniester'
        elif n.startswith('Ovruch'):
            p['label'] = 'Avrutch'
        elif n.startswith('Mezhyrich'):
            p['label'] = 'Mezritch'
        elif '(Rivne)' in n or n.startswith('Rivne'):
            p['label'] = 'Rovno'
    return p


# veyadata coordinates checked and corrected (veyadata place id: lat, lon, how)
COORD_FIX = {'p5168': (50.4526, 26.8975, 'OpenStreetMap: Ганнопіль, Шепетівський район (Anipoli, where the Maggid passed away; veyadata had 50.15, 26.67, "not checked")'),
             'p5172': (51.0724, 35.9146, 'OpenStreetMap: Пены, Беловский район, Курская область (veyadata had 51.07, 36.3, "not checked on a map")'),
             # (veyadata's point is 2 km east of the town, across the border in Russia: the growth map put the Alter
             # Rebbe's Liadi in Russia)
             'p5137': (54.6003, 31.1678, 'Wikipedia, "Lyady, Vitebsk Region": 54°36′1″N 31°10′4″E; Yad Vashem\'s community page 54.602, 31.172 (veyadata had 54.597, 31.197, 2 km east, in Russia)')}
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


PREP = re.compile(r'(?:^|\s)([במל])(?:-)?((?:ניו |סנט |ארץ |ארצות |תל |פתח |בני |כפר |ריו |סאו |לוס |סן )?[\u05d0-\u05ea\'"]{3,})')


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
    # veyadata writes a journey "A → B" or, in right-to-left text, "A ← B": both read from A to B. ";" separates
    # places; a part tagged (הכותב) / (הנמען) is a letter's writer / recipient.
    segs = [x.strip() for x in raw.split(';') if x.strip()]
    tagged = [x for x in segs if ROLE.search(x)]
    route = next((x for x in segs if '→' in x or '←' in x), None)
    r['placeText'] = raw if len(segs) > 1 or route else r.get('placeText')
    if route:
        pl = [x for x in (_place(y, PIDX, place_fn) for y in re.split(r'→|←', route) if y.strip())]
        if pl:
            r['place'], r['to'] = pl[0], pl[-1]
            if len(pl) > 2:
                r['viaPlaces'] = pl[1:-1]
            if len(pl) > 2 and _same(pl[0], pl[-1]):   # a round trip: the line goes to its farthest stop
                r['to'], r['roundTrip'] = max(pl[1:-1], key=lambda q: _km(pl[0], q)), True
            r['_journey'] = True
        rest = [x for x in segs if x is not route and not ROLE.search(x)]
        if rest:
            r['alsoAt'] = [q for q in (_place(x, PIDX, place_fn) for x in rest) if q]
    elif len(segs) >= 2:
        pl = [_place(x, PIDX, place_fn) for x in segs]
        rec = [i for i, x in enumerate(segs) if re.search(r'נמע|מקבל', x)]
        if rec:
            w = [i for i, x in enumerate(segs) if re.search(r'כותב|שולח', x)]
            i = w[0] if w else next(i for i in range(len(segs)) if i not in rec)
            r['place'], r['to'] = pl[i], pl[rec[0]]
            r['_letter'] = True
        else:
            r['place'] = pl[0]
            r['alsoAt'] = [x for x in pl[1:] if x]
    else:
        r['place'] = _place(raw, PIDX, place_fn)
        if r['place'] is None:
            r['placeText'] = raw
    for k in ('to', 'alsoAt', 'viaPlaces', 'placeText'):
        if not r.get(k):
            r.pop(k, None)


def _km(a, b):
    import math
    if not a or not b or a.get('lat') is None or b.get('lat') is None:
        return 0
    dy, dx = (a['lat'] - b['lat']) * 111, (a['lon'] - b['lon']) * 111 * math.cos(math.radians(a['lat']))
    return (dx * dx + dy * dy) ** .5


def _same(a, b):
    return bool(a and b) and (a.get('name_he') == b.get('name_he') or
                              (a.get('lat') is not None and b.get('lat') is not None and _km(a, b) < 20))


# a Rebbe (or his secretary) writing, instructing, blessing ...: it happened where he sat, so it is not a mark on the map
SPEECH = re.compile(r'^(?:הרבי|אדמו"ר|הרמ"מ|הרש"ג|הצמח צדק|המזכיר|ר\' [^ ]+ [^ ]+)[^:,]{0,14}?\s(?:כותב|מורה|מבקש|מברך|משיב|קורא|נוזף|'
                    r'מוחה|מציע|דורש|תומך|מסכים|מסכם|מעודד|מזרז|מודיע|מתנצל|מתנה|מדריך|ממליץ|שולל|מאשר|מתייחס|מסביר|מבטיח|'
                    r'מזהיר|מעורר|מגיב|פונה|סוקר|מתאר|מספר|אומר|מביע|מחזק|מתריע|מוסר|מבהיר|מבקר את|מעיר|מתלונן|מאריך|מנחה|'
                    r'מטיל|מזמין|מכריז|מבטל|נותן|דן|חוזר על|מעלה|מורה ל|לר\'|לזקני|לוועד|לתלמיד|לאנ"ש|לבנו|לבתו|לחתנו|לאחיו|'
                    r'במכתב|באגרת|במברק|בשיחה|ביומנו|בי"ט)')
# titles that open with a Rebbe (or the Ramam, the Rashag) are a pin only when he moves, founds or is arrested/freed
REBBE_FIRST = re.compile(r'^(?:ה?רבי |אדמו"ר |הרמ"מ|הרש"ג|הצמח צדק|הרז"א)')
REBBE_ACTS = re.compile(r'^(?:ה?רבי |אדמו"ר |הרמ"מ|הרש"ג|הצמח צדק|הרז"א)[^ ]*(?: [^ ]+){0,4}?\s(?:ו?(?:נוסע|עוזב|עוזבים|קובע את מושבו|מעתיק|נרשמים|נוסעים|יוצא|יוצאים|חוזר|חוזרים|שב |מגיע|מגיעים|עובר|'
                        r'עוברים|בורח|טס|מתלווה|מלווה|מבקר ב|מתיישב|מתאכסן|משתטח|נעצר|נאסר|משתחרר|מוגלה|מייסד|מקים|פותח|סוגר|'
                        r'עולה|נכנס ל|יורד|מפליג))')
NOT_HAPPENED = re.compile(r'שמועה|השמועה|(?:^|\s)(?:אינו|אינה|אינם|לא) |מבקשים|מחליט|מסרב|דוחה|מתכנן|תוכנית|בעיני|הוראות|מכתב|אגרת|מברק|'
                          r'יומן|זכרונות|רשימת|מספר על|מתאר|^עד |עדות|קריאת|קורא ל|המלצה|יבקר|יבוא|ייסע|^[^ :]{2,14}: ')
# a line is a person (or a group) moving; letters, money and books stay dots
MOVES = re.compile(r'נוסע|נוסעים|נוסעת|נסיעת|נסיעתו|הנסיעה|יוצא|יוצאת|יוצאים|חוזר|חוזרת|חוזרים|מגיע|מגיעה|מגיעים|עובר|עוברים|'
                   r'בורח|בורחים|בריחת|טס |נשלח|נשלחת|נשלחים|מתלווה|מלווה|מסע|ביקור|מבקר|עולה לארץ|ברגל|מובל|מוגלה|הלוויית')
THINGS = re.compile(r'ספרים|ספרי |כרכי|כתבי היד|כתבי יד|חוברת|חבילות|מברק|כספי|כסף|ויזה|אשרת')
# veyadata's routes that are one journey (a line); the others are collections (shluchim, branches, books ...)
ROUTE_LINE = {'rebbe', 'ramam', 'rashab', 'nesiim', 'family'}
ROUTE_LINE_IDS = {'dubin'}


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
        if r.get('script'):
            r['show'], r['tier'] = 'caption', 1
            r['subject'] = REBBEIM.get(r.get('captionPid'))
        elif k == 'episode':
            r['show'], r['tier'] = 'chapter', 1   # a title card for one of veyadata's main episodes, not a point
        elif k == 'route':
            if r.get('routeKind') in ROUTE_LINE or r['id'].replace('vey-route-', '') in ROUTE_LINE_IDS:
                r['show'], r['tier'] = 'line', 2
            else:   # many people or things: each stop a dot of its own; shown already as records of their own
                r['show'], r['tier'] = 'stops', 2
        elif k == 'residence':   # the Frierdiker Rebbe's addresses: his stays in data/history-lives.json
            r['show'], r['tier'] = 'none', 3
        elif k == 'org' and (not r.get('from') or (r.get('place') or {}).get('region')
                             or re.search(r'קופ|ועד|לשכה|מאמצי|תקומה|ג\'וינט|פדיון', r.get('title') or '')):
            r['show'], r['tier'], r['why'] = 'none', 3, 'a fund or committee, or no date or only a country'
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
    r['type'] = r.pop('typeGiven', None) or t
    t = r['type']
    if t in ('founding', 'closing', 'arrest', 'release', 'sending') and not r.get('script') and _PIDX:
        found = [q for pr, q in _from_title(title, *_PIDX) if pr == ('ל' if t == 'sending' else 'ב')]
        here = r.get('place') or {}
        found = [q for q in found if not q.get('region')]   # a city named in the title, never a country
        if found and here.get('lat') is not None and _km(here, found[0]) > 50:
            r['placeVeyadata'] = here.get('name_he')
            r['place'] = dict(found[0], coordHow='named in the title (veyadata gives ' + (here.get('name_he') or '?') + ')')
    pids = r.get('pids') or []
    named = [p for p, rx in REB_NAME.items() if p in pids and re.search(rx, title)]
    if named:
        r['rebbeim'] = [REBBEIM[p] for p in named]
    big = [p for p in named if re.search(CAPTION_OPEN + REB_NAME[p], title) or re.match(REB_NAME[p] + CAPTION_VERB, title)
           or (t == 'marriage' and re.search(r'^(?:חתונת|נישואי) [^,:]{0,30} עם ' + REB_NAME[p], title))
           or (t == 'leadership' and re.match(REB_NAME[p], title))]
    r.pop('promote', None)
    placed = (r.get('place') or {}).get('lat') is not None and not (r.get('place') or {}).get('region')
    # captions only where captions.py puts them (checked by hand); what the title rules call a big moment is a dot
    if r.get('script'):
        r['show'], r['tier'], r['subject'] = 'caption', 1, REBBEIM.get(r.get('captionPid'))
    elif t in ('journey', 'sending', 'move') and r.get('to') and (r['to'] or {}).get('lat') is not None and placed \
            and MOVES.search(title) and not THINGS.search(title) and not r.get('_letterOnly'):
        r['show'], r['tier'] = 'line', 2
    elif placed and (NOT_HAPPENED.search(title) or (REBBE_FIRST.match(title) and not REBBE_ACTS.match(title))):
        r['show'], r['tier'], r['why'] = 'none', 3, 'not something that happened at this place (a Rebbe writing, deciding, a rumor ...)'
    elif placed and (r.get('from') or '0') < '1745' and not big:
        r['show'], r['tier'], r['why'] = 'none', 3, 'before the Alter Rebbe (background)'
    elif placed and THINGS.search(title) and t in ('sending', 'journey', 'move'):
        r['show'], r['tier'], r['why'] = 'none', 3, 'things sent, not people'
    elif placed and (t in ('founding', 'closing', 'move', 'journey', 'sending', 'arrest', 'release', 'exile') or big):
        if big:
            r['bigMoment'] = REBBEIM[big[0]]
        r['show'], r['tier'] = 'pin', 2   # a moment at a place: it flashes, it does not stay
    else:
        r['show'], r['tier'] = 'none', 3


_PIDX = []


def finish(recs, PIDX, place_fn, people=()):
    _PIDX[:] = [PIDX, place_fn]
    for pe in people:
        b, d = pe.get('born'), pe.get('died')
        PIDS_PLACE[pe['id']] = ((b.get('place') if isinstance(b, dict) else '') or '', (d.get('place') if isinstance(d, dict) else '') or '')
    for r in recs:
        fix_places(r, PIDX, place_fn)
        if r.get('captionPlace'):
            r['captionPlace'] = _place(r['captionPlace']['name_he'], PIDX, place_fn)
        for st in r.get('captionSteps') or []:   # a caption told in stages: each step's place (and line) placed like any other
            for k in ('place', 'to'):
                if isinstance(st.get(k), str):
                    st[k] = label(_place(st[k], PIDX, place_fn), st.get('date') or r.get('from'))
            if st.get('via'):
                st['via'] = [label(_place(x, PIDX, place_fn)) for x in st['via']]
        for k in ('place', 'to', 'captionPlace'):
            label(r.get(k), r.get('captionDate') or r.get('from'))
        for x in (r.get('viaPlaces') or []) + (r.get('alsoAt') or []):
            label(x, r.get('from'))
        for st in r.get('stops') or []:
            label(st.get('place'), st.get('date'))
        classify(r)
        for k in ('_letter', '_journey'):
            r.pop(k, None)
    # a pin or line that is the same moment as a caption (same Rebbe, within ten days, within 50 km) is left to the caption
    import datetime as _dt

    def _d(x):
        x = str(x or '')
        try:
            return _dt.date(int(x[:4]), int(x[5:7] or 6) if len(x) >= 7 else 6, int(x[8:10]) if len(x) >= 10 else 15)
        except ValueError:
            return None
    caps = [r for r in recs if r.get('show') == 'caption']
    for r in recs:
        if r.get('show') not in ('pin', 'line') or r.get('kind') != 'event':
            continue
        d, pid = _d(r.get('from')), (r.get('pids') or [None])[0]
        if r.get('type') in ('founding', 'closing', 'institution'):
            continue

        def far(a, b):
            return _km(a, b) if a and b and a.get('lat') is not None and b.get('lat') is not None else 1e9
        for c in caps:
            cd = _d(c.get('captionDate') or c.get('from'))
            cp = c.get('captionPlace') or c.get('to') or c.get('place')
            if d and cd and pid == c.get('captionPid') and abs((d - cd).days) <= 10 and \
                    (far(r.get('place'), cp) < 50 or far(r.get('place'), c.get('place')) < 50 or far(r.get('to'), cp) < 50):
                r['show'], r['tier'], r['why'] = 'none', 3, 'the same moment as the caption on ' + c['id']
                break
    return recs
