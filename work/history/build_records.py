# History records (Dec 9): who was sent, by whom, from where, to where, from when, until when, and what they set up.
# The end result is the complete sourced history of Lubavitch (who, where, when, what); the map video is one thing made
# from it at the end (owner, Dec 8: "show that the Mittler Rebbe sent someone there ... and then you could show him
# sending people across the country"). Each record stands on its own; one that ended simply ends (owner: "Why does
# there have to be continuity?"). Chains are links: `sentByRecord` is the record of whoever (or whichever branch) sent
# this one, `sentFrom` where it came from.
# Sources: veyadata.org (data/veyadata; credit: וידעת – מאגר מחקר ומפה לתולדות חב"ד) for the Rebbe Rayatz's shluchim
# network (1916-1943) and the Tomchei Tmimim branches in the former Soviet Union (1897-1946), its Hebrew kept as is;
# and our own research (MANUAL below: Chabadpedia, Queens Jewish Link, Beis Moshiach), FSU outside Russia/Ukraine first.
# Writes data/history-records.json.   python3 -I work/history/build_records.py
import json, os, re, urllib.parse
ROOT = os.getcwd()
V = json.load(open(os.path.join(ROOT, 'data/veyadata/data.json'), encoding='utf-8'))
P = {p['id']: p for p in V['places']}
PEO = {p['id']: p for p in V['people']}
FSU = {'בלארוס', 'ליטא', 'לטביה', 'גאורגיה', 'קזחסטן', 'אוזבקיסטן', "אזרבייג'ן", 'מולדובה', 'אסטוניה', 'ארמניה',
       'קירגיזסטן', 'רוסיה', 'אוקראינה', 'אוקראינה (קרים)', 'קרים (שנוי במחלוקת)'}
VEY = 'veyadata.org'


def cpd(t):
    return 'https://chabadpedia.co.il/wiki/' + urllib.parse.quote(t.replace(' ', '_'))


def place(pid, he=None):
    p = P.get(pid) or {}
    return {k: v for k, v in dict(name=p.get('name_modern') or he or p.get('name_he') or '', name_he=he or p.get('name_he') or '',
                                  country_he=p.get('country_modern') or '', lat=p.get('lat'), lon=p.get('lon'),
                                  veyadata=pid, coordCertainty=p.get('coord_certainty')).items() if v not in ('', None)}


def year(s):
    m = re.match(r'(\d{4})', str(s or ''))
    return int(m.group(1)) if m else None


recs = []
# ---- 1. The Rebbe Rayatz's shluchim network (veyadata route "שליחי הרבי הריי"צ ברחבי רוסיה")
R = next(r for r in V['routes'] if r['title_he'].startswith('שליחי הרבי הריי"צ'))
LBL = {b['key']: b['label_he'] for b in R['branches']}
ST = {s['n']: s for s in R['stops']}
byplace = {}  # (branch, actor, place) -> record
for s in R['stops']:
    br = s.get('branch')
    lead = LBL.get(br, '').split(' – ')[0]
    actor = s.get('actor') or lead
    prev = ST.get(s.get('from'))
    key = (br, actor, s.get('place_id'))
    ev = {k: v for k, v in dict(date=s.get('date_iso'), heb=s.get('heb_date'), title=s.get('title_he'), text=s.get('text_he'),
                                 sources=s.get('sources'), certainty=s.get('certainty'), veyadata=f"route {R['id']} stop {s['n']}").items() if v}
    if key in byplace:
        byplace[key]['events'].append(ev); continue
    rid = f"vey-{R['id']}-{s['n']}"
    rec = dict(id=rid, kind='shlichus', title=s.get('title_he'), who=[actor] if actor else [],
               sentBy='the Rebbe Rashab' if (year(s.get('date_iso')) or 9999) < 1920 else 'the Rebbe Rayatz',
               network=LBL.get(br), place=place(s.get('place_id'), s.get('place_he')), **{'from': s.get('date_iso')},
               end=None, events=[ev], certainty=s.get('certainty'), sources=s.get('sources') or [],
               via=f"{VEY}: route '{R['title_he']}', stop {s['n']}", pids=s.get('pids') or [])
    names = {actor}
    for q in s.get('pids') or []:  # the man himself among the people named at this stop
        pp = PEO.get(q) or {}
        if actor and (pp.get('name_he') == actor or actor in (pp.get('aliases') or [])):
            rec['pid'] = q; break
    if prev:
        rec['sentFrom'] = place(prev.get('place_id'), prev.get('place_he'))
        pk = (prev.get('branch'), prev.get('actor') or lead, prev.get('place_id'))
        if pk in byplace:
            rec['after'] = byplace[pk]['id']
            if (prev.get('actor') or lead) == actor and byplace[pk]['end'] is None:  # he moved on: the earlier one ends
                byplace[pk]['end'] = s.get('date_iso'); byplace[pk]['endHow'] = 'moved on (the next stop)'
    byplace[key] = rec
    recs.append(rec)
# a stop with no end: the same man's next stop anywhere in the route, else his death (both flagged to revisit)
route = [r for r in recs if r['id'].startswith(f"vey-{R['id']}-")]
for r in route:
    me = r.get('pid')
    if r['end'] or not me:
        continue
    later = sorted((x for x in route if x.get('pid') == me and (x['from'] or '') > (r['from'] or '')
                    and x['place'] != r['place']), key=lambda x: x['from'])
    died = ((PEO.get(me) or {}).get('died') or {}).get('greg')
    if later:
        r['end'] = later[0]['from']; r['endHow'] = f"placeholder: his next stop in the route ({later[0]['id']}); revisit"
    elif died:
        r['end'] = died; r['endHow'] = 'placeholder: his death (veyadata people); revisit'
    else:
        continue
    r['endIsPlaceholder'] = True
# ---- 2. Tomchei Tmimim branches in the former Soviet Union (veyadata yeshivas)
YS = {y['id']: y for y in V['yeshivas']}
for y in V['yeshivas']:
    # (Dec 11: all 111 branches, not only the former Soviet Union's)
    o, c = y.get('opened') or {}, y.get('closed') or {}
    par = YS.get(y.get('parent_id'))
    rec = dict(id='vey-' + y['id'], kind='yeshiva', title=y['name_he'], who=[x.get('name_he') for x in y.get('staff') or []],
               staff=[{k: v for k, v in x.items() if v and k != 'pid'} for x in y.get('staff') or []],
               place=place(y.get('place_id'), y.get('place_he')), **{'from': o.get('greg') or None}, end=c.get('greg') or None,
               fromHe=o.get('heb'), endHe=c.get('heb'), endCause=y.get('end_cause_he'),
               students=y.get('students') or [], certainty=y.get('certainty'),
               sources=list(dict.fromkeys(x for x in [o.get('source'), c.get('source')] + list(y.get('sources') or []) if x)),
               note=y.get('support_he'), via=f"{VEY}: yeshiva {y['id']}")
    rec['sentBy'] = 'the Rebbe Rashab' if (year(o.get('greg')) or 9999) < 1920 else 'the Rebbe Rayatz'
    if par:
        rec['sentByRecord'] = 'vey-' + par['id']; rec['sentFrom'] = place(par.get('place_id'), par.get('place_he'))
    if y.get('successor_id'):
        rec['successor'] = 'vey-' + y['successor_id']
    recs.append({k: v for k, v in rec.items() if v not in (None, '', [])} | {'end': rec['end'], 'from': rec['from']})
# ---- 2b. The rest of veyadata (Dec 11, owner: "start pulling in veyadata"; the whole history of Lubavitch, back to the
# Alter Rebbe and before): its dated events, journeys (routes), residences, organizations and main episodes, Hebrew kept.
TX = json.load(open(os.path.join(ROOT, 'data/veyadata/text.json'), encoding='utf-8')).get('e', {})
PIDX = {}
for _p in V['places']:
    for _n in (_p.get('name_he'), _p.get('name_period'), _p.get('name_modern'), *(_p.get('name_doc_variants') or [])):
        if _n:
            PIDX.setdefault(_n.strip(), _p['id']); PIDX.setdefault(re.sub(r'\s*\(.*?\)', '', _n).strip(), _p['id'])
def place_by_name(n):
    n = (n or '').strip()
    if not n:
        return None
    for c in [n, re.sub(r'\s*\(.*?\)', '', n).strip()] + [x.strip() for x in re.split(r'[,–/]| - ', n)]:
        if c in PIDX:
            return place(PIDX[c], n)
    return {'name': n, 'name_he': n}
def gdate(*xs):
    for x in xs:
        m = re.search(r'\d{4}(?:-\d{2}(?:-\d{2})?)?', str(x or ''))
        if m:
            return m.group(0)
    return None
def clean(r):
    return {k: v for k, v in r.items() if v not in (None, '', [], {})} | {'end': r.get('end'), 'from': r.get('from')}
for e in V['events']:
    d = gdate(e.get('greg_sort'), e.get('greg_date'))
    t = TX.get(e['id']) or {}
    recs.append(clean(dict(id='vey-' + e['id'], kind='event', title=e.get('title'), category=e.get('category'),
                           who=e.get('people') or [], pids=e.get('pids') or [], place=place_by_name(e.get('place')),
                           **{'from': d}, end=d, point=True, heb=e.get('heb_date'), gregText=e.get('greg_date'),
                           precision=e.get('precision'), certainty=e.get('certainty'), inScope=e.get('in_scope'),
                           sources=t.get('sources') or [], text=(t.get('details') or '')[:1500], conflict=t.get('conflict'),
                           via=f"{VEY}: event {e['id']}")))
for rt in V['routes']:
    stops = [{k: v for k, v in dict(n=x.get('n'), prev=x.get('from'), place=place(x.get('place_id'), x.get('place_he')),
                                     date=x.get('date_iso'), dateEnd=x.get('date_end_iso'), heb=x.get('heb_date'),
                                     title=x.get('title_he'), branch=x.get('branch'), actor=x.get('actor'),
                                     sources=x.get('sources'), certainty=x.get('certainty')).items() if v not in (None, '', [])}
             for x in rt.get('stops') or []]
    ds = sorted(d for x in stops for d in [x.get('date'), x.get('dateEnd')] if d)
    recs.append(clean(dict(id='vey-route-' + rt['id'], kind='route', title=rt.get('title_he'), subtitle=rt.get('subtitle_he'),
                           who=[rt['who_he']] if rt.get('who_he') else [], routeKind=rt.get('kind'),
                           place=stops[0]['place'] if stops else None, **{'from': ds[0] if ds else None},
                           end=ds[-1] if ds else None, text=rt.get('summary_he'), stops=stops,
                           via=f"{VEY}: route {rt['id']}")))
for r in V['residences']:
    recs.append(clean(dict(id='vey-' + r['id'], kind='residence', title=r.get('name_he'), veyType=r.get('type'),
                           place=place(r.get('place_id'), r.get('city_he')), address=r.get('address_he'),
                           **{'from': gdate((r.get('from') or {}).get('greg'))}, end=gdate((r.get('to') or {}).get('greg')),
                           fromHe=(r.get('from') or {}).get('heb'), endHe=(r.get('to') or {}).get('heb'),
                           who=[x.get('name_he') for x in r.get('residents') or [] if x.get('name_he')],
                           text=(r.get('desc_he') or '')[:1500], via=f"{VEY}: residence {r['id']}")))
for o in V['orgs']:
    recs.append(clean(dict(id='vey-' + o['id'], kind='org', title=o.get('name_he'), veyType=o.get('type'),
                           place=place(o.get('place_id'), o.get('country_he')),
                           **{'from': gdate((o.get('founded') or {}).get('greg'))}, end=gdate((o.get('ended') or {}).get('greg')),
                           fromHe=(o.get('founded') or {}).get('heb'), endHe=(o.get('ended') or {}).get('heb'),
                           text=(o.get('purpose_he') or '')[:1500], via=f"{VEY}: org {o['id']}")))
