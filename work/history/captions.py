# The video's captions, chosen and checked by hand (Dec 11). Only these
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

DOL, TANK, SEF, STROKE, KH, KFAR56, RCK, RBZ = (C + urllib.parse.quote(x) for x in (
    'חלוקת_דולרים', 'טנק_מבצעים', 'פרשת_הספרים', 'האירוע_הבריאותי_(תשנ"ב_-_תשנ"ד)', 'מהומות_קראון_הייטס',
    'הטבח_בבית_הספר_למלאכה', 'ראש_חודש_כסלו', 'הרבנית_חיה_מושקא_שניאורסון'))
UFAR, TZACH, NSHEI, CHAN, MENORAH, STORAH, TZIVOS, PARADE, N28 = (C + urllib.parse.quote(x) for x in (
    'ופרצת', 'צעירי_אגודת_חב"ד', 'נשי_חב"ד', 'מבצע_חנוכה', 'הדלקה_מרכזית', 'אות_בספר_התורה_לילדי_ישראל', 'צבאות_השם',
    'תהלוכת_ל"ג_בעומר', 'השיחה_הידועה'))
TANYA, KFAR, TEF, TT18, VAAD, ARR1, ARR2, ARR6, CHAD, MINSK, SHCH, ROST, NESI3 = (C + urllib.parse.quote(x) for x in (
    'ספר_התניא', 'כפר_חב"ד', 'מבצע_תפילין', 'ישיבת_תומכי_תמימים', 'ועידת_הרבנים_תר"ג', 'מאסר_וגאולת_אדמו"ר_הזקן',
    'מאסר_וגאולת_אדמו"ר_האמצעי', 'מאסר_וגאולת_הרבי_הריי"צ', 'חדרים_(אדמו"ר_הזקן)', 'ויכוח_מינסק', 'שצעדרין',
    'המסע_לרוסטוב_(תרע"ו)', 'קבלת_הנשיאות_של_אדמו"ר_הצמח_צדק'))
NIDCHEI, LIPSKER, MATUSOF, GARELIK, CUNIN, BCH, SHLUCHIM, SHLAH, SHLAH56, KINUS, MIVT, NESHEK = (C + urllib.parse.quote(x) for x in (
    'שלוחי_הרבי', 'מיכאל_ליפסקר', 'שלמה_מטוסוב', 'גרשון_מענדל_גרליק', 'שלמה_קונין', 'בית_חב"ד', 'שלוחי_הרבי',
    'השלוחים_לארץ_הקודש', 'קבוצת_השלוחים_לארץ_הקודש_(תשט"ז)', 'כינוס_השלוחים_העולמי', 'עשרת_המבצעים', 'מבצע_נרות_שבת_קודש'))


# the words shown are in VOICE below; the `en` and `detail` given here are earlier drafts, kept only as notes
def c(id, pid, date, heb, place, en, detail, src, quote, **kw):
    return dict(id=id, pid=pid, date=date, heb=heb, place=place, en=en, detail=detail, src=src, quote=quote, **kw)


