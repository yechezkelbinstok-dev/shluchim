# Batch il-02 (Dec 9): Israel and a few world listings dated from COL (col.org.il), after the owner's "so nu why can't
# u fucking find more ... I'm expecting big numbers". COL was searched three ways: every page of its search for the
# phrases that announce new shluchim or an anniversary (col_harvest.py), the director's Hebrew surname with the city
# (col_search2.py, 218 Israeli and 373 world listings), and the Hebrew place name (col_search3.py, 140 Israeli
# listings). Every article below was read on col.org.il (its date from the page's datePublished).
# Then every Israeli listing still without an entry gets the category its chabad.org listing date allows, as the
# world's did in w-01: by2004 (first directory), batch (an upload date), fallback (a later listing; the listing date
# kept, no year), open (not on chabad.org).
#   python3 -I work/founding-years/israel-col/il02.py  -> work/founding-years/batches/il-02.json, applied with add.py
import sys
sys.path.insert(0, 'work/founding-years/world')
from common import e, keep, who, listed, dump, FY, LD, BAD, INFO

C = 'https://col.org.il/news/'
R = "(read Dec 9 on col.org.il)"


def col(n, day, title):
    return f"COL, {day} ('{title}') {R}"


B = dict([
    # ---- Israel: reports of the time (new shluchim, a new house)
    e('7316323', 2026, 'news', C + '174051', 'high',
      col(174051, '14 Jan 2026', 'הרב מענדי ושיינדי בייטש יקימו את הבית חב"ד ה-50 בנתניה') +
      ": 'בימים אלו יצאו בשליחותו של הרבי לעיר נתניה הרב מענדי ושיינדי בייטש שיפעלו ויקימו בית חב\"ד במזרח השכונה "
      "החדשה פארק הים' (these days Rabbi Mendy and Sheindy Baitch went out to Netanya, to work and set up a Chabad house "
      "in the east of the new Park HaYam neighborhood; Netanya's 50th shluchim family). " + listed('7316323') +
      " HIGH (a report of the time).", [who('Rabbi Menachem Mendel Baitch', 'founder', 2026)], hebrewYear=5786,
      date='2026-01'),
    e('581510', 2006, 'news', C + '23221', 'high',
      col(23221, '13 Sep 2006', 'שלוחים חדשים לכפר אורנים: משפחת סגל') +
      ": 'הרב שניאור זלמן הלוי, זוגתו שיינא ובתם מושקא סגל יוצאים לכפר האורנים השוכן בסמיכות לעיר מודיעין' (a new "
      "shluchim family going out to Kfar HaOranim, a settlement founded five years before). " + listed('581510') +
      " HIGH (a report of the time).", [who('Rabbi Shneor Zalman Segal', 'founder', 2006)], hebrewYear=5766,
      date='2006-09'),
    e('5412725', 2010, 'news', C + '57880', 'high',
      col(57880, '2 Nov 2010', 'שלוחים חדשים לשכונת אם המושבות בפ"ת: משפחת גורליק') +
      ": new shluchim to Petah Tikva's Em HaMoshavot neighborhood, 'הרב מרדכי ומינה גורליק וילדיהם ● השלוחים יקימו "
      "בשכונה בעז\"ה בית חב\"ד' (they will set up a Chabad house in the neighborhood). " + listed('5412725') +
      " HIGH (a report of the time).", [who('Rabbi Mordechai Gorelik', 'founder', 2010)], hebrewYear=5771,
      date='2010-11'),
    e('extra-il-holon-kiryat-eilon', 2006, 'news', C + '18098', 'high',
      col(18098, '6 Mar 2006', 'שלוחים חדשים לחולון: משפחת שטיינברגר') +
      ": 'הרב מנחם שטיינברגר ורעייתו רוחמה, יפתחו סניף חדש של בית חב\"ד בשכונת קריית אלון בעיר, שכונה שנמצאת בשלבי "
      "איכלוס' (they will open a new branch of the Chabad house in Kiryat Eilon, a neighborhood then being settled). "
      "HIGH (a report of the time).", [who('Rabbi Menachem Mendel Steinberger', 'founder', 2006)], hebrewYear=5766,
      date='2006-03'),
    e('extra-il-netanya-ramat-poleg', 2009, 'news', C + '46980', 'high',
      col(46980, '11 May 2009', 'רמת פולג: ערב ראשון של בית-חב"ד בשכונה') +
      ": 'שלושה חודשים אחרי שיצאו לשליחות בשכונות רמת-פולג ועיר-ימים בנתניה, ערכו הרב שניאור ונחמי ברוד ערב מיוחד' "
      "(three months after they went out to Ramat Poleg and Ir Yamim, so about February 2009). HIGH (a report of the "
      "time).", [who('Rabbi Shneor Zalman Brod', 'founder', 2009)], hebrewYear=5769, date='2009-02'),
    e('1020028', 2009, 'news', C + '50949', 'high',
      col(50949, '9 Nov 2009', 'שלוחים חדשים לגני יוחנן: משפחות פרודנשטסקי') +
      ": 'הרב אברהם יצחק ורעייתו לאה פרודנשטסקי ... יצאו לשליחות במושב גני יוחנן. השלוחים פתחו בית חב\"ד חדש' (they "
      "went out to Moshav Ganei Yochanan and opened a new Chabad house). " + listed('1020028') +
      " HIGH (a report of the time).", [who('Rabbi Avraham Yitzchak Prodanshetsky', 'founder', 2009)],
      hebrewYear=5770, date='2009-11'),
    e('2589103', 2012, 'news', C + '70751', 'low',
      col(70751, '26 Aug 2012', '2 שלוחים חדשים מצטרפים למפת האור הגדולה של תל-אביב') +
      ": 'לשכונות צהלה וגני-צהלה, שבצפון-מזרח העיר, הגיעו בחודש האחרון הרב מנחם-מענדל בריקמן ורעייתו, וכבר החלו "
      "בפעילות מלאה', two families 'השוקדות בימים אלו על פתיחת בתי-חב\"ד בשכונותיהם' (Rabbi Menachem Mendel Brikman "
      "came to Zahala and Ganei Zahala in the past month to open its Chabad house). " + listed('2589103') +
      " LOW: the listing is under Rabbi Levi Gerlitzky, so that it is the house the Brikmans opened is assumed.",
      [who('Rabbi Menachem Mendel Brikman', 'founder', 2012)], hebrewYear=5772, date='2012-08'),
    e('583750', 2004, 'news', C + '5326', 'low',
      col(5326, '30 May 2004', 'התחלה חדשה באלפי מנשה') +
      ": 'בחודש האחרון, יצא בשליחות לישוב אלפי מנשה, הרב יצחק שטיינמיץ ומשפחתו' (in the past month Rabbi Yitzchak "
      "Steinmetz and his family went out to Alfei Menashe). " + listed('583750') + " LOW: this listing names no "
      "director, so that it is the house Rabbi Steinmetz began is assumed (a second listing, Rabbi Raskin's, went up "
      "in 2014).", [who('Rabbi Yitzchak Steinmetz', 'founder', 2004)], hebrewYear=5764, date='2004-05'),
    e('2750454', 2013, 'news', C + '80672', 'low',
      col(80672, '27 Jan 2014', 'סטודנטים רבים שמחו על פתיחת בית חב"ד במכללת ספיר') +
      ": the new shliach to Sapir College, Rabbi Yair Rosenthal: 'מאז פתיחת בית חב\"ד במכללה, החלו להתקיים מניינים' "
      "(since the Chabad house opened at the college, prayer services began). " + listed('2750454') +
      " LOW: opened in the 5774 academic year (from October 2013), by January 2014; 2013 is the likelier.",
      [who('Rabbi Yair Rosenthal', 'founder', 2013)], hebrewYear=5774),
    # ---- Israel: looking back (years of work, an anniversary)
    e('1013158', 2007, 'stated', C + '120478', 'medium',
      col(120478, '5 Sep 2019', 'חריש על המפה: מה יש לעיר חריש להציע לחב"דניקים?') +
      ": 'לפני 12 שנה יצאו הרב אביחי כהן ורעייתו לשליחות בחריש-קציר'; Rabbi Avichai Cohen: 'לפני 12 שנה בדיוק, כשניגשנו "
      "... והצענו את עצמנו לשליחות' (12 years before 2019). " + listed('1013158') + " MEDIUM (a look back).",
      [who('Rabbi Avichai Cohen', 'founder', 2007)], hebrewYear=5767),
    e('1514737', 2011, 'stated', C + '111533', 'medium',
      col(111533, '4 Jun 2018', 'חב"ד מתרחבת: בישוב ברקן נחנך בית חב"ד') +
      ": 'לאחר שבע שנות עשייה ברוכה, בהם משמשים הרב מענדי קורנט ורעייתו כשלוחי הרבי בישוב ברקן' (after seven years as "
      "shluchim in Barkan, its Chabad house building was dedicated). " + listed('1514737') +
      " MEDIUM (a look back; the May 2011 listing agrees).", [who('Rabbi Menachem Mendel Kurant', 'founder', 2011)],
      hebrewYear=5771),
    e('118016', 1990, 'anniversary', C + '91880', 'medium',
      col(91880, '27 Aug 2015', 'השליח שלא נכנע למתקפה: חצי יובל לבית-חב"ד אבן-יהודה') +
      ": 'חצי יובל לחב\"ד אבן יהודה', Rabbi Menachem Noyman 'רגע אחרי שחגג חצי יובל' (25 years of Chabad of Even "
      "Yehuda, celebrated in summer 2015). " + listed('118016') + " MEDIUM (an anniversary).",
      [who('Rabbi Menachem Noyman', 'founder', 1990)], hebrewYear=5750),
    e('118159', 1980, 'anniversary', C + '9142', 'medium',
      col(9142, '2 Jan 2005', 'חצי יובל שנות פעילות לבית חב"ד קריית משה') +
      ": 'בית חב\"ד בשכונת קריית משה ברחובות בהנהלת השליח הרב שמעון שאער, מארגן ערב הוקרה והצדעה במלאות חצי יובל "
      "שנות פעילות לבית חב\"ד' (25 years of the Chabad house, marked in Tevet 5765). " + listed('118159') +
      " MEDIUM (an anniversary).", [who('Rabbi Shimon Shaer', 'founder', 1980)], hebrewYear=5740),
    # ---- World
    e('6133495', 2022, 'news', C + '140787', 'high',
      col(140787, '8 Sep 2022', 'משפחת צוקרמן פותחת בית חב"ד בשכונת פרידריכסהיין ברלין') +
      ": 'השבוע הצטרפו לשלוחי הרבי הרבים הפועלים בעיר ברלין שבגרמניה, הרב משה ונירית צוקרמן' (opening a Chabad house "
      "in Friedrichshain); COL, 2024 (160151): its house was dedicated 'אחרי שנה וחצי שהם פועלים במקום'. " +
      listed('6133495') + " HIGH (a report of the time).", [who('Rabbi Moshe Zuckermann', 'founder', 2022)],
      hebrewYear=5782, date='2022-09'),
    e('7239104', 2025, 'news', C + '173777', 'high',
      col(173777, '29 Dec 2025', 'שלוחים חדשים בליטא: הרב יצחק ושפרה פבזנר') +
      ": 'הרב יצחק פבזנר ורעייתו הרבנית שפרה ובתם יוצאים לשליחות ויפעלו ... בליטא, בערים קלייפדה, שאוליי, שדובה ועיירת "
      "הנופש דרוסקינינקיי' (KSD: Klaipėda, Šiauliai, Druskininkai). " + listed('7239104') +
      " HIGH (a report of the time).", [who('Rabbi Yosef Yitzchak Shlomo Pevzner', 'founder', 2025)],
      hebrewYear=5786, date='2025-12'),
    e('6519411', 2024, 'news', C + '162781', 'medium',
      col(162781, '30 May 2024', 'קביעת מזוזה והתוועדות: בית חב"ד חדש ברובע ברסי בפריז') +
      ": 'חנוכת בית חב\"ד חדש ברובע ברסי 12, בניהולו של השליח הרב שלמה אוחיון ורעייתו' (the dedication of a new Chabad "
      "house in Bercy, Paris 12). " + listed('6519411') + " MEDIUM (a dedication: the house is new, the couple may have "
      "begun a little earlier).", [who('Rabbi Shlomo Israel Ohayon', 'founder', 2024)], hebrewYear=5784,
      date='2024-05'),
    e('998343', 2009, 'news', C + '50805', 'medium',
      col(50805, '2 Nov 2009', 'שלוחים חדשים לפרנקפורט: משפחת מנדלסון') +
      ": 'קעמפ סתיו, שיעורים פרטיים, בית ספר יום ראשון ... כל אלה הם חלק מפעילותם של השלוחים החדשים לעיר פרנקפורט: "
      "הרב מוישי ודבורה מנדלסון'; 'במרכז פועל בית ספר ליום ראשון שמונה למעלה משלושים ילדים' (the new shluchim's center "
      "already ran a Sunday school of 30 children). " + listed('998343') + " MEDIUM (begun with the Mendelsons' "
      "arrival in 2009).", [who('Rabbi Moshe Mendelson', 'founder', 2009)], hebrewYear=5770, date='2009-11'),
])