for m in V['majors']:
    ph = [{k: v for k, v in dict(date=gdate(x.get('greg')), heb=x.get('heb'), place=place(x['place_id'], x.get('place_he'))
                                 if x.get('place_id') else None, text=(x.get('text_he') or '')[:400]).items() if v}
          for x in m.get('phases') or []]
    recs.append(clean(dict(id='vey-' + m['id'], kind='episode', title=m.get('name_he'), heb=m.get('date_he'), phases=ph,
                           place=next((x['place'] for x in ph if x.get('place')), None),
                           **{'from': gdate(m.get('from'))}, end=gdate(m.get('to')), text=(m.get('summary_he') or '')[:2000],
                           via=f"{VEY}: main episode {m['id']}")))
# ---- 3. Our own research (FSU outside Russia/Ukraine, Dec 8-9)
QJL = ('https://www.queensjewishlink.com/index.php/local/20-community-corner/by-sergey-kadinsky/'
       '12106-rabbi-emanuel-shimonov-reflects-on-30-years-since-immigrating')
BM = 'https://beismoshiach.org/articles/chabad-empire-in-kazakhstan.html'
CITY = {'Samarkand': (39.6547, 66.9758, 'p496'), 'Tashkent': (41.2995, 69.2401, 'p505'), 'Almaty': (43.2389, 76.8897, 'p620'),
        'Hebron': (31.5326, 35.0998, None), 'Jerusalem': (31.7683, 35.2137, None), 'Georgia': (42.2662, 42.7180, 'p031'),
        'Munich': (48.1351, 11.5820, None), 'Bucharest': (44.4268, 26.1025, None), 'Kfar Chabad': (31.9886, 34.8522, None),
        'Kiryat Gat': (31.6100, 34.7642, None), 'Kishinev': (47.0105, 28.8638, None), 'Bender': (46.8303, 29.4740, None)}
MDA = 'https://chabad.md/'
MDA_BIO = MDA + '%d1%80%d0%b0%d0%b2%d0%b2%d0%b8%d0%bd-%d1%81-%d1%83%d0%bb%d0%b8%d1%86%d1%8b-%d1%85%d0%b0%d0%b1%d0%b0%d0%b4-%d0%bb%d1%8e%d0%b1%d0%b0%d0%b2%d0%b8%d1%87/'
MDA_PATH = MDA + '%d0%bf%d1%83%d1%82%d1%8c-%d0%bf%d0%be%d1%81%d0%bb%d0%b0%d0%bd%d0%bd%d0%b8%d0%ba%d0%b0/'


def pl(c):
    lat, lon, vid = CITY[c]
    return {k: v for k, v in dict(name=c, lat=lat, lon=lon, veyadata=vid).items() if v}


def M(i, kind, title, who, city, frm, end, sources, quote, sentBy='', sentFrom=None, sentByRecord=None, **kw):
    r = dict(id=i, kind=kind, title=title, who=who, sentBy=sentBy, place=pl(city), **{'from': frm}, end=end,
             sources=sources, quote=quote, via='our research')
    if sentFrom: r['sentFrom'] = pl(sentFrom)
    if sentByRecord: r['sentByRecord'] = sentByRecord
    r.update(kw)
    return {k: v for k, v in r.items() if v not in ('', None, [])} | {'end': end}


MANUAL = [
    M('sam-eliezrov', 'shlichus', "Rabbi Shlomo Yehuda Leib Eliezrov, the Rebbe Rashab's shliach to Samarkand: rav of the "
      "city and of its Bukharan community, with a beis din", ['Rabbi Shlomo Yehuda Leib Eliezrov'], 'Samarkand', '1890', '1920',
      [QJL, cpd('אוזבקיסטן'), cpd('חזקיהו קייקוב')],
      "Queens Jewish Link (5 Feb 2025): 'Chabad shliach Rabbi Shlomo Leib Eliezrov, who settled in Samarkand in 1890'; "
      "Chabadpedia (Uzbekistan): sent 'בשנת תרנ\"ב (ואולי אף מספר שנים קודם) מטעם העדה הספרדית בחברון ובברכת רבו אדמו\"ר "
      "הרש\"ב' (in 5652 or a few years earlier, by Hebron's Sephardic community with the Rebbe Rashab's blessing); "
      "Chabadpedia (Kaikov): 'בשנת תר\"פ כאשר הרב אליעזרוב השלים את שליחותו' (in 5680, 1920, he finished his shlichus).",
      sentBy="the Rebbe Rashab (and Hebron's Sephardic community)", sentFrom='Hebron',
      fromNote='1890 (Queens Jewish Link); Chabadpedia: 1892 or a few years earlier'),
    M('sam-naeh', 'shlichus', "Rabbi Avraham Chaim Naeh, sent in his uncle Eliezrov's place: taught boys and men, fixed the "
      "shechita, printed 'Chinuch LaNaar' (tefillin laws in Hebrew and Bukhori)", ['Rabbi Avraham Chaim Naeh'], 'Samarkand',
      '1911', None, [cpd('סמרקנד')],
      "'בשנת תרע\"א, כשהיה בגיל 21 שנים, יצא הרב נאה בשליחות אדמו\"ר הרש\"ב, לעיר סמרקנד ... למלאות את מקום דודו'; at the end "
      "of the shlichus he went to Lubavitch.", sentBy='the Rebbe Rashab', sentFrom='Jerusalem', sentByRecord='sam-eliezrov',
      revisit='When his shlichus ended was not found (Nodah BaShiurim, ch. 4).'),
    M('sam-kaikov', 'shlichus', "Rabbi Chizkiyahu Kaikov, Eliezrov's student, sent back by him to be rav; later chief rabbi "
      "of Samarkand and one of the heads of its Chabad group: underground chadarim, mikvaos (the Rebbe Rayatz's shlichus to "
      "him, 5686), shochtim; arrested 1949, sentenced to 25 years, freed after Stalin's death", ['Rabbi Chizkiyahu Kaikov'],
      'Samarkand', '1920', '1966', [cpd('חזקיהו קייקוב')],
      "'בשנת תר\"פ ... מנע ממנו הרב אליעזרוב להמשיך איתו לארץ ישראל והורה לו לחזור לסמרקנד ולמלא את תפקידו כרב'; died 10 "
      "Teves 5726.", sentBy='Eliezrov; the Rebbe Rayatz (mikvaos, 5686)', sentByRecord='sam-eliezrov'),
    M('sam-shakarov', 'institution', "Rabbi Daniel Shakarov's yeshiva (he was Eliezrov's student), taken underground when "
      "it was closed: chadarim for Bukharan boys 'under a method created by Chabad' (ten who each taught ten)",
      ['Rabbi Daniel Shakarov'], 'Samarkand', '1930', '1986', [QJL],
      "Queens Jewish Link (5 Feb 2025), Rabbi Emanuel Shimonov: 'In the early Soviet years, Rabbi Shakarov operated a "
      "yeshivah. When it was closed by the government in 1930, he took the classes underground, continuing to educate "
      "generations of Bukharian youths during the Soviet period.'", teacher='sam-eliezrov',
      fromNote='1930, when it went underground; the yeshiva itself from the early Soviet years',
      endIsPlaceholder=True, revisit="End: 'during the Soviet period'; 1986 is glasnost. Revisit (Niyazov, 'Defiance in Samarkand')."),
    M('sam-community', 'community', "The Chabad community of Samarkand (the war refugees and those who stayed after 1946): "
      "three minyanim every Shabbos, farbrengens, an underground yeshiva (refounded in the 5720s with ten students under "
      "Rabbi Michoel Mishulovin), Rabbi Eliyahu Levin its rav (died 1968)",
      ['Rabbi Eliyahu Levin', 'Rabbi Michoel Mishulovin', 'Rabbi Hillel Zaltzman', 'Rabbi Mendel Futerfas'], 'Samarkand',
      '1941', '1972', [cpd('סמרקנד'), cpd('אוזבקיסטן'), cpd('אליהו לוין')],
      "'עד התחלות שנות הלמ\"דים הראשונות, חסידי חב\"ד בסמרקנד החזיקו מדי שבת 3 מניינים'; 'בשנות הלמ\"דים הראשונות עלו רוב "
      "מוחלט של אנ\"ש לארץ הקודש'.", endIsPlaceholder=True, revisit="End: 'the early 5730s' (1970-1973)."),
    M('sam-shimonov', 'shlichus', "Rabbi Emanuel Shimonov, the Rebbe's shliach and the city's rabbi (born in Samarkand 1961, "
      "taught in its underground cheder); then chief rabbi of Uzbekistan from Tashkent for about three years",
      ['Rabbi Emanuel Shimonov'], 'Samarkand', '1990', '1994', [cpd('סמרקנד'), QJL],
      "Chabadpedia: 'הרב עמנואל שמעונוב - שליח ורב העיר בשנות הנ''; Queens Jewish Link: his family left for Queens in 1994.",
      sentBy='the Rebbe', teacher='sam-shakarov', fromIsPlaceholder=True, revisitFrom="Start: 'in the 5750s'."),
    M('tas-community', 'community', "The Chabad community of Tashkent: war refugees from summer 1941 (part of the Moscow "
      "community moved there in 1942), a Chabad shul, an underground mikvah, chadarim (Rabbi Aharon Chazan's four for other "
      "children, about 80, from 5704); its rav in the war Rabbi Shneur Zalman Garelik, then Rabbi Yaakov Shneur Zalman "
      "Pevzner (Bober)", ['Rabbi Shneur Zalman Garelik', 'Rabbi Yaakov Shneur Zalman Pevzner', 'Rabbi Aharon Chazan',
                         'Rabbi Mordechai Kozliner', 'Reb Shaul Moshe Klein'], 'Tashkent', '1941', '1971',
      [cpd('טשקנט'), cpd('יעקב שניאור זלמן פבזנר'), cpd('שואל משה קליין'), cpd('אבא דוד גורביץ')],
      "'החסידים החלו להגיע לטשקנט בקיץ תש\"א'; the community lasted 'עד שנות הלמ\"דים הראשונות'. Pevzner died there 13 Nisan "
      "5731; its leaders left in 1971 (Pressman and Gurevitch in 5731, Kozliner early 5732, Klein 19 Kislev 5732).",
      endNote='1971: its rav died and its leaders left; a few stayed'),
    M('tas-tt', 'yeshiva', "Tomchei Tmimim Tashkent (about 60 boys in the war; the seat of Rabbi Yona HaKohen)",
      ['Rabbi Shlomo Chaim Kesselman', 'Rabbi Yona HaKohen'], 'Tashkent', '1943', '1969', [cpd('שואל משה קליין')],
      "Klein came to Tashkent at 16 and joined the bochurim 'שהיוותה את הבסיס להקמתה של ישיבת תומכי תמימים טשקנט'; it "
      "closed 'בשלהי שנות הכ\"פים'.", sentBy='the Rebbe Rayatz', endIsPlaceholder=True, revisit="End: 'the end of the 5720s'."),
    M('alm-shul', 'community', "Almaty's Chabad shul, set up by the war refugees", [], 'Almaty', '1945', '1994',
      [cpd('קזחסטן'), BM], "Chabadpedia: 'בזמן זה הוקם בית כנסת חב\"די שפעל עד שנות הנו\"נים'. In 1994 Rabbi Yeshaya Cohen found "
      "the shul open only on Shabbos 10:00-12:00, with a gabbai and no rav (Beis Moshiach, 2019).",
      fromNote="'after the end of WWII'", endIsPlaceholder=True, revisit="End: 'until the 5750s'; 1994 is when Cohen came."),
    M('alm-liberow', 'shlichus', "Rabbi Hillel Liberow, rav and shochet of Almaty's community, kept there by the Rebbe",
      ['Rabbi Hillel Liberow'], 'Almaty', '1945', '1982', [cpd('הלל ליברוב'), BM],
      "'שימש כרב הקהילה והשוחט באלמא אטא במשך כמה שנים'; 'הרבי ענה שעליו להישאר באלמא אטא'; died there 8 Cheshvan 5743.",
      sentBy='the Rebbe (told him to stay)', fromIsPlaceholder=True, revisitFrom='When he became rav was not found.',
      earlier="He is the Hillel Liberow the Rebbe Rayatz sent in mid-Tammuz 5681 (1921) to be mashpia of the Chabad community "
              "of Orsha (Chabadpedia), then to Polotsk (veyadata); 'after' points to his Polotsk record."),
    M('alm-nimotin', 'shlichus', "Rabbi Yosef Nimotin: a mikvah in his home, and the upkeep of the Ohel of Rabbi Levi Yitzchak",
      ['Rabbi Yosef Nimotin'], 'Almaty', '1944', '1979', [cpd('יוסף נימוטין')],
      "'לאחר פטירתו של ר' לוי יצחק עסק באחזקת וניקיון הציון עד יציאתו מרוסיה בשנת תשל\"ט'; 'הקים בביתו מקוה טהרה'."),
    M('geo-shluchim', 'network', "The Chabad shluchim in Georgia, from Levitin's first network to the 1946 exit",
      ['Rabbi Shmuel Levitin'], 'Georgia', '1916', '1946', [cpd('גאורגיה')],
      "'השליח הראשון היה הרב שמואל לויטין שנשלח בשנת תרע\"ו לעיר כותאיס'; 'הרב לויטין הביא תחתיו כעשרים משפחות נוספות של "
      "חסידי חב\"ד, שהתמנו בקהילות השונות כרבנים, מלמדים ושוחטים'; 'בשנת תש\"ו עזבו השלוחים את גיאורגיה'.",
      sentBy='the Rebbe Rashab, then the Rebbe Rayatz', parts='the Georgia records from veyadata (Levitin, Slavin, Perlov, '
      'Zuber, Yakobashvili, Sasonkin in Batumi, and Tomchei Tmimim Kutaisi, Kulashi, Sinaki)'),
    # ---- Rabbi Zalman Abelsky: from the underground yeshiva in Samarkand to Romania, Israel, and Kishinev (chabad.md)
    M('abelsky-romania', 'shlichus', "Rabbi Zalman Abelsky, the Rebbe Rayatz's shliach to Romania: Jewish education in "
      "Bucharest, and helping refugees across the border", ['Rabbi Zalman Abelsky'], 'Bucharest', '1948', '1951',
      [MDA_BIO, MDA_PATH, MDA + 'twenty-years-later/'],
      "Abelsky (born Moscow 1927) learned in the underground yeshiva in Samarkand, which was taken to Europe in 1946: 'Наша "
      "ешива была в лагере Вальдштадт под Мюнхеном, там я проучился целый год. Оттуда в 1948 году меня еще предыдущий, "
      "шестой Ребе направил в Румынию посланником' (our yeshiva was in the Waldstadt camp near Munich ... from there in 1948 "
      "the sixth Rebbe sent me to Romania as a shliach); 'Шлихус в Румынии продлился три года' (three years).",
      sentBy='the Rebbe Rayatz', sentFrom='Munich', studiedAt='vey-ysh058',
      fromNote="sent from the yeshiva in the DP camp near Munich, the Samarkand yeshiva's continuation"),
    M('abelsky-israel', 'shlichus', "Rabbi Zalman Abelsky in Israel: teacher, then director of the Chabad schools network "
      "(first named for the Rebbe Rayatz), opened in its first year in Jerusalem, Kfar "
      "Saba, Jaffa and Zarnuga, then more every year; then Kiryat Gat (1959-1980), then the kibbutzim",
      ['Rabbi Zalman Abelsky'], 'Kfar Chabad', '1951', '1989', [MDA_BIO],
      "'После работы в Бухаресте получил указание приехать в Эрец Исроэл, поселился в Кфар Хабаде'; the Rebbe wrote him: "
      "'Твоя миссия в этом Мире – это воспитание'; 'в первый же год мы открыли их в четырех местах: Иерусалиме, Кфар Сабе, "
      "Яффо и Зарнуге'; 'Кирьят Гат ... с 1959-го по 1980-й'; then 'меня направляют в левые кибуцы'.",
      sentBy='the Rebbe', sentFrom='Bucharest', after='abelsky-romania'),
    M('abelsky-kishinev', 'shlichus', "Rabbi Zalman and Leah Abelsky, the Rebbe's shluchim to Moldova (chosen by Ezras "
      "Achim, the Rebbe approving): chief rabbi of Moldova; the Glazier Shul, a day school (Jewish Secondary School #15), a "
      "day care center, Gan Yisroel, the paper 'Istoki', kosher supervision, a mikvah, communities in Tiraspol, Bender, "
      "Beltsy and Arkhei", ['Rabbi Zalman Abelsky', 'Leah Abelsky'], 'Kishinev', '1989', '2014-06-27',
      [MDA_BIO, MDA + 'chief-rabbinate-of-moldova/', MDA + 'rabbi-zalman-abelsky-obm/', MDA + 'lifting-the-iron-curtain-chabad-of-moldova-part-i/'],
      "Abelsky: 'В Кишиневе наших не было, поэтому мне предложили Кишинев'; 'Когда мы приехали в конце 1989 года'. His son: "
      "'My parents discussed it, and then wrote to the Rebbe for approval ... A line under the word Maskim'. He passed away "
      "on 29 Sivan 5774.", sentBy='the Rebbe', sentFrom='Kfar Chabad', after='abelsky-israel', listings=['117940', '119529'],
      fromNote="the end of 1989 in his own words; the site also says 1990"),
    M('gotzel-bender', 'shlichus', "Rabbi Mendel (Mendy) and Leah Gotzel, Chabad's shluchim in Bender (Transnistria): from "
      "Kishinev, where he came as a yeshiva student in 2017 and was a shliach with his wife by Dec 2018; holidays in Bender "
      "from Pesach 2019; 'the rabbi of Transnistria' by Oct 2022; moved to Bender in Jan 2024 and opened a kindergarten there",
      ['Rabbi Mendel Gotzel', 'Leah Gotzel'], 'Bender', '2022', None,
      [MDA + 'photo-from-bender/', MDA + 'kindergarten-goodbye-party/', MDA + 'shluchim-moldova/'],
      "25 Oct 2022: 'Посланник Хабада – раввин Приднестровья – Мэнди Гоцель'; 17 Jan 2024: a farewell 'в честь переезда раввина "
      "Менди Гоцеля и его семьи в Бендеры'.", sentBy='Chabad of Moldova', sentFrom='Kishinev',
      sentByRecord='abelsky-kishinev', listings=['extra-moldova-bendery'],
      fromNote='first mention as the rabbi there (Oct 2022); he served Bender from Kishinev from 2019', ongoing=True),
]
# Morocco (Dec 11, owner: "Anything you have, though, please add, even if it closed"): the Oholei Yosef Yitzchak
# network of the 1950s, most of whose 70 places closed as the Jews left. The full list (69 towns and villages, plus
# Casablanca and Meknes) is on p. 375 of Rabbi Shneur Zalman Berger's book "Chabad B'Morocco" (Cheshvan 5777), not online.
CITY.update({'Meknes': (33.8935, -5.5473, None), 'Casablanca': (33.5731, -7.5898, None), 'Midelt': (32.6852, -4.7451, None),
             'Sidi Rahal': (31.6497, -7.4740, None), 'Agadir': (30.4278, -9.5981, None), 'Brooklyn': (40.6694, -73.9422, None)})
