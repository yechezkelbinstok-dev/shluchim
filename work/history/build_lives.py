# The Rebbeim's lives (Dec 11, owner: "zoom into where the Alter Rebbe was born ... Shneur Zalman is born to blank and
# blank in blank ... follow each Rebbe's life on the map"). One entry per Rebbe: birth (parents, place, date), passing,
# leadership, the stays (where he was, from when to when) and the records of his life in data/history-records.json.
# Stays come from veyadata's "who was where when" log (data/veyadata `where`: w=None the Frierdiker Rebbe, 's' the Rebbe
# Rashab, 'r' the Rebbe, 't' others, of which before 1828 the Alter Rebbe and the Mitteler Rebbe), its residences and its
# routes; the seats before 1880 (thin in veyadata) from Chabadpedia (SEATS below).
# Run after build_records.py:   python3 -I work/history/build_lives.py   -> data/history-lives.json
import json, os, re, sys
ROOT = os.getcwd()
sys.path.insert(0, os.path.join(ROOT, 'work/history'))
from classify import COORD_FIX, ALIAS, label  # noqa: E402
V = json.load(open(os.path.join(ROOT, 'data/veyadata/data.json'), encoding='utf-8'))
H = json.load(open(os.path.join(ROOT, 'data/history-records.json'), encoding='utf-8'))['records']
P = {p['id']: p for p in V['places']}
PEO = {p['id']: p for p in V['people']}
PIDX = {}
for _p in V['places']:
    for _n in (_p.get('name_he'), _p.get('name_period'), _p.get('name_modern'), *(_p.get('name_doc_variants') or [])):
        if _n:
            PIDX.setdefault(_n.strip(), _p['id']); PIDX.setdefault(re.sub(r'\s*\(.*?\)', '', _n).strip(), _p['id'])
CPD = 'https://chabadpedia.co.il/wiki/'


HE = {'פיענא': 'פייענא', 'ליוזנה': 'ליאוזנה'}
# the names Chabad uses (owner: "Dnepr", not "Dnipro"), for captions
CHABAD = {'Lyubavichi': 'Lubavitch', 'Mykolaiv': 'Nikolaev', 'Nizhyn': 'Nezhin', 'Rostov-on-Don': 'Rostov',
          'Pena, Kursk Oblast, Russia': 'Pena', 'Saint Petersburg': 'Petersburg', 'Liozna': 'Liozna', 'Lyady': 'Liadi',
          'Dnipro': 'Yekaterinoslav', 'Hadiach': 'Haditch', 'Kremenchuk': 'Kremenchug', 'Vitebsk': 'Vitebsk'}


def place(pid=None, he=None):
    if pid is None and he:
        for c in (he, re.sub(r'\s*\(.*?\)', '', he).strip(), he.split(',')[0].strip()):
            c = HE.get(c, c)
            pid = PIDX.get(c)
            if pid:
                break
    p = P.get(pid) or {}
    if not p and he in ALIAS:
        en, lat, lon, reg = ALIAS[he]
        return {'name': en, 'name_he': he, 'lat': lat, 'lon': lon, 'coordHow': 'alias table (work/history/classify.py)'}
    out = {k: v for k, v in dict(name=p.get('name_modern') or he, name_he=he or p.get('name_he'), lat=p.get('lat'),
                                 lon=p.get('lon'), veyadata=pid, coordCertainty=p.get('coord_certainty')).items() if v not in (None, '')}
    if pid in COORD_FIX:
        out['lat'], out['lon'], out['coordFix'] = COORD_FIX[pid]
    return label(out)


def near(a, b, km=20):
    if a.get('lat') is None or b.get('lat') is None:
        return a.get('veyadata') == b.get('veyadata') and a.get('name_he') == b.get('name_he')
    import math
    dy, dx = (a['lat'] - b['lat']) * 111, (a['lon'] - b['lon']) * 111 * math.cos(math.radians(a['lat']))
    return (dx * dx + dy * dy) ** .5 < km