# Every other Israeli listing with no entry: the category its listing date allows.
NOTE = ("No start year found: searched by COL's own search (Dec 9: its new-shluchim and anniversary announcements, the "
        "director's surname with the city, and the Hebrew place name), after the Dec 7 sweeps (Chabadpedia, research "
        "agents, COL, the amutot register, the Education Ministry's school data).")
import json
ISR = []
for f in json.load(open('web/data/centers.geojson'))['features']:
    if f['properties'].get('country') == 'ISR':
        ISR += [str(c['id']) for c in f['properties'].get('centers') or []]
for i in ISR:
    if i in B or FY.get(i) or i not in INFO:
        continue
    d = LD['dates'].get(i)
    if d == '2004-07-22':
        B.update([e(i, None, 'range', f'https://www.chabad.org/jewish-centers/{i}', 'by2004', NOTE + ' ' + listed(i),
                    by=2004)])
    elif i in BAD:
        B.update([e(i, None, 'listing', f'https://www.chabad.org/jewish-centers/{i}', 'batch',
                    NOTE + f" Its chabad.org listing date ({d}) is an upload date, not an opening: {BAD[i]['why']}.",
                    listed=d)])
    elif d:
        B.update([e(i, None, 'listing', f'https://www.chabad.org/jewish-centers/{i}', 'fallback',
                    NOTE + ' ' + listed(i) + " Fallback (no year; the listing date kept). Israel's listing dates "
                    "against 256 known years (Dec 9): listed 2010 or later, 82% within a year; 2005-09, 42%.",
                    listed=d)])
    else:
        B.update([e(i, None, 'range', '', 'open', NOTE + " Not on chabad.org, so no listing date either.")])
dump(B, 'work/founding-years/batches/il-02.json')