DERHER_MA = 'https://derher.org/wp-content/uploads/61-Tishrei-5778-05.pdf'
CL = 'https://chabadlibrary.org/books/'
MANUAL += [
    M('mor-network', 'network', "Oholei Yosef Yitzchak Lubavitch, Chabad's school network in Morocco: about fifty schools in "
      "its first year, in time institutions in some 70 cities, towns and villages (centres in Casablanca, Meknes and Agadir; "
      "yeshivas with dormitories, Talmud Torahs, Beis Rivkah girls' schools, evening yeshivas for working youth, summer "
      "schools in the villages). Most closed as Morocco's Jews emigrated; it still runs in Casablanca",
      ['Rabbi Shlomo Matusof', 'Rabbi Michoel Lipsker', 'Rabbi Nissan Pinson', 'Rabbi Leibel Raskin', 'Rabbi Sholom Eidelman',
       'Rabbi Azriel Chaikin'], 'Casablanca', '1950', None,
      [DERHER_MA, cpd('אהלי יוסף יצחק ליובאוויטש (מרוקו)')],
      "A Chassidisher Derher (Tishrei 5778): 'In the first year, fifty schools were opened throughout Morocco! ... some "
      "schools, located in bigger towns, had hundreds of students; others were in tiny villages'; a Joint official: 'Why must "
      "you spread yourselves throughout the entire Morocco, to more than fifty places?'. Chabadpedia: 'בשבעים ערים עיירות "
      "וכפרים הרב שלמה מטוסוב הקים בהוראת הרבי - מוסדות חינוך חב\"דיים', citing the list of 69 places on p. 375 of 'חב\"ד "
      "במרוקו'.", sentBy='the Rebbe', ongoing=True, listings=['117865'],
      fromNote="Rabbi Lipsker's arrival in Meknes, 5710 (1950); Rabbi Matusof came at the start of 5711 and spread it"),
    M('mor-meknes-lipsker', 'shlichus', "Rabbi Michoel Lipsker, the Rebbe's first shliach to Morocco: founded Tomchei "
      "Tmimim in Meknes on arriving, then Talmud Torahs, a girls' school and Tiferes Bachurim (evening learning for working "
      "youth)", ['Rabbi Michoel Lipsker'], 'Meknes', '1950', None,
      [DERHER_MA, cpd('ישועה חדאד'), cpd('מיכאל ליפסקר')],
      "Chabadpedia (Yeshua Haddad): 'עבר בשנת תש\"י לעיר מקנס ... ללמוד בישיבת תומכי תמימים שיסד עם הגעתו באותה שנה הרב "
      "מיכאל ליפסקר כשליח הרבי למדינה'. The Derher: 'Within a few months of landing in Morocco ... Reb Michoel had managed "
      "to establish two schools and multiple afternoon programs.'", sentBy='the Rebbe', listings=['119546', '119549'],
      sentByRecord='mor-network'),
    M('mor-midelt', 'institution', "Lubavitch Talmud Torah in Midelt, with an evening yeshiva for the older youth: set up "
      "by Rabbi Michoel Lipsker at the community's request (it paid half), in the home and shul of the Chacham Rabbi Meir "
      "Abuchatzera; closed when the town's Jews left (when is not known)", ['Rabbi Michoel Lipsker', 'Rabbi Meir Abuchatzera'],
      'Midelt', '1950', None, [DERHER_MA, CL + '1200780023', CL + '1200780057'],
      "Lipsker (the Derher): 'we discussed locations, teachers, and financial sources ... it was agreed that they would pay "
      "50% and we would provide the other 50% ... The next day, they began signing up students, and they also decided to make "
      "an evening yeshiva for the older youth.' The Rebbe, 11 Kislev 5711 (Igros Kodesh vol. 4, letter 821): 'זה עתה נתקבלו "
      "רשימות התלמיד' דמעקנעס ומידלת' (the student lists of Meknes and Midelt have just arrived). Earlier, 5 Cheshvan 5711 (Oct 1950), to Binyamin Abu of Midelt: 'בנועם נודעתי על ידי ... מיכאל שי' ליפסקר מעבודתם המסורה ... ובהחזקת הת\"ת דק\"ק מידלת בפרט' (thanks for supporting Midelt's Talmud Torah).",
      sentByRecord='mor-meknes-lipsker', listings=['117865'],
      fromNote='in his first months (he came in 5710); the students were listed by Kislev 5711 (Dec 1950)'),
    M('mor-casablanca-matusof', 'shlichus', "Rabbi Shlomo Matusof, the Rebbe's shliach in Casablanca and director of the "
      "Moroccan network: built its central institutions in Casablanca and spread it to the towns and villages",
      ['Rabbi Shlomo Matusof'], 'Casablanca', '1950', None, [DERHER_MA, cpd('אהלי יוסף יצחק ליובאוויטש (מרוקו)')],
      "The Derher: 'The first one was Rabbi Matusof, who arrived in the beginning of 5711 ... creating a second Lubavitch "
      "capitol in Morocco—he was the pioneer in spreading it out'.", sentBy='the Rebbe', listings=['117865'],
      sentByRecord='mor-network', fromNote='the start of 5711 (autumn 1950)'),
    M('mor-sidi-rahal', 'institution', "Lubavitch school in the village of Sidi Rahal, one of the network's village "
      "schools that a Joint official called 'a complete waste'; closed by the end of 1961", [], 'Sidi Rahal', '1951', None,
      [DERHER_MA], "The Derher: 'Why must you spread yourselves throughout the entire Morocco, to more than fifty places? ... "
      "The way you're operating in the village of Sidi Rahcal is a complete waste.' The Joint was loathe to sponsor schools "
      "where the students sat on the ground in cloaks'.", sentByRecord='mor-network', listings=['117865'],
      fromIsPlaceholder=True, fromNote='placeholder: the network\'s first years; the article gives no year'),
    M('mor-meknes-stam', 'institution', "Beis Medrash Chabad, the central school for STaM (sofrim) of Morocco, in Meknes, "
      "founded by Rabbi Binyamin Eliyahu Gorodetsky and headed by Rabbi Leib Levin", ['Rabbi Binyamin Eliyahu Gorodetsky',
      'Rabbi Leib Levin'], 'Meknes', '1955', None, [cpd('בית מדרש חב"ד לעניני סת"ם - מרוקו')],
      "Chabadpedia: 'בשנת תשט\"ו ייסד הרב בנימין אליהו גורודצקי במקנס שבמרוקו את בית מדרש חב\"ד - המרכזי לעניני סת\"ם - "
      "מרוקו, בראשו העמיד את הרב לייב לוין'.", sentByRecord='mor-network', listings=['119546', '119533'],
      fromNote='5715 (1954-55)'),
    M('mor-agadir-yeshiva', 'yeshiva', "Yeshivas Chabad in Agadir, founded by the teacher Avraham Ben Shoshan, with a "
      "dormitory for boys from the villages; run by Rabbi Azriel Chaikin from 1956, then by Chaim Elbaz; destroyed in the "
      "Agadir earthquake of 2 Adar 5720, when 25 of its students were killed", ['Avraham Ben Shoshan', 'Rabbi Azriel Chaikin',
      'Chaim Elbaz'], 'Agadir', '1955', '1960-02-29', [cpd('ישיבת חב"ד אגאדיר'), cpd('עזריאל חייקין')],
      "Chabadpedia: 'ישיבה חב\"דית שפעלה בין השנים תשט\"ו - תש\"כ בעיר אגאדיר ... אז נחרבה ברעידת אדמה'; 'בניין הישיבה "
      "קרס תחתיו, 25 תלמידים נהרגו, ורבים נפצעו'.", sentByRecord='mor-network', listings=['119530'],
      fromNote='5715 (1954-55)', endHow='the earthquake, the night of 29 Feb 1960'),
    M('mor-agadir-chaikin', 'shlichus', "Rabbi Azriel and Chaya Chaikin (Rabbi Lipsker's daughter), the Rebbe's shluchim in "
      "Agadir: ran the yeshiva and opened the Beis Rivkah girls' school; expelled by the Moroccan government",
      ['Rabbi Azriel Chaikin', 'Chaya Chaikin'], 'Agadir', '1956', '1958-02',
      [cpd('עזריאל חייקין'), cpd('ישיבת חב"ד אגאדיר')],
      "Chabadpedia: 'בתחילת קיץ תשט\"ז הגיע לראשונה לאגאדיר'; 'הזוג הצעיר התיישבו באגאדיר לשליחות קבועה'; 'בט\"ז שבט "
      "תשי\"ח הקונסול האמריקאי הודיע לרב חייקין כי הממשלה המרוקאית רוצה לגרשו ... ואכן הרב חייקין עזב את מרוקו'.",
      sentBy='the Rebbe', sentByRecord='mor-network', listings=['119530'], endHow='16 Shevat 5718: told he was being expelled'),
    M('mor-agadir-beisrivkah', 'institution', "Beis Rivkah girls' school in Agadir, opened by Rabbi Azriel and Chaya "
      "Chaikin; the city was destroyed in the earthquake of Feb 1960", ['Rabbi Azriel Chaikin', 'Chaya Chaikin'], 'Agadir',
      '1956', '1960-02-29', [cpd('עזריאל חייקין')],
      "Chabadpedia: 'הרב חייקין ורעייתו הקימו בית ספר בית רבקה באגאדיר, בו למדו בנות מקומיות. בשנת תשי\"ז כתב לו הרבי על "
      "הדחיפות שבפתיחת בית רבקה ליום לימודים מלא'.", sentByRecord='mor-agadir-chaikin', listings=['119530'],
      fromIsPlaceholder=True, fromNote='placeholder: the Chaikins settled in Agadir in 5716', endIsPlaceholder=True,
      endHow='placeholder: the earthquake that destroyed the city; its own end is not stated'),
    M('mor-agadir-mikvah', 'institution', "The mikvah of Agadir, built at the Rebbe's urging (in the desert climate it was "
      "filled with blocks of ice), Rabbi Azriel Chaikin its moving spirit; dedicated on 8 Teves 5717", ['Rabbi Azriel Chaikin'],
      'Agadir', '1956-12', '1960-02-29', [CL + '1200880333', cpd('עזריאל חייקין')],
      "The Rebbe to the heads of the Agadir community, 23 Teves 5717 (Igros Kodesh vol. 14, letter 5075): 'בנועם קבלתי "
      "מכתבם מה-17 בדצמבר עם הבשורה טובה ומשמחת על דבר גמר הבנין של המקוה ... ואשר הרה\"ח ... הרב עזריאל שי' חייקין הי' "
      "הרוח החי' במפעל הרם הזה. גם זכו לברך על המוגמר בחנוכת בנין המקוה בשמיני לחודש טבת'.",
      sentByRecord='mor-agadir-chaikin', listings=['119530'], endIsPlaceholder=True,
      endHow='placeholder: the earthquake that destroyed the city; its own end is not stated'),
]
# Morocco from the book itself (Dec 11; the owner's copy of "תולדות חב"ד במרוקו", Rabbi Shneur Zalman Berger, 5777; page
# numbers are the book's printed ones): the towns and villages of Rabbi Matusof's notebook (work/history/morocco_notebook.py)
# and the shluchim and schools it dates.
import sys as _sys
_sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from morocco_notebook import notebook_records, BOOK as MBOOK
CITY.update({'Sefrou': (33.8305, -4.8372, None), 'Erfoud': (31.4333, -4.2333, None), 'Marrakech': (31.6295, -7.9811, None),
             'Beni Mellal': (32.3373, -6.3498, None)})
