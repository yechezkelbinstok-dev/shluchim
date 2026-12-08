import json
from urllib.parse import quote

FY = json.load(open('data/founding-years.json'))['centers']
L = {r['id']: r for r in json.load(open('work/founding-years/france/list.json'))}
SH = 'france'
F = "(read Dec 8 through Firecrawl, the quote checked on the page)"


def cp(title):
    return 'https://chabadpedia.co.il/wiki/' + quote(title.replace(' ', '_'), safe='_()')


CP = "Chabadpedia (the Chabad wiki encyclopedia), the article on "


def e(i, year, how, source, conf, note, people=None, **kw):
    r = L[i]
    old = FY.get(i)
    if old and old.get('note'):
        note = note + f" Was {old.get('year') or 'no year'} {old.get('confidence')}. Earlier note: " + old['note']
    d = {'name': r['name'], 'city': r['city'], 'shetach': SH, 'year': year, 'how': how, 'source': source,
         'confidence': conf, 'note': note}
    d.update(kw)
    d['people'] = people or (old or {}).get('people') or []
    return i, d


def listed(day):
    y, m, dd = day.split('-')
    mon = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[int(m) - 1]
    return f"Its chabad.org listing went up on {mon} {int(dd)} {y} (chabad.org's own record), so it existed by then."


FIRST = ("Its chabad.org listing is in the first online directory (listings published July 22 2004), so it existed by "
         "then.")
BY2004 = (" By-2004 category (owner, Dec 8: \"the by 2004 should be its own category ... of basically that situation\"; "
          "\"by 2004 for the listing situation is never, ever ... considered enough to be finalized ... It's not even "
          "low\"): the only bound is that chabad.org listed it in 2004 (its first online directory went up July 22 2004), "
          "so it is kept apart, with no year, until a real source turns up.")


def by2004(i, note):
    return e(i, None, 'range', f'https://www.chabad.org/jewish-centers/{i}', 'by2004',
             'No start year found. ' + note + ' ' + FIRST + BY2004, by=2004)


def rng(i, source, note, people=None, **kw):
    return e(i, None, 'range', source, 'range', 'No start year found. ' + note, people, **kw)


def fallback(i, note=''):
    day = L[i]['listed']
    n = ((note + ' ') if note else '') + listed(day) + (
        " Fallback category (owner, Nov 15: \"the fallback is meant to be only applied once the research is done and we "
        "haven't found anything ... for now they should be in their seperate category of being from the chabad.org "
        "fallback\"): no source found for its start yet, so no year; the date its chabad.org listing went up is kept in "
        f"'listed' ({day}), for when the research is finished.")
    return e(i, None, 'listing', f'https://www.chabad.org/jewish-centers/{i}', 'fallback', n, listed=day)


U_BITTON = cp('יעקב ביטון')
U_MATUSOF_C = cp('יהודה לייב מטוסוב')
U_MIMOUN = cp('דוד מימון')
U_LMIMOUN = cp('לוי יצחק מימון')
U_MERGUI = cp('בנימין מרגי')
U_TOUBOUL = cp('מסעוד טובול')
U_MAROZOV = cp('אלחנן דב מרוזוב (פריז)')
U_MAZIMOV = cp('מנחם מענדל אזימוב')
U_AMAR = cp('יוסף יצחק עמאר')
U_MATUSOF_T = cp('יוסף יצחק מטוסוב')
U_PEVZNER = cp('יוסף יצחק פבזנר (צרפת)')
U_PINSON = cp('יוסף יצחק פינסון')
U_SAZIMOV = cp('שמואל אזימוב')
U_LUBECKI = cp('שמואל לובעצקי')

TOULOUSE = (f"{CP}Rabbi Yosef Yitzchak Matusof {F}, who came to Toulouse in Nissan 5735 (spring 1975) and runs Jeunesse "
            "Lubavitch - Beth Habad Toulouse (117851, dated 1975).")