# who, how veyadata's where-log marks him, and the birth/passing captions (names from Chabadpedia; dates and places
# from veyadata's people records, which cite Wikipedia/Chabadpedia)
REBBEIM = [
    dict(id='alter-rebbe', pid='per025', name='the Alter Rebbe', full='Rabbi Shneur Zalman of Liadi', first='Shneur Zalman',
         parents='Rabbi Baruch and Rebbetzin Rivkah', where=('t', None, '1812-12-31'), cpd='אדמו"ר הזקן',
         leader=dict(start='1776-11-30', how='the chevraya kadisha in Horodok lay the leadership of the Chassidim of '
                     'Lithuania on him (veyadata event e3929); he leads alone from the passing of Rabbi Menachem Mendel of '
                     'Vitebsk (1788)'), died_more='fleeing Napoleon; buried in Haditch'),
    dict(id='mitteler-rebbe', pid='per024', name='the Mitteler Rebbe', full='Rabbi Dovber Schneuri', first='Dovber',
         parents='the Alter Rebbe and Rebbetzin Sterna', where=('t', '1813-01-01', '1827-12-31'), cpd='אדמו"ר האמצעי',
         born_place='ליאזנא', born_src='Chabadpedia: "נולד בט\' בכסלו תקל"ד בעיר ליאזנא"',
         leader=dict(start='1812-12-27', how="from his father's passing")),
    dict(id='tzemach-tzedek', pid='per023', name='the Tzemach Tzedek', full='Rabbi Menachem Mendel Schneersohn',
         first='Menachem Mendel', parents='Rabbi Shalom Shachna and Rebbetzin Devorah Leah, daughter of the Alter Rebbe',
         where=None, cpd='צמח צדק', leader=dict(start='1827-11-28', how="from the Mitteler Rebbe's passing")),
    dict(id='maharash', pid='per022', name='the Rebbe Maharash', full='Rabbi Shmuel Schneersohn', first='Shmuel',
         parents='the Tzemach Tzedek and Rebbetzin Chaya Mushka', where=None, cpd='אדמו"ר המהר"ש',
         leader=dict(start='1866-03-29', how="from his father's passing")),
    dict(id='rashab', pid='per011', name='the Rebbe Rashab', full='Rabbi Sholom Dovber Schneersohn', first='Sholom Dovber',
         parents='the Rebbe Maharash and Rebbetzin Rivkah', where=('s', None, None), cpd='אדמו"ר הרש"ב',
         leader=dict(start='1882-09-26', how="from his father's passing; in full from 1893 (veyadata: \"מתחיל לנהוג את "
                     "נשיאותו במלואה\", Elul 5653)")),
    dict(id='frierdiker-rebbe', pid='per001', name='the Frierdiker Rebbe', full='Rabbi Yosef Yitzchak Schneersohn',
         first='Yosef Yitzchak', parents='the Rebbe Rashab and Rebbetzin Shterna Sarah', where=(None, None, None),
         cpd='אדמו"ר הריי"צ', leader=dict(start='1920-03-21', how="from his father's passing")),
    dict(id='the-rebbe', pid='per007', name='the Rebbe', full='Rabbi Menachem Mendel Schneerson', first='Menachem Mendel',
         parents='Rabbi Levi Yitzchak and Rebbetzin Chana', where=('r', None, None), cpd='הרבי',
         leader=dict(start='1950-01-28', formal='1951-01-17', how="from the Frierdiker Rebbe's passing; accepts the "
                     "leadership formally on 10 Shevat 5711")),
]
# seats veyadata's log does not cover (Chabadpedia), so the map knows where each Rebbe lived between the dated sightings
SEATS = {
    'alter-rebbe': [('ליאזנא', '1745', '1801-07', 'born there; his seat until he moved to Liadi in Av 5561 (veyadata where-log)'),
                    ('ליאדי', '1801-07-24', '1812-08', 'his seat until the flight from Napoleon (veyadata route azr1812)')],
    'mitteler-rebbe': [('ליאזנא', '1773-11-24', '1801-07', "his father's court"), ('ליאדי', '1801-07', '1812-08', "his father's court"),
                       ('ליובאוויטש', '1813', '1827-11', 'settles in Lubavitch, which becomes the seat of Chabad for 102 years')],
    'tzemach-tzedek': [('ליאזנא', '1789', '1801-07', 'raised by his grandfather the Alter Rebbe'),
                       ('ליאדי', '1801-07', '1812-08', 'in the Alter Rebbe\'s court'),
                       ('ליובאוויטש', '1813', '1866-03-29', 'in Lubavitch from 1813, its Rebbe from 1827')],
    'maharash': [('ליובאוויטש', '1834-05-11', '1882-09-26', 'born, lived and passed away in Lubavitch')],
    'rashab': [('ליובאוויטש', '1860-11-05', '1915-10', 'Lubavitch until the move to Rostov in 1915 (veyadata route move1915)'),
               ('רוסטוב', '1915-11', '1920-03-21', 'Rostov-on-Don until his passing')],
    'frierdiker-rebbe': [('ליובאוויטש', '1880-06-21', '1915-10-24', 'born in Lubavitch; there until the move of 1915'),
                         ('רוסטוב', '1915-11-03', '1924-06', 'Rostov (veyadata route move1915; event e032)'),
                         ('לנינגראד', '1924-06', '1927-10-20', 'Leningrad until he leaves the Soviet Union (e032, e052)'),
                         ('ריגא', '1927-10-21', '1933-08-22', 'Riga (e053; route poland, stop 21)'),
                         ('ווארשא', '1933-08-22', '1935-09-23', 'Warsaw (route poland)'),
                         ('אטוואצק', '1935-09-23', '1939-09-04', 'settles in Otwock (e209) until the war (route rescue)'),
                         ('ווארשא', '1939-09-04', '1939-12-14', 'besieged Warsaw (route rescue)'),
                         ('ריגא', '1939-12-17', '1940-03-04', 'Riga (route rescue)'),
                         ('770 איסטרן פארקוויי', '1940-03-19', '1950-01-28', 'New York; at 770 from Elul 5700 (route rescue, stop 19)')],
    'the-rebbe': [('ניקולייב', '1902-04-18', '1909', 'born in Nikolaev'),
                  ('יקטרינוסלב', '1909', '1927', 'his father becomes Rabbi of Yekaterinoslav in 1909'),
                  ('ברלין', '1929-01-21', '1933-03-09', 'Berlin, from 10 Shevat 5689 (veyadata route ramam)'),
                  ('פריז', '1933-03-09', '1940-06-11', 'Paris until the German invasion (route ramam)'),
                  ('ניס', '1940-08-29', '1941-05-05', 'Vichy, then Nice (route ramam, stops 53-54)'),
                  ('ברוקלין', '1941-06-23', '1994-06-12', 'arrives in New York on 28 Sivan 5701; Crown Heights until his passing')],
}