MANUAL += [
    M('mor-sefrou-beisrivkah', 'institution', "Beis Rivkah girls' school in Sefrou, the network's first school for girls "
      "(Rabbi Matusof began it on a visit in Elul 5711, with Rabbi Ovadia of Sefrou)", ['Rabbi Shlomo Matusof'], 'Sefrou',
      '1951-12', None, [MBOOK + ', ch. 7, pp. 71-72'],
      "The book: 'לאחר עבודה של שלושה חודשים הוקם בית ספר \"בית רבקה\" בצפרו, והוא היה המוסד החב\"די הראשון לבנות "
      "במרוקו. עם פתיחתו בשלהי כסלו ת[שי\"ב]'; its teachers are still listed in 1962-63 (p. 410).",
      sentByRecord='mor-network', listings=['117865'], fromNote='the end of Kislev 5712'),
    M('mor-sefrou-liberow', 'shlichus', "Rabbi Saadia and Miriam Liberow in Sefrou: the town's yeshiva passed to the "
      "network and he reopened it in the spirit of Chabad, 32 students living in; before that he had served in Midelt",
      ['Rabbi Saadia Liberow', 'Miriam Liberow'], 'Sefrou', '1954-05', None, [MBOOK + ', ch. 6-7, pp. 69, 73'],
      "The book: 'עבר המוסד לידי חב\"ד והרב ליברוב יחד עם רעייתו מרת מרים (מארייאשא) יצאו לצפרו, אליה הגיעו בשלהי אייר "
      "תשי\"ד. עם הגיעו פתח את הישיבה מחדש ומעתה נוהלה ברוח חב\"ד. בעת הפתיחה היו בישיבה 32 תלמידים'.",
      sentBy='the Rebbe', sentByRecord='mor-network', listings=['117865'], fromNote='the end of Iyar 5714'),
    M('mor-erfoud-crispin', 'shlichus', "Rabbi Makhlouf Crispin in Erfoud: director of its Talmud Torah, then of Chabad's "
      "schools in the Tafilalt (Midelt, Tinjdad, Rich, Ksar es-Souk, Jorf, Rissani); son-in-law of the Baba Meir",
      ['Rabbi Makhlouf Crispin'], 'Erfoud', '1953-06', '1961-05', [MBOOK + ', ch. 8, pp. 79-86'],
      "The book: 'בחודש סיון תשי\"ג הגיע לארפוד לנהל את התלמוד תורה, ובמשך הזמן מונה למנהל מוסדות חב\"ד במחוז תפיללת'; "
      "Kislev 5715: '202 תלמידים ו-121 תלמידות'; at the start of Iyar 5721 he left for Marrakech.",
      sentBy='Rabbi Shlomo Matusof', sentFrom='Casablanca', sentByRecord='mor-network', listings=['117865'],
      fromNote='Sivan 5713', endHow='the start of Iyar 5721, when he moved to Marrakech'),
    M('mor-marrakech-blinov', 'shlichus', "Rabbi Mordechai Blinov, the Rebbe's first permanent shliach in Marrakech: "
      "founded a yeshiva with a dormitory and the Oholei Yosef Yitzchak Talmud Torah; expelled by the authorities",
      ['Rabbi Mordechai Blinov'], 'Marrakech', '1960', '1961-03', [MBOOK + ', ch. 9, pp. 86-92'],
      "The book: 'בתחילת שנת תשכ\"א נשלח למרקש שליח קבוע, הרב מרדכי בלינוב שליט\"א, והוא שייסד בה ישיבה'; 'בשלהי חורף "
      "תשכ\"א, הרב מרדכי בלינוב השליח במרקש ... גורש על ידי השלטונות' (the expulsion at the start of Nissan).",
      sentBy='the Rebbe', sentFrom='Brooklyn', sentByRecord='mor-network', listings=['119545', '117865'],
      fromNote='the start of 5721 (autumn 1960)', endHow='expelled at the start of Nissan 5721'),
    M('mor-marrakech-crispin', 'shlichus', "Rabbi Makhlouf Crispin in Marrakech: ran the yeshiva and Chabad's schools in "
      "Marrakech and around it after Rabbi Blinov's expulsion, until he moved to Israel (later rav of Kiryat Bialik)",
      ['Rabbi Makhlouf Crispin'], 'Marrakech', '1961-05', '1965', [MBOOK + ', ch. 9, pp. 86-94'],
      "The book: 'בתחילת אייר תשכ\"א עזב את המקום [ארפוד]'; 'ארבע שנים ניהל הרב קריספין את מוסדות חב\"ד במרקש וסביבותיה, "
      "ובשנת תשכ\"ה עלה לארץ הקודש'.", sentByRecord='mor-erfoud-crispin', after='mor-erfoud-crispin',
      listings=['119545', '117865'], fromNote='the start of Iyar 5721', endHow='5725, his aliyah'),
    M('mor-casablanca-shochtim', 'institution', "Beis Medrash for shochtim in Casablanca, set up by Rabbi Sholom Eidelman "
      "with Rabbi Matusof as Morocco's shochtim left for Israel (the shochet Rabbi Avraham Maman taught it; about 20 students "
      "at first); with the Beis Medrash for rabbis that Eidelman also headed, this is today's Beth Midrach LaRabanim "
      "VelaShochatin VelaSofrim", ['Rabbi Sholom Eidelman', 'Rabbi Avraham Maman'], 'Casablanca', '1964', None,
      [MBOOK + ', ch. 16, pp. 139-140'],
      "The book: 'בשנת תשכ\"ד נוסד בית מדרש לשוחטים בהנהלת הרב איידלמן ... יחד עם הרב שלמה מטוסוב הקים את בית המדרש'; "
      "a photo caption: 'בית מדרש לרבנים בשנת תשמ\"ג ... הרב שלום איידלמן מנהל בית מדרש לרבנים'.",
      sentByRecord='mor-network', listings=['119533'], fromNote='5724 (1963-64)', ongoing=True),
    M('mor-beni-mellal', 'institution', "Lubavitch school in Beni Mellal (a yeshiva and a Beis Rivkah): four teachers on the "
      "network's partial list of 1962-63; closed in 1969", [], 'Beni Mellal', '1962', None, [MBOOK + ', ch. 67, p. 410'],
      "The book, 'ערי מרוקו - מורים', 'רשימה חלקית מהשנים 1962-1963': 'בני מעלאל - יודא הרוש', 'בני מעלאל - עמרם "
      "וואענונו', 'בני מעלאל - דוד ישראל', 'בני מעלאל - יעקב אוחיון'.", sentByRecord='mor-network', listings=['117865'],
      fromIsPlaceholder=True, fromNote='placeholder: the 1962-63 teachers list; it may be older'),
]
for _r in MANUAL:
    if _r['id'] == 'mor-sidi-rahal':
        _r.pop('fromIsPlaceholder', None)
        _r['fromNote'] = ("in Rabbi Matusof's notebook from its first list, Iyar 5711 to Cheshvan 5712 (May-Nov 1951), as "
                          "'זאוויא סידי ראחאל'; no. 5 of the list of 69 (Av 5712 to Jan 1953)")
        _r['sources'] = _r['sources'] + [MBOOK + ', ch. 57, pp. 372-375']
    if _r['id'] == 'mor-midelt':
        _r['ourNote'] = ("Rabbi Matusof's notebook has Midelt from its first list (May-Nov 1951; no. 58 of the 69); Rabbi "
                         "Saadia Liberow served there before Sefrou (1954), then local directors ran it; teachers still "
                         "listed in 1962-63: 'מידלת - ר' יעקב עטיא', 'מידלת - יודא טורזמן' (" + MBOOK + ", pp. 69, 410).")
