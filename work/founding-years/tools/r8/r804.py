# Round 8, batch 4 (Dec 10): start years for undated houses in Israel, and one upgrade (Antibes)
import copy, json
fy = json.load(open('data/founding-years.json', encoding='utf-8'))['centers']
out = {}
def put(i, year, how, confidence, src, note, heb=None, new=None):
    """A start year for a house with no year. new: fields for a house with no entry yet."""
    base = fy.get(i) or dict(new or {})
    e = copy.deepcopy(base)
    for k in ('by', 'after', 'lead', 'hebrewYear', 'date', 'season', 'hebrewDate'): e.pop(k, None)
    e.update(year=year, how=how, confidence=confidence, source=src)
    before = ("Before: no year (" + (base.get('confidence') or 'no entry') + "). " + (base.get('note') or '')).strip()
    e['note'] = note + " " + before
    if heb: e['hebrewYear'] = heb
    out[i] = e

def up(i, year, how, confidence, src, note, heb=None):
    """A better source for a house that already has a year (not counted as a new year)."""
    base = fy[i]
    e = copy.deepcopy(base)
    for k in ('by', 'after', 'lead', 'hebrewYear', 'date', 'season', 'hebrewDate'): e.pop(k, None)
    e.update(year=year, how=how, confidence=confidence, source=src)
    before = ("Before: " + str(base.get('year')) + " (" + str(base.get('confidence')) + ", " + str(base.get('source')) + "). " + (base.get('note') or '')).strip()
    e['note'] = note + " " + before
    if heb: e['hebrewYear'] = heb
    out[i] = e
CPL = 'https://chabadpedia.co.il/index.php/בתי_חב"ד_בארץ_הקודש'
put('7391661', 2026, 'news', 'high', 'https://chabad.info/news/1320852/',
    "chabad.info, 18 May 2026 (2 Sivan 5786): 'יציאתם של הרב מנחם מענדל ורעייתו אדלר לשליחות ... במושב לוזית ... "
    "פתחו את הבית חב\"ד הראשון במושב'. A report of the opening. Same year as its chabad.org listing (2026-07-22).", heb=5786)
put('6776136', 2023, 'news', 'medium', 'https://chabad.info/shishi-info-magazine/1025688/',
    "chabad.info roundup of new Chabad houses of the year, 9 Nov 2023 ('איפה נפתחו בתי חב\"ד השנה?'): "
    "'הרב מוישי וחיה גרינוולד – יצאו לשליחות בישוב גדעונה'. Also chabad.info/news/1036483. Listed 2025-02-13.", heb=5783)
put('1332907', 1994, 'stated', 'high', 'https://www.youtube.com/watch?v=eDBPyamvuos',
    "The shliach himself, Rabbi Uzi Shinan, in the video 'בונים את הלב של ענב' (uploaded 2026-06-17; read through its "
    "transcript): 'לפני 32 שנה תשנ\"ד התקבלה החלטה אצלנו במשפחה לצאת לשליחות ... והזמן שבו עלינו לישוב עינב היה חודש תמוז "
    "תשנ\"ד ממש בימים הסמוכים לג' תמוז'. The campaign page kafool.com/einav/uzi agrees: 'ל״ב שנים לבית חב״ד ענב'.", heb=5754)
put('2756590', 2005, 'list', 'low', CPL,
    "Chabadpedia's list of Chabad houses in Israel: 'אלפי מנשה - מנהל: הרב יצחק שטינמיץ. הגיע לאלפי מנשה בשנת תשס\"ה, "
    "כיום הרב השליח הוא הרב שניאור רסקין'. The year of the first Chabad rabbi; the Raskins came in 5775 "
    "(Chabadpedia place page אלפי מנשה). Chabadpedia only, so low.", heb=5765)
put('118021', 1992, 'list', 'low', CPL,
    "Chabadpedia's list of Chabad houses in Israel: 'מנהל בית חב\"ד: הרב ינאם בן הרוש. הגיע לאורנית בשנת תשנ\"ב'. "
    "Chabadpedia only, so low.", heb=5752)
put('118025', 1991, 'list', 'low', CPL,
    "Chabadpedia's list of Chabad houses in Israel: 'מנהל: הרב ניסן חסדיאל נחשון. הגיע לאפרת בשנת תנש\"א'. "
    "Chabadpedia only, so low.", heb=5751)
put('118017', 1986, 'list', 'low', CPL,
    "Chabadpedia's list of Chabad houses in Israel: 'מנהל בית חב\"ד: הרב מיכאל מויאל - הגיע לאדרת בשנת תשמ\"ו'. "
    "Chabadpedia only, so low.", heb=5746)
put('1545827', 2004, 'list', 'low', CPL,
    "Chabadpedia's list of Chabad houses in Israel: 'בית חב\"ד באוניברסיטת אריאל בהנהלת הרב ששון כרמל שהחל את פעילותו "
    "שנת תשס\"ד'. Chabadpedia only, so low. Listed 2011-06-13.", heb=5764)
up('213962', 2001, 'news', 'medium',
    'https://www.nicematin.com/societe/religion/plus-de-60-ans-d-enracinement-a-juan-les-pins-la-saga-de-cette-station-balneaire-devenue-l-un-des-poumons-du-judaisme-sur-la-cote-d-azur-10717120',
    "Nice-Matin, 7 Sep 2026 (Arnaud Ciaravino): 'le couple Mendel et Hannah Sebag, envoyés sur place – et à vie – par "
    "l'émissaire Rav Yossef Yitschok Pinson, de Nice, en 2001'. One secondary source, so medium.")
json.dump(out, open(1, 'w'), ensure_ascii=False, indent=1)