def gd(s):
    m = re.match(r'\d{4}(?:-\d{2}(?:-\d{2})?)?', str(s or ''))
    return m.group(0) if m else None


def stays_for(spec):
    w, lo, hi = spec
    pts = [x for x in V['where'] if x.get('w') == w and gd(x.get('g')) and (not lo or x['g'] >= lo) and (not hi or x['g'] <= hi)]
    pts.sort(key=lambda x: x['g'])
    out = []
    for x in pts:
        pl = label(place(x.get('p'), x.get('ph')), x['g'])
        if out and near(out[-1]['place'], pl):
            s = out[-1]
            s['to'] = gd(x['g']); s['n'] += 1; s['weak'] = s['weak'] and bool(x.get('weak'))
            if x.get('s') and len(s['sources']) < 3 and x['s'] not in s['sources']:
                s['sources'].append(x['s'])
            continue
        out.append({'place': pl, 'from': gd(x['g']), 'to': gd(x['g']), 'n': 1,
                    'weak': bool(x.get('weak')), 'address': x.get('a') or None, 'sources': [x['s']] if x.get('s') else [],
                    'line': (x.get('ev') or '')[:200]})
    for s in out:
        for k in ('address', 'sources'):
            if not s.get(k):
                s.pop(k, None)
        if not s['weak']:
            s.pop('weak')
    return out


def who_match(names, r):
    he = PEO[r['pid']]['name_he']
    keys = {'per025': ['אדמו"ר הזקן'], 'per024': ['אדמו"ר האמצעי'], 'per023': ['הצמח צדק'], 'per022': ['המהר"ש'],
            'per011': ['הרש"ב'], 'per001': ['הריי"צ'], 'per007': ['הרמ"מ', '(הרבי)', 'הרבי והרבנית']}[r['pid']]
    return any(k in (n or '') for n in names for k in keys) or he in names