# ---- Soviet Russia after the war (Dec 24; owner: "Was there really zero chabad in the Russian SFSR from the Holocaust
# till the lameds??? Even clandestine ones?"). Moscow's and Leningrad's Chabad communities, with their places as
# written by hand in data/history-records.json (the place's Hebrew name and label included).
SOVIET_RUSSIA = json.loads(r"""
[
 {
  "id": "mos-marina",
  "kind": "community",
  "title": "Marina Roshcha, the shul of Moscow's Chabad chassidim through the Soviet years: farbrengens, weddings and brissin, the Rebbe's secret emissaries; its underground mikvah (5746), destroyed by the KGB and reopened a year later",
  "who": [
   "Reb Avraham Genin",
   "Rabbi Gershon Tzvi Rosenstein",
   "Reb Sasha Lukatsky"
  ],
  "place": {
   "name": "Moscow",
   "name_he": "מוסקבה",
   "lat": 55.7908,
   "lon": 37.6081,
   "veyadata": "p005",
   "coordHow": "Wikipedia (5a Vtoroy Vysheslavtsev Lane)"
  },
  "from": "1926",
  "end": "1990",
  "sources": [
   "https://chabadpedia.co.il/wiki/%D7%94%D7%9E%D7%A8%D7%9B%D7%96_%D7%94%D7%99%D7%94%D7%95%D7%93%D7%99_%D7%A7%D7%94%D7%99%D7%9C%D7%AA%D7%99_%D7%9E%D7%90%D7%A8%D7%99%D7%A0%D7%94_%D7%A8%D7%95%D7%A9%D7%A6%27%D7%94_%28%D7%9E%D7%95%D7%A1%D7%A7%D7%91%D7%94%29",
   "https://en.wikipedia.org/wiki/Maryina_Roshcha_Synagogue",
   "https://mikvah.org/article/thank-you-mr-brezhnev",
   "https://chabadpedia.co.il/wiki/%D7%90%D7%91%D7%A8%D7%94%D7%9D_%D7%92%D7%A0%D7%99%D7%9F",
   "https://chabadpedia.co.il/wiki/%D7%96%D7%90%D7%91_%D7%95%D7%95%D7%92%D7%A0%D7%A8",
   "https://chabadpedia.co.il/wiki/%D7%91%D7%A2%D7%A8%D7%9C_%D7%9C%D7%90%D7%96%D7%90%D7%A8"
  ],
  "quote": "Chabadpedia: 'שמו של בנין בית הכנסת של חסידי חב\"ד בתקופת הקומוניזם במוסקבה'; 'שימש את הקהילה בתקופות החשוכות ביותר של השלטון, והיווה את מרכז העצבים של הפעילות החב\"דית'; 'אל בית כנסת זה נהגו להגיע שלוחיו החשאיים של הרבי'. Wikipedia: a Hasidic congregation 'established in 1925'. Sichos in English (mikvah.org): 'in 5746 (1986) the Chassidim decided to build a mikvah in Moscow's Chassidic shul, Marina Roscha'; the KGB destroyed it, and 'After a year ... the Russian authorities agreed to reopen the mikvah'. Genin came there after his wounding in 1943 (Chabadpedia); Wagner walked there every Shabbos in the 5730s (Chabadpedia). Rabbi Berel Lazar was sent in 5750 as its rav (Chabadpedia).",
  "via": "our research",
  "fromNote": "Chabadpedia: the land given in 5686; the building 1926-28 (founding-years note); Wikipedia: the congregation 'established in 1925'",
  "endNote": "5750 (1990): Rabbi Berel Lazar sent as its rav; today's center",
  "listings": [
   "249438"
  ]
 },
 {
  "id": "mos-lifshitz",
  "kind": "shlichus",
  "title": "Reb Mottel Lifshitz ('der shochet'), shochet and mohel of Moscow; the Rebbe would not let him leave the city without a shochet",
  "who": [
   "Reb Mottel Lifshitz"
  ],
  "place": {
   "name": "Moscow",
   "name_he": "מוסקבה",
   "lat": 55.752,
   "lon": 37.617,
   "veyadata": "p005",
   "coordHow": "veyadata"
  },
  "from": "1967",
  "end": "1993",
  "sources": [
   "https://chabadpedia.co.il/wiki/%D7%91%D7%A8%D7%95%D7%9A_%D7%9E%D7%A8%D7%93%D7%9B%D7%99_%D7%9C%D7%99%D7%A4%D7%A9%D7%99%D7%A5",
   "https://derher.org/wp-content/uploads/5785-12-6.pdf"
  ],
  "quote": "Chabadpedia: 'בשנת תשכ\"ז עבר לגור במוסקבה שם התגורר למעלה מחצי יובל שנים'; 'הרבי לא אישר לו להשאיר את המקום בלי שוחט', the Rebbe writing in 5737: 'בכל העיר וסביבותיה נשארו רק מתי מספר ביותר כשוחט וכיוצא בזה - ואיך זה יעזבם'; his wife passed away in Shevat 5753 and a month later he left Russia. A Chassidisher Derher (5785): 'If the authorities find out I shechted here, they'll revoke my permit in Moscow.'",
  "via": "our research",
  "endNote": "a month after Shevat 5753"
 },
 {
  "id": "len-community",
  "kind": "community",
  "title": "The Chabad community of Leningrad after the war: small and underground; Rabbi Moshe Mordechai Epstein its unofficial rav; Rabbi Refoel Nimotin its shochet, with a mikvah in his home, kept there by the Rebbe",
  "who": [
   "Rabbi Moshe Mordechai Epstein",
   "Rabbi Refoel Nimotin",
   "Reb Avraham Medalia"
  ],
  "place": {
   "name": "Saint Petersburg",
   "name_he": "לנינגרד",
   "label": "Leningrad",
   "lat": 59.939,
   "lon": 30.315,
   "veyadata": "p006",
   "coordHow": "veyadata"
  },
  "from": "1945",
  "end": "1992-07",
  "sources": [
   "https://chabadpedia.co.il/wiki/%D7%A4%D7%98%D7%A8%D7%91%D7%95%D7%A8%D7%92",
   "https://chabadpedia.co.il/wiki/%D7%9E%D7%A9%D7%94_%D7%9E%D7%A8%D7%93%D7%9B%D7%99_%D7%A2%D7%A4%D7%A9%D7%98%D7%99%D7%99%D7%9F",
   "https://chabadpedia.co.il/wiki/%D7%A8%D7%A4%D7%90%D7%9C_%D7%A0%D7%99%D7%9E%D7%95%D7%98%D7%99%D7%9F",
   "https://chabad.info/news/470742/",
   "https://derher.org/wp-content/uploads/5785-12-6.pdf",
   "https://feor.ru/administrative-units/sankt-peterburg/"
  ],
  "quote": "Chabadpedia (Petersburg): 'אחרי המלחמה, קהילת חב\"ד בעיר קמה בשנית, קטנה יותר, מחתרתית אבל חסידית ביותר'; Epstein was the unofficial rav of the Chabad chassidim from 5679 'עד עלייתו לארץ הקודש' (5736). Chabadpedia (Nimotin): 'החזיק בתוך ביתו מקווה טהרה ששימש יהודים מכל רחבי ברית-המועצות'; 'ביקש את רשות הרבי לעזוב את רוסיה, אך הרבי הורה לו להישאר' (Ki Karov 117); 'עם נפילת מסך הברזל, יצא'. A Chassidisher Derher (5785): most of the community that stayed 'left the Soviet Union in the years after the Six-Day War. Only a tiny handful of Chassidim remained'; Kogan became 'a close talmid of Reb Refoel Neymotin, an elderly Tomim from Lubavitch still living in Leningrad, and other Chassidim like Reb Avraham Medalia'. FEOR, Rabbi Mendel Pewzner's bio: 'С июля 1992г. – посланник Любавического Ребе в С.-Петербурге'; Chabadpedia (Petersburg): today he is 'רבה הראשי של פטרבורג ורב קהילת חב\"ד המקומית'.",
  "via": "our research",
  "fromNote": "'after the war'",
  "endNote": "July 1992: Rabbi Mendel Pewzner, the Rebbe's shliach, rav of the city's Chabad community (today's center)",
  "listings": [
   "117980"
  ]
 },
 {
  "id": "len-kogan",
  "kind": "shlichus",
  "title": "Rabbi Yitzchok Kogan's home in Leningrad, 'the Chabad House behind the Iron Curtain': a minyan, shiurim, weddings and brissin in secret, kosher food; he learned shechita when the city was left without kosher meat",
  "who": [
   "Rabbi Yitzchok Kogan"
  ],
  "place": {
   "name": "Saint Petersburg",
   "name_he": "לנינגרד",
   "label": "Leningrad",
   "lat": 59.939,
   "lon": 30.315,
   "veyadata": "p006",
   "coordHow": "veyadata"
  },
  "from": "1976",
  "end": "1986-11",
  "sources": [
   "https://derher.org/wp-content/uploads/5785-12-6.pdf",
   "https://chabadpedia.co.il/wiki/%D7%99%D7%A6%D7%97%D7%A7_%D7%A7%D7%95%D7%92%D7%9F",
   "https://chabadpedia.co.il/wiki/%D7%A4%D7%98%D7%A8%D7%91%D7%95%D7%A8%D7%92",
   "https://www.lubavitch.com/profile-in-courage-the-tzadik-of-leningrad/",
   "https://www.chabad.org/5387559"
  ],
  "quote": "A Chassidisher Derher (5785), on his coming to 770 in Kislev 5747: 'For the previous ten years, he had been responsible for a spiritual revolution in ... the city of Leningrad. His \"Chabad House\" had been operating right under the nose of the Soviet regime'; 'His home served as a shul and the central hub of Jewish life in Leningrad'; 'no kosher meat could be obtained in Leningrad for a full two years', so he learned shechita. Chabadpedia: 'היה מראשי פעילי חב\"ד בלנינגרד משנות הלמ\"דים המאוחרות'; (Petersburg) 'בעיקר בשנות בין השנים תש\"מ - תשמ\"ז'. Chabad.org: exit visas in 1986 after a 14-year wait.",
  "via": "our research",
  "fromNote": "the ten years before Kislev 5747 (Derher); Chabadpedia: from the late 5730s",
  "endNote": "he left the Soviet Union in Nov 1986"
 }
]
""")
MANUAL += SOVIET_RUSSIA
# ---- Soviet Ukraine after the war (Dec 24; owner: "Do the same for Ukraine and Belarus after the war"): the escape
# through Lvov, the Chernovtsy community, Reb Mottel Lifshitz in Kharkov, Reb Avraham Abba Rogalin in Dnepropetrovsk. Belarus:
# Reb Efraim Fishel Demichovsky in Minsk (Chabadpedia alone for what he did there), so not added. As written by hand in
# data/history-records.json.
SOVIET_UKRAINE = json.loads(r"""
[
 {
  "id": "lvov-escape",
  "kind": "community",
  "title": "Lvov, 5706: the Great Escape: about 1,200 Lubavitcher chassidim gathered there and crossed into Poland on false Polish papers, its committee led by Reb Leibel Mochkin and Reb Mendel Futerfas; the last crossing on 9 Teves 5707",
  "who": [
   "Reb Leibel Mochkin",
   "Rabbi Mendel Futerfas",
   "Reb Moshe Chaim Dubrowski",
   "Reb Yona Kahan",
   "Mrs. Tzipa Kozliner"
  ],
  "place": {
   "name": "Lviv",
   "name_he": "לבוב",
   "label": "Lvov",
   "lat": 49.8419,
   "lon": 24.0315,
   "coordHow": "the city (the railway station, its gateway, not placed)"
  },
  "from": "1946-06",
  "end": "1947-01-01",
  "sources": [
   "https://www.chabad.org/library/article_cdo/aid/5619816/jewish/Memo-to-Secret-Police-Chief-Reveals-Hunt-for-Chabads-Soviet-Underground.htm",
   "https://chabadpedia.co.il/wiki/%D7%99%D7%A6%D7%99%D7%90%D7%AA_%D7%A8%D7%95%D7%A1%D7%99%D7%94_%D7%AA%D7%A9%22%D7%95",
   "https://stljewishlight.org/jewish-history/memo-to-secret-police-chief-reveals-hunt-for-chabads-soviet-underground/",
   "https://www.chabad.org/library/article_cdo/aid/2961929/jewish/The-Shpitz-Chabad-Minyan.htm"
  ],
  "quote": "Chabad.org (Dovid Margolin): 'beginning in the spring of 1946 and concluding on New Year's Day 1947, approximately 1,200 Lubavitcher Chassidim procured false or doctored Polish citizenship papers and fled the Soviet Union via the Ukrainian border city of Lvov'; 'The last successful crossing took place on Jan. 1, 1947 (9 Tevet, 5707)'; 'Leibel Mochkin was in charge of arranging fake Polish passports, Kahan and Futerfas handled the money, and the elder Dubrowski dealt with various emergencies. Another active member of the smaller operating committee was Tzipa Kozliner'; 'The single largest illegal transport arranged by the Chassidim from Lvov left on Dec. 2, 1946 (9 Kislev, 5707), all together numbering 232 people.' Chabadpedia (יציאת רוסיה תש\"ו): 'הקבוצה הראשונה שאורגנה על ידי הוועד יצאה בחודש סיון תש\"ו'. Hillel Zaltzman (chabad.org): 'In 1946, many of the Chabad Chassidim who had sheltered in Samarkand ... managed to flee the Soviet Union, traveling via Lvov in Western Ukraine'.",
  "via": "our research",
  "fromNote": "Sivan 5706, the committee's first group (Chabadpedia); 'the spring of 1946' (chabad.org)",
  "endNote": "the last crossing, 9 Teves 5707 (1 Jan 1947)"
 },
 {
  "id": "cher-community",
  "kind": "community",
  "title": "The Chabad community of Chernovtsy: chassidim who missed the escape through Lvov settled there; a Chabad shul, a mikvah, Reb Yoel Itkin its shochet and unofficial rav; the MGB's 'anti-Soviet underground' of 5709, whose people were arrested",
  "who": [
   "Reb Moshe Vishedsky",
   "Reb Yoel Itkin",
   "Reb Chaim Zalman Kozliner",
   "Rabbi Mendel Futerfas",
   "Reb Hirshel Rabinovich"
  ],
  "place": {
   "name": "Chernivtsi",
   "name_he": "צ׳רנוביץ",
   "label": "Chernovtsy",
   "lat": 48.2921,
   "lon": 25.9358,
   "coordHow": "the city"
  },
  "from": "1946",
  "endAfter": "1967-12",
  "sources": [
   "https://www.chabad.org/library/article_cdo/aid/5619816/jewish/Memo-to-Secret-Police-Chief-Reveals-Hunt-for-Chabads-Soviet-Underground.htm",
   "https://chabadpedia.co.il/wiki/%D7%9E%D7%A9%D7%94_%D7%95%D7%99%D7%A9%D7%A6%D7%A7%D7%99",
   "https://chabadpedia.co.il/wiki/%D7%99%D7%95%D7%90%D7%9C_%D7%90%D7%99%D7%98%D7%A7%D7%99%D7%9F",
   "https://chabadpedia.co.il/wiki/%D7%9E%D7%90%D7%99%D7%A8_%D7%95%D7%95%D7%A8%D7%96%D7%95%D7%91",
   "https://chabadpedia.co.il/wiki/%D7%97%D7%99%D7%99%D7%9D_%D7%A9%D7%A0%D7%99%D7%90%D7%95%D7%A8_%D7%96%D7%9C%D7%9E%D7%9F_%D7%A7%D7%95%D7%96%D7%9C%D7%99%D7%A0%D7%A8",
   "https://chabadpedia.co.il/wiki/%D7%A6%D7%91%D7%99_%D7%94%D7%99%D7%A8%D7%A9_%D7%A8%D7%91%D7%99%D7%A0%D7%95%D7%91%D7%99%D7%A5'",
   "https://chabadpedia.co.il/wiki/%D7%93%D7%95%D7%91%D7%A2%D7%A8_%D7%95%D7%95%D7%99%D7%9C%D7%A2%D7%A0%D7%A7%D7%99%D7%9F"
  ],
  "quote": "Chabad.org (Dovid Margolin): 'Following the end of the Great Escape, a number of Chassidim decamped to the city of Chernovtsy, Soviet Ukraine ... namely Moshe Chaim Dubrowski, Moshe Vishedsky, Chaim Zalman Kozliner, Asher Sossonko and others'; the MGB memo of 6 June 1950: 'the foreign Schneerson organization established contact with the anti-Soviet underground in the cities of Moscow and Chernovtsy'; Dubrowski 'was finally released sometime in 1959, but died shortly after returning to Chernovtsy'. Chabadpedia (Vishetsky): 'בשנת תש\"ו ... הגיע ללבוב, אך פספס את ההזדמנות, והתיישב יחד עם משפחתו בצ'רנוביץ''; 'פעל בין השאר להקמת המקווה בעיר יחד עם ר' מענדל פוטרפס'; in Kislev 5726 he reached Eretz Yisrael. Chabadpedia (Itkin): 'לאחר המלחמה עבר לצ'רנוביץ', ושימש שם כשוחט ובודק ... שימש כרב בלתי רשמי של קהילת חב\"ד'; died 21 Adar II 5719. Chabadpedia (Vorzov): 'בית כנסת חב\"די שנפתח מפליטים שהגיעו לצ'רנוביץ אחרי המלחמה, כמו ר' מנחם מענדל פוטרפס, ר' חיים זלמן קוזלינר ור' משה וישצקי'. Chabadpedia (Kozliner): after his release in 5713 'התגורר עם בני משפחתו בצ'רנוביץ. בביתם התגורר במשך זמן המשפיע ר' מענדל פוטרפס'. Chabadpedia (Rabinovich): 'מראשי הלוחמים למען חיזוק חומת היהדות בצ'רנוביץ''; 'שלוחי הרבי לרוסיה היו עוברים דרך צ'רנוביץ''; he passed away on 14 Kislev 5728. Chabadpedia (Dovber Vilenkin): born in Chernovtsy on 1 Sivan 5706, 'ברית המילה שלו התקיימה בחשאי'.",
  "via": "our research",
  "fromNote": "5706: Vishetsky settled there after missing the escape; Dovber Vilenkin born there 1 Sivan 5706",
  "endNote": "its end not found; the last we found: Reb Hirshel Rabinovich, who led it, passed away on 14 Kislev 5728"
 },
 {
  "id": "khar-lifshitz",
  "kind": "shlichus",
  "title": "Reb Mottel Lifshitz, shochet in the market of Kharkov, after he learned shechita in Chernovtsy; in 5717 to Moscow's Kol Yaakov yeshiva",
  "who": [
   "Reb Mottel Lifshitz"
  ],
  "place": {
   "name": "Kharkiv",
   "name_he": "חרקוב",
   "label": "Kharkov",
   "lat": 49.993,
   "lon": 36.231,
   "veyadata": "p026",
   "coordHow": "veyadata"
  },
  "from": "1949",
  "end": "1957",
  "sources": [
   "https://www.chabad.org/news/article_cdo/aid/2528350/jewish/Reb-Mottel-der-Shoichet-97-Survived-and-Detailed-Life-in-the-Gulag.htm",
   "https://chabadpedia.co.il/wiki/%D7%91%D7%A8%D7%95%D7%9A_%D7%9E%D7%A8%D7%93%D7%9B%D7%99_%D7%9C%D7%99%D7%A4%D7%A9%D7%99%D7%A5"
  ],
  "quote": "Chabad.org (2014): 'He later relocated to Kharkov to serve as a shochet (a skill he had learned in Chernovitz in 1949), standing in the market place unobtrusively serving slaughtering chickens for whomever came his way. In 1957 he moved to Moscow to learn at the newly formed Yeshiva Kol Ya'akov'. Chabadpedia: 'נאלץ ר' מוטל לברוח מלבוב בשנת תש\"ח. באותם שנים למד ר' מוטל שחיטה אצל ר' יואל איטקין, והתחיל לעבוד כשוחט בחרקוב. כשנפתחה במוסקבה בשנת תשי\"ז ישיבת \"קול יעקב\" למד שם'.",
  "via": "our research",
  "fromNote": "after he learned shechita in Chernovtsy in 1949 (chabad.org)",
  "endNote": "1957, to Kol Yaakov in Moscow; he came back to Kharkov for a while after Frunze (chabad.org)"
 },
 {
  "id": "dnep-rogalin",
  "kind": "shlichus",
  "title": "Reb Avraham Abba Rogalin, back in Dnepropetrovsk from his exile in 5705: he rebuilt its ruined shul and was its chazzan, baal korei, gabbai and shammes, and the city's shochet, until his passing in 5735",
  "who": [
   "Reb Avraham Abba Rogalin"
  ],
  "place": {
   "name": "Dnipro",
   "name_he": "דנייפרופטרובסק",
   "label": "Dnepropetrovsk",
   "lat": 48.465,
   "lon": 35.046,
   "veyadata": "p028",
   "coordHow": "veyadata"
  },
  "from": "1945",
  "end": "1975",
  "sources": [
   "https://chabadpedia.co.il/wiki/%D7%90%D7%91%D7%A8%D7%94%D7%9D_%D7%90%D7%91%D7%90_%D7%A8%D7%95%D7%92%D7%90%D7%9C%D7%99%D7%9F",
   "https://media.chabad.info/chabadinfoheb/wp-content/uploads/2024/07/06-07-2024-20-04-53-%D7%94%D7%AA%D7%9E%D7%99%D7%9D-%D7%92%D7%99%D7%9C%D7%99%D7%95%D7%9F-%D7%A0%D7%B4%D7%92-%D7%92%D7%99%D7%A8%D7%A1%D7%AA-%D7%A7%D7%A8%D7%99%D7%90%D7%94-1.pdf"
  ],
  "quote": "HaTamim no. 53 (Menachem Mendel Adler, 'החסיד שמסר את נפשו עבור ר' לויק'): 'בסיום גלותו, בשנת תש\"ה, כשהסובייטים כבר שבו וכבשו את העיר מידי הנאצים, חזר ר' אברהם לעיר ומצא אותה כשהיא הרוסה לחלוטין וריקה מיהודים'; 'הוא שיקם את בית הכנסת ההרוס ... הוא שימש כחזן, בעל קריאה, גבאי ושמש, ובו בזמן החל לשמש שוב כשוחט הקהילה. ר' אברהם החזיק את יהדות העיר ורק בזכותו לא כבתה הגחלת היהודית בדנייפרפטרבוסק. הוא זכה להאריך ימים עד לשנת תשל\"ה בהיותו בגיל 91'. Chabadpedia: 'בשנת תש\"ה, בסיום גלותו ... חזר לעיר ההרוסה, שיקם את בית הכנסת ההרוס והחל לפעול עם היהודים. הוא שימש כחזן, בעל קורא, גבאי ושמש הבית הכנסת, ובנוסף החל לשמש שוב כשוחט הקהילה'; 'נפטר בשנת תשל\"ה בגיל 91'.",
  "via": "our research",
  "endNote": "his passing, 5735"
 }
]
""")
MANUAL += SOVIET_UKRAINE
# ---- Shluchim who were rabbis of shuls that were not Chabad, and Kalmanson's Chabad House (Dec 24; owner: "people like
# posner in Tennessee should be rings like the friederker Rebbe's shluchim that were just rav or whatever / Like for
# example feldman in Cape Town garden shul same story or hecht in the sea point shul"; "shereith Israel becomes chabad of
# Tennessee which makes NO FUCKING SENSE"). Each a place of its own; the shetach history's flagship entries point at them
# ('mark'). As written by hand in data/history-records.json.
SHUL_RABBIS = json.loads(r"""
[
 {
  "id": "nash-posner",
  "kind": "shlichus",
  "title": "Rabbi Zalman Posner, sent by the Frierdiker Rebbe as rav of Congregation Sherith Israel in Nashville (not a Chabad shul), which he led for 53 years; he founded the Akiva day school",
  "who": [
   "Rabbi Zalman Posner"
  ],
  "sentBy": "the Rebbe Rayatz",
  "place": {
   "name": "Nashville",
   "name_he": "נאשוויל",
   "lat": 36.1316,
   "lon": -86.8239,
   "coordHow": "ours (Sherith Israel, West End Ave.)"
  },
  "from": "1949",
  "end": "2002",
  "sources": [
   "https://www.chabad.org/news/article_cdo/aid/2561928/jewish/Rabbi-Zalman-I-Posner-Prolific-Author-Pioneer-in-Jewish-Outreach-87.htm",
   "https://www.lubavitch.com/rabbi-zalman-i-posner-emissary-author-leader/",
   "https://crownheights.info/notices/433746/boruch-dayan-hoemes-rabbi-zalman-posner-obm/",
   "https://www.jewishledger.com/2014/04/zalman-posner-was-a-pioneer-in-jewish-outreach/",
   "https://en.wikipedia.org/wiki/Zalman_I._Posner"
  ],
  "quote": "Chabad.org (2014): 'In 1949, he was told by the sixth Rebbe about a rabbinic post at Congregation Sherith Israel in Nashville, Tenn'. CrownHeights.info: 'sent as a Chabad Shliach to revitalize Jewish life in Tennessee by the Previous Lubavitcher Rebbe in 1949'. Lubavitch.com: 'In Nashville, Posner served as the rabbi of Congregation of Sherith Israel and the founder of Akiva Jewish day school.' Jewish Ledger: 'the Chabad rabbi in Nashville, Tenn. for 53 years'.",
  "via": "our research",
  "endNote": "53 years from 1949 (Jewish Ledger); he died on 23 Apr 2014",
  "type": "shlichus",
  "show": "dot",
  "tier": 2
 },
 {
  "id": "chi-hecht",
  "kind": "shlichus",
  "title": "Rabbi Shlomo Zalman Hecht, the Frierdiker Rebbe's choice as rav of Congregation Anshei Lubavitch in Lawndale, Chicago (from the end of 1942), until he took the Warsaw Bikur Cholim Congregation in the mid-1960s",
  "who": [
   "Rabbi Shlomo Zalman Hecht"
  ],
  "sentBy": "the Rebbe Rayatz",
  "place": {
   "name": "Chicago",
   "name_he": "שיקגו",
   "label": "Lawndale",
   "lat": 41.8625,
   "lon": -87.714,
   "coordHow": "Lawndale (the shul's address not found: data/shetach-history.json, flagships, illinois)"
  },
  "from": "1942-12",
  "end": "1967",
  "sources": [
   "https://www.chabad.org/news/article_cdo/aid/4265602/jewish/The-150-Year-Old-Chicago-Synagogue-the-Rebbe-Didnt-Let-Die.htm",
   "https://www.juf.org/rabbi-daniel-moscowitz-regional-director-chabad-lubavitch-of-illinois-dies/"
  ],
  "quote": "Chabad.org: 'The candidate the Rebbe had in mind was none other than Rabbi Shlomo Zalman (Solomon S.) Hecht ... Finally, as 1942 came to a close, the Hechts relocated to Chicago.' JUF News: 'Rabbi Shlomo Zalman Hecht of Congregation Anshei Lubavitch, the Head Shliach of the state'.",
  "via": "our research",
  "endNote": "'In the mid-1960s' he took the Warsaw Bikur Cholim post (chabad.org): after 1963, by 1967",
  "type": "shlichus",
  "show": "dot",
  "tier": 2,
  "endAfter": "1963"
 },
 {
  "id": "chi-hecht-wbc",
  "kind": "shlichus",
  "title": "Rabbi Shlomo Zalman Hecht, rav of the Warsaw Bikur Cholim Congregation in Peterson Park, Chicago (not a Chabad shul), from the mid-1960s until his passing",
  "who": [
   "Rabbi Shlomo Zalman Hecht"
  ],
  "place": {
   "name": "Chicago",
   "name_he": "שיקגו",
   "label": "Peterson Park",
   "lat": 41.9953,
   "lon": -87.7262,
   "coordHow": "Peterson Park (data/shetach-history.json, flagships, illinois)"
  },
  "from": "1967",
  "fromNote": "by 1967: 'In the mid-1960s' (chabad.org)",
  "end": "1979-08-17",
  "sources": [
   "https://www.chabad.org/news/article_cdo/aid/4265602/jewish/The-150-Year-Old-Chicago-Synagogue-the-Rebbe-Didnt-Let-Die.htm"
  ],
  "quote": "Chabad.org: 'In the mid-1960s, Rabbi Hecht accepted a rabbinic position at the large and well-established Warsaw Bickur Cholim Congregation in Peterson Park.'",
  "via": "our research",
  "sentByRecord": "chi-hecht",
  "endNote": "his passing, 24 Menachem Av 5739",
  "type": "shlichus",
  "show": "dot",
  "tier": 2
 },
 {
  "id": "cin-chabad-house",
  "kind": "institution",
  "title": "The Chabad House of Cincinnati, Rabbi Sholom Ber Kalmanson's: from Sept 1975 at 7719 Reading Road, Roselawn, from July 1976 on Summit Road; it became Congregation Lubavitch, the regional headquarters of Chabad of Southern Ohio",
  "who": [
   "Rabbi Sholom Ber Kalmanson"
  ],
  "place": {
   "name": "Cincinnati",
   "name_he": "סינסינטי",
   "lat": 39.19404,
   "lon": -84.47409,
   "coordHow": "Summit Road, Roselawn (data/shetach-history.json, flagships, southern-ohio)"
  },
  "from": "1975-09",
  "endAfter": "2008",
  "sources": [
   "https://www.cincinnatijudaicafund.com/Detail/objects/1593",
   "https://lukeford.net/blog/?p=2780"
  ],
  "quote": "Cincinnati Post (10 May 1977, the catalogue's description): 'The Local Chabad House has been operating since September 1975, first at 7719 Reading Road, Roselawn, and since last July on Summit Road.' Cincinnati Post (19 Sept 1998, quoted by Luke Ford, 2008): 'The small Chabad House on Summit Road later became Congregation Lubavitch and the regional headquarters for Chabad of Southern Ohio.' His biography (chabadoh.org, quoted there, 2008): 'At present, Rabbi Kalmanson serves as Executive Vice President, Chabad of Southern Ohio, and Spiritual Leader, Congregation Lubavitch'.",
  "via": "our research",
  "endNote": "open in 2008 (his biography of then); its own end not found",
  "type": "institution",
  "show": "dot",
  "tier": 2
 },
 {
  "id": "cpt-feldman",
  "kind": "shlichus",
  "title": "Rabbi Osher Feldman, a Chabad rabbi from Sydney, rabbi of the Gardens Shul (the Cape Town Hebrew Congregation, not a Chabad shul) since 2007",
  "who": [
   "Rabbi Osher Feldman"
  ],
  "place": {
   "name": "Cape Town",
   "name_he": "קייפטאון",
   "lat": -33.9297,
   "lon": 18.4172,
   "coordHow": "ours (the Gardens Shul, 88 Hatfield St.)"
  },
  "from": "2007",
  "ongoing": true,
  "sources": [
   "https://en.wikipedia.org/wiki/Gardens_Shul",
   "https://gardensshul.co.za/about/",
   "https://www.sajr.co.za/cape-town-s-gardens-shul-glorious-past-bright-future/"
  ],
  "quote": "Wikipedia: 'In 2007, the congregation hired a 24-year old Chabad rabbi, Osher Feldman from Sydney as its new spiritual leader.' The shul: 'Rabbi Osher and Sarah Feldman have been at the Gardens Shul since 2007.' SA Jewish Report: 'In 2007 we hit the jackpot when we employed (then 24-year-old) Rabbi Oshie Feldman and his wife Sarah'.",
  "via": "our research",
  "type": "shlichus",
  "show": "dot",
  "tier": 2
 },
 {
  "id": "cpt-hecht",
  "kind": "shlichus",
  "title": "Rabbi Pini Hecht at the Marais Road Shul (the Green & Sea Point Hebrew Congregation, not a Chabad shul): its assistant rabbi from 2013, its rabbi from 2022",
  "who": [
   "Rabbi Pini Hecht"
  ],
  "place": {
   "name": "Cape Town",
   "name_he": "קייפטאון",
   "label": "Sea Point",
   "lat": -33.9186,
   "lon": 18.3866,
   "coordHow": "ours (the Marais Road Shul, Sea Point)"
  },
  "from": "2013",
  "ongoing": true,
  "sources": [
   "https://en.wikipedia.org/wiki/Marais_Road_Shul",
   "https://maraisroadshul.com/about/"
  ],
  "quote": "Wikipedia: 'Rabbi Pini Hecht, also from the Chabad movement, has been with the congregation since 2013 as an assistant rabbi, and as a rabbi since 2022.' The shul: 'Rabbi Pini and Rebbetzin Chani Hecht have been part of the Marais Road Shul community since 2013, with Rabbi Hecht now serving as Senior Rabbi.'",
  "via": "our research",
  "type": "shlichus",
  "show": "dot",
  "tier": 2
 }
]
""")
MANUAL += SHUL_RABBIS
# ---- More of them (Dec 24, the sweep): Rabbi Avraham Hecht (Brooklyn's Syrian community), Rabbi Shmuel Pesach
# Bogomilsky (Ivy Hill, Newark), Rabbi Chaim Gutnick (Elwood, Melbourne). As written by hand in data/history-records.json.
SHUL_RABBIS_2 = json.loads(r"""
[
 {
  "id": "bk-avh-hecht",
  "kind": "shlichus",
  "title": "Rabbi Avraham Hecht, rav of Brooklyn's Syrian community (not Chabad): from Oct 1945 at Bnai Magen David in Bensonhurst, which the Frierdiker Rebbe recommended he take, then Congregation Shaare Zion, which he made the largest Sephardi congregation in North America; on leave from Nov 1995",
  "who": [
   "Rabbi Avraham Hecht"
  ],
  "place": {
   "name": "New York",
   "name_he": "ברוקלין",
   "label": "Brooklyn",
   "lat": 40.6052,
   "lon": -73.9677,
   "coordHow": "ours (Shaare Zion, Ocean Parkway, Midwood; Bnai Magen David in Bensonhurst not placed)"
  },
  "from": "1945-10",
  "end": "1995-11",
  "sources": [
   "https://chabadpedia.co.il/wiki/%D7%90%D7%91%D7%A8%D7%94%D7%9D_%D7%93%D7%95%D7%91_%D7%94%D7%A2%D7%9B%D7%98",
   "https://crownheights.info/chabad-news/369070/a-chabad-rabbi-who-led-sephardic-congregations",
   "https://www.jta.org/2013/01/06/ny/rabbi-abraham-b-hecht-sephardic-and-chabad-leader-dies-at-90",
   "https://en.wikipedia.org/wiki/Abraham_Hecht"
  ],
  "quote": "Chabadpedia: 'נשיא הקהילה נפגש עם הרבי הריי\"צ, והתייעץ אודות המינוי. הרבי הריי\"צ המליץ בחום'; 'בחודש חשוון ה'תש\"ו מונה ר' אברהם באופן רשמי לרב קהילת בני מגן דוד, שבשכונת בנסונהרסט'. CrownHeights.info: 'In October he accepted the position of youth rabbi at the Bnai Magen David synagogue in the Bensonhurst neighborhood of Brooklyn, N.Y., and headed their school'; 'Hecht later became the rabbi of Congregation Shaare Zion, which he led to grow to over 3,500 families'. JTA (2013): 'leader of Congregation Shaare Zion in Midwood, Brooklyn for over 50 years'; 'In November, 1995, following the assassination of Prime Minister Yitzchak Rabin, Rabbi Hecht was placed on leave from Shaare Zion'. Wikipedia: 'He was subsequently let go from his position by the synagogue.'",
  "via": "our research",
  "fromNote": "October 1945 (CrownHeights.info); Cheshvan 5706 (Chabadpedia)",
  "endNote": "placed on leave in Nov 1995, then let go (JTA, Wikipedia); rabbi emeritus at his death, 5 Jan 2013"
 },
 {
  "id": "nwk-bogomilsky",
  "kind": "shlichus",
  "title": "Rabbi Shmuel Pesach Bogomilsky, rav of Mount Sinai Congregation in Ivy Hill, Newark (not a Chabad shul), from his wedding in Tammuz 5724, with the Rebbe's guidance",
  "who": [
   "Rabbi Shmuel Pesach Bogomilsky"
  ],
  "place": {
   "name": "Newark",
   "name_he": "נוארק",
   "lat": 40.7331,
   "lon": -74.2475,
   "coordHow": "Ivy Hill (the shul's address not found)"
  },
  "from": "1964-07",
  "ongoing": true,
  "sources": [
   "https://chabadpedia.co.il/wiki/%D7%A9%D7%9E%D7%95%D7%90%D7%9C_%D7%A4%D7%A1%D7%97_%D7%91%D7%95%D7%92%D7%95%D7%9E%D7%99%D7%9C%D7%A1%D7%A7%D7%99",
   "https://chabadinfo.com/?p=352690"
  ],
  "quote": "Chabadpedia: 'בשנת תשכ\"ד הקהילה האורתודוכסית באיווי היל, בעיר נוארק, שבניו ג'רזי חיפשה רב לקהילה ... התקבל כרב, ולאחר חתונתו בחודש תמוז תשכ\"ד התיישב במקום ... החל בפעילות משולבת של רבנות ושליחות עם הקהילה הלא חב\"דית'; 'בהוראת הרבי שרבני קהילות לא יוכנסו לספר השלוחים, הושמט שמו מהספר אף שפעל לאורך כל השנים בשליחות הרבי'. Beis Moshiach (Avrohom Rainitz, on chabadinfo.com): 'has been serving for almost sixty years as the rabbi of the Mount Sinai Congregation in the Ivy Hill section of Newark, New Jersey'; 'when he was appointed to the position of rabbi of the Mount Sinai Congregation ... he was privileged to receive instructions from the Rebbe in the field of rabbonus and shlichus'.",
  "via": "our research",
  "fromNote": "Tammuz 5724, after his wedding (Chabadpedia)"
 },
 {
  "id": "mel-gutnick",
  "kind": "shlichus",
  "title": "Rabbi Chaim Gutnick, rav of the Elwood Talmud Torah Hebrew Congregation in Melbourne from the seventh day of Pesach 5718 for some forty-five years; the Frierdiker Rebbe had told him to stay in Australia",
  "who": [
   "Rabbi Chaim Gutnick"
  ],
  "place": {
   "name": "Melbourne",
   "name_he": "מלבורן",
   "lat": -37.8823,
   "lon": 144.9874,
   "coordHow": "Wikipedia (39 Dickens Street, Elwood), placed by hand"
  },
  "from": "1958-04",
  "end": "2003",
  "sources": [
   "https://chabadpedia.co.il/wiki/%D7%97%D7%99%D7%99%D7%9D_%D7%92%D7%95%D7%98%D7%A0%D7%99%D7%A7",
   "https://en.wikipedia.org/wiki/Elwood_Talmud_Torah_Hebrew_Congregation",
   "https://en.wikipedia.org/wiki/Chaim_Gutnick"
  ],
  "quote": "Chabadpedia: 'אדמו\"ר הריי\"צ הורה להם להישאר באוסטרליה'; 'ובשביעי של פסח תשי\"ח מונה לרב קהילת \"אלווד\" במלבורן, שם כיהן ברבנות במשך כ-45 שנים'. Wikipedia (Elwood Talmud Torah Hebrew Congregation): 'A new synagogue building was constructed and dedicated at the site in 1957 ... The following year Rabbi Chaim Gutnick was appointed Chief Minister of the synagogue, a position he held for some forty-five years until his retirement in 2003.' Wikipedia (Chaim Gutnick): 'In 1958 Gutnick was offered the rabbinate of the newly constructed Elwood Talmud Torah Hebrew Congregation'.",
  "via": "our research",
  "fromNote": "the seventh day of Pesach 5718 (Chabadpedia)",
  "endNote": "his retirement in 2003 (Wikipedia); he passed away on 29 Tishrei 5764"
 }
]
""")
MANUAL += SHUL_RABBIS_2
MANUAL += notebook_records()
# closings found so far (Dec 11): the Joint's Geneva files on the Lubavitch schools in Morocco (G 55-64 / 4 / 45 / 10,
# MO.88-MO.93; PDFs at search.archives.jdc.org/multimedia/Documents/Geneva55-64/G55-64_CR/G55-64_CR_210/...)
JDC_SEFROU = 'https://search.archives.jdc.org/multimedia/Documents/Geneva55-64/G55-64_CR/G55-64_CR_210/G55-64_CR_210_0315.pdf'
for _r in MANUAL:
    if _r['id'] == 'mor-sefrou-liberow':
        _r['end'] = '1964-10'
        _r['endHow'] = "the yeshiva's closure, from the start of the school year in October 1964 (open through the summer)"
        _r['sources'] = _r['sources'] + [JDC_SEFROU]
        _r['ourNote'] = ("JDC Casablanca (Abe Loskove) to Stanley Abramovitch, 26 May 1964, 'Re: Yeshiva in Sefrou': 'He [Rabbi "
                         "Gorodetski] agrees, and I am told that the \"Rebbe\" has reluctantly given his approval, for the closure "
                         "of the Yeshiva commencing with the next new year in October. They want, however, to keep the Yeshiva "
                         "open throughout the summer'; Rabbi Liberow 'is troubled concerning his future'. The book (p. 360): the "
                         "great aliyah shrank Sefrou's community and he ended his shlichus in Morocco in 5724.")
