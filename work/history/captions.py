# The video's captions, chosen and checked by hand (Dec 11; owner: "your captions are probably shit"). Only these
# records get `show: caption`. Each line: the record it sits on (a veyadata event or route, one of ours, or `new:` for a
# moment no record has yet), the English sentence, the date and Hebrew date as checked, the place ("A → B" is drawn as a
# line), and the source with the words it rests on. Dates were converted from the Hebrew with the Hebrew calendar and
# compared with veyadata's; where they differ, `note` says which was kept and why.
# Applied by build_records.py before classify.py.
import urllib.parse

C = 'https://chabadpedia.co.il/wiki/'
AZR, MIT, TT, MHS = (C + urllib.parse.quote(x) for x in ('אדמו"ר_הזקן', 'אדמו"ר_האמצעי', 'צמח_צדק', 'אדמו"ר_המהר"ש'))
RSB, RYZ, RBE = (C + urllib.parse.quote(x) for x in ('אדמו"ר_הרש"ב', 'אדמו"ר_הריי"צ', 'הרבי'))
VEY = 'veyadata.org'

S = [
    # the Alter Rebbe
    dict(id='vey-e4343', pid='per025', role='born', en='Shneur Zalman is born in Liozna to Rabbi Baruch and Rebbetzin Rivkah',
         date='1745-09-15', heb='י"ח אלול תק"ה', place='ליאזנא', src=AZR,
         quote='י"ח באלול תק"ה ... נולד ... להוריו רבי ברוך ... ומרת רבקה', note="veyadata's event has the year only; the day is from its record of him"),
    dict(id='vey-e4362', pid='per025', en='Shneur Zalman marries Sterna, daughter of Reb Yehuda Leib Segal of Vitebsk', date='1760-07-25',
         heb='י"ב מנחם אב תק"כ', place='ויטבסק', src=AZR,
         quote='ר\' יהודה לייב סגל, שהיה אחד מעשירי ונכבדי העיר ויטבסק, לקחו לחתן לבתו מרת סטערנא ... קבע את זמן החתונה ליום '
               'שישי, ערב שבת נחמו, י"ב במנחם אב תק"כ', note='placed at Vitebsk, the bride\'s city; where the wedding was held is not stated'),
    dict(id='new:azr-mezritch', pid='per025', en='Shneur Zalman leaves to learn from the Maggid in Mezritch', date='1764', heb='תקכ"ד',
         place='ויטבסק → מעזריטש', title='אדמו"ר הזקן נוסע למזריטש ללמוד אצל המגיד', type='journey', src=AZR,
         quote='לאחר חג הפסח בשנת תקכ"ד נסע ... אחר התלבטות בחר לנסוע למזריטש ללמוד אצל רבי דובער המגיד ממזריטש'),
    dict(id='vey-e4371', pid='per025', en='The Tanya is printed in Slavita', date='1797', heb='תקנ"ז', place='סלאוויטא', src=AZR,
         quote='שלח אדמו"ר הזקן את התניא לבית הדפוס בסלאוויטא', note='veyadata: 1797, no place'),
    dict(id='vey-e4666', pid='per025', en='Denounced to the Czar, the Alter Rebbe is arrested and taken to Petersburg',
         date='1798-10-04', heb='כ"ד תשרי תקנ"ט', place='ליאזנא → פטרבורג', src=AZR,
         quote='ביום כ"ד בתשרי אסר שלטון הצאר את אדמו"ר הזקן והוא נידון למוות כמורד במלכות',
         note='veyadata has 1798-09; its route of the arrests starts on 1798-10-03'),
    dict(id='vey-e3847', pid='per025', en='After 53 days in the Peter and Paul Fortress, the Alter Rebbe is freed on 19 Kislev', date='1798-11-27',
         heb='י"ט כסלו תקנ"ט', place='פטרבורג', src=AZR,
         quote='חמישים ושלושה יום ישב אדמו"ר הזקן במאסר במבצר הפטרופבלי שבפטרבורג ... יום צאתו לחירות, י"ט בכסלו'),
    dict(id='vey-e4373', pid='per025', en='After a second arrest, the Alter Rebbe settles in Liadi with thousands of chassidim',
         date='1801-07-24', heb='י"ד מנחם אב תקס"א', place='פטרבורג → ליאדי', src=AZR,
         quote='ביום שישי, ערב שבת נחמו, י"ד במנחם אב תקס"א הגיע אדמו"ר הזקן עם חמשת אלפים חסידים והתיישב בליאדי',
         note="veyadata's event has 1801-07-21; Chabadpedia's 14 Av 5561 is 1801-07-24, as veyadata's own where-log"),
    dict(id='vey-route-azr1812', pid='per025', en="Fleeing Napoleon's army, the Alter Rebbe leaves Liadi", date='1812-08-07', place='ליאדי',
         heb='כ"ט מנחם אב תקע"ב', src=VEY + ': route azr1812', quote='הבריחה מפני נפוליאון'),
    dict(id='vey-e4205', pid='per025', role='died', en='The Alter Rebbe passes away in the village of Pena; he is buried in Haditch',
         date='1812-12-27', heb='כ"ד טבת תקע"ג', place='פייענא', src=AZR, quote='כ"ד בטבת תקע"ג'),
    # the Mitteler Rebbe
    dict(id='vey-e3896', pid='per024', role='born', en='Dovber, the Mitteler Rebbe, is born in Liozna to the Alter Rebbe and Rebbetzin Sterna',
         date='1773-11-24', heb='ט\' כסלו תקל"ד', place='ליאזנא', src=MIT, quote='נולד בט\' בכסלו תקל"ד בעיר ליאזנא'),
    dict(id='new:mit-lubavitch', pid='per024', en='The Mitteler Rebbe settles in Lubavitch, the seat of Chabad for the next century',
         date='1813-09-13', heb='ח"י אלול תקע"ג', place='קרעמענצוג → ויטבסק → ליובאוויטש', type='move', src=MIT,
         title='אדמו"ר האמצעי מתיישב בליובאוויטש',
         quote='המסע הסתיים בבחירת אדמו"ר האמצעי למקום מגוריו את העיירה ליובאוויטש, אליה הגיע יחד עם אלפי חסידים ביום ח"י באלול תקע"ג'),
    dict(id='vey-e4963', pid='per024', en='Falsely denounced, the Mitteler Rebbe is arrested and brought to Vitebsk', date='1825-10',
         heb='אחרי סוכות תקפ"ו', place='ליובאוויטש → ויטבסק', src=MIT,
         quote='בשנת תקפ"ה הגיש יהודי בשם שמחה קיסין, הלשנה לרשויות'),
    dict(id='vey-e4972', pid='per024', en='The Mitteler Rebbe is freed on 10 Kislev', date='1825-11-20', heb='י\' כסלו תקפ"ו', place='ויטבסק',
         src=VEY + ': event e4972', quote='אדמו"ר האמצעי משתחרר מן המעצר בוויטבסק'),
    dict(id='vey-e3900', pid='per024', role='died', en='The Mitteler Rebbe passes away in Nezhin on his 54th birthday', date='1827-11-28',
         heb='ט\' כסלו תקפ"ח', place="ניעז'ין", src=MIT, quote='באור ליום רביעי ט\' בכסלו שנת תקפ"ח ... והסתלק בגיל 54. מקום מנוחתו כבוד - בניעז\'ין'),
    # the Tzemach Tzedek
    dict(id='vey-e4570', pid='per023', role='born', en="Menachem Mendel, the Tzemach Tzedek, is born in Liozna to Rebbetzin Devorah Leah, "
         "the Alter Rebbe's daughter, and Rabbi Shalom Shachna", date='1789-09-20', heb='כ"ט אלול תקמ"ט', place='ליאזנא', src=TT,
         quote='נולד ביום ראשון, כ"ט באלול תקמ"ט בליאזנא, לר\' שלום שכנא והרבנית דבורה לאה'),
    dict(id='cpd-tt-wedding', pid='per023', en='The Tzemach Tzedek marries Chaya Mushka, daughter of the Mitteler Rebbe, in Liadi', date='1803-11-20',
         heb='ה\' כסלו תקס"ד', src=TT, quote='ביום ה\' בכסלו שנת תקס"ד ... התחתן בעיר ליאדי'),
    dict(id='cpd-tt-leadership', pid='per023', en='After long refusing, the Tzemach Tzedek accepts the leadership in Lubavitch',
         date='1829-06-04', heb='ג\' סיון תקפ"ט', src=TT, quote='בסופו של דבר ניאות'),
    dict(id='cpd-tt-petersburg-1843', pid='per023', en='At the government\'s rabbinical conference in Petersburg the Tzemach Tzedek stands firm, '
         'and is arrested 22 times', date='1843', heb='תר"ג', src=TT, quote='נאסר עשרים ושניים פעמים בגין מחאותיו הנמרצות'),
    dict(id='vey-e4446', pid='per023', role='died', en='The Tzemach Tzedek passes away in Lubavitch', date='1866-03-29',
         heb='י"ג ניסן תרכ"ו', place='ליובאוויטש', src=TT, quote='באור ליום חמישי י"ג בניסן ... הסתלק'),
    # the Rebbe Maharash
    dict(id='new:mhs-birth', pid='per022', role='born', en='Shmuel, the Rebbe Maharash, is born in Lubavitch, the seventh son of the '
         'Tzemach Tzedek and Rebbetzin Chaya Mushka', date='1834-05-11', heb='ב\' אייר תקצ"ד', place='ליובאוויטש', type='birth',
         title='הולדת אדמו"ר המהר"ש', src=MHS,
         quote='ביום ב\' באייר תקצ"ד (11 במאי 1834) ... נולד בעיירה ליובאוויטש ... כבן שביעי לאדמו"ר הצמח צדק ורעייתו הרבנית חיה מושקא'),
    dict(id='cpd-mhs-leadership', pid='per022', en='The Rebbe Maharash, his youngest son, succeeds the Tzemach Tzedek in Lubavitch',
         date='1866', heb='תרכ"ו', src=TT, quote='ממשיך דרכו של הצמח צדק בליובאוויטש היה בנו הצעיר אדמו"ר המהר"ש'),
    dict(id='vey-e3145', pid='per022', role='died', en='The Rebbe Maharash passes away in Lubavitch, at 48', date='1882-09-26',
         heb='י"ג תשרי תרמ"ג', place='ליובאוויטש', src=MHS,
         quote='ביום י"ג בתשרי תרמ"ג (26 בספטמבר 1882) ... הסתלק ... בהיותו בן ארבעים ושמונה וחצי'),
    # the Rebbe Rashab
    dict(id='vey-e4445', pid='per011', role='born', en='Sholom Dovber, the Rebbe Rashab, is born in Lubavitch to the Rebbe Maharash and Rebbetzin Rivkah',
         date='1860-11-05', heb='כ\' מרחשון תרכ"א', place='ליובאוויטש', src=RSB,
         quote='נולד ביום ב\' לפרשת חיי שרה כ\' בחשוון תרכ"א לאדמו"ר המהר"ש ורבקה שניאורסון, בעיירה ליובאוויטש'),
    dict(id='vey-e3189', pid='per011', en="Eleven years after his father's passing, the Rebbe Rashab takes up the leadership in full",
         date='1893-09-11', heb='א\' תשרי (ראש השנה) תרנ"ד', place='ליובאוויטש', src=RSB,
         quote='במשך כאחת עשרה שנים נמשך תהליך קבלת הנשיאות של אדמו"ר הרש"ב'),
    dict(id='vey-e1481', pid='per011', en='The Rebbe Rashab founds the Tomchei Tmimim yeshiva in Lubavitch', date='1897-09-12',
         heb='ט"ו אלול תרנ"ז', place='ליובאוויטש', src=RSB,
         quote='ביום ראשון ט"ו אלול תרנ"ז, בעיצומם של ימי השבע ברכות של חתונת בנו ... הודיע להם על החלטתו לייסד את ישיבת תומכי תמימים'),
    dict(id='vey-route-move1915', pid='per011', en='As the front nears, the Rebbe Rashab leaves Lubavitch for Rostov', date='1915-10-24', place='ליובאוויטש',
         heb='ט"ז מרחשון תרע"ו', src=RSB, quote='בחודש חשוון תרע"ו עזב אדמו"ר הרש"ב את ליובאוויטש ועבר לרוסטוב בעקבות מלחמת העולם הראשונה'),
    dict(id='new:rashab-passing', pid='per011', role='died', en='The Rebbe Rashab passes away in Rostov; his only son, Yosef Yitzchak, succeeds him',
         date='1920-03-21', heb='ב\' ניסן תר"פ', place='רוסטוב', type='death', title='הסתלקות הרבי הרש"ב ברוסטוב', src=RSB,
         quote='במוצאי שבת, אור לב\' ניסן תר"פ ... לאחר ההסתלקות קיבל את הנשיאות בנו יחידו, אדמו"ר הריי"צ'),
    # the Frierdiker Rebbe
    dict(id='new:rayatz-birth', pid='per001', role='born', en='Yosef Yitzchak, the Frierdiker Rebbe, is born in Lubavitch to the Rebbe Rashab and Rebbetzin Shterna Sarah',
         date='1880-06-21', heb='י"ב תמוז תר"מ', place='ליובאוויטש', type='birth', title='הולדת הרבי הריי"צ', src=RYZ,
         quote='נולד בי"ב תמוז תר"מ להוריו אדמו"ר הרש"ב ומרת שטערנא שרה', note="birthplace from veyadata's record of him"),
    dict(id='vey-e1438', pid='per001', en='Yosef Yitzchak marries Rebbetzin Nechama Dina in Lubavitch', date='1897-09-10', heb='י"ג אלול תרנ"ז',
         place='ליובאוויטש', src=VEY + ': event e1438', quote='חתונת הרבי הריי"צ והרבנית נחמה דינה'),
    dict(id='vey-e032', pid='per001', en='Hounded by the Soviet authorities, the Frierdiker Rebbe moves from Rostov to Leningrad',
         date='1924-06', heb='כשבוע לפני שבועות תרפ"ד', place='רוסטוב → לנינגראד', src=VEY + ': event e032', quote='המעבר מרוסטוב ללנינגראד'),
    dict(id='vey-e037', pid='per001', en='The Soviet secret police arrest the Frierdiker Rebbe in Leningrad', date='1927-06-15',
         heb='ט"ו סיון תרפ"ז', place='לנינגראד', src=RYZ, quote='בחצות ליל רביעי, ט"ו בסיון תרפ"ז פרצו אנשי הק.ג.ב.'),
    dict(id='vey-e039', pid='per001', en='Exiled to Kostroma, the Frierdiker Rebbe is freed on 12–13 Tammuz', date='1927-07-13', heb='י"ג תמוז תרפ"ז',
         place='לנינגראד → קוסטרומה', src=VEY + ': event e039', quote='הגאולה: הרבי הריי"צ משתחרר מגלות קוסטרומה'),
    dict(id='vey-e052', pid='per001', en='Allowed to leave, the Frierdiker Rebbe leaves the Soviet Union for Riga', date='1927-10-20',
         heb='כ"ד תשרי תרפ"ח', place='לנינגראד → ריגא', src=VEY + ': event e052', quote='הרבי הריי"צ יוצא מרוסיה ברכבת לריגא'),
    dict(id='vey-route-eretz', pid='per001', en='The Frierdiker Rebbe visits the Holy Land', date='1929-08-08', heb='ב\' מנחם אב תרפ"ט', place='ירושלים',
         src=VEY + ': route eretz', quote='המסע לארץ ישראל', note="the route's date is the arrival; it leaves Riga on 1929-07-30"),
    dict(id='vey-route-usa1929', pid='per001', en='The Frierdiker Rebbe visits America for ten months', place='ניו יורק', date='1929-09-17', heb='י"ב אלול תרפ"ט',
         src=RYZ, quote='הביקור הסתיים בכ"א תמוז תר"צ, אז חזר הרבי לאירופה'),
    dict(id='new:rayatz-poland', pid='per001', en='The Frierdiker Rebbe moves to Poland: Warsaw, then Otwock', date='1933-08-22',
         heb='ל\' מנחם אב תרצ"ג', place='ריגא → ווארשא', type='move', title='הרבי הריי"צ עובר מריגא לווארשא', src=VEY + ': route poland, stop 21',
         quote='ההגעה לווארשא'),
    dict(id='vey-route-rescue', pid='per001', en='Trapped in Warsaw under German bombardment, the Frierdiker Rebbe is rescued', date='1939-12-14', place='ווארשא',
         heb='ב\' טבת ת"ש', src=VEY + ': route rescue', quote='ההצלה', note="dated at the departure from Warsaw (the route's stop 7)"),
    dict(id='vey-e271', pid='per001', en='The Frierdiker Rebbe arrives in New York', date='1940-03-19', heb='ט\' אדר ב\' ת"ש',
         place='ניו יורק', src=VEY + ': event e271', quote='הרבי הריי"צ מגיע לניו יורק',
         note='Chabadpedia: Monday 8 Adar II (1940-03-18), the ship\'s arrival; veyadata: 1940-03-19, the day he came ashore (9 Adar II)'),
    dict(id='new:rayatz-passing', pid='per001', role='died', en='The Frierdiker Rebbe passes away in New York', date='1950-01-28',
         heb='י\' שבט תש"י', place='770 איסטרן פארקוויי', type='death', title='הסתלקות הרבי הריי"צ', src=RYZ, quote='י\' בשבט תש"י'),
    # the Rebbe
    dict(id='vey-e3077', pid='per007', role='born', en='Menachem Mendel, the Rebbe, is born in Nikolaev to Rabbi Levi Yitzchak and Rebbetzin Chana',
         date='1902-04-18', heb='י"א ניסן תרס"ב', place='ניקולייב', src=RBE,
         quote='הרבי נולד ביום שישי, י"א בניסן תרס"ב (18 באפריל 1902 למניינם) בעיירה ... ניקולייב, לרבי לוי יצחק'),
    dict(id='new:rebbe-yekaterinoslav', pid='per007', en="Menachem Mendel's father becomes Rabbi of Yekaterinoslav, and the family moves there", date='1909',
         heb='תרס"ט', place='ניקולייב → יקטרינוסלב', type='move', title='משפחת הרמ"מ עוברת ליקטרינוסלב', src=RBE,
         quote='שבשנת תרס"ט התמנה אביו של הרבי, הרב לוי יצחק לרבה הראשי של ... יקטרינוסלב ומשפחתו עברה לגור במקום'),
    dict(id='vey-e091', pid='per007', en="Menachem Mendel marries Rebbetzin Chaya Mushka, the Frierdiker Rebbe's daughter, in Warsaw", date='1928-11-27',
         heb='י"ד כסלו תרפ"ט', place='ווארשא', src=VEY + ': event e091', quote='חתונת הרבנית חיה מושקא עם הרמ"מ'),
    dict(id='new:rebbe-berlin', pid='per007', en='The Rebbe and Rebbetzin settle in Berlin', date='1929-01-21', heb='י\' שבט תרפ"ט',
         place='ריגא → ברלין', type='move', title='הרמ"מ והרבנית עוברים לברלין', src=RBE,
         quote='בי\' שבט תרפ"ט עזב הרבי את לטביה, ונסע לברלין ... שם קבע את מגוריו יחד עם רעייתו הרבנית חיה מושקא'),
    dict(id='new:rebbe-paris', pid='per007', en="After Hitler's rise to power, the Rebbe and Rebbetzin move to Paris", date='1933-03-09', heb='י"א אדר תרצ"ג',
         place='ברלין → פריז', type='move', title='הרמ"מ והרבנית עוברים מברלין לפריז', src=RBE,
         quote='בניסן תרצ"ג, בעקבות המצב הקשה והאנטישמיות שהייתה בגרמניה ... עזבו הרבי והרבנית את ברלין והיגרו לפריז',
         note="dated by veyadata's route of the Rebbe (stop 32, entering France on 1933-03-09); Chabadpedia says Nissan 5693"),
    dict(id='new:rebbe-nyc', pid='per007', en='Escaping occupied France through Lisbon, the Rebbe and Rebbetzin arrive in New York',
         date='1941-06-23', heb='כ"ח סיון תש"א', place='ליסבון → ניו יורק', type='journey', title='הרמ"מ והרבנית מגיעים לניו יורק',
         src=VEY + ': route ramam, stops 53-59', quote='ליסבון: עלייה על "סרפא פינטא" ... ניו יורק'),
    dict(id='new:rebbe-leadership', pid='per007', en='On the first yahrzeit of the Frierdiker Rebbe, the Rebbe formally accepts the leadership',
         date='1951-01-17', heb='י\' שבט תשי"א', place='770 איסטרן פארקוויי', type='leadership', title='הרבי מקבל את הנשיאות', src=RBE,
         quote='במוצאי י\' בשבט תשי"א, בהתוועדות לרגל יום ההילולא הראשון של הרבי הריי"צ, אמר הרבי את המאמר "באתי לגני", ובכך קיבל '
               'באופן רשמי את הנהגת חסידות חב"ד'),
    dict(id='new:rebbe-gimmel-tammuz', pid='per007', role='died', en='Gimmel Tammuz', date='1994-06-12', heb='ג\' תמוז תשנ"ד',
         place='ניו יורק', type='death', title='ג\' תמוז תשנ"ד', src=RBE, quote='בג\' בתמוז תשנ"ד'),
]
for i, s in enumerate(S, 1):
    s['order'] = i