lives = []
for r in REBBEIM:
    pe = PEO[r['pid']]
    b, d = pe.get('born') or {}, pe.get('died') or {}
    bp = place(he=r.get('born_place') or b.get('place'))
    if r.get('born_place'):
        bp['coordHow'] = 'our research: ' + r['born_src']
    dp = place(he=d.get('place'))
    # birth and passing: the hand-checked captions (work/history/captions.py) when there is one
    cap = {x.get('captionRole'): x for x in H if x.get('captionPid') == r['pid'] and x.get('captionRole')}
    cb, cd = cap.get('born') or {}, cap.get('died') or {}
    born = dict(date=cb.get('from') or b.get('greg'), heb=cb.get('captionHeb') or b.get('heb'), place=cb.get('place') or bp,
                source=cb.get('captionSource') or b.get('source'), record=cb.get('id'), detail=cb.get('captionDetail'),
                caption=cb.get('caption') or f"{r['first']} is born to {r['parents']} in {bp.get('label') or bp.get('name', '?')}")
    died = dict(date=cd.get('from') or d.get('greg'), heb=cd.get('captionHeb') or d.get('heb'), place=cd.get('place') or dp,
                source=cd.get('captionSource') or d.get('source'), record=cd.get('id'), caption=cd.get('caption'),
                detail=cd.get('captionDetail'))
    stays = stays_for(r['where']) if r['where'] else []
    seats = [dict(place=label(place(he=n), f), **{'from': f}, to=t, note=note) for n, f, t, note in SEATS.get(r['id'], [])]
    recs_of = [x for x in H if x.get('kind') == 'event' and (x.get('pids') or [None])[0] == r['pid']]
    moments = [x['id'] for x in sorted((x for x in H if x.get('captionPid') == r['pid']),
                                       key=lambda x: str(x.get('captionDate') or x.get('from')))]
    routes = [x['id'] for x in H if x.get('kind') == 'route' and who_match(x.get('who') or [], r)]
    res = [x['id'] for x in H if x.get('kind') == 'residence' and who_match(x.get('who') or [], r)]
    lives.append(dict(id=r['id'], name=r['name'], fullName=r['full'], name_he=pe.get('name_he'), veyadata=r['pid'],
                      chabadpedia=CPD + r['cpd'].replace(' ', '_'), born=born, died=died, leader=r['leader'],
                      seats=seats, stays=stays, moments=moments, routes=routes, residences=res,
                      events=[x['id'] for x in recs_of if x.get('show') in ('pin', 'line', 'dot')],
                      counts=dict(stays=len(stays), sightings=sum(s['n'] for s in stays), events=len(recs_of),
                                  shown=sum(1 for x in recs_of if x.get('show') in ('pin', 'line', 'dot')))))
OUT = {'about': "The Rebbeim's lives, for the map video: birth (parents, place, date) and passing with a caption each, "
                "the leadership, the seats (where each lived, Chabadpedia), the stays (where he was from when to when, "
                "merged from veyadata's dated where-log, one row per run of sightings in one place), and the ids of his "
                "records in data/history-records.json (moments = tier-1 captions, events shown on the map, routes, "
                "residences); `timeline` is every caption in the order the video plays them, one timeline by date. Built by work/history/build_lives.py. Credit: veyadata.org (וידעת – מאגר מחקר ומפה לתולדות חב\"ד).",
       'lives': lives,
       # the video's order: every caption on one timeline by date (captions.py `order`), so a Rebbe's birth and wedding
       # play inside his father's years (owner, Dec 11)
       'timeline': [dict(order=x['script'], id=x['id'], rebbe=x.get('captionPid'), date=x.get('captionDate') or x.get('from'),
                         heb=x.get('captionHeb'), caption=x.get('caption'), label=x.get('captionLabel'),
                         steps=[dict(text=st.get('text'), date=st.get('date'), heb=st.get('heb')) for st in x.get('captionSteps') or []])
                    for x in sorted((x for x in H if x.get('script')), key=lambda x: x['script'])]}
json.dump(OUT, open(os.path.join(ROOT, 'data/history-lives.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for x in lives:
    print(x['id'], x['born']['caption'], '|', x['died']['caption'], '|', x['counts'], '| moments', len(x['moments']),
          'routes', len(x['routes']), 'res', len(x['residences']))
