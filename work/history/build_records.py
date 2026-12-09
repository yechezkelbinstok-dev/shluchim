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
                                  veyadata=pid).items() if v not in ('', None)}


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
    if (P.get(y.get('place_id')) or {}).get('country_modern') not in FSU:
        continue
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
revisit = [r['id'] for r in recs if (r.get('end') is None and not r.get('ongoing')) or r.get('endIsPlaceholder') or r.get('fromIsPlaceholder') or not r.get('from')]
OUT = {'about': "History records: who was sent (or what was set up), by whom, from where, to where, from when, until when. "
                "Each stands on its own; one that ended simply ends. Links: sentByRecord (the record that sent or started "
                "this one), after (the same person's previous stop), successor, teacher. Records from veyadata.org (וידעת – "
                "מאגר מחקר ומפה לתולדות חב\"ד; credit it wherever used) keep its Hebrew, sources and certainty; 'via' says "
                "where each came from. Started Dec 9 with the former Soviet Union. Built by work/history/build_records.py.",
       'counts': {k: sum(1 for r in recs if r['kind'] == k) for k in sorted({r['kind'] for r in recs})},
       'revisit': revisit, 'records': recs}
json.dump(OUT, open(os.path.join(ROOT, 'data/history-records.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(recs), 'records', OUT['counts'], '| no end or a placeholder:', len(revisit))
