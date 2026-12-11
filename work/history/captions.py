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

TANYA, KFAR, TEF, TT18, VAAD, ARR1, ARR2, ARR6, CHAD, MINSK, SHCH, ROST, NESI3 = (C + urllib.parse.quote(x) for x in (
    'ספר_התניא', 'כפר_חב"ד', 'מבצע_תפילין', 'ישיבת_תומכי_תמימים', 'ועידת_הרבנים_תר"ג', 'מאסר_וגאולת_אדמו"ר_הזקן',
    'מאסר_וגאולת_אדמו"ר_האמצעי', 'מאסר_וגאולת_הרבי_הריי"צ', 'חדרים_(אדמו"ר_הזקן)', 'ויכוח_מינסק', 'שצעדרין',
    'המסע_לרוסטוב_(תרע"ו)', 'קבלת_הנשיאות_של_אדמו"ר_הצמח_צדק'))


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
    c('cpd-tt-petersburg-1843', 'per023', '1843-06', 'סיון תר"ג', None, "In Petersburg, the Tzemach Tzedek fights the government's plan to reform Judaism",
      "The government's rabbinical commission was to sign changes to Jewish law and education and ban Chassidus. He refuses, is arrested 22 times, and the government drops the reforms.",
      VAAD, 'ניסו המשכילים בשיתוף פעולה עם הממשלה הרוסית להכריח את הרבנים לחתום ... איסור מוחלט על לימוד חסידות ... הצמח צדק נעצר עשרים ושתיים '
      'פעמים ... שר הפנים נסוג מכל הצעותיו', note='the commission met from after Shavuos to Elul 5603'),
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
    c('vey-route-eretz', 'per001', '1929-08-08', 'ב\' מנחם אב תרפ"ט', 'ירושלים', 'The Frierdiker Rebbe visits the Holy Land',
      'Jerusalem, Hebron, Safed, Meron and Tel Aviv. Days after he leaves, the riots of 5689 end the Chabad community in Hebron.',
      VEY + ': route eretz, event e4997', 'המסע לארץ ישראל; באונייה: הידיעה על הפרעות; טבח חברון: קץ קהילת חב"ד בחברון',
      note="the route's date is the arrival; it leaves Riga on 1929-07-30"),
    c('vey-route-usa1929', 'per001', '1929-09-17', 'י"ב אלול תרפ"ט', 'ניו יורק', 'The Frierdiker Rebbe visits America for ten months',
      'New York, Philadelphia, Baltimore, Chicago, Washington: everywhere he raises help for the Jews of Russia.', RYZ + '; ' + VEY + ': route usa1929',
      'עורר אותם על מצבם של יהודי רוסיה ... הביקור הסתיים בכ"א תמוז תר"צ'),
    c('new:rayatz-poland', 'per001', '1933-08-22', 'ל\' מנחם אב תרצ"ג', 'ריגא → ווארשא', 'The Frierdiker Rebbe moves to Poland',
      'To Warsaw, then Otwock, home of the central Tomchei Tmimim yeshiva.', VEY + ': route poland', 'ההגעה לווארשא',
      title='הרבי הריי"צ עובר מריגא לווארשא', type='move'),
    c('vey-route-rescue', 'per001', '1939-12-14', 'ב\' טבת ת"ש', 'ווארשא', 'Trapped in besieged Warsaw, the Frierdiker Rebbe is rescued',
      "Chabad's people in America press the U.S. government; he is brought out through Berlin to Riga, and from there to New York.",
      RYZ + '; ' + VEY + ': route rescue', 'פעלו כל הזמן בניסיונות להבריח את אדמו"ר הריי"צ מתחומה של פולין. הם יצרו קשר עם אישים בממשל האמריקאי',
      note="dated at the departure from Warsaw (the route's stop 7)"),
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
    c('new:rebbe-morocco', 'per007', '1950', 'תש"י', 'מקנס', 'The first shluchim go to Morocco',
      'Rabbi Michoel Lipsker settles in Meknes and Rabbi Shlomo Matusof builds the Oholei Yosef Yitzchak school network across the country.', RBE,
      'עוד טרום קבלת הנשיאות, שלח הרבי שלוחים ראשונים למרוקו - הרב מיכאל ליפסקר והרב שלמה מטוסוב ... הרב מיכאל ליפסקר הקים מוסדות בעיר שליחותו מקנס',
      title='השלוחים הראשונים למרוקו', type='sending'),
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
    c('new:rebbe-gimmel-tammuz', 'per007', '1994-06-12', 'ג\' תמוז תשנ"ד', 'ניו יורק', 'Gimmel Tammuz', '3 Tammuz 5754.', RBE, 'בג\' בתמוז תשנ"ד',
      title='ג\' תמוז תשנ"ד', type='death', role='died'),
]
# How the captions read (owner, Dec 11: "I'm a bochur"): written for chassidim and bochurim, in the words they use.
# No glosses, no parentheses explaining Chabad terms, no "what Chabad means" lines; names and dates as they are said
# (the Alter Rebbe, the Maggid, the Gra, nesius, histalkus, maamar, Yud-Tes Kislev, Chevron, Tzfas, Teveria). A plainer
# version for outsiders may come later as its own field; this one is the bochurim's.
VOICE = {
    'vey-e4343': ('Shneur Zalman is born in Liozna to Reb Baruch and Rebbetzin Rivkah',
                  'Chai Elul 5505. In Mezhibuzh the Baal Shem Tov tells his talmidim a neshama chadasha has come down.'),
    'new:azr-lubavitch': ('At nine, the Alter Rebbe is sent to Lubavitch to learn by Reb Yissachar Ber',
                          'Two years later Reb Yissachar Ber tells Reb Baruch the boy no longer needs a melamed.'),
    'vey-e4362': ('The Alter Rebbe marries Rebbetzin Sterna, daughter of Reb Yehuda Leib Segal of Vitebsk',
                  'He gives away the whole nadan, 5,000 gold coins, to families who want to make a living working the land.'),
    'new:azr-mezritch': ('The Alter Rebbe goes to the Maggid in Mezritch',
                         '"In Vilna they teach how to learn, and that I know; in Mezritch they teach how to daven." He stays a year and a half.'),
    'vey-e4363': ('At 22, the Alter Rebbe becomes the Maggid of Liozna',
                  'Back in Vitebsk he spreads Chassidus, and his father-in-law turns against him.'),
    'vey-e4364': ('The Maggid charges the Alter Rebbe with writing a new Shulchan Aruch',
                  'As he gives him the task, the Maggid rises to his full height, puts his hands on his head and gives him Birchas Kohanim.'),
    'vey-e4365': ('The Alter Rebbe founds Chassidus Chabad', 'Within four years hundreds of yungeleit have joined him.'),
    'new:azr-maggid': ('Yud-Tes Kislev 5533: histalkus of the Maggid in Anipoli',
                       'His talmidim set up a vaad to lead the chassidim against the Misnagdim, with the Alter Rebbe at its head.'),
    'vey-e4368': ('The Alter Rebbe and Reb Menachem Mendel of Vitebsk go to Vilna to meet the Gra',
                  'The Gra shuts the door on them twice and leaves town until they are gone.'),
    'vey-e3927': ("The Alter Rebbe opens the Chadarim in Liozna",
                  "To get into Cheder Alef you need all of Shas, Midrash, Chakirah and Kabbalah."),
    'vey-e3929': ("In Horodok, the Maggid's talmidim make the Alter Rebbe nasi of the chassidim in Lita", None),
    'vey-e3934': ('The Alter Rebbe sets out for Eretz Yisroel with Reb Menachem Mendel of Vitebsk, and turns back at Mohilev',
                  'Reb Menachem Mendel goes on with 300 chassidim to Tzfas; at his word the Alter Rebbe returns to lead the chassidim in Russia.'),
    'vey-e4369': ('The great vikuach in Minsk',
                  "The cherem on the Maggid's talmidim is lifted for the debate; afterwards hundreds of yungeleit come over to Chassidus."),
    'new:azr-rebbe': ('The Alter Rebbe formally accepts the nesius',
                      'Reb Menachem Mendel of Vitebsk had written from Teveria insisting he become Rebbe; he is nistalek there on Rosh Chodesh Iyar 5548.'),
    'vey-e4371': ('The Tanya is printed in Slavita', 'Forged copies had been going around, so the Alter Rebbe has it printed.'),
    'vey-e4666': ('The Alter Rebbe is arrested',
                  'The Misnagdim denounce him to the Czar for treason, claiming he sends money to the Turks in Eretz Yisroel. '
                  'He is held in the Petropavlovsk fortress, in the cell for rebels against the crown.'),
    'vey-e3847': ('Yud-Tes Kislev: the Alter Rebbe is freed', "After 53 days, cleared by the Czar's ministers themselves."),
    'vey-e4373': ('The Alter Rebbe settles in Liadi',
                  'After a second arrest, Czar Alexander frees him for good. Prince Lubomirski invites him to Liadi, and he arrives with 5,000 chassidim.'),
    'vey-route-azr1812': ('The Alter Rebbe flees Liadi ahead of Napoleon', 'He has his house burned before the French arrive.'),
    'vey-e4205': ('Chof-Daled Teves: histalkus of the Alter Rebbe in Pena', 'He is buried in Haditch.'),
    'vey-e3896': ('The Mitteler Rebbe is born in Liozna', 'Tes Kislev 5534.'),
    'new:mit-lubavitch': ('The Mitteler Rebbe settles in Lubavitch',
                          'Three months on the road from Kremenchug, saying maamarim in every town; he arrives with thousands of chassidim. '
                          'Lubavitch stays the center for 102 years.'),
    'vey-e4930': ('The Mitteler Rebbe establishes the Chabad community in Chevron', 'It lasts until the pogrom of Tarpa"t.'),
    'vey-e4963': ('The Mitteler Rebbe is arrested and brought to Vitebsk',
                  "Simcha Kisin of Vitebsk informs that he pocketed the money raised for the Alter Rebbe's family and sends money to the Turks."),
    'vey-e4972': ('Yud Kislev: the Mitteler Rebbe is freed', 'He proves the letters behind the charges were forged.'),
    'vey-e3900': ('Tes Kislev: histalkus of the Mitteler Rebbe in Nezhin',
                  "His 54th birthday, at the end of a maamar, on the way back from the Alter Rebbe's ohel in Haditch."),
    'vey-e4570': ('The Tzemach Tzedek is born in Liozna',
                  "To Rebbetzin Devorah Leah, the Alter Rebbe's daughter, and Reb Shalom Shachna. He is named after Reb Menachem Mendel of Vitebsk."),
    'cpd-tt-wedding': ("The Tzemach Tzedek marries Rebbetzin Chaya Mushka, the Mitteler Rebbe's daughter, in Liadi",
                       'He is 14, and supports himself making wax seals rather than take money for learning.'),
    'cpd-tt-leadership': ('The Tzemach Tzedek accepts the nesius',
                          'After a year and a half of refusing, on condition chassidim not come to him for eitzos in gashmiyus.'),
    'cpd-tt-shchedrin': ('The Tzemach Tzedek founds Shchedrin',
                         'A farming colony for 300 Chabad families, on land he bought from Prince Shchedrinov.'),
    'cpd-tt-petersburg-1843': ('The Tzemach Tzedek at the rabbinical conference in Petersburg',
                               'The government and the Maskilim want the rabbonim to sign off on changing chinuch and banning Chassidus. '
                               'He refuses, is arrested 22 times, and the decree is dropped.'),
    'vey-e4446': ('Histalkus of the Tzemach Tzedek in Lubavitch',
                  'Three of his sons open courts of their own; the youngest, the Rebbe Maharash, continues in Lubavitch.'),
    'new:mhs-birth': ('The Rebbe Maharash is born in Lubavitch', 'Beis Iyar 5594, the seventh son of the Tzemach Tzedek.'),
    'cpd-mhs-leadership': ('The Rebbe Maharash takes over the nesius in Lubavitch',
                           'He keeps up his shtadlanus in Petersburg and abroad against the decrees on Russian Jewry.'),
    'vey-e3145': ('Histalkus of the Rebbe Maharash in Lubavitch', 'He is 48; the Rebbe Rashab is 21.'),
    'vey-e4445': ('The Rebbe Rashab is born in Lubavitch', 'Chof Cheshvan 5621.'),
    'new:rashab-wedding': ('The Rebbe Rashab marries Rebbetzin Shterna Sarah in Avrutch', None),
    'vey-e3189': ('The Rebbe Rashab fully accepts the nesius', "Rosh Hashanah 5654, eleven years after the Maharash's histalkus."),
    'vey-e1481': ('The Rebbe Rashab founds Tomchei Tmimim',
                  "Announced at the Frierdiker Rebbe's sheva brachos; the first 18 bochurim start two days later."),
    'vey-route-move1915': ('The Rebbe Rashab leaves Lubavitch', 'With the Germans approaching, after 102 years. He settles in Rostov.'),
    'new:rashab-passing': ('Beis Nissan: histalkus of the Rebbe Rashab in Rostov', '"Ich gei in himmel, di kesovim loz ich far aich."'),
    'new:rayatz-birth': ('The Frierdiker Rebbe is born in Lubavitch', "Yud-Beis Tammuz 5640, the Rebbe Rashab's only son."),
    'vey-e1438': ('The Frierdiker Rebbe marries Rebbetzin Nechama Dina',
                  'At the sheva brachos the Rebbe Rashab founds Tomchei Tmimim, and makes the Frierdiker Rebbe its menahel.'),
    'vey-e032': ('The Frierdiker Rebbe moves from Rostov to Leningrad',
                 'From there he runs the underground network of chadarim, yeshivos and mikvaos across Russia.'),
    'vey-e037': ('Tes-Vov Sivan: the Frierdiker Rebbe is arrested',
                 'Taken by the GPU for his fight for Yiddishkeit. In Spalerka he is sentenced to death; pressure from abroad commutes it.'),
    'vey-e039': ('Yud-Beis Tammuz: the Frierdiker Rebbe is freed',
                 'Death, then ten years in Solovki, then three years in Kostroma; on his birthday he is told he is free.'),
    'vey-e052': ('The Frierdiker Rebbe leaves Russia for Riga', 'Thousands of chassidim see him off at the station.'),
    'vey-route-eretz': ('The Frierdiker Rebbe visits Eretz Yisroel',
                        'Yerushalayim, Chevron, Tzfas, Meron, Tel Aviv. Days after he leaves, the pogrom in Chevron ends the community there.'),
    'vey-route-usa1929': ("The Frierdiker Rebbe's visit to America",
                          'Ten months, New York to Chicago and Washington, raising help for the Yidden of Russia.'),
    'new:rayatz-poland': ('The Frierdiker Rebbe moves to Poland', 'Warsaw, then Otwock, with the central Tomchei Tmimim.'),
    'vey-route-rescue': ('The Frierdiker Rebbe is rescued from Warsaw',
                         'Trapped under German bombardment; Agudas Chassidei Chabad in America gets the U.S. government involved, '
                         'and he is brought out through Berlin to Riga.'),
    'vey-e271': ('Tes Adar Sheni: the Frierdiker Rebbe arrives in New York',
                 'On the Drottningholm. Within days he opens Tomchei Tmimim in America.'),
    'new:rayatz-770': ('The Frierdiker Rebbe moves into 770', 'Yud-Tes Elul 5700.'),
    'new:rayatz-merkos': ("The Frierdiker Rebbe founds Merkos L'Inyonei Chinuch and Machne Israel",
                          'With the Rebbe at their head; Kehot follows a year later.'),
    'new:rayatz-kfar-chabad': ("Kfar Chabad is founded at the Frierdiker Rebbe's word", 'For the chassidim who got out of Russia after the war.'),
    'new:rayatz-passing': ('Yud Shevat: histalkus of the Frierdiker Rebbe', None),
    'vey-e3077': ('The Rebbe is born in Nikolaev', 'Yud-Alef Nissan 5662, to Reb Levi Yitzchak and Rebbetzin Chana.'),
    'new:rebbe-yekaterinoslav': ('The family moves to Yekaterinoslav', 'Reb Levi Yitzchak becomes its Rav.'),
    'vey-e091': ('The Rebbe marries Rebbetzin Chaya Mushka in Warsaw', 'Yud-Daled Kislev 5689, in the Tomchei Tmimim building.'),
    'new:rebbe-berlin': ('The Rebbe and Rebbetzin move to Berlin', "At the Frierdiker Rebbe's instruction, the Rebbe attends university."),
    'new:rebbe-paris': ('The Rebbe and Rebbetzin move to Paris', 'After Hitler comes to power.'),
    'new:rebbe-nyc': ('Chof-Ches Sivan: the Rebbe and Rebbetzin arrive in New York', 'Escaping France through Vichy, Nice, Marseille and Lisbon.'),
    'new:rebbe-morocco': ('The first shluchim arrive in Morocco',
                          'Rabbi Michoel Lipsker in Meknes; Rabbi Shlomo Matusof builds Oholei Yosef Yitzchak across the country.'),
    'new:rebbe-leadership': ('Yud Shevat 5711: the Rebbe accepts the nesius', 'With the maamar Basi Legani.'),
    'new:rebbe-tefillin': ('The Rebbe launches Mivtza Tefillin', 'Two days before the Six-Day War.'),
    'new:rebbe-nachlat': ('Nachalat Har Chabad is founded', 'For olim from Russia, in Kiryat Malachi.'),
    'new:rebbe-rebbetzin': ('Chof-Beis Shevat: histalkus of Rebbetzin Chaya Mushka', None),
    'new:rebbe-gimmel-tammuz': ('Gimmel Tammuz', None),
}
for s_ in S:
    if s_['id'] in VOICE:
        s_['en'], s_['detail'] = VOICE[s_['id']]
missing = [s_['id'] for s_ in S if s_['id'] not in VOICE]
assert not missing, missing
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
        r.update(caption=s['en'], captionDetail=s.get('detail'), script=s['order'], captionHeb=s['heb'], captionSource=s['src'],
                 captionQuote=s['quote'], captionPid=s['pid'])
        if s.get('role'):
            r['captionRole'] = s['role']
        if s.get('note'):
            r['captionNote'] = s['note']
        if s.get('type'):
            r['typeGiven'] = s['type']
    return recs