# all the other closings, from the Joint's tables of pupils, budgets and visit reports (work/history/morocco_closings.py)
from morocco_notebook import PLACES as MPLACES, last_list as mlast
import morocco_closings
morocco_closings.apply(MANUAL, [p[0] for p in MPLACES], mlast)
for _r in MANUAL:  # Beni Mellal's start, from the same files
    if _r['id'] == 'mor-beni-mellal':
        _r['from'] = '1960'
        _r.pop('fromIsPlaceholder', None)
        _r['fromNote'] = ("new in 1960: Kirsch (JDC Casablanca), 3 Jan 1961, on Rabbi Gorodetzki's letter of 11 Dec 1960: 'proposal "
                          "for one-time grants covering installation equipment for the new institutions in Marrakech and "
                          "Beni-Mellal', which he had already equipped ('a fait accompli'); the 1961 budget has a 'BENI MELLAL "
                          "Yeshivah'")
        _r['sources'] = _r['sources'] + [morocco_closings.G % '0460', morocco_closings.G % '0432']
# what our research adds to veyadata's own records of the same thing
EXTRA = {'vey-ysh058': "Chabadpedia (Uzbekistan): 'המחלקה בעיר זו המשיכה להתקיים עד אמצע הקיץ תש\"ו' (" + cpd('אוזבקיסטן') + ")."}
for r in recs:
    if r['id'] in EXTRA: r['ourNote'] = EXTRA[r['id']]