S = [
    # ---- the Alter Rebbe: from Liozna to the founding of Chabad, the arrests, Liadi, the flight from Napoleon
    c('vey-e4343', 'per025', '1745-09-15', 'י"ח אלול תק"ה', 'ליאזנא',
      'Shneur Zalman is born in Liozna to Rabbi Baruch and Rebbetzin Rivkah',
      'In Mezhibuzh the Baal Shem Tov tells his disciples that a new soul has come down to the world.',
      VEY + ': events e4343, e4344', 'הבעש"ט: "ירדה נשמה חדשה" בתורת הנגלה והחסידות', role='born',
      note="veyadata's event has the year only; the day is from its record of him"),
    c('new:azr-lubavitch', 'per025', '1754', 'תקי"ד', 'ליאזנא → ליובאוויטש',
      'At nine, Shneur Zalman is sent to Lubavitch to learn under Rabbi Yissachar Ber',
      'Two years later his teacher tells his father the boy no longer needs a teacher.', AZR,
      'בהיותו בן תשע לקחו אביו לעיירה ליובאוויטש ללמוד תורה אצל הגאון ר\' יששכר דב. כשמלאו לרבינו הזקן אחת עשרה שנים ... '
      'אמר רבי יששכר דב לרבי ברוך שבנו אינו זקוק עוד למלמד', title='אדמו"ר הזקן נשלח ללמוד בליובאוויטש', type='move',
      note='the year is from his age (nine)'),
    c('vey-e4362', 'per025', '1760-07-25', 'י"ב מנחם אב תק"כ', 'ויטבסק',
      'Shneur Zalman marries Sterna, daughter of Reb Yehuda Leib Segal of Vitebsk',
      'He gives his dowry of 5,000 gold coins to families ready to make their living from farming.', AZR,
      'לקחו לחתן לבתו מרת סטערנא ... קבע את זמן החתונה ליום שישי, ערב שבת נחמו, י"ב במנחם אב תק"כ ... מסר את כל הסכום ... '
      'עבור משפחות שרצו להתפרנס מעב[ודת האדמה]', note="placed at Vitebsk, the bride's city; where the wedding was held is not stated"),
    c('new:azr-mezritch', 'per025', '1764', 'תקכ"ד', 'ויטבסק → מעזריטש',
      "Shneur Zalman goes to Mezritch, to the Maggid, the Baal Shem Tov's successor",
      '"In Vilna they teach how to learn, and that I know; in Mezritch they teach how to pray." He stays a year and a half.',
      AZR, 'לאחר חג הפסח בשנת תקכ"ד נסע ... בחר לנסוע למזריטש ... שבווילנה מלמדים כיצד ללמוד וזאת הוא כבר יודע, ואילו '
      'במזריטש מלמדים כיצד להתפלל ... לאחר ששהה במזריטש במשך שנה וחצי', title='אדמו"ר הזקן נוסע למזריטש אל המגיד',
      type='journey', note='veyadata (e4351) has after Pesach 5525 (1765)'),
    c('vey-e4363', 'per025', '1767', 'תקכ"ז', 'ליאזנא', 'At 22, Shneur Zalman becomes the maggid, the preacher, of Liozna',
      "Back from Mezritch he spreads Chassidus in Vitebsk; his father-in-law turns against him.", AZR,
      'חזר לביתו בעיר ויטבסק, והחל לפרסם את שיטת החסידות ... בגיל עשרים ושתיים - בשנת תקכ"ז, נתמנה אדמו"ר הזקן למגיד העיר ליאזנא'),
    c('vey-e4364', 'per025', '1770', 'תק"ל', 'ראוונא', 'At the Maggid\'s request, Shneur Zalman begins writing his Shulchan Aruch',
      'The Maggid stands, lays his hands on his head and blesses him. He is 25.', AZR,
      'בגיל עשרים וחמש - בשנת תק"ל, החל בהוראת המגיד לחבר את השולחן ערוך ... עמד המגיד מלוא קומתו, הניח את ידיו על ראשו וברכו',
      note="placed at Rovno, where veyadata's letters put the Maggid's court in 1770-72; the article names no place"),
    c('vey-e4365', 'per025', '1772', 'תקל"ב', 'ליאזנא', 'Shneur Zalman founds Chabad: serving G-d through Chochmah, Binah and Da\'as',
      'The year Russia takes Vitebsk and Liozna from Poland. Within four years hundreds of young scholars have joined him.', AZR,
      'בשנת תקל"ב, כאשר כבשו הרוסים את כל אזור ויטבסק וליאזנא מידי הפולנים, ייסד את שיטת חסידות חב"ד ... הצטרפו אליה מאות אברכים',
      note='placed at Liozna, where he was maggid; the article names no place'),
    c('new:azr-maggid', 'per025', '1772-12-15', 'י"ט כסלו תקל"ג', 'אניפולי',
      "The Maggid passes away in Anipoli; his disciples put Shneur Zalman at the head of their council",
      "Against the Misnagdim's war on Chassidus they set up a council with authority over every chassidic center; he leads it for three years.",
      AZR, 'ביום י"ט בכסלו תקל"ג, הסתלק המגיד ... הוחלט למנות ועד הנהגה והיו"ר שלו יהיה מוסמך לתת פקודות לכל מרכזי החסידים ... '
      'כיו"ר נבחר אדמו"ר הזקן. בתפקיד זה היה אדמו"ר הזקן במשך שלוש שנים', title='הסתלקות המגיד; אדמו"ר הזקן נבחר ליו"ר ועד ההנהגה',
      type='leadership'),
    c('vey-e4368', 'per025', '1774', 'תקל"ד', 'ווילנא', 'With Rabbi Menachem Mendel of Vitebsk, Shneur Zalman goes to Vilna to make peace with the Vilna Gaon',
      'The Gaon shuts the door on them twice and leaves the city until they are gone; the war on the chassidim goes on.', AZR,
      'וסגר הדלת בעדנו פעמיים ... חלף והלך לו ונסע מן העיר ושהה שם עד יום נסיעתנו מן העיר ... ומלחמת המתנגדים נמשכה במלוא עוזה'),
    c('vey-e3927', 'per025', '1776', 'תקל"ו', 'ליאזנא', "In Liozna he founds the 'chadarim', a yeshiva for gifted young men",
      'Three classes; to enter the first one had to know all of Shas, Midrash, philosophy and Kabbalah. For twenty years they work through the depths of Chassidus.',
      CHAD, 'כדי להתקבל לחדר א\' ... דרשו מהמועמד בקיאות בכל הש"ס, במדרשים, בספרי חקירה וקבלה ... ובמשך עשרים שנה עמלו בענינים העמוקים ביותר בתורת החסידות'),
    c('vey-e3929', 'per025', '1776-11-30', 'י"ט כסלו תקל"ז', 'גורודוק',
      "In Horodok the Maggid's disciples make Shneur Zalman leader of the chassidim of Lithuania",
      'The chevraya kadisha of Horodok lays the leadership on him.', VEY + ': event e3929; ' + CHAD,
      'החבריא קדישא בהורודוק מטילה על אדמו"ר הזקן את הנשיאות על ליטא; לאחר הכתרת אדמו"ר הזקן באסיפת תלמידי המגיד לנשיא ליטא'),
    c('vey-e3934', 'per025', '1777-05', 'אייר תקל"ז', 'ויטבסק → מוהילוב־פודולסק',
      'Setting out with Rabbi Menachem Mendel of Vitebsk for the Holy Land, he turns back at Mohilev on the Dniester',
      'Rabbi Menachem Mendel and 300 chassidim go on to settle in Safed; Shneur Zalman stays to lead the chassidim at home.',
      VEY + ': events e3934, e4556; ' + AZR, 'בשנת תקל"ז נסע ר\' מנחם מענדל מוויטבסק יחד עם שלוש מאות איש לארץ ישראל ... '
      'אדמו"ר הזקן יוצא לארץ ישראל וחוזר מפודוליה בעצת ר\' מנחם מענדל'),
    c('vey-e4369', 'per025', '1783-08-12', 'י"ד מנחם אב תקמ"ג', 'מינסק', 'In the great debate in Minsk, Shneur Zalman answers the Misnagdim\'s leading scholars',
      'The ban on the Maggid\'s disciples is lifted for the debate; afterwards hundreds of young scholars come over to Chassidus.', MINSK,
      'הוויכוח יערך ביום שלישי י"ד מנחם אב ... להתיר את החרם והנידוי שעשו על תלמידי המגיד ממעזריטש ... בעקבות ויכוח זה התקרבו מאות אברכים'),
    c('new:azr-rebbe', 'per025', '1788', 'תקמ"ח', 'ליאזנא', 'Fifteen years after the Maggid\'s passing, Shneur Zalman formally becomes Rebbe',
      'Rabbi Menachem Mendel of Vitebsk had written from Tiberias demanding he take it on; Rabbi Menachem Mendel passes away there on 1 Iyar 5548.',
      AZR, 'בשנת תקמ"ו שלח רבי מנחם מענדל מוויטבסק מכתב ... שהגיע הזמן שיקבל על עצמו את הנהגת החסידים ברוסיה ושיהיה \'רבי\' ... '
      'רק לאחר חמש-עשרה שנה מהסתלקות הרב המגיד, בשנת תקמ"ח קיבל אדמו"ר הזקן על עצמו להיות רבם ומנהיגם הרשמי של החסידים',
      title='אדמו"ר הזקן מקבל על עצמו את הנשיאות', type='leadership'),
    c('vey-e4371', 'per025', '1796-12-20', 'כ\' כסלו תקנ"ז', 'סלאוויטא', 'The Tanya is printed in Slavita',
      'Twenty years in the writing. Hand copies had spread, and forgeries with them, so he has it printed; the first copies reach him on 26 Kislev.',
      TANYA, 'ההדפסה הסתיימה בכ\' בכסלו תקנ"ז. ביום כ"ו בכסלו הגיעו העותקים הראשונים ... בעקבות זויפים מכוונים של התניא החליט אדמו"ר להדפיסו',
      note='veyadata: 1797, no place'),
    c('vey-e4666', 'per025', '1798-10-04', 'כ"ד תשרי תקנ"ט', 'ליאזנא → פטרבורג', "Denounced to the Czar as a traitor, the Alter Rebbe is arrested",
      "Opponents of Chassidus accuse him of plotting against the Czar and of sending money to the Turks, who rule the Holy Land. "
      "He is held in the Peter and Paul Fortress in the cell for rebels against the crown.", ARR1 + '; ' + AZR,
      'הלשינו המתנגדים על אדמו"ר הזקן שהוא אוסף כסף לטובת הטורקים ... ביום כ"ד בתשרי אסר שלטון הצאר את אדמו"ר הזקן ... הכניסו את '
      'הרבי לתא המיועד ל"מורדים במלכות"', note='veyadata has 1798-09; its route of the arrests starts on 1798-10-03'),
    c('vey-e3847', 'per025', '1798-11-27', 'י"ט כסלו תקנ"ט', 'פטרבורג', 'After 53 days in prison, the Alter Rebbe is freed on 19 Kislev',
      "Questioned by the Czar's ministers themselves, he is cleared. The day, the Maggid's yahrzeit, becomes the Rosh Hashanah of Chassidus.",
      ARR1, 'לאחר חקירה ממושכת וישיבה בבית הסוהר חמישים ושלושה ימים, נוכחו שרי המלוכה ... וחתמו על כתב השיחרור ... כחג הגאולה וכ\'ראש השנה לחסידות\''),
    c('vey-e4373', 'per025', '1801-07-24', 'י"ד מנחם אב תקס"א', 'פטרבורג → ליאדי', 'The Alter Rebbe settles in Liadi with 5,000 chassidim',
      'Arrested again in Tishrei 5561, he was kept in Petersburg until Czar Alexander I freed him for good. Prince Lubomirski offers him a home in Liadi.',
      AZR + '; ' + VEY + ': event "תעודת שחרור גמור לאדמו"ר הזקן מאת הקיסר אלכסנדר"',
      'בכ"ד בתשרי שנת תקס"א נאסר אדמו"ר הזקן בשנית ... ביום שישי, ערב שבת נחמו, י"ד במנחם אב תקס"א הגיע אדמו"ר הזקן עם חמשת אלפים חסידים והתיישב בליאדי',
      note="veyadata's event has 1801-07-21; Chabadpedia's 14 Av 5561 is 1801-07-24, as veyadata's own where-log"),
    c('vey-route-azr1812', 'per025', '1812-08-07', 'כ"ט מנחם אב תקע"ב', 'ליאדי', "Refusing to live under Napoleon, the Alter Rebbe flees Liadi",
      'He has his own house burned before the French arrive. The flight takes him east through Smolensk, Vladimir and Tambov to Kursk province.',
      AZR + '; ' + VEY + ': route azr1812', 'כאשר צבא נפוליאון התקדם במהירות לעבר עירו ליאדי, ציווה אדמו"ר הזקן על כל התושבים היהודים לעזוב'),
    c('vey-e4205', 'per025', '1812-12-27', 'כ"ד טבת תקע"ג', 'פייענא', 'The Alter Rebbe passes away in the village of Pena',
      'He is buried in Haditch. The seat of Chabad moves to Lubavitch.', AZR,
      'כ"ד בטבת תקע"ג ... העתיקה ממלכת חסידות חב"ד את בירתה מהעיר ליאדי למקום מושבה החדש בעיירה ליובאוויטש', role='died'),
    # ---- the Mitteler Rebbe
    c('vey-e3896', 'per024', '1773-11-24', 'ט\' כסלו תקל"ד', 'ליאזנא', 'Dovber, the Mitteler Rebbe, is born in Liozna to the Alter Rebbe and Rebbetzin Sterna',
      'His father gives a special cloth to swaddle him in.', MIT + '; ' + VEY + ': event e3896',
      'נולד בט\' בכסלו תקל"ד בעיר ליאזנא; ואדמו"ר הזקן נותן בד מיוחד לחיתולו', role='born'),
    c('new:mit-nesius', 'per024', '1813', 'תקע"ג', 'קרעמענצוג', 'The Mitteler Rebbe accepts the nesius in Kremenchug', None, MIT,
      'בעת הסתלקות אביו אדמו"ר הזקן ביום כ"ד בטבת שנת תקע"ג, שהה אדמו"ר האמצעי בעיר קרמנצ\'וג ... מיד לאחר ההסתלקות נסעו בני '
      'המשפחה אל רבי דובער בקרמנצ\'וג, שם קיבל על עצמו את הנשיאות', title='אדמו"ר האמצעי מקבל את הנשיאות', type='leadership',
      sort='1813-01', note='right after the histalkus of 24 Teves 5573 (27 Dec 1812); the article gives no day, so the year only'),
    c('new:mit-lubavitch', 'per024', '1813-09-13', 'ח"י אלול תקע"ג', 'קרעמענצוג → ויטבסק → ליובאוויטש',
      'The Mitteler Rebbe settles in Lubavitch, Chabad\'s seat for the next 102 years',
      'After his father\'s passing he travels three months through White Russia saying Chassidus in every town, and arrives in Lubavitch with thousands of chassidim.',
      MIT + '; ' + ROST, 'כשלושה חודשים ארך מסעו ... בכל מקום שהגיע אמר מאמרי חסידות ... העיירה ליובאוויטש, אליה הגיע יחד עם אלפי חסידים ביום ח"י באלול תקע"ג',
      title='אדמו"ר האמצעי מתיישב בליובאוויטש', type='move'),
    c('vey-e4930', 'per024', '1821', 'תקפ"א', 'חברון', 'The Mitteler Rebbe founds a Chabad community in Hebron',
      'It lasts until the massacre of 5689 (1929).', VEY + ': events e4930, e4997',
      'ייסוד ישוב חב"ד בחברון ויציאת שני שד"רים מטעם הקהילה; טבח חברון: קץ קהילת חב"ד בחברון'),
    c('vey-e4963', 'per024', '1825-10-10', 'כ"ח תשרי תקפ"ו', 'ליובאוויטש → ויטבסק', 'Denounced by an informer, the Mitteler Rebbe is arrested and taken to Vitebsk',
      "Simcha Kisin of Vitebsk accuses him of pocketing money raised for his father's family and of sending money to the Turks.",
      ARR2, 'תחילת מאסרו היה בכ"ח בתשרי בעיר ויטבסק. המאסר נבע מהלשנה כי הרבי שולח כספים לארץ ישראל ומסייע לטורקים ... '
      'מסר יהודי בשם שמחה קיסין מויטבסק שלוש הלשנות', note='veyadata: after Sukkos 5586 (1825-10)'),
    c('vey-e4972', 'per024', '1825-11-20', 'י\' כסלו תקפ"ו', 'ויטבסק', 'The Mitteler Rebbe is freed on 10 Kislev',
      'He shows the letters behind the charges were forged; the court clears him fully a year later. 10 Kislev becomes a Chabad holiday.', ARR2,
      'ביום י\' כסלו תקפ"ו שוחרר הרבי לביתו ... בי"א כסלו תקפ"ז החליט בית משפט העליון בפלך מוהילוב לזכות את רבינו מכל אשמה'),
    c('vey-e3900', 'per024', '1827-11-28', 'ט\' כסלו תקפ"ח', "ניעז'ין", 'The Mitteler Rebbe passes away in Nezhin, on his 54th birthday',
      "Returning from his father's grave in Haditch he fell ill; he passes away at dawn, finishing a maamar.", MIT,
      'יצא מליובאוויטש לציון אביו בהאדיטש. במהלך הדרך חזור חלה מאוד ... לקראת עלות השחר סיים את המאמר ... והסתלק בגיל 54', role='died'),
    # ---- the Tzemach Tzedek
    c('vey-e4570', 'per023', '1789-09-20', 'כ"ט אלול תקמ"ט', 'ליאזנא', 'Menachem Mendel, the Tzemach Tzedek, is born in Liozna',
      "To Rebbetzin Devorah Leah, the Alter Rebbe's daughter, and Rabbi Shalom Shachna. He is named for Rabbi Menachem Mendel of Vitebsk, who passed away the year before.",
      TT, 'נולד ביום ראשון, כ"ט באלול תקמ"ט בליאזנא, לר\' שלום שכנא והרבנית דבורה לאה ... קראו לו "מנחם מענדל" על שם רבי מנחם מענדל מויטבסק',
      role='born'),
    c('cpd-tt-wedding', 'per023', '1803-11-20', 'ה\' כסלו תקס"ד', None, "At 14, the Tzemach Tzedek marries Chaya Mushka, the Mitteler Rebbe's daughter, in Liadi",
      'He supports himself with a workshop making wax seals, so as not to live from his Torah.', TT,
      'בהיות אדמו"ר הצמח צדק בן ארבע עשרה שנה, התחתן בעיר ליאדי ... כדי שלא להתפרנס מהתורה ... בפתיחת בית מלאכה לייצור חותמות שעווה'),
    c('cpd-tt-leadership', 'per023', '1829-06-04', 'ג\' סיון תקפ"ט', None, 'After a year and a half of refusing, the Tzemach Tzedek accepts the leadership',
      'The elder chassidim chose him right after the Mitteler Rebbe\'s passing. He gives in before Shavuos, on condition they not come to him about worldly matters.',
      TT + '; ' + NESI3, 'לאחר שנה וחצי מהסתלקות אדמו"ר האמצעי, בערב חג השבועות של שנת תקפ"ט, קיבל ... ניאות, אך בתנאי שלא יטרידוהו בשאלת עצות בענינים גשמיים',
      note='Chabadpedia: Tuesday 3 Sivan (the main article) and erev Shavuos (the article on the leadership)'),
    c('cpd-tt-petersburg-1843', 'per023', '1843-06', 'אחרי שבועות תר"ג', None, "In Petersburg, the Tzemach Tzedek fights the government's plan to reform Judaism",
      "The government's rabbinical commission was to sign changes to Jewish law and education and ban Chassidus. He refuses, is arrested 22 times, and the government drops the reforms.",
      VAAD, 'ניסו המשכילים בשיתוף פעולה עם הממשלה הרוסית להכריח את הרבנים לחתום ... איסור מוחלט על לימוד חסידות ... הצמח צדק נעצר עשרים ושתיים '
      'פעמים ... שר הפנים נסוג מכל הצעותיו; מורד במלכות חייב מיתה בגוף, לעומת זאת מורד במלכות שמים, חייב בנפש. ואיזו היא מרידה גדולה יותר?!',
      note='the commission met from after Shavuos to Elul 5603'),
    c('cpd-tt-shchedrin', 'per023', '1842', 'תר"ב', 'שצעדרין', 'The Tzemach Tzedek founds Shchedrin, a farming town of 300 Chabad families',
      'He bought the land from Prince Shchedrinov in 5599; everyone in the town is a Chabad chassid. The government names him an honored citizen.',
      SHCH, 'שטח העיירה שצעדרין נקנה על ידי אדמו"ר הצמח צדק בשנת תקצ"ט ... ובשנת תר"ב החלה בפועל ההתיישבות ... כל תושביה היו יהודים חסידי חב"ד',
      note="the Tzemach Tzedek's main article has תר\"ד (1844); the article on Shchedrin has settlement from תר\"ב"),
    c('vey-e4446', 'per023', '1866-03-29', 'י"ג ניסן תרכ"ו', 'ליובאוויטש', 'The Tzemach Tzedek passes away in Lubavitch',
      'Chabad splits: three of his sons open courts of their own, and his youngest, Shmuel, carries on in Lubavitch.', TT,
      'לאחר הסתלקותו התפצלה חסידות חב"ד, ו-3 מבניו פתחו חצרות שונות ... ממשיך דרכו של הצמח צדק בליובאוויטש היה בנו הצעיר אדמו"ר המהר"ש', role='died'),
    # ---- the Rebbe Maharash
    c('new:mhs-birth', 'per022', '1834-05-11', 'ב\' אייר תקצ"ד', 'ליובאוויטש', 'Shmuel, the Rebbe Maharash, is born in Lubavitch',
      'The seventh son of the Tzemach Tzedek and Rebbetzin Chaya Mushka.', MHS,
      'נולד בעיירה ליובאוויטש ... כבן שביעי לאדמו"ר הצמח צדק ורעייתו הרבנית חיה מושקא', title='הולדת אדמו"ר המהר"ש', type='birth', role='born'),
    c('cpd-mhs-leadership', 'per022', '1866', 'תרכ"ו', None, "The Rebbe Maharash leads Chabad from Lubavitch",
      "He travels to Petersburg, Kiev, Germany and France to overturn decrees against Russia's Jews.", MHS,
      'בשנת תרי"ח נסע שוב לקייב ופטרבורג להשתדל לבטל גזירת הגירוש ... בשנת תרכ"ח נסע לצרפת לפגישה עם עסקנים'),
    c('vey-e3145', 'per022', '1882-09-26', 'י"ג תשרי תרמ"ג', 'ליובאוויטש', 'The Rebbe Maharash passes away in Lubavitch, at 48',
      'His son Sholom Dovber is 21.', MHS, 'ביום י"ג בתשרי תרמ"ג ... הסתלק ... בהיותו בן ארבעים ושמונה וחצי', role='died'),
    # ---- the Rebbe Rashab
    c('vey-e4445', 'per011', '1860-11-05', 'כ\' מרחשון תרכ"א', 'ליובאוויטש', 'Sholom Dovber, the Rebbe Rashab, is born in Lubavitch',
      'To the Rebbe Maharash and Rebbetzin Rivkah.', RSB, 'נולד ... כ\' בחשוון תרכ"א לאדמו"ר המהר"ש ורבקה שניאורסון, בעיירה ליובאוויטש', role='born'),
    c('new:rashab-wedding', 'per011', '1875-09-11', 'י"א אלול תרל"ה', 'אוורוטש', 'Sholom Dovber marries Shterna Sarah in Avrutch',
      'The family travels from Lubavitch for the wedding.', RYZ + '; ' + VEY + ': event e3008',
      'נישאו בי"א אלול תרל"ה; הנסיעה לחתונת הרבי הרש"ב באוורוטש', title='חתונת הרבי הרש"ב באוורוטש', type='marriage'),
    c('vey-e3189', 'per011', '1893-09-11', 'א\' תשרי תרנ"ד', 'ליובאוויטש', 'The Rebbe Rashab takes up the leadership in full',
      "Eleven years after his father's passing; until then he had refused.", RSB,
      'במשך כאחת עשרה שנים נמשך תהליך קבלת הנשיאות של אדמו"ר הרש"ב ... על סירובו לקבל את הנשיאות'),
    c('vey-e1481', 'per011', '1897-09-12', 'ט"ו אלול תרנ"ז', 'ליובאוויטש', 'The Rebbe Rashab founds Tomchei Tmimim in Lubavitch',
      'At the sheva brachos of his son Yosef Yitzchak he announces a yeshiva where Chassidus is learned every day. The first 18 students start two days later.',
      TT18, 'ביום ראשון ט"ו באלול תרנ"ז ... החליט ... לייסד ישיבה לבחורים יודעי תורה שיתעסקו בלימוד החסידות ... ביום שלישי י"ז באלול '
      'תרנ"ז בחר אדמו"ר הרש"ב בשמונה עשר התלמידים הראשונים'),
    c('vey-route-move1915', 'per011', '1915-10-24', 'ט"ז מרחשון תרע"ו', 'ליובאוויטש', 'As the Germans near, the Rebbe Rashab leaves Lubavitch',
      'After 102 years Chabad leaves Lubavitch. On the way, Rostov\'s community invites him; he arrives on 28 Cheshvan.', ROST,
      'בט"ז חשוון תרע"ו ... כאשר הגרמנים התקרבו לעיר סמולנסק ... הגיעה בקשה מהקהילה היהודית ברוסטוב ... ביום כ"ח בחשוון הגיע לרוסטוב'),
    c('new:rashab-passing', 'per011', '1920-03-21', 'ב\' ניסן תר"פ', 'רוסטוב', 'The Rebbe Rashab passes away in Rostov',
      '"I am going to heaven; I leave you the writings." His only son, Yosef Yitzchak, succeeds him.',
      RSB + '; ' + VEY + ': main episode mev01', 'איך גיי אין הימעל, די כתבים לאז איך פאר אייך ... לאחר ההסתלקות קיבל את הנשיאות בנו יחידו, אדמו"ר הריי"צ',
      title='הסתלקות הרבי הרש"ב ברוסטוב', type='death', role='died'),
    # ---- the Frierdiker Rebbe
    c('new:ryz-nesius', 'per001', '1920-03-27', 'ח\' ניסן תר"פ', 'רוסטוב', 'The Frierdiker Rebbe accepts the nesius', None, RYZ,
      'בצוואתו כתב שימנו את בנו יחידו, רבי יוסף יצחק, לממלא מקומו בהנהגת חסידות חב"ד ... מינו חסידי חב"ד ביום ההסתלקות את אדמו"ר '
      'הריי"צ ... כבר בשבת פרשת צו, היום האחרון לשבעה, אחר תפילת מנחה, אמר מאמר דא"ח ... מה שמהווה אות לתחילת כהונה בפועל כנשיא',
      title='אדמו"ר הריי"צ מקבל את הנשיאות', type='leadership',
      note='the day worked out: Beis Nissan 5680 was Sunday 21 March 1920, so the last day of the shiva, Shabbos Parshas Tzav, was 8 Nissan, 27 March'),
    c('new:rayatz-birth', 'per001', '1880-06-21', 'י"ב תמוז תר"מ', 'ליובאוויטש', 'Yosef Yitzchak, the Frierdiker Rebbe, is born in Lubavitch',
      'The only son of the Rebbe Rashab and Rebbetzin Shterna Sarah.', RYZ, 'נולד בי"ב תמוז תר"מ להוריו אדמו"ר הרש"ב ומרת שטערנא שרה',
      title='הולדת הרבי הריי"צ', type='birth', role='born'),
    c('vey-e1438', 'per001', '1897-09-10', 'י"ג אלול תרנ"ז', 'ליובאוויטש', 'Yosef Yitzchak marries Rebbetzin Nechama Dina in Lubavitch',
      'At the sheva brachos his father founds Tomchei Tmimim; he becomes its director.', VEY + ': event e1438; ' + TT18 + '; ' + RYZ,
      'חתונת הרבי הריי"צ והרבנית נחמה דינה; בסעודת שבע ברכות בנו אדמו"ר הריי"צ; בשנת תרנ"ח, מונה אדמו"ר הריי"צ למנהלה בפועל'),
    c('vey-e032', 'per001', '1924-06', 'סיון תרפ"ד', 'רוסטוב → לנינגראד', 'Hounded by the Soviet authorities, the Frierdiker Rebbe moves from Rostov to Leningrad',
      'From there he sends shluchim to set up chadarim, yeshivos, shuls and mikvaos across the Soviet Union in secret.', ARR6,
      'אדמו"ר הריי"צ ששולח לכל עיר ועיירה שיש בה יהודים שלוחים בכדי שיקימו חדר וישיבת תומכי תמימים ... בית כנסת, מקווה טהרה'),
    c('vey-e037', 'per001', '1927-06-15', 'ט"ו סיון תרפ"ז', 'לנינגראד', 'The Soviet secret police arrest the Frierdiker Rebbe in Leningrad',
      'At midnight, for leading the fight to keep Judaism alive. In Spalerka prison he is told he will be shot; pressure from abroad turns it into exile.', ARR6,
      'בליל יום רביעי, ט"ו בסיוון שנת תרפ"ז ... לקחו את הרבי למעצר בבית הסוהר \'שׁפֹּלַרְקֶה\' ... בתוך עשרים וארבע שעות תומת ביריה ... '
      'עונש המוות שריחף על הרבי בוטל'),
    c('vey-e039', 'per001', '1927-07-13', 'י"ג תמוז תרפ"ז', 'לנינגראד → קוסטרומה', 'Exiled to Kostroma, the Frierdiker Rebbe is freed on 12–13 Tammuz',
      'The death sentence had become ten years in the Solovki islands, then three years in Kostroma. He hears of his release on 12 Tammuz, his birthday.',
      ARR6 + '; ' + VEY + ': event e039', 'הוחלט להגלות את הרבי לעשר שנים באיי סלובקי ... החליף את גזר הדין בפעם השלישית לשלש שנות גלות בקוסטרומה; '
      'הבשורה – יום ג\' י"ב תמוז'),
    c('vey-e052', 'per001', '1927-10-20', 'כ"ד תשרי תרפ"ח', 'לנינגראד → ריגא', 'The Frierdiker Rebbe leaves the Soviet Union for Riga',
      'Thousands of chassidim see him off at the station in Leningrad.', RYZ,
      'בשמחת תורה לרגל היציאה המתקרבת ... עלה על רכבת היוצאת מרוסיה, בנוכחות אלפי חסידים שהגיעו לתחנת הרכבת'),
    c('vey-route-eretz', 'per001', '1929-07-30', 'כ"ב תמוז תרפ"ט', 'ירושלים', 'The Frierdiker Rebbe visits the Holy Land',
      'Jerusalem, Hebron, Safed, Meron and Tel Aviv. Days after he leaves, the riots of 5689 end the Chabad community in Hebron.',
      VEY + ': route eretz, event e4997', 'המסע לארץ ישראל; באונייה: הידיעה על הפרעות; טבח חברון: קץ קהילת חב"ד בחברון',
      note="dated at the departure from Riga (the route's stop 1); the steps follow the route's stops"),
    c('vey-route-usa1929', 'per001', '1929-09-11', 'ו\' אלול תרפ"ט', 'ניו יורק', 'The Frierdiker Rebbe visits America for ten months',
      'New York, Philadelphia, Baltimore, Chicago, Washington: everywhere he raises help for the Jews of Russia.', RYZ + '; ' + VEY + ': route usa1929',
      'עורר אותם על מצבם של יהודי רוסיה ... הביקור הסתיים בכ"א תמוז תר"צ'),
    c('new:rayatz-poland', 'per001', '1933-07-05', 'י"א תמוז תרצ"ג', 'ריגא → ווארשא', 'The Frierdiker Rebbe moves to Poland',
      'To Warsaw, then Otwock, home of the central Tomchei Tmimim yeshiva.', VEY + ': route poland', 'ההגעה לווארשא',
      title='הרבי הריי"צ עובר מריגא לווארשא', type='move'),
    c('vey-route-rescue', 'per001', '1939-09-01', 'י"ז אלול תרצ"ט', 'ווארשא', 'Trapped in besieged Warsaw, the Frierdiker Rebbe is rescued',
      "Chabad's people in America press the U.S. government; he is brought out through Berlin to Riga, and from there to New York.",
      RYZ + '; ' + VEY + ': route rescue', 'פעלו כל הזמן בניסיונות להבריח את אדמו"ר הריי"צ מתחומה של פולין. הם יצרו קשר עם אישים בממשל האמריקאי',
      note="dated at the outbreak of the war (the route's stop 1); the steps follow the route's stops to the ship"),
    c('vey-e271', 'per001', '1940-03-19', 'ט\' אדר ב\' ת"ש', 'ניו יורק', 'The Frierdiker Rebbe arrives in New York',
      'On the ship Drottningholm. Within days he opens Tomchei Tmimim in New York.', VEY + ': events e271, e273',
      'הרבי הריי"צ מגיע לניו יורק; ישיבת תומכי תמימים נפתחת בניו יורק',
      note="Chabadpedia: Monday 8 Adar II (1940-03-18), the ship's arrival; veyadata: 1940-03-19, the day he came ashore (9 Adar II)"),
    c('new:rayatz-770', 'per001', '1940-09-22', 'י"ט אלול ת"ש', '770 איסטרן פארקוויי', 'The Frierdiker Rebbe moves into 770 Eastern Parkway',
      'The house becomes the headquarters of Chabad.', VEY + ': events e281, e285', 'הבית ב-770 איסטרן פארקוויי נקנה; הרבי הריי"צ נכנס ל-770',
      title='הרבי הריי"צ נכנס ל-770', type='move'),
    c('new:rayatz-merkos', 'per001', '1941-07-15', 'תמוז תש"א', '770 איסטרן פארקוויי', 'The Frierdiker Rebbe founds Merkos L\'Inyonei Chinuch and Machne Israel',
      'He puts his son-in-law Menachem Mendel at their head; a year later he founds the Kehot publishing house.', VEY + ': events e1451, e1452, e1461; ' + TEF,
      'הרבי הריי"צ מייסד את "מחנה ישראל"; מייסד את "מרכז לעניני חינוך"; מייסד את הוצאת קה"ת; כיו"ר ועד הפועל של מחנה ישראל',
      title='הרבי הריי"צ מייסד את מרכז לעניני חינוך ומחנה ישראל', type='founding'),
    c('new:rayatz-kfar-chabad', 'per001', '1949-05-20', 'כ"א אייר תש"ט', 'כפר חב"ד', 'At the Frierdiker Rebbe\'s word, Kfar Chabad is founded',
      'For the chassidim who escaped the Soviet Union after the war.', KFAR,
      'היישוב הוקם בכ"א אייר תש"ט בהוראת אדמו"ר הריי"צ כדי לקלוט את החסידים שיצאו מברית המועצות בתום מלחמת העולם השנייה',
      title='ייסוד כפר חב"ד', type='founding'),
    c('new:rayatz-passing', 'per001', '1950-01-28', 'י\' שבט תש"י', '770 איסטרן פארקוויי', 'The Frierdiker Rebbe passes away in New York',
      'On Shabbos, 10 Shevat 5710.', RYZ, 'י\' בשבט תש"י', title='הסתלקות הרבי הריי"צ', type='death', role='died'),
    # ---- the Rebbe
    c('vey-e3077', 'per007', '1902-04-18', 'י"א ניסן תרס"ב', 'ניקולייב', 'Menachem Mendel, the Rebbe, is born in Nikolaev',
      'To Rabbi Levi Yitzchak and Rebbetzin Chana.', RBE, 'הרבי נולד ביום שישי, י"א בניסן תרס"ב ... ניקולייב, לרבי לוי יצחק', role='born'),
    c('new:rebbe-yekaterinoslav', 'per007', '1909', 'תרס"ט', 'ניקולייב → יקטרינוסלב', 'The family moves to Yekaterinoslav',
      'His father, Rabbi Levi Yitzchak, becomes its chief rabbi.', RBE,
      'בשנת תרס"ט התמנה אביו של הרבי, הרב לוי יצחק לרבה הראשי של ... יקטרינוסלב ומשפחתו עברה לגור במקום', title='משפחת הרמ"מ עוברת ליקטרינוסלב', type='move'),
    c('vey-e091', 'per007', '1928-11-27', 'י"ד כסלו תרפ"ט', 'ווארשא', 'Menachem Mendel marries Rebbetzin Chaya Mushka in Warsaw',
      "She is the Frierdiker Rebbe's daughter. The wedding is held in the Tomchei Tmimim yeshiva.", VEY + ': event e091; route ramam, stop 15',
      'חתונת הרבנית חיה מושקא עם הרמ"מ; החתונה בווארשא – ישיבת תומכי תמימים, ווארשא'),
    c('new:rebbe-berlin', 'per007', '1929-01-21', 'י\' שבט תרפ"ט', 'ריגא → ברלין', 'The Rebbe and Rebbetzin settle in Berlin',
      'At his father-in-law\'s direction he studies at the university.', RBE,
      'בי\' שבט תרפ"ט עזב הרבי את לטביה, ונסע לברלין ... בהוראת חמיו, החל הרבי ללמוד לימודים אקדמאיים באוניברסיטת ברלין',
      title='הרמ"מ והרבנית עוברים לברלין', type='move'),
    c('new:rebbe-paris', 'per007', '1933-03-09', 'י"א אדר תרצ"ג', 'ברלין → פריז', "After Hitler's rise to power, the Rebbe and Rebbetzin move to Paris",
      'They live there until the Germans reach Paris in 1940.', RBE + '; ' + VEY + ': route ramam',
      'בעקבות המצב הקשה והאנטישמיות שהייתה בגרמניה ... עזבו הרבי והרבנית את ברלין והיגרו לפריז', title='הרמ"מ והרבנית עוברים מברלין לפריז', type='move',
      note="dated by veyadata's route of the Rebbe (stop 32, entering France on 1933-03-09); Chabadpedia says Nissan 5693"),
    c('new:rebbe-nyc', 'per007', '1941-06-23', 'כ"ח סיון תש"א', 'ליסבון → ניו יורק', 'Escaping occupied France, the Rebbe and Rebbetzin reach New York',
      'Through Vichy, Nice and Marseille to Lisbon, then by ship.', VEY + ': route ramam, stops 53-59', 'ליסבון: עלייה על "סרפא פינטא" ... ניו יורק',
      title='הרמ"מ והרבנית מגיעים לניו יורק', type='journey'),
    c('new:rebbe-flight-1940', 'per007', '1940-06-11', 'ה\' סיון ת"ש', 'פריז → ווישי → ניס', 'The Rebbe and Rebbetzin flee Paris for Vichy, then Nice',
      None, VEY + ': route ramam, stops 53-54', "ווישי – מלון שאטו ד'או (1940-06-11); ניס – מלון רושמבו (1940-08-29)",
      title='הרמ"מ והרבנית בורחים מפריז', type='journey', note="veyadata's route: Vichy on 11 June 1940, Nice on 29 August 1940; "
      "split from the arrival in New York so that each plays at its own date"),
    c('new:rebbe-morocco', 'per007', '1950-02-07', 'כ\' שבט תש"י', 'פריז → מקנס', 'The first shluchim go to Morocco',
      'Rabbi Michoel Lipsker settles in Meknes and Rabbi Shlomo Matusof builds the Oholei Yosef Yitzchak school network across the country.', RBE,
      'עוד טרום קבלת הנשיאות, שלח הרבי שלוחים ראשונים למרוקו - הרב מיכאל ליפסקר והרב שלמה מטוסוב ... הרב מיכאל ליפסקר הקים מוסדות בעיר שליחותו מקנס; '
      'במכתב שנכתב על ידי הרבי בכ\' בשבט תש"י, עשרה ימים לאחר הסתלקות הרבי הריי"צ ... הרב ליפסקר הגיע למקנס במרוקו בחודש אייר תש"י והחל בהקמת ישיבה',
      title='השלוחים הראשונים למרוקו', type='sending', note='the letter is the Rebbe\'s of 20 Shevat 5710 (Igros Kodesh 3, 559); '
      'Lipsker arrived in Meknes in Iyar 5710. Both before the nesius was formally accepted (Yud Shevat 5711)'),
    c('new:rebbe-matusof', 'per007', '1951-01', 'שבט תשי"א', 'מרסיי → קזבלנקה', '', '', MATUSOF,
      'היה השליח הראשון שנשלח ישירות על ידי הרבי ... קבלת הניירות נמשכה זמן רב עד חודש שבט תשי"א שאז קיבל את הויזה ויצא לקזבלנקה ... '
      'הקים מוסדות חב"דיים בלמעלה משבעים ערים עיירות וכפרים ברחבי מרוקו', title='הרב שלמה מטוסוב יוצא לקזבלנקה', type='sending',
      sort='1951-01-25', note='Shevat 5711 is 8 Jan to 6 Feb 1951; the day is not given, so it plays after Yud Shevat'),
    c('new:rebbe-leadership', 'per007', '1951-01-17', 'י\' שבט תשי"א', '770 איסטרן פארקוויי', 'The Rebbe formally accepts the leadership',
      'At the farbrengen on the Frierdiker Rebbe\'s first yahrzeit he says the maamar Basi Legani.', RBE,
      'במוצאי י\' בשבט תשי"א, בהתוועדות לרגל יום ההילולא הראשון של הרבי הריי"צ, אמר הרבי את המאמר "באתי לגני", ובכך קיבל באופן רשמי את הנהגת חסידות חב"ד',
      title='הרבי מקבל את הנשיאות', type='leadership'),
    c('new:rebbe-tefillin', 'per007', '1967-06-03', 'כ"ד אייר תשכ"ז', '770 איסטרן פארקוויי', 'The Rebbe launches Mivtza Tefillin',
      'Two days before the Six-Day War he calls on chassidim to go out to the streets and help every Jew put on tefillin.', TEF,
      'נשא הרבי דברים בהתוועדות ... ופנה לחסידים בקריאה נרגשת לצאת ל"רחובה של עיר" ולזכות יהודים בהנחת תפילין ... יומיים לפני פרוץ מלחמת ששת הימים',
      title='הרבי מכריז על מבצע תפילין', type='founding'),
    c('new:rebbe-nachlat', 'per007', '1969', 'תשכ"ט', 'קריית מלאכי', 'Nachalat Har Chabad is founded for Jews coming from the Soviet Union',
      'At the Rebbe\'s word, in Kiryat Malachi.', RBE, 'בשנת תשכ"ט ייסד עבור העולים את שכונת נחלת הר חב"ד שבקריית מלאכי',
      title='ייסוד נחלת הר חב"ד', type='founding'),
    c('new:rebbe-rebbetzin', 'per007', '1988-02-10', 'כ"ב שבט תשמ"ח', 'ניו יורק', 'Rebbetzin Chaya Mushka passes away', '22 Shevat 5748.', RBE,
      'הסתלקות הרבנית כ"ב שבט תשמ"ח', title='הסתלקות הרבנית חיה מושקא', type='death'),
    # ---- the Rebbe's nesius (Chabadpedia's series on the Rebbe's life)
    c('new:rebbe-kfar1956', 'per007', '1956-04-11', 'אור לא\' אייר תשט"ז', 'כפר חב"ד', '', '', KFAR56,
      'רצח יד החמישה אירע בליל יום חמישי, אור לא\' אייר תשט"ז ... נהרגו מדריך וחמשה תלמידים ... הרבי הורה לא לעזוב ... "להרחיב הכפר ומוסדותיו"; '
      '"בהמשך הבניין תנוחמו" ... שלח הרבי קבוצת שלוחים מיוחדים לארץ ישראל, שתפקידם היה לחזק את כפר חב"ד ואת ישיבת \'תומכי תמימים\' בלוד',
      title='הטבח בבית הספר למלאכה בכפר חב"ד', type='other'),
    c('new:rebbe-tanks', 'per007', '1974-06', 'סיון תשל"ד', '770 איסטרן פארקוויי', '', '', TANK + '; ' + MIVT + '; ' + NESHEK,
      'בחודש סיון תשל"ד לאחר הטבח במעלות ... "הרי עד אז יכולת ואפשר למבצעים שליט"א לכבוש נ.י. וסביבותיה" ... שכרו שתי משאיות ... '
      'אמר לנהגו שאלה הם הטנקים נגד ההתבוללות; בשנת תשל"ד הכריז הרבי על המבצעים: "מבצע מזוזה", "מבצע צדקה", "מבצע בית מלא ספרים", '
      '"מבצע נרות שבת קודש" ... המבצע החל בפועל בשיחה ... בכ"ד אלול תשל"ד', title='המבצעים וטנקי המבצעים', type='founding'),
    c('new:rebbe-mivtzoim-ten', 'per007', '1975', 'תשל"ה', '770 איסטרן פארקוויי', '', '', MIVT,
      'בשנת תשל"ה הכריז על המבצעים: "כשרות האכילה והשתיה" ו"טהרת המשפחה". בשנת תשל"ו הכריז על המבצעים: "מבצע חינוך" ו"מבצע אהבת ישראל ואחדות ישראל"',
      title='עשרת המבצעים', type='founding', note='the article gives the years only; 5735 is late 1974 to 1975'),
    c('new:rebbe-heart', 'per007', '1977-10-03', 'ליל שמיני עצרת תשל"ח', '770 איסטרן פארקוויי', '', '', RCK,
      'בעת ההקפה החמישית ... לאחר בדיקות גילו שהרבי עבר התקף לב חזק ביותר ... הרופאים הציעו לרבי לעבור למחלקה לטיפול נמרץ ... אך הרבי '
      'סירב בתוקף ... בא\' כסלו, לראשונה מאז ההתקף לב, יצא הרבי מחדרו לביתו ... ערכו ריקודים והתוועדות בזאל של 770 במשך כל הלילה',
      title='התקף הלב בשמיני עצרת תשל"ח וראש חודש כסלו', type='other'),
    c('new:rebbe-seforim', 'per007', '1987-01-06', 'ה\' טבת תשמ"ז', '770 איסטרן פארקוויי', '', '', SEF,
      'בתחילת חורף תשמ"ה החל בלקיחת ספרים ... ביום ה\' טבת תשמ"ז ... פסק השופט כי הספרייה והספרים שייכים לאגודת חסידי חב"ד ... נהרו אלפי '
      'חסידים ל־770 ... רקדו ושמחו במשך 7 ימים', title='דידן נצח – ה\' טבת', type='other'),
    c('new:rebbe-seforim-start', 'per007', '1984', 'תחילת חורף תשמ"ה', '770 איסטרן פארקוויי', '', '', SEF,
      'בתחילת חורף תשמ"ה החל בלקיחת ספרים', title='ספרים נעלמים מספריית 770', type='other', sort='1984-11',
      note='"the beginning of winter 5745" is late 1984 (the step was dated 1985 before); split from Hei Teves so that each plays at its own date'),
    c('new:rebbe-dollars', 'per007', '1986-04-20', 'י"א ניסן תשמ"ו', '770 איסטרן פארקוויי', '', '', DOL,
      'החל מי"א בניסן שנת תשמ"ו החל הרבי לקיים מעמד זה בקביעות מדי יום ראשון ... הרבי עומד על רגליו ומחלק לאלפי אנשים',
      title='חלוקת הדולרים בימי ראשון', type='other'),
    c('new:rebbe-stroke', 'per007', '1992-03-02', 'כ"ז אדר א\' תשנ"ב', 'האוהל', '', '', STROKE,
      'ביום כ"ז אדר א\' תשנ"ב עבר הרבי שבץ מוחי, בעת שהותו באוהל', title='כ"ז אדר', type='other'),
    c('new:rebbe-stroke2', 'per007', '1994-03-10', 'כ"ז אדר תשנ"ד', 'ניו יורק', '', '', STROKE,
      'עד להאירוע הבריאותי השני שהתרחש בכ"ז אדר תשנ"ד', title='כ"ז אדר תשנ"ד', type='other',
      note='Chabadpedia: "the second health event", on 27 Adar 5754 (Thursday 10 March 1994), two years to the day after the first; it names no place'),
    c('new:rebbe-tzach', 'per007', '1952', 'תשי"ב', '770 איסטרן פארקוויי', '', '', TZACH + '; ' + NSHEI,
      'הארגון הוקם על ידי הרבי בשנת תשי"ב; ארגון נשי ובנות חב"ד הוא ארגון שנוסד על ידי הרבי בשנת תשי"ב', title='ייסוד צעירי אגודת חב"ד ונשי ובנות חב"ד', type='founding'),
    c('new:rebbe-ufaratzta', 'per007', '1958-06-30', 'י"ב תמוז תשי"ח', '770 איסטרן פארקוויי', '', '', UFAR,
      'בהתוועדות חג הגאולה י"ב תמוז תשי"ח ... שעניין "ופרצת" שייך בעבודת ה\' של כל אחד ... התלמידים צעקו "ופרצת"', title='ופרצת', type='other'),
    c('new:rebbe-chanukah', 'per007', '1967-12-27', 'חנוכה תשכ"ח', 'אסף הרופא', '', '', CHAN,
      'במסגרת המבצע שהתחיל בחנוכה תשכ"ח ... בעקבות מלחמת ששת הימים, בחנוכה תשכ"ח יצאו חסידי חב"ד ... למבצע חנוכה בבית הרפואה אסף הרופא',
      title='מבצע חנוכה הראשון', type='founding'),
    c('new:rebbe-white-house', 'per007', '1979-12-15', 'חנוכה תש"מ', 'וושינגטון', '', '', MENORAH,
      'הדלקה ציבורית בעלת משמעות מיוחדת התקיימה בשנת תש"מ, בפארק "לפאייט", מול הבית הלבן. נשיא ארצות הברית, ג\'ימי קרטר, השתתף אישית בטקס',
      title='הדלקת החנוכיה מול הבית הלבן', type='other'),
    c('new:rebbe-parades', 'per007', '1980-05-04', 'ל"ג בעומר תש"מ', '770 איסטרן פארקוויי', '', '', PARADE,
      'ברחבי העולם החלו התהלוכות בהוראת הרבי בשנת תש"מ', title='תהלוכות ל"ג בעומר בכל העולם', type='other'),
    c('new:rebbe-sefer-torah', 'per007', '1981-04-15', 'י"א ניסן תשמ"א', '770 איסטרן פארקוויי', '', '', STORAH,
      'בי"א ניסן בשנת תשמ"א ביקש הרבי לאחד את כל ילדי ישראל ... בספר תורה מיוחד שאת אותיותיו יקנו ילדי ישראל', title='ספר התורה של ילדי ישראל', type='founding'),
    c('new:rebbe-tzivos', 'per007', '1981', 'תשמ"א', '770 איסטרן פארקוויי', '', '', TZIVOS,
      'ארגון "צבאות השם" נוסד על ידי הרבי בשנת תשמ"א (1981)', title='ייסוד צבאות השם', type='founding'),
    c('new:rebbe-28nissan', 'per007', '1991-04-12', 'כ"ח ניסן תנש"א', '770 איסטרן פארקוויי', '', '', N28,
      'הדבר היחידי שעוד יכולני לעשות: הנני מוסר זאת לכל אחד מכם, ועשו כל אשר ביכולתכם לפעול ביאת משיח בפועל ממש; '
      'און איך האב מיינס אפגעטאן, ומכאן ולהבא, טוט אלץ וואס איר קענט', title='כ"ח ניסן', type='other'),
    # ---- shlichus
    c('new:shlichus-garelik', 'per007', '1958-11-23', 'י"א כסלו תשי"ט', '770 איסטרן פארקוויי → מילאנו', '', '', GARELIK,
      'בשבת שלפני כן, שבת פרשת ויצא י\' כסלו ... "את העצם של הרבי לוקחים כאשר הולכים בשליחותו, ודוקא למקום רחוק" ... ביום ראשון, י"א בכסלו תשי"ט '
      'יצא בשליחות הרבי לעיר מילאנו ... הרבי עצמו יצא והשתתף בליווי', title='הרב גרשון מענדל גרליק יוצא למילאנו', type='sending'),
    c('new:shlichus-cunin', 'per007', '1965', 'תשכ"ה', '770 איסטרן פארקוויי → לוס אנג\'לס', '', '', CUNIN,
      'בשנת תשכ"ה ... נשלח לקליפורניה על ידי הרבי על מנת לכבוש את כל קליפורני\'ה', title='הרב שלמה קונין נשלח לקליפורניה', type='sending'),
    c('new:shlichus-ucla', 'per007', '1969-03', 'אדר–ניסן תשכ"ט', 'לוס אנג\'לס', '', '', CUNIN + '; ' + BCH,
      'ופתח את מרכז חב"ד בלוס אנג\'לס - בית חב"ד הראשון בעולם כשהוא מסר לרבי את המפתח, הרבי קובע שזה יהא דפוס לכל העולם. בית חב"ד זה נרכש '
      'סמוך לקמפוס אוניברסיטת UCLA', title='בית חב"ד הראשון', type='founding',
      note='the month (March 1969) is from our listing of the house (Wikipedia); Chabadpedia gives no date'),
    c('new:shlichus-eretz5736', 'per007', '1976-01-13', 'י"א שבט תשל"ו', '770 איסטרן פארקוויי', '', '', SHLAH,
      'בשנת תשל"ו החליט הרבי לשלוח קבוצה של 22 שלוחים לארץ הקודש - 11 לירושלים ו-11 לצפת ... השלוחים יצאו בי"א בשבט תשל"ו, לאחר התוועדות '
      '"צאתכם לשלום" שערך הרבי בי\' שבט', title='השלוחים לארץ הקודש (תשל"ו)', type='sending'),
    c('new:shlichus-kinus', 'per007', '1987-11-21', 'שבת מברכים כסלו תשמ"ח', '770 איסטרן פארקוויי', '', '', KINUS,
      'כינוס השלוחים החל בשנת תשד"מ כהתכנסות אזורית של השלוחים בארצות הברית. לאחר ארבע שנים, בשנת תשמ"ח - שהייתה שנת הקהל - הפך כינוס השלוחים לעולמי',
      title='כינוס השלוחים העולמי הראשון', type='other', note='the article gives the year; the kinus is held at Shabbos Mevarchim Kislev'),
    c('new:rebbe-gimmel-tammuz', 'per007', '1994-06-12', 'ג\' תמוז תשנ"ד', 'ניו יורק', 'Gimmel Tammuz', '3 Tammuz 5754.', RBE, 'בג\' בתמוז תשנ"ד',
      title='ג\' תמוז תשנ"ד', type='death', role='died'),
]
# How the captions read: written for chassidim and bochurim, in the words they use.
# No glosses, no parentheses explaining Chabad terms, no "what Chabad means" lines; names and dates as they are said
# (the Alter Rebbe, the Maggid, the Gra, nesius, histalkus, maamar, Yud-Tes Kislev, Chevron, Tzfas, Teveria). A plainer
# version for outsiders may come later as its own field; this one is the bochurim's.
VOICE = {
    # Each caption is the event itself, said once, with its why when the why matters. An event that happens in stages is
    # given as `steps` the map plays in order (a line drawn, then the next words where it stops).
    # Only the steps are shown; the `en` given with them is the moment's name in the data (`captionLabel`), not on screen. The Alter Rebbe is named
    # Shneur Zalman at his birth and the Alter Rebbe after it, as chassidim tell it.
    'vey-e4343': 'Shneur Zalman is born in Liozna to Reb Baruch and Rebbetzin Rivkah; in Mezhibuzh, the Baal Shem Tov tells his talmidim a neshama chadasha has entered the world',
    'new:azr-lubavitch': 'At nine, the Alter Rebbe is sent to Lubavitch to learn under Reb Yissachar Ber',
    'vey-e4362': 'The Alter Rebbe marries Rebbetzin Sterna, daughter of Reb Yehuda Leib Segal of Vitebsk',
    'new:azr-mezritch': 'The Alter Rebbe goes to Mezritch to learn from the Maggid, and stays a year and a half',
    'vey-e4363': 'At 22, the Alter Rebbe is appointed maggid of Liozna',
    'vey-e4364': 'The Maggid gives the Alter Rebbe the task of writing a new Shulchan Aruch, then stands, places his hands on his head and blesses him with Birchas Kohanim',
    'vey-e4365': 'The Alter Rebbe founds Chassidus Chabad',
    'new:azr-maggid': dict(en='Yud-Tes Kislev: the Maggid is nistalek in Anipoli, and his talmidim choose the Alter Rebbe to head their vaad', steps=[
        dict(text='Yud-Tes Kislev: the Maggid is nistalek in Anipoli', place='אניפולי'),
        dict(text='His talmidim set up a vaad to lead the chassidim against the Misnagdim, and choose the Alter Rebbe to head it', place='אניפולי')]),
    'vey-e4368': 'The Alter Rebbe and Reb Menachem Mendel of Vitebsk go to Vilna to make peace with the Vilna Gaon, who refuses to see them',
    'vey-e3927': 'The Alter Rebbe opens chadarim in Liozna for outstanding avreichim',
    'vey-e3929': "At a gathering in Horodok, the Maggid's talmidim make the Alter Rebbe nasi of the chassidim in Lithuania",
    'vey-e3934': dict(en='The Alter Rebbe sets out for Eretz Yisroel with Reb Menachem Mendel of Vitebsk, and turns back at Mohilev', steps=[
        dict(text='The Alter Rebbe sets out for Eretz Yisroel with Reb Menachem Mendel of Vitebsk', place='ויטבסק', to='מוהילוב־פודולסק'),
        dict(text='At Mohilev, Reb Menachem Mendel tells him not to continue, but to go back and lead the chassidim in Russia', place='מוהילוב־פודולסק'),
        dict(text='Reb Menachem Mendel goes on with 300 chassidim and settles in Tzfas', place='מוהילוב־פודולסק', to='צפת')]),
    'vey-e4369': "At the great vikuach in Minsk, the Alter Rebbe defeats the gedolei haMisnagdim",
    'new:azr-rebbe': "At the urging of Reb Menachem Mendel of Vitebsk, who led the chassidim in Russia from Teveria, the Alter Rebbe accepts the nesius",
    'vey-e4371': 'The Tanya is printed in Slavita',
    'vey-e4666': dict(en='Informed on to the Czar by the Misnagdim, the Alter Rebbe is arrested and taken to Petersburg', steps=[
        dict(text="After the Vilna Gaon's passing, the Misnagdim inform on the Alter Rebbe to the Czar as a traitor, claiming the tzedakah he sends to the chassidim in Eretz Yisroel goes to the Ottoman Empire, Russia's enemy",
             place='פטרבורג', date='1798-05-19', heb='ד\' סיון תקנ"ח'),
        dict(text='The Alter Rebbe is arrested in Liozna and taken to Petersburg, where he is held in the Petropavlovsk fortress as a rebel against the crown',
             place='ליאזנא', to='פטרבורג', date='1798-10-04', heb='כ"ד תשרי תקנ"ט')]),
    'vey-e3847': dict(en='Yud-Tes Kislev and Chof Kislev: the Alter Rebbe is freed', steps=[
        dict(text='In his cell, the Baal Shem Tov and the Maggid appear to the Alter Rebbe. The arrest, they tell him, is a kitrug milemaalah over his spreading Chassidus openly. He asks if he should stop; they tell him to spread it even more',
             place='פטרבורג', date='1798-11-27', heb='י"ט כסלו תקנ"ט'),
        dict(text='Yud-Tes Kislev: after 53 days, the Alter Rebbe is cleared and freed', place='פטרבורג', date='1798-11-27', heb='י"ט כסלו תקנ"ט'),
        dict(text='Freed, he is taken by mistake to the home of Reb Nota Notkin, a leading Misnaged and one of the informers. Notkin sits him down and serves him tea, then berates him over the chassidim\'s new ways',
             place='פטרבורג', date='1798-11-27', heb='י"ט כסלו תקנ"ט'),
        dict(text='Chof Kislev: the chassidim, waiting upstairs in the same building, hear Notkin through the door and bring the Alter Rebbe out. Those three hours, he tells them, were harder than all his days in prison',
             place='פטרבורג', date='1798-11-28', heb='כ\' כסלו תקנ"ט')]),
    'vey-e4373': dict(en='After his second arrest, the Alter Rebbe settles in Liadi', steps=[
        dict(text='The Alter Rebbe is arrested a second time, on graver charges, and taken to Petersburg', place='ליאזנא', to='פטרבורג',
             date='1800-10-13', heb='כ"ד תשרי תקס"א'),
        dict(text='Freed, he is ordered to stay in Petersburg, far from his chassidim', place='פטרבורג', date='1800-12-14', heb='כ"ז כסלו תקס"א'),
        dict(text="Prince Lubomirski hears from a chassid how the chassidim suffer, and meets the Alter Rebbe. He offers to get the government to let him live in one of the prince's towns instead",
             place='פטרבורג', date='1801', heb='תקס"א'),
        dict(text='The Alter Rebbe chooses Liadi, and the prince has houses built there for him and his chassidim', place='פטרבורג', date='1801', heb='תקס"א'),
        dict(text='He arrives in Liadi with 5,000 chassidim', place='פטרבורג', to='ליאדי', date='1801-07-24', heb='י"ד מנחם אב תקס"א')]),
    'vey-route-azr1812': dict(en='When Napoleon invades, the Alter Rebbe backs the Czar, and flees Liadi as the French close in', steps=[
        dict(text='Napoleon invades Russia. The Alter Rebbe backs the Czar: if Napoleon wins, he writes, Yidden will gain wealth and standing but their hearts will be cut off from their Father in Heaven; if the Czar wins, they will be poorer but their hearts will cleave to Him',
             place='ליאדי', date='1812-06-24', heb='י"ד תמוז תקע"ב'),
        dict(text='As the French close in on Liadi, he flees east with 300 families, having his house burned so nothing of his is left for Napoleon',
             place='ליאדי', route=True, date='1812-08-07', heb='כ"ט מנחם אב תקע"ב')]),
    'vey-e4205': 'Chof-Daled Teves: histalkus of the Alter Rebbe in Pena, still on the road; he is buried in Haditch',
    'vey-e3896': 'Dovber, the Mitteler Rebbe, is born in Liozna to the Alter Rebbe and Rebbetzin Sterna',
    'new:mit-lubavitch': dict(en='The Mitteler Rebbe settles in Lubavitch', steps=[
        dict(text="After Shavuos, the Mitteler Rebbe leaves Kremenchug for White Russia, saying maamarim in town after town",
             place='קרעמענצוג', to='ויטבסק', date='1813-06', heb='אחרי שבועות תקע"ג'),
        dict(text='Ches-Yud Elul: he settles in Lubavitch', place='ויטבסק', to='ליובאוויטש',
             date='1813-09-13', heb='ח"י אלול תקע"ג')]),
    'new:mit-nesius': 'The Mitteler Rebbe accepts the nesius in Kremenchug',
    'vey-e4930': 'The Mitteler Rebbe establishes a Chabad community in Chevron',
    'vey-e4963': 'An informer accuses the Mitteler Rebbe of pocketing tzedakah money and aiding the Turks, and he is arrested and brought to Vitebsk',
    'vey-e4972': 'Yud Kislev: the Mitteler Rebbe is cleared and freed',
    'vey-e3900': "Tes Kislev: histalkus of the Mitteler Rebbe in Nezhin, on his 54th birthday, on the way back from the Alter Rebbe's ohel",
    'vey-e4570': "The Tzemach Tzedek is born in Liozna to Rebbetzin Devorah Leah, the Alter Rebbe's daughter, and Reb Shalom Shachna",
    'cpd-tt-wedding': "At 14, the Tzemach Tzedek marries Rebbetzin Chaya Mushka, the Mitteler Rebbe's daughter, in Liadi",
    'cpd-tt-leadership': 'After a year and a half of refusing, the Tzemach Tzedek accepts the nesius',
    'cpd-tt-shchedrin': 'The Tzemach Tzedek founds Shchedrin, a farming colony for 300 Chabad families',
    'cpd-tt-petersburg-1843': dict(en='The asifas harabbonim in Petersburg: the Tzemach Tzedek stands firm and the gezeiros are dropped', steps=[
        dict(text='The government calls the Tzemach Tzedek to the asifas harabbonim in Petersburg. Pushed by the Maskilim, it wants the rabbonim to sign its "tikkunim": secular studies for Jewish children, and a ban on learning Chassidus',
             place='ליובאוויטש', to='פטרבורג', date='1843-06', heb='אחרי שבועות תר"ג'),
        dict(text='For the three months of the asifa he refuses to sign. He is arrested 22 times, each time held a few days and let go, and the asifa goes on',
             place='פטרבורג', date='1843-07', heb='תמוז–אב תר"ג'),
        dict(text='The minister calls him a rebel against the Czar. He answers: a rebel against the king pays with his body, a rebel against the King of Kings pays with his neshama. Which is the greater rebellion?',
             place='פטרבורג', date='1843-07', heb='תמוז–אב תר"ג'),
        dict(text='Yidden across Russia fast for him. The minister backs down from all of it: Chassidus may be learned as before, and the gezeira of secular studies is cancelled',
             place='פטרבורג', date='1843-09', heb='אלול תר"ג')]),
    'vey-e4446': 'Histalkus of the Tzemach Tzedek in Lubavitch',
    'new:mhs-birth': 'The Rebbe Maharash is born in Lubavitch, the seventh son of the Tzemach Tzedek',
    'cpd-mhs-leadership': "The Rebbe Maharash, the Tzemach Tzedek's youngest son, takes on the nesius in Lubavitch",
    'vey-e3145': 'Histalkus of the Rebbe Maharash in Lubavitch, at 48',
    'vey-e4445': 'The Rebbe Rashab is born in Lubavitch to the Rebbe Maharash and Rebbetzin Rivkah',
    'new:rashab-wedding': 'The Rebbe Rashab marries Rebbetzin Shterna Sarah in Avrutch',
    'vey-e3189': "Eleven years after the Maharash's histalkus, the Rebbe Rashab fully accepts the nesius",
    'vey-e1481': "At the Frierdiker Rebbe's sheva brachos, the Rebbe Rashab founds Tomchei Tmimim",
    'vey-route-move1915': 'With the German army approaching, the Rebbe Rashab leaves Lubavitch for Rostov',
    'new:rashab-passing': 'Beis Nissan: histalkus of the Rebbe Rashab in Rostov',
    'new:rayatz-birth': "The Frierdiker Rebbe is born in Lubavitch, the Rebbe Rashab's only son",
    'vey-e1438': 'The Frierdiker Rebbe marries Rebbetzin Nechama Dina in Lubavitch',
    'vey-e032': 'The Frierdiker Rebbe moves from Rostov to Leningrad',
    'vey-e037': dict(en='Tes-Vov Sivan: the Frierdiker Rebbe is arrested and sentenced to death', steps=[
        dict(text='Tes-Vov Sivan: the GPU arrests the Frierdiker Rebbe in Leningrad for keeping Yiddishkeit alive across Russia. In Spalerka they tell him he will be shot',
             place='לנינגראד', date='1927-06-15', heb='ט"ו סיון תרפ"ז'),
        dict(text='Chof Sivan: the death sentence is lifted, and turned into ten years in Solovki', place='לנינגראד', date='1927-06-20', heb='כ\' סיון תרפ"ז')]),
    'vey-e039': dict(en='Yud-Beis and Yud-Gimmel Tammuz: the geulah of the Frierdiker Rebbe', steps=[
        dict(text='Gimmel Tammuz: the sentence is changed again, to three years in Kostroma, and he leaves Spalerka. At the station he tells the chassidim: only our bodies were handed over to galus, not our neshamos',
             place='לנינגראד', to='קוסטרומה', date='1927-07-03', heb='ג\' תמוז תרפ"ז'),
        dict(text='Yud-Beis Tammuz, his birthday: in Kostroma he is told he is free', place='קוסטרומה', date='1927-07-12', heb='י"ב תמוז תרפ"ז'),
        dict(text='Yud-Gimmel Tammuz: he gets his release papers, and says the maamar Baruch HaGomel', place='קוסטרומה', date='1927-07-13', heb='י"ג תמוז תרפ"ז'),
        dict(text='Tes-Vov Tammuz: he comes home to Leningrad', place='קוסטרומה', to='לנינגראד', date='1927-07-15', heb='ט"ו תמוז תרפ"ז')]),
    'new:ryz-nesius': "As the Rebbe Rashab's tzavaah directs, the Frierdiker Rebbe takes on the nesius in Rostov. On Shabbos Parshas Tzav, the last day of the shiva, he says his first maamar as Rebbe",
    'vey-e052': 'The Frierdiker Rebbe leaves the Soviet Union for Riga',
    'vey-route-eretz': dict(en='The Frierdiker Rebbe in Eretz Yisroel', steps=[
        dict(text="Since he can't go to his fathers' tziyunim in Russia, the Frierdiker Rebbe sets out from Riga to the kevarim of tzaddikim in Eretz Yisroel",
             place='ריגא', to='ברלין', date='1929-07-30', heb='כ"ב תמוז תרפ"ט'),
        dict(text='In Berlin the Rebbe and Rebbetzin meet him, and the Rebbe travels on with him through Prague and Vienna to the ship in Trieste',
             place='ברלין', to='טריאסט', via=['פראג', 'וינה'], date='1929-07-31', heb='כ"ג תמוז תרפ"ט'),
        dict(text='At Brindisi the Rebbe parts from him. The ship goes on to Alexandria, and he crosses the Suez Canal at Kantara',
             place='טריאסט', to='קנטרה', via=['ברינדיזי', 'אלכסנדריה'], date='1929-08-04', heb='כ"ז תמוז תרפ"ט'),
        dict(text='Beis Av: he enters Eretz Yisroel at Lod. At his first sight of Yerushalayim he tears kriah, and that day he is at the Kosel',
             place='קנטרה', to='ירושלים', via=['לוד'], date='1929-08-08', heb='ב\' מנחם אב תרפ"ט'),
        dict(text="Hei Av, the Arizal's yahrzeit: in Tzfas, at the kevarim until eight at night",
             place='ירושלים', to='צפת', date='1929-08-11', heb='ה\' מנחם אב תרפ"ט'),
        dict(text='Before dawn at Meron, then Teveria, and back to Yerushalayim', place='צפת', to='ירושלים', via=['מירון', 'טבריה'],
             date='1929-08-12', heb='ו\' מנחם אב תרפ"ט'),
        dict(text='Kever Rochel, then Chevron, where the chachamim of Chevron come out to greet him, and the Meoras HaMachpelah',
             place='ירושלים', to='חברון', via=['קבר רחל'], date='1929-08-13', heb='ז\' מנחם אב תרפ"ט'),
        dict(text="Tisha B'Av on Har HaZeisim", place='הר הזיתים', date='1929-08-15', heb='ט\' מנחם אב תרפ"ט'),
        dict(text='Tel Aviv, Yafo, Petach Tikva and Bnei Brak', place='ירושלים', to='בני ברק', via=['תל אביב', 'יפו', 'פתח תקוה'],
             date='1929-08-19', heb='י"ג מנחם אב תרפ"ט'),
        dict(text='Tes-Zayin Av: he leaves from Lod, back through Egypt', place='לוד', to='אלכסנדריה', via=['קנטרה', 'קהיר'],
             date='1929-08-22', heb='ט"ז מנחם אב תרפ"ט'),
        dict(text='At sea he hears of the pogrom in Chevron. The Chabad community there, founded by the Mitteler Rebbe, is no more',
             place='בים התיכון, בדרך לטריאסט', date='1929-08-25', heb='י"ט מנחם אב תרפ"ט'),
        dict(text='Through Trieste to Baden-Baden to rest, then Paris, and on to Le Havre for America', place='טריאסט', to='האוור',
             via=['מינכן', 'באדן-באדן', 'פריז'], date='1929-08-27', heb='כ"א מנחם אב תרפ"ט')]),
    'vey-route-usa1929': dict(en='The Frierdiker Rebbe in America', steps=[
        dict(text='Vov Elul: the Frierdiker Rebbe sails from Le Havre for America', place='האוור', to='ניו יורק', date='1929-09-11', heb='ו\' אלול תרפ"ט'),
        dict(text='Yud-Beis Elul: he arrives in New York, to raise help for the Yidden of Russia, and spends the Yomim Noraim in Brownsville',
             place='ניו יורק', date='1929-09-17', heb='י"ב אלול תרפ"ט'),
        dict(text='Philadelphia, Baltimore and Washington', place='ניו יורק', to='וושינגטון', via=['פילדלפיה', 'בולטימור'],
             date='1929-12-15', heb='י"ג כסלו תר"צ'),
        dict(text='Yud-Aleph Shevat: to Chicago for nearly three months, with a few days in Milwaukee', place='ניו יורק', to='שיקגו',
             date='1930-02-09', heb='י"א שבט תר"צ'),
        dict(text='Detroit and St. Louis', place='שיקגו', to='סנט לואיס', via=['דטרויט'], date='1930-04-27', heb='כ"ט ניסן תר"צ'),
        dict(text='Back to New York, and after Shavuos to Boston', place='סנט לואיס', to='בוסטון', via=['ניו יורק'],
             date='1930-06-15', heb='י"ט סיון תר"צ'),
        dict(text='Yud-Daled Tammuz: President Hoover receives him at the White House', place='ניו יורק', to='וושינגטון',
             date='1930-07-10', heb='י"ד תמוז תר"צ'),
        dict(text='Chof-Aleph Tammuz: after ten months, he sails back on the "Bremen", and by Elul he is home in Riga', place='ניו יורק', to='ריגא',
             via=['ברמרהאפן', 'ברלין'], date='1930-07-17', heb='כ"א תמוז תר"צ')]),
    'new:rayatz-poland': dict(en='The Frierdiker Rebbe moves to Poland', steps=[
        dict(text='After years of the chassidim in Poland asking, the Frierdiker Rebbe decides to move there. He leaves Riga, stops at the yeshiva in Warsaw, and goes on to Marienbad to arrange the move',
             place='ריגא', to='מריאנבאד', via=['ווארשא'], date='1933-07-05', heb='י"א תמוז תרצ"ג'),
        dict(text='Rosh Chodesh Elul: he arrives in Warsaw, and his family follows from Riga', place='מריאנבאד', to='ווארשא',
             date='1933-08-22', heb='ל\' מנחם אב תרצ"ג'),
        dict(text='He spends the winter at the sanatorium in Purkersdorf, near Vienna', place='ווארשא', to='פורקרסדורף',
             date='1934-11', heb='כסלו תרצ"ה'),
        dict(text='Tammuz 5695: he moves to Otwock, outside Warsaw, and settles there, and Tomchei Tmimim moves to Otwock with him',
             place='ווארשא', to='אטוואצק', date='1935-07-02', heb='א\' תמוז תרצ"ה')]),
    'vey-route-rescue': dict(en='The Frierdiker Rebbe escapes Warsaw and reaches America', steps=[
        dict(text='The war breaks out. Days later the Frierdiker Rebbe leaves Otwock for Warsaw', place='אטוואצק', to='ווארשא',
             date='1939-09-04', heb='כ\' אלול תרצ"ט'),
        dict(text='Erev Rosh Hashanah, under the German bombing: the house catches fire, and he flees to the other end of the city. Through Yom Kippur and the siege he is in Warsaw under the bombs',
             place='ווארשא', date='1939-09-13', heb='כ"ט אלול תרצ"ט'),
        dict(text='Beis Teves: through the efforts of chassidim in America with the U.S. government, he is brought out of Warsaw by train to Berlin',
             place='ווארשא', to='ברלין', date='1939-12-14', heb='ב\' טבת ת"ש'),
        dict(text='Hei Teves: he reaches Riga', place='ברלין', to='ריגא', date='1939-12-17', heb='ה\' טבת ת"ש'),
        dict(text='Chof-Daled Adar Rishon: he flies from Riga to Stockholm', place='ריגא', to='שטוקהולם', date='1940-03-04', heb='כ"ד אדר א\' ת"ש'),
        dict(text='In Gothenburg he boards the Drottningholm, and sails by way of Bergen for New York', place='שטוקהולם', to='ניו יורק',
             via=['גוטבורג', 'בערגען (ברגן)'], date='1940-03-07', heb='כ"ז אדר א\' ת"ש')]),
    'vey-e271': 'Tes Adar Sheni: the Frierdiker Rebbe arrives in New York',
    'new:rayatz-770': 'The Frierdiker Rebbe moves into 770',
    'new:rayatz-merkos': "The Frierdiker Rebbe founds Merkos L'Inyonei Chinuch and Machne Israel, and puts the Rebbe at their head",
    'new:rayatz-kfar-chabad': "Kfar Chabad is founded at the Frierdiker Rebbe's directive, for the chassidim who escaped Russia after the war",
    'new:rayatz-passing': 'Yud Shevat: histalkus of the Frierdiker Rebbe',
    'vey-e3077': 'The Rebbe is born in Nikolaev to Reb Levi Yitzchak and Rebbetzin Chana',
    'new:rebbe-yekaterinoslav': 'Reb Levi Yitzchak becomes Rav of Yekaterinoslav, and the family moves there',
    'vey-e091': "The Rebbe marries Rebbetzin Chaya Mushka, the Frierdiker Rebbe's daughter, in Warsaw",
    'new:rebbe-berlin': 'The Rebbe and Rebbetzin move to Berlin',
    'new:rebbe-paris': 'After Hitler comes to power, the Rebbe and Rebbetzin move to Paris',
    'new:rebbe-flight-1940': dict(en='The Rebbe and Rebbetzin flee Paris', steps=[
        dict(text='Erev Shavuos, as the Germans close in on Paris, the Rebbe and Rebbetzin flee by train to Vichy', place='פריז', to='ווישי',
             date='1940-06-11', heb='ה\' סיון ת"ש'),
        dict(text='In Av they move on to Nice, where they wait almost a year for visas', place='ווישי', to='ניס', date='1940-08-29',
             heb='כ"ה מנחם אב ת"ש')]),
    'new:rebbe-nyc': dict(en='The Rebbe and Rebbetzin get out of France and reach New York', steps=[
        dict(text='Chof Nissan: after nearly a year of efforts, their visas finally come through, in Marseille', place='ניס', to='מרסיי',
             date='1941-04-17', heb='כ\' ניסן תש"א'),
        dict(text='In Sivan they leave France through Toulouse and Cerbère, and cross Spain to Lisbon', place='מרסיי', to='ליסבון',
             via=['טולוז', 'סרבר'], date='1941-06', heb='סיון תש"א'),
        dict(text='Yud-Zayin Sivan: they sail from Lisbon on the Serpa Pinto', place='ליסבון', to='ניו יורק', date='1941-06-12', heb='י"ז סיון תש"א'),
        dict(text='Chof-Ches Sivan: the Rebbe and Rebbetzin arrive in New York', place='ניו יורק', date='1941-06-23', heb='כ"ח סיון תש"א')]),
    'new:rebbe-morocco': dict(en='The first shliach to Morocco', steps=[
        dict(text='Chof Shevat, ten days after Yud Shevat: the Rebbe writes to Reb Michoel Lipsker in Paris that the Frierdiker Rebbe wanted him in Morocco',
             place='פריז', date='1950-02-07', heb='כ\' שבט תש"י'),
        dict(text='Iyar 5710: Reb Michoel Lipsker arrives in Meknes and opens a yeshiva, the first shliach to Morocco', place='פריז', to='מקנס',
             date='1950-05', heb='אייר תש"י')]),
    'new:rebbe-matusof': 'Reb Shlomo Matusof, the first shliach the Rebbe sends on his own, leaves Marseille for Casablanca. He goes on to build Oholei Yosef Yitzchak in over seventy towns across Morocco',
    'new:rebbe-leadership': 'Yud Shevat 5711: the Rebbe accepts the nesius with the maamar Basi Legani',
    'new:rebbe-tefillin': 'Shabbos Parshas Bamidbar, two days before the Six-Day War: the Rebbe starts Mivtza Tefillin, for the protection of the soldiers in Eretz Yisroel',
    'new:rebbe-nachlat': 'Nachalat Har Chabad is founded in Kiryat Malachi for olim from Russia',
    'new:rebbe-kfar1956': dict(en='The attack in Kfar Chabad, and the Rebbe\'s answer', steps=[
        dict(text='Terrorists open fire during Maariv at the vocational school in Kfar Chabad, killing five talmidim and their madrich', place='כפר חב"ד',
             date='1956-04-11', heb='אור לא\' אייר תשט"ז'),
        dict(text="The Rebbe's answer: not to leave, but to expand the kfar and its mosdos. \"Through continuing to build you will be comforted\"",
             place='כפר חב"ד', date='1956-04-15', heb='ד\' אייר תשט"ז'),
        dict(text='Hei Av: twelve bochurim arrive from 770, the Rebbe\'s shluchim to strengthen Kfar Chabad and the yeshiva in Lod',
             place='770 איסטרן פארקוויי', to='כפר חב"ד', date='1956-07-13', heb='ה\' מנחם אב תשט"ז')]),
    'new:rebbe-tanks': dict(en='The mivtzoim and the Mitzvah Tanks', steps=[
        dict(text='Sivan 5734, after Maalot: farbrengen after farbrengen, the Rebbe calls for the mivtzoim: tefillin, mezuzah, Torah, bayis malei seforim and tzedakah',
             place='770 איסטרן פארקוויי', date='1974-06', heb='סיון תשל"ד'),
        dict(text='Bochurim in 770 rent two trucks and take them out on mivtzoim. The Rebbe calls them tanks, and from then on they are the Mitzvah Tanks',
             place='770 איסטרן פארקוויי', date='1974-06', heb='סיון תשל"ד'),
        dict(text='Chof-Daled Elul: Mivtza Neshek, for every Jewish woman and girl to light Shabbos and Yom Tov candles', place='770 איסטרן פארקוויי',
             date='1974-09-11', heb='כ"ד אלול תשל"ד')]),
    'new:rebbe-mivtzoim-ten': 'Kashrus and Taharas Hamishpacha in 5735, then Chinuch and Ahavas Yisroel in 5736: the ten mivtzoim',
    'new:rebbe-heart': dict(en='The heart attack on Shemini Atzeres, and Rosh Chodesh Kislev', steps=[
        dict(text='Hakafos on Shemini Atzeres: the Rebbe turns pale and leans on his stender. He tells them to go on and finish the hakafos, and dances the seventh hakafah with the Sefer Torah himself. The doctors later say it was l\'maalah mi\'derech hateva',
             place='770 איסטרן פארקוויי', date='1977-10-03', heb='ליל שמיני עצרת תשל"ח'),
        dict(text='Upstairs in his room, the doctors find he has had a severe heart attack', place='770 איסטרן פארקוויי', date='1977-10-03',
             heb='ליל שמיני עצרת תשל"ח'),
        dict(text='Through Shemini Atzeres and Simchas Torah he davens in his room with a minyan, and has the chassidim told to be b\'simcha even more',
             place='770 איסטרן פארקוויי', date='1977-10-04', heb='שמיני עצרת תשל"ח'),
        dict(text='Motzei Simchas Torah: from his room, over the loudspeaker, he speaks to the chassidim and says the maamar Lehavin Inyan Simchas Torah. He stays in his room in 770 for more than a month',
             place='770 איסטרן פארקוויי', date='1977-10-05', heb='מוצאי שמחת תורה תשל"ח'),
        dict(text='Rosh Chodesh Kislev: the Rebbe goes home for the first time since the heart attack. Chassidim dance in 770 all night',
             place='770 איסטרן פארקוויי', to='ביתו ברחוב פרזידנט', date='1977-11-11', heb='א\' כסלו תשל"ח')]),
    'new:rebbe-seforim-start': "Seforim begin disappearing from the Frierdiker Rebbe's library in 770. His grandson has been taking them to sell, and Agudas Chassidei Chabad takes him to court",
    'new:rebbe-seforim': "Hei Teves, Didan Notzach: the court rules the library belongs to Agudas Chassidei Chabad. Chassidim dance in 770 for seven days",
    'new:rebbe-dollars': 'Yud-Aleph Nissan 5746: Sunday dollars begin. Every Sunday the Rebbe stands for hours as thousands pass by for a dollar for tzedakah and a bracha',
    'new:rebbe-stroke': 'Chof-Zayin Adar Rishon 5752: the Rebbe has a stroke at the Ohel',
    'new:rebbe-stroke2': 'Chof-Zayin Adar 5754, two years later to the day: a second stroke',
    'new:rebbe-tzach': "The Rebbe founds Tzeirei Agudas Chabad and N'shei uBnos Chabad",
    'new:rebbe-ufaratzta': 'Yud-Beis Tammuz 5718: the Rebbe says Ufaratzta is part of every Yid\'s avodas Hashem, and the bochurim shout "Ufaratzta"',
    'new:rebbe-chanukah': 'Chanukah 5728, the first Mivtza Chanukah: chassidim light Chanukah candles with the soldiers wounded in the Six-Day War, at Assaf HaRofeh',
    'new:rebbe-white-house': 'Chanukah 5740: Mivtza Chanukah reaches the White House. A public menorah is lit across from it, with President Carter',
    'new:rebbe-parades': 'At the Rebbe\'s call, Lag BaOmer parades are held around the world',
    'new:rebbe-sefer-torah': 'Yud-Aleph Nissan 5741: the Rebbe starts the Sefer Torah of Jewish children, a letter for every child',
    'new:rebbe-tzivos': 'The Rebbe founds Tzivos Hashem',
    'new:rebbe-28nissan': 'Chof-Ches Nissan: "טוט אלץ וואס איר קענט". The Rebbe gives over to every one of us the shlichus of bringing Moshiach',
    'new:shlichus-garelik': dict(en='Reb Gershon Mendel Garelik goes to Milan', steps=[
        dict(text='Shabbos Vayeitzei, Yud Kislev: the Rebbe says that the atzmus of the Rebbe is taken by those who go on his shlichus, and specifically to a faraway place',
             place='770 איסטרן פארקוויי', date='1958-11-22', heb='י\' כסלו תשי"ט'),
        dict(text='Yud-Aleph Kislev: Reb Gershon Mendel Garelik leaves for Milan, and the Rebbe himself comes out to see him off',
             place='770 איסטרן פארקוויי', to='מילאנו', date='1958-11-23', heb='י"א כסלו תשי"ט')]),
    'new:shlichus-cunin': 'The Rebbe sends Reb Shlomo Cunin to California, "to conquer all of California"',
    'new:shlichus-ucla': 'The first Chabad House opens, by UCLA. When Reb Shlomo Cunin gives the Rebbe the key, the Rebbe says it is to be the model for the whole world',
    'new:shlichus-eretz5736': dict(en='The shluchim to Eretz Yisroel of 5736', steps=[
        dict(text='Yud Shevat 5736: the Rebbe farbrengs with the 22 shluchim he is sending to Eretz Yisroel', place='770 איסטרן פארקוויי',
             date='1976-01-12', heb='י\' שבט תשל"ו'),
        dict(text='Yud-Aleph Shevat: they leave, eleven to Yerushalayim', place='770 איסטרן פארקוויי', to='ירושלים', date='1976-01-13', heb='י"א שבט תשל"ו'),
        dict(text='and eleven to Tzfas', place='770 איסטרן פארקוויי', to='צפת', date='1976-01-13', heb='י"א שבט תשל"ו')]),
    'new:shlichus-kinus': '5748, the year of Hakhel: the Kinus HaShluchim becomes worldwide, with shluchim from all over the world in 770',
    'new:rebbe-rebbetzin': 'Chof-Beis Shevat: histalkus of Rebbetzin Chaya Mushka',
    'new:rebbe-gimmel-tammuz': 'Gimmel Tammuz: histalkus of the Rebbe',
}
for s_ in S:
    v = VOICE[s_['id']]
    s_['en'], s_['detail'] = (v, None) if isinstance(v, str) else (v['en'], None)
    if isinstance(v, dict) and v.get('steps'):
        s_['steps'] = v['steps']