def apply(recs):
    """put the captions on their records, adding the records that do not exist yet"""
    by = {r['id']: r for r in recs}
    for s in S:
        rid = s['id'].replace('new:', 'cap-')
        r = by.get(rid)
        if r is None:
            r = dict(id=rid, kind='event', title=s.get('title'), who=[], pids=[s['pid']], point=True,
                     via='our research, work/history/captions.py')
            recs.append(r)
            by[rid] = r
        if s.get('date'):
            if r.get('from') and r['from'] != s['date']:
                r['fromVeyadata'] = r['from']
            r['from'] = r['end'] = s['date'] if r.get('kind') != 'route' else r['from']
            if r.get('kind') == 'route':
                r['captionDate'] = s['date']
        if s.get('place'):
            if r.get('kind') == 'route':   # the caption's anchor; the route keeps its stops
                r['captionPlace'] = {'name': s['place'], 'name_he': s['place']}
            elif r.get('place') and r['place'].get('name_he') != s['place']:
                r['placeVeyadata'] = r['place'].get('name_he')
            if r.get('kind') != 'route':
                r['place'] = {'name': s['place'], 'name_he': s['place']}
                r.pop('to', None)
        r.update(caption=s['en'], script=s['order'], captionHeb=s['heb'], captionSource=s['src'], captionQuote=s['quote'],
                 captionPid=s['pid'])
        if s.get('role'):
            r['captionRole'] = s['role']
        if s.get('note'):
            r['captionNote'] = s['note']
        if s.get('type'):
            r['typeGiven'] = s['type']
    return recs