for r in recs:  # Gorodetsky in Samarkand: Chabadpedia's numbers and end
    if r['kind'] == 'shlichus' and r.get('place', {}).get('veyadata') == 'p496':
        r['ourNote'] = ("Chabadpedia (" + cpd('סמרקנד') + "): 'מיד עם בואו לסמרקנד בשנת תרפ\"ו יסד \"תלמוד תורה\" גדול ... ולמדו "
                        "בו כאלף תלמידים'; he worked there 'עד למלחמת העולם השנייה'.")
        if not r['end'] or r.get('endIsPlaceholder'):
            r['end'] = '1941'; r['endIsPlaceholder'] = True
            r['endHow'] = "placeholder: Chabadpedia says he worked there 'until WWII'; revisit"
recs += MANUAL
BYID = {r['id']: r for r in recs}
BYID['vey-ysh017']['sentByRecord'] = 'vey-shluchim-15'  # Levitin's yeshiva in Kutaisi came out of his shlichus there
# today's listings (chabad.org ids) at or for the same place, so the research page can show these records there
LISTINGS = {'117887': ['tas-community', 'tas-tt'],
            '237922': ['geo-shluchim', 'vey-shluchim-15', 'vey-shluchim-17', 'vey-ysh017', 'vey-ysh034', 'vey-ysh054'],
            '4936718': ['alm-shul', 'alm-liberow', 'alm-nimotin'], '249353': ['alm-shul', 'alm-liberow', 'alm-nimotin'],
            '249317': ['sam-eliezrov', 'sam-naeh', 'sam-kaikov', 'sam-shakarov', 'vey-shluchim-36', 'vey-ysh058',
                       'sam-community', 'sam-shimonov']}