missing = [s_['id'] for s_ in S if s_['id'] not in VOICE]
assert not missing, missing
def _when(s_):   # a year alone sorts mid-year, a month alone mid-month, unless `sort` says otherwise
    d = s_.get('sort') or s_['date']
    return d + ('-07-01' if len(d) == 4 else '-15' if len(d) == 7 else '')


# The video is one timeline by date across all the Rebbeim (owner, Dec 11: "his birth should be during the alter rebbes
# life"): a Rebbe's birth and wedding play inside his father's years, not after his predecessor's histalkus.
for i, s_ in enumerate(sorted(S, key=_when), 1):
    s_['order'] = i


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
        r.update(captionDetail=s.get('detail'), script=s['order'], captionHeb=s['heb'], captionSource=s['src'],
                 captionQuote=s['quote'], captionPid=s['pid'])
        # a moment told in steps shows only its steps on screen, one after another; the one-line summary is kept as
        # `captionLabel`, a name for the moment in the data, never shown (owner, Dec 11: "Shouldn't it just be the
        # separate thing?")
        if s.get('steps'):
            r.pop('caption', None)
            r['captionLabel'] = s['en']
        else:
            r.pop('captionLabel', None)
            r['caption'] = s['en']
        if s.get('role'):
            r['captionRole'] = s['role']
        if s.get('note'):
            r['captionNote'] = s['note']
        if s.get('type'):
            r['typeGiven'] = s['type']
        r.pop('captionSteps', None)
        if s.get('steps'):
            r['captionSteps'] = [dict(st) for st in s['steps']]
    return recs