B = dict([
    # --- a year from a dated statement ---
    e('117843', 1977, 'stated', U_MERGUI, 'medium',
      f"{CP}Rabbi Binyomin Mergui {F}: after his match in Tammuz 5736 he settled at the Place des Fêtes (Paris 19); "
      "'בתשרי תשל\"ח נסע לרבי וביקש ברכה להקמת בית הכנסת ובית חב\"ד, ובברכת הרבי הקים בחודש חשוון את בית הכנסת' (in "
      "Tishrei 5738 he went to the Rebbe and asked a blessing to set up the synagogue and Chabad house, and with the "
      "Rebbe's blessing he set up the synagogue in the month of Cheshvan), i.e. Cheshvan 5738, October-November 1977. "
      + FIRST + " MEDIUM (one secondary source, a wiki biography, with a month).",
      [{'name': 'Rabbi Binyomin Mergui', 'role': 'founder', 'from': '1977'}], hebrewYear=5738, season='fall'),
    e('117849', 1985, 'stated', U_BITTON, 'medium',
      f"{CP}Rabbi Yaakov Bitton {F}: 'וב ל\"ג בעומר תשמ\"ה החל לפעול כשליח הרבי בסרסל שבפרברי פאריז, למסד את הפעילות "
      "שהחל במקום השליח הרב שמואל אזימוב' (on Lag BaOmer 5745 he began working as the Rebbe's emissary in Sarcelles, in "
      "the Paris suburbs, to put on a firm footing the activity that the emissary Rabbi Shmuel Azimov had begun there), "
      "i.e. 9 May 1985; some activity by Rabbi Azimov came before, with no date. " + FIRST +
      " MEDIUM (one secondary source, a wiki biography, with a day).",
      [{'name': 'Rabbi Yaakov Bitton', 'role': 'founder', 'from': '1985'}], hebrewYear=5745, date='1985-05'),
    e('117832', 1989, 'stated', U_MATUSOF_C, 'medium',
      f"{CP}Rabbi Yehuda Leib Matusof {F}: 'בשנת תשמ\"ט עבר בהוראת הרבי לעיר קאן והקים בית חב\"ד מפואר ובית ספר' (in "
      "5749 he moved to Cannes on the Rebbe's instruction and set up a splendid Chabad house and a school); 5749 is "
      "Sept 1988 to Sept 1989. " + FIRST + " MEDIUM (one secondary source, a wiki biography).",
      [{'name': 'Rabbi Yehuda Leib Matusof', 'role': 'founder', 'from': '1989'}], hebrewYear=5749),
    e('117990', 1992, 'stated', U_MIMOUN, 'medium',
      f"{CP}Rabbi David Mimoun {F}: 'בשנת תשנ\"ב יצא בשליחותו של הרבי עצמו לעיר מונרוז'' (in 5752 he went out on the "
      "Rebbe's own mission to the town of Montrouge); before that he was in Strasbourg from 5748. 5752 is Sept 1991 to "
      "Sept 1992. " + FIRST + " MEDIUM (one secondary source, a wiki biography).",
      [{'name': 'Rabbi David Mimoun', 'role': 'founder', 'from': '1992'}], hebrewYear=5752),
    e('118360', 1993, 'stated', U_MAZIMOV, 'low',
      f"{CP}Rabbi Menachem Mendel Azimov {F}: 'בשנת תשנ\"ג נישא ... ומייד לאחר מכן יצא לפעול בשליחות הרבי והצטרף "
      "לשלוחי הרבי בפריז ברובע ה-16' (in 5753 he married ... and right after went out on the Rebbe's mission and "
      "joined the Rebbe's emissaries in Paris in the 16th arrondissement). 'Joined' may mean the 16th already had "
      "emissaries, so this dates him, not surely the house. " + FIRST + " LOW (one secondary source, and it is not "
      "clear the house began with him).",
      [{'name': 'Rabbi Mendel Azimov', 'role': 'director', 'from': '1993'}], hebrewYear=5753),
    e('120226', 1995, 'stated', U_MATUSOF_T, 'medium',
      f"{TOULOUSE} It says: 'בשנת תשנ\"ה הקים חתנו קעמפ לבנים שנקרא ... \"פרדס ממ\"ש\"' (in 5755 his son-in-law set up a "
      "boys' camp called ... 'Pardess Mamash'); a summer camp of 5755 is summer 1995. " + FIRST +
      " MEDIUM (one secondary source, a wiki biography).", hebrewYear=5755, season='summer'),
    e('117839', 1979, 'anniversary', 'https://collive.com/french-award-chabad-chaplain/', 'medium',
      f"COLlive, 18 Oct 2009 {F}, on the award to Rabbi Yosef Yitzchak Labkowski: 'Labkowski and his wife arrived 30 "
      "years ago to the 2nd most populous French city', so about 1979. " + FIRST + " MEDIUM (counted back from a "
      "report).", [{'name': 'Rabbi Yosef Y. Labkowski', 'role': 'founder', 'from': '1979'}]),
    # --- bounded by dated sources ---
    rng('117836', 'https://hassidout.org/en-images-il-y-a-40-ans-le-beth-habad-de-grenoble-alpes-dirige-par-le-rav-yhia-lahiany-et-son-epouse/',
        f"hassidout.org (French Chabad news), 20 July 2018 {F}: 'EN IMAGES. Il y a 40 ans, le \"Beth Habad de Grenoble & "
        "Alpes\" dirigé par le Rav Yhia Lahiany et son épouse' (photos of the Beth Habad 40 years ago), so it was running "
        "by about 1978. Chabad.org News, July 2025 "
        "(https://www.chabad.org/news/article_cdo/aid/6971031/jewish/Remaining-Grateful-in-Grenoble-Even-After-Antisemitic-Firebomb-Destroyed-Rabbis-Home.htm) "
        f"{F}: 'Rabbi Yichya and Batsheva Lahiany—Chabad-Lubavitch emissaries in Grenoble, France, for more than 40 "
        "years'. No start year. " + FIRST,
        [{'name': 'Rabbi Yhia Lahiany', 'role': 'founder'}, {'name': 'Batsheva Lahiany', 'role': 'founder'}], by=1978),
    rng('117850', 'https://www.charidy.com/Jls2025/Simhachalom',
        f"Its Charidy campaign of Sept 2025 {F}: 'Depuis plus de 40 ans, la Jeunesse Loubavitch Strasbourg et ses "
        "structures éducatives portent haut la flamme de la transmission juive.' (for more than 40 years), so by about "
        "1985. Chabadpedia's article on Rabbi David Mimoun has him in Strasbourg from 5748 (1987-88). " + FIRST, by=1985),
    rng('117835', 'https://beth-menahem.fr/',
        f"Its own site (2026, enrolment for 2026-2027 open) {F}: 'Fondée il y a plus de 40 ans par le Dr Daniel Danan et "
        "Mme Betty Danan, sous l'impulsion du Rav Azimov du Beth Loubavitch, Chalia'h du Rabbi de Fontenay-sous-Bois, "
        "notre école n'a cessé de grandir.' (founded more than 40 years ago), so by about 1986. " + FIRST,
        [{'name': 'Dr. Daniel Danan', 'role': 'founder'}, {'name': 'Betty Danan', 'role': 'founder'}], by=1986),
    rng('117837', 'https://hassidout.org/il-y-a-23-ans-interview-televise-du-rav-elie-dahan-chaliah-a-lille-a-loccasion-de-hanouccah/',
        f"hassidout.org, 1 Jan 2012 {F}: 'Il y a 23 ans, interview télévisé du Rav Elie Dahan, Chalia'h à Lille, à "
        "l'occasion de ‘Hanouka' (a TV interview 23 years before, at Chanukah), so Rabbi Dahan was the emissary in Lille "
        "by about Chanukah 1988; the post is only the videos, with no start year. " + FIRST,
        [{'name': 'Rabbi Eliahou Dahan', 'role': 'director'}], by=1989),
    rng('118983', U_TOUBOUL,
        f"{CP}Rabbi Messod Touboul {F}: 'בשלהי שנות המ\"מים מונה על ידי הרב אזימוב לנהל את מוסדות החינוך המרכזיים "
        "לבנות בפריז – סמינר \"בית חנה\" ובית הספר \"בית חיה מושקא\"' (at the end of the 5740s he was named by Rabbi "
        "Azimov to run the main girls' schools in Paris, the Beth Chana seminary and the Beth Haya Mouchka school), so the "
        f"school was running by about 1989. {CP}Rabbi Binyomin Mergui {F}: 'בשנת תש\"ס נקבע מקומו של בית הספר בבניין "
        "\"בית חיה מושקא\" ברובע ה-19' (in 5760, 1999-2000, the school was settled in the Beth Haya Mouchka building in "
        "the 19th). " + FIRST, [{'name': 'Rabbi Messod Touboul', 'role': 'director', 'from': 'late 1980s', 'until': '2020'}],
        by=1989),
    rng('119001', U_MATUSOF_T,
        f"{TOULOUSE} It says: 'בשנים תשמ\"ג, תשד\"מ ... הרב מטוסוב הקים מחנה קיץ לבנות ובשנת תשמ\"ה ... בחר הרבי ... "
        "\"פרדס חנה\"' (in 5743 and 5744 Rabbi Matusof set up a girls' summer camp, and in 5745 the Rebbe chose the "
        "name 'Pardess Hanna'), so the first camp was in summer 1983 or 1984. " + FIRST, after=1983, by=1984),
    rng('119000', U_MATUSOF_T,
        f"{TOULOUSE} It says only 'בהמשך הקים את בית הספר לבנות \"גן רש\"י\"' (later he set up the girls' school 'Gan "
        "Rashi'), with no year, so not before 1975. " + FIRST, after=1975, by=2004),
    rng('118966', U_MATUSOF_C,
        f"{CP}Rabbi Yehuda Leib Matusof {F}: 'בשנת תשמ\"ט עבר בהוראת הרבי לעיר קאן והקים בית חב\"ד מפואר ובית ספר' (in "
        "5749, from Sept 1988, he moved to Cannes and set up a Chabad house and a school), with no year for the school, "
        "so not before 1988; 'בתשס\"ה הקימו בניין גדול לבית הספר בקאן' (in 5765 they put up a large building for the "
        "school) dates only the building. " + FIRST, after=1988, by=2004),
    rng('118665', U_MAROZOV,
        f"{CP}Rabbi Elchonon Dov Marosow {F}: married in 5755 (1994-95); 'לאחר חתונתו קבע את מושבו בפריז ... הוא מונה "
        "לשליח הרבי ברובע ה-5' (after his wedding he settled in Paris ... he was made the Rebbe's emissary in the 5th), "
        "with no year, so not before 1994. " + FIRST,
        [{'name': 'Rabbi Elchonon Marasow', 'role': 'director'}], after=1994, by=2004),
    rng('119266', U_PEVZNER,
        f"{CP}Rabbi Yosef Yitzchak Pevzner (France) {F}: 'בשנת תשמ\"א נשלח לפריז ... והקים בעיר את \"קריית החינוך "
        "סיני\" הכוללת את הקמפוסים \"סיני-ליובאוויטש\", \"היכל מנחם\" ו\"כיטוב\"' (in 5741 he was sent to Paris and set "
        "up the Sinai education complex, with the Sinai-Loubavitch, Heikhal Menahem and Kitov campuses), with no year "
        "for Heikhal Menahem, so not before 1980. " + FIRST, after=1980, by=2004),
    rng('119267', U_PEVZNER,
        f"{CP}Rabbi Yosef Yitzchak Pevzner (France) {F}: 'בשנת תשמ\"א נשלח לפריז ... והקים בעיר את \"קריית החינוך "
        "סיני\" הכוללת את הקמפוסים \"סיני-ליובאוויטש\", \"היכל מנחם\" ו\"כיטוב\"' (in 5741 he was sent to Paris and set "
        "up the Sinai education complex, with the Sinai-Loubavitch, Heikhal Menahem and Kitov campuses), with no year "
        "for Heikhal Menahem, so not before 1980. " + FIRST,
        [{'name': 'Rabbi Yoseph Y. Pevzner', 'role': 'founder'}], after=1980, by=2004),
    rng('118976', U_PINSON,
        f"{CP}Rabbi Yosef Yitzchak Pinson {F}: 'בפורים קטן תשל\"ו ... נסע לשליחות לניס' (on Purim Katan 5736, Feb "
        "1976, he went to Nice) and 'בית ספר \"כרם מנחם\" נפתח עם חמישה ילדים במרתף' (the Kerem Menahem school opened "
        "with five children in a basement), with no year for the school, so not before 1976. " + FIRST,
        [{'name': 'Rabbi Yossef Yitschok Pinson', 'role': 'founder'}], after=1976, by=2004),
    rng('1182673', U_AMAR,
        f"{CP}Rabbi Yosef Yitzchak Amar {F}: 'בשנת תשס\"ב יצא לפעול בשליחות הרבי והתיישב בעיר פונטו קומבו' (in 5762, "
        "2001-02, he went out on the Rebbe's mission and settled in Pontault-Combault) and 'הקים מקווה טהרה מפואר' (he "
        "built a splendid mikveh), with no year for the mikveh, so not before 2001. " + listed('2010-04-15'),
        [{'name': 'Rabbi Yosef Yitzchok Amar', 'role': 'founder'}], after=2001, by=2010, listed='2010-04-15'),
    # --- in the first online directory, nothing else ---
    by2004('118268', f"The synagogue of the Beth Haya Mouchka school complex in the 19th (118983, which was running by "
                     f"about 1989); no year of its own."),
    by2004('118269', f"The kindergarten of the Beth Haya Mouchka complex; {CP}Rabbi Shmuel Azimov {F} lists 'גן פרדס "
                     "חנה' among the institutions he founded, with no year."),
    by2004('118981', "The crèche of the Beth Haya Mouchka complex (118983, running by about 1989); no year of its own."),
    by2004('118982', "The mikveh of Beth Loubavitch Flandre (117845); no year of its own."),
    by2004('118977', "The mikveh of Beth Loubavitch Place des Fêtes (117843, whose synagogue opened in Cheshvan 5738, "
                     "1977); no year of its own."),
    by2004('118996', "The crèche of Beth Habad Loubavitch Sarcelles (117849, from Lag BaOmer 5745, 1985); no year of "
                     "its own."),
    by2004('118969', "The nursery of Beth Menahem, Fontenay-sous-Bois (117835, founded by about 1986); no year of its "
                     "own."),
    by2004('119284', "The kindergarten of Habad Loubavitch of Nice Côte d'Azur (117841, 1976); no year of its own."),
    by2004('118979', f"The Loubavitch boys' school in Paris; {CP}Rabbi Shmuel Azimov {F} lists a boys' school among the "
                     "institutions he founded, with no year."),
    by2004('118965', "The heder of the Brunoy yeshiva (117831); no year of its own."),
    by2004('119216', "The boys' primary school of Beth Rivkah, Yerres (117956); no year of its own."),
    by2004('118221', "Social services in Paris (Rabbi Yaakov and Sarah Amar)."),
    by2004('119818', f"Beth Loubavitch of the 4th arrondissement, Paris, with Rabbi Shmuel Azimov first among its staff. "
                     f"{CP}Rabbi Shmuel Azimov {F}: he was sent to Paris on 2 Iyar 5728 (1968) to run Tzeirei Agudas "
                     "Chabad there; that dates the Paris headquarters (330228), not this house."),
    by2004('117833', "Choisy-le-Roi (Rabbi Messod Bensoussan)."),
    by2004('117840', "Montpellier (Rabbi Peretz Partouche); its own site did not load."),
    by2004('117844', "Paris 20th (Rabbi Nissim Berdah)."),
    by2004('117954', "Massy (Rabbi David Cohen)."),
    by2004('118361', "Paris 13th (Rabbi Meir Lachkar)."),
    by2004('119262', "Paris 13th (Rabbi Elie Assouline)."),
    by2004('118463', "Épinay-sur-Seine and Enghien (Rabbi Yossef Abrahami)."),
    by2004('118466', "Paris 18th (Rabbi Schmuel Touboul)."),
    by2004('118468', "Paris 1st (Rabbi Levi Itshak Asseraf)."),
    by2004('118968', "Écully, by Lyon (Rabbi Levy Yitzchok Gurewitz, a son of Rabbi Shmuel Gurevitch of Lyon, who came "
                     "in 5736)."),
    by2004('118970', "Les Lilas (Rabbi Moshe Sarfati)."),
    by2004('119817', "Noisy-le-Grand (Rabbi David Benchetrit)."),
    # --- later listings, nothing found yet ---
    fallback('464530', "CrownHeights.info, 9 Nov 2011, from Chabad.org (https://crownheights.info/shlichus/38897/"
                       "welcoming-frances-very-first-chabad-on-campus/, read Dec 8, plain fetch): Rabbi Levi Mimoun "
                       "'first came with a friend for Chanukah four years ago' (Chanukah 2007, after this listing went "
                       "up) and 'They were very happy that we came back'; the center the report is about is the campus "
                       f"house of 2011 (1564999). {CP}Rabbi Levi Yitzchak Mimoun {F} (an article with no sources) has "
                       "him coming after his marriage in 5769 (2008-09). So this listing is older than the Mimouns' "
                       "time, and no start was found for it."),
    e('1564999', 2011, 'news', 'https://crownheights.info/shlichus/38897/welcoming-frances-very-first-chabad-on-campus/',
      'high',
      "CrownHeights.info, 9 Nov 2011, 'Welcoming France's Very First Chabad on Campus' (by Karen Schwartz, Chabad.org; "
      "read Dec 8, plain fetch, the quote checked on the page): 'The new center, which Chabad-Lubavitch Rabbi Levi and "
      "Bracha Mimoun opened just four months ago in the southern Paris suburb of Sceaux, is enticing Jewish families to "
      "move into the area's university community.' So about July 2011; the Mimouns 'focus on four area universities'. "
      + listed('2011-07-11') + " HIGH (a report of the time, four months after the opening; the listing went up the "
      f"same month). {CP}Rabbi Levi Yitzchak Mimoun {F} puts the start of his campus work in 5775 (2014-15), which this "
      "report contradicts. (A 2013 association in France's register was noted on Dec 7.)",
      [{'name': 'Rabbi Levi Mimoun', 'role': 'founder', 'from': '2011'},
       {'name': 'Bracha Mimoun', 'role': 'founder', 'from': '2011'}], date='2011-07'),
    fallback('6895262', f"The mikveh of Beth Loubavitch Rouen (431635); {CP}Rabbi Shmuel Lubecki {F}: he went to Rouen "
                        "in Menachem Av 5766 (2006), no year for the mikveh."),
    fallback('627546', "A nursery of Beth Menahem, Fontenay-sous-Bois (117835, by about 1986)."),
    fallback('627550', "A kindergarten of Beth Menahem, Fontenay-sous-Bois (117835, by about 1986)."),
    fallback('7008948', "The school of Beth Loubavitch Montrouge (117990, 1992)."),
] + [fallback(i) for i in [
    '289992', '334144', '359459', '405638', '405367', '405383', '430314', '430323', '430337', '430344', '430347',
    '430349', '430353', '430360', '430608', '431265', '431269', '431274', '588950', '589508', '1017875', '1073844',
    '1076143', '1076162', '1129156', '1195621', '1196977', '1221153', '1237652', '1332991', '1455634', '1574050',
    '1610326', '1848628', '1952181', '2435282', '2675205', '2977142', '3103889', '3329666', '3409050', '3818901',
    '4092831', '4249078', '4535197', '4410802', '4551757', '4080686', '5715255', '5776866', '6518150', '6637583',
    '6519411', '6624425', '6755051', '7086672', '6490532', '7025746', '6965349', '7224714', '6765818', '7388818',
    '7464475']])

und = [i for i, r in L.items() if not i.startswith('extra') and i not in FY]
missing = sorted(set(und) - set(B))
extra = sorted(set(B) - set(und))
print(len(B), 'entries; undated without an entry:', missing, '; entries for ids that already had one:', extra)
from collections import Counter
print(Counter(v['confidence'] for v in B.values()))
json.dump(B, open('work/founding-years/batches/fr-01.json', 'w'), ensure_ascii=False, indent=1)