for lid, ids in LISTINGS.items():
    for i in ids:
        if lid not in BYID[i].setdefault('listings', []):
            BYID[i]['listings'].append(lid)
# the same man's later shlichus: link it, and end the earlier one there if nothing better is known (flagged)
for later, earlier in [('alm-liberow', 'vey-shluchim-10')]:
    BYID[later]['after'] = earlier
    if not BYID[earlier]['end']:
        BYID[earlier]['end'] = BYID[later]['from']; BYID[earlier]['endIsPlaceholder'] = True
        BYID[earlier]['endHow'] = f"placeholder: the start of his next known shlichus ({later}); revisit"
# how each record would show in the video, and proper places (work/history/classify.py, DESIGN.md)
import sys; sys.path.insert(0, os.path.join(ROOT, 'work/history'))
from lives_research import records as lives_research  # the Tzemach Tzedek and the Maharash, from Chabadpedia
recs += lives_research()
from captions import apply as put_captions  # the video's captions, chosen and checked by hand
recs = put_captions(recs)
from classify import finish
recs = finish(recs, PIDX, place, V['people'])
revisit = [r['id'] for r in recs if (r.get('end') is None and not r.get('ongoing')) or r.get('endIsPlaceholder') or r.get('fromIsPlaceholder') or not r.get('from')]
OUT = {'about': "History records: who was sent (or what was set up), by whom, from where, to where, from when, until when. "
                "Each stands on its own; one that ended simply ends. Links: sentByRecord (the record that sent or started "
                "this one), after (the same person's previous stop), successor, teacher. Records from veyadata.org (וידעת – "
                "מאגר מחקר ומפה לתולדות חב\"ד; credit it wherever used) keep its Hebrew, sources and certainty; 'via' says "
                "where each came from. Started Dec 9 with the former Soviet Union; from Dec 11 all of veyadata (its events back to the Alter Rebbe and before, journeys, residences, organizations, main episodes, all 111 Tomchei Tmimim branches). Built by work/history/build_records.py.",
       'counts': {k: sum(1 for r in recs if r['kind'] == k) for k in sorted({r['kind'] for r in recs})},
       'revisit': revisit, 'records': recs}
json.dump(OUT, open(os.path.join(ROOT, 'data/history-records.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(recs), 'records', OUT['counts'], '| no end or a placeholder:', len(revisit))
