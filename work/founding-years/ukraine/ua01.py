# Batch ua-01 (Dec 8): Ukraine (owner, Dec 8: "everywhere else, You're telling me it's at 61%? That's low as crap. We
# need to start research on some places"). The worklist is list.json: Ukraine's 114 chabad.org listings (Crimea and
# Donbas in the Russia shetach included). Every listing gets an entry.
#   python3 -I work/founding-years/ukraine/ua01.py  -> work/founding-years/batches/ua-01.json
import json
from collections import Counter
from urllib.parse import quote

FY = json.load(open('data/founding-years.json'))['centers']
LD = json.load(open('data/chabad-listing-dates.json'))
BAD = LD['unusable']
L = {r['id']: r for r in json.load(open('work/founding-years/ukraine/list.json'))}
F = "(read Dec 8 through Firecrawl, the quote checked on the page)"
P = "(read Dec 8, plain fetch, the quote checked on the page)"
E = "(read Dec 8 through Firecrawl; the quote was checked on the page when it was read)"


def cp(title):
    return 'https://chabadpedia.co.il/wiki/' + quote(title.replace(' ', '_'), safe='_()\'')


CP = "Chabadpedia (the Chabad wiki encyclopedia), the article on "


def ch(pid, slug):
    return f'https://crownheights.info/{slug}/{pid}/'


def cdo(aid):
    return f'https://www.chabad.org/news/article_cdo/aid/{aid}'


def e(i, year, how, source, conf, note, people=None, **kw):
    r = L[i]
    old = FY.get(i)
    if old and old.get('note'):
        note = note + f" Was {old.get('year') or 'no year'} {old.get('confidence')}. Earlier note: " + old['note']
    sh = r['shetach'] if r['shetach'] != '(none)' else None
    d = {'name': r['name'], 'city': r['city'], 'shetach': sh, 'year': year, 'how': how, 'source': source,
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


def by2004(i, note='', **kw):
    return e(i, None, 'range', f'https://www.chabad.org/jewish-centers/{i}', 'by2004',
             'No start year found. ' + ((note + ' ') if note else '') + FIRST + BY2004, by=2004, **kw)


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


def batch(i, note=''):
    day = L[i]['listed']
    n = (((note + ' ') if note else '') + f"Its chabad.org listing date ({day}) is an upload date, not an opening: "
         f"{BAD[i]['why']}. So it is never to be used as a year, not even at the end (owner, Dec 8: batch uploads in "
         "their own category). No other source found yet.")
    return e(i, None, 'listing', f'https://www.chabad.org/jewish-centers/{i}', 'batch', n, listed=day)


def auto(i, note=''):
    """No source: by2004 for the first directory, batch for an unusable listing date, else fallback."""
    if L[i]['listed'] == '2004-07-22':
        return by2004(i, note)
    if i in BAD:
        return batch(i, note)
    return fallback(i, note)


def who(name, role='founder', frm=None):
    d = {'name': name, 'role': role}
    if frm:
        d['from'] = str(frm)
    return d



def keep(i, add, **kw):
    """An existing entry kept as it is (year, source, confidence), with a note added."""
    d = dict(FY[i])
    d['note'] = d['note'] + ' ' + add
    d.update(kw)
    return i, d


def lech(no, page):
    return f'https://lechaim.ru/ARHIV/{no}/{page}.htm'


LN = "Lechaim (the Russian-language monthly of the FJC/FEOR), "
LP = "(read Dec 8, plain fetch of the archive page, the quote checked on the page)"
DJC = 'https://djc.com.ua/istoriya-synagogy__trashed/'
DJC_N = (f"The Dnipro Jewish Community's own site, its history page 'Історія синагоги' ({DJC}) {P}")
DJC_SCHOOL = 'https://djc.com.ua/dniprovsykyj-liczej-144-im-levi-iczhaka-sh/'
DJC_GIRLS = 'https://djc.com.ua/pansion-dlya-divchatok-bajt-lebanot/'
DJC_BOYS = 'https://djc.com.ua/pansion-dlya-hlopchykiv-bajt-lebanim/'
DJC_GAN = 'https://djc.com.ua/dytyachi-sadky-ta-yasla/'
DNI = cdo(3542426)
DNI_N = f"Chabad.org News, 29 Dec 2016 ({DNI}) {F}"
KAM = ("Rabbi Shmuel and Chana Kaminezki came to Dnipro (then Dnepropetrovsk) in the summer of 1990: " + DJC_N +
       ": 'справжній початок єврейського відродження в Дніпропетровську починається з приїздом у червні 1990 року "
       "посланця Любавицького Ребе рабина Шмуеля Камінецького і його дружини ребецн Хани' (the real start of the Jewish "
       "revival in Dnipropetrovsk begins with the arrival in June 1990 of the Lubavitcher Rebbe's emissary Rabbi Shmuel "
       f"Kaminezki and his wife Rebbetzin Chana); {DNI_N}: 'A year later, on July 12, 1990, the Kaminezkis settled in "
       f"that twilight zone'; {CP}Rabbi Shmuel Kaminezki ({cp('שמואל קמינצקי')}) {F}: 'בתמוז תש\"נ יצא בשליחות הרבי "
       "לעיר דנייפרו' (in Tammuz 5750 he went out on the Rebbe's mission to the city of Dnipro; Tammuz 5750 is June 24 "
       f"to July 23 1990); and {LN}Oct 2000 (no. 102, {lech(102, 'fede')}) {LP}: 'Когда десять лет назад в "
       "Днепропетровск приехал раввин Шмуэль Каминецкий' (when ten years ago Rabbi Shmuel Kaminezki came to "
       "Dnepropetrovsk). The site says June, chabad.org July 12; both are in Tammuz 5750, and the date kept is "
       "chabad.org's exact day.")
KAMP = [who('Rabbi Shmuel Kaminezki', 'founder', 1990), who('Chana Kaminezki', 'founder', 1990)]
KH = cdo(5414721)
KH_N = f"Chabad.org News, 23 Feb 2022 ({KH}) {F}"
MOSK = cp("משה מוסקוביץ'")
WOLFF_K = ("Rabbi Yosef Yitzchak Wolff's Kherson community (117987) is dated 1993 from his own answer to Shturem; "
           "CrownHeights.info, 3 Aug 2011, 'Kherson Votes Chabad Rabbi Among Most Influential' (" +
           ch(36679, 'chabad-news') + ") says 'Since his arrival in 1993, Rabbi Wolff has helped the community open a "
           "Jewish kindergarten, day school, high school'.")
GOTT = ch(711657, 'chabad-news')
VISH = cp('יצחק פנחס וישצקי')
STAM = cp('מאיר צבי סטמבלר (דנייפרו)')
GOPIN = cp('שלום דובער גופין')
WIL = ch(809916, 'chabad-news')
WIL_N = (f"CrownHeights.info, 22 Feb 2023, 'The Jews of Ukraine Mark One Year of War and Resolve' ({WIL}) {P}")
GLITZ = cp("מנחם מענדל גליצנשטיין (צ'רנוביץ')")
MARK = cp("יונתן בנימין מרקוביץ'")
ZHI = ("Chabad of Zhitomir (117995) is dated 1994, from Rabbi Shlomo Wilhelm's own words.")

B = dict([
    # ---------------- Dnipro ----------------
    e('117953', 1990, 'stated', DJC, 'high',
      KAM + " " + FIRST + " HIGH (the community's own site, with a report of the time, Lechaim 2000, agreeing).",
      KAMP, date='1990-07-12', hebrewYear=5750, hebrewDate='תמוז תש"נ'),
    e('119607', 1990, 'stated', DJC, 'high',
      "The Jewish community of Dnipro as it is now (the Golden Rose synagogue's community) dates its revival from the "
      "Kaminezkis' arrival. " + KAM + " " + FIRST + " HIGH (the community's own site).",
      KAMP, date='1990-07-12', hebrewYear=5750, hebrewDate='תמוז תש"נ'),
    e('119604', 1991, 'stated', DJC_SCHOOL, 'high',
      f"The Dnipro Jewish Community's own page on the school, 'Дніпровський ліцей №144 ім. Леві Іцхака Шнеєрсона' "
      f"({DJC_SCHOOL}) {P}: 'Школу було засновано 1991 року, коли рішенням міськвиконкому у вересні було організовано "
      "єврейські класи в середній школі №58' (the school was founded in 1991, when by a decision of the city executive "
      f"committee Jewish classes were set up in September in secondary school no. 58). {LN}Aug 2001 (no. 112, "
      f"{lech(112, 'fede')}) {LP}, on its first graduation: '10 лет назад и была создана в Днепропетровске школа' (ten "
      f"years ago the school was created in Dnepropetrovsk). {CP}Rabbi Shmuel Kaminezki {F}: 'שנה לאחר מכן פתח את "
      "בית הספר \"אור אבנר לוי יצחק\"' (a year later [after Tammuz 5750] he opened the Ohr Avner Levi Yitzchak school). "
      + FIRST + " HIGH (the community's own site, with the 2001 report agreeing).",
      [who('Rabbi Shmuel Kaminezki', 'founder', 1991)], date='1991-09'),
    e('118878', 1998, 'stated', DJC_GIRLS, 'high',
      f"The Dnipro Jewish Community's own page, 'Пансіон для дівчаток \"Байт леБанот\"' ({DJC_GIRLS}) {P}: 'Уперше "
      "пансіон відчинив свої двері 1998 року' (the boarding house first opened its doors in 1998). " + FIRST +
      " HIGH (the community's own site)."),
    e('534943', 2003, 'stated', DJC, 'high',
      f"{DJC_N}: 'Відкривається унікальний дитячий освітній центр \"Бейт Циндліхт\" (2003 р.)' (the unique children's "
      f"educational center Beit Tzindlicht opens, 2003); its kindergartens page ({DJC_GAN}) {P}: 'До 2003 року в "
      "єврейській громаді працював один повноцінний дитячий садок \"Ілана\" ... 2003 року було створено великий дитячий "
      "освітній центр' (until 2003 the community had one full kindergarten, Ilana ... in 2003 a large children's "
      "educational center was created). " + listed('2007-07-02') + " HIGH (the community's own site)."),
    e('2352717', 2012, 'stated', DJC, 'medium',
      f"{DJC_N}: 'У 2012 році відкривається найбільший у світі єврейський центр \"Менора\"' (in 2012 the world's "
      "largest Jewish center, Menorah, opens), and the page lists the museum among what the Menorah center houses. The "
      "museum 'Jewish Memory and Holocaust in Ukraine' is in the Menorah center, so it is dated with the center; the "
      "page does not give the museum's own opening. Its chabad.org listing went up Oct 11 2013 (in a batch, so that "
      "date is not used). MEDIUM (the year is the building's, not stated for the museum)."),
    e('119605', 1995, 'stated', STAM, 'medium',
      f"{CP}Rabbi Meir Tzvi Stambler ({STAM}) {F}: 'ייסד הרב סטמבלר בעיר בשנת תשנ\"ה את סמינר \"בית חנה\"' (Rabbi "
      "Stambler founded the Beit Chana seminary in the city in 5755). 5755 is Sept 1994 to Aug 1995. " + FIRST +
      " MEDIUM (one secondary source).", [who('Rabbi Meir Tzvi Stambler', 'founder', 1995)], hebrewYear=5755),
    e('249574', 1999, 'stated', STAM, 'medium',
      f"{CP}Rabbi Meir Tzvi Stambler {F}: 'בשנת תשנ\"ט הקים את איגוד הקהילות היהודיות של אוקראינה' (in 5759 he "
      "founded the Federation of Jewish Communities of Ukraine). 5759 is Sept 1998 to Sept 1999. Its chabad.org listing "
      "went up Jan 6 2005, in a batch (not used). MEDIUM (one secondary source).",
      [who('Rabbi Meir Tzvi Stambler', 'founder', 1999)], hebrewYear=5759),
    rng('118880', DJC_GAN,
        f"The Dnipro Jewish Community's kindergartens page ({DJC_GAN}) {P}: 'До 2003 року в єврейській громаді працював "
        "один повноцінний дитячий садок \"Ілана\"' (until 2003 the community had one full kindergarten, Ilana), so it "
        "was running before 2003; when it opened is not said. " + FIRST, by=2003),
    auto('118882', f"The Dnipro Jewish Community's page on the boys' boarding house ({DJC_BOYS}) {P} says 'За тридцять "
         "років існування' (in thirty years of existence), but the page carries no date, so no year can be taken from "
         "it. The girls' boarding house (118878) opened in 1998."),
    # ---------------- Kharkov ----------------
    e('117888', 1990, 'stated', KH, 'medium',
      f"{KH_N}: Rabbi Moshe Moskovitz leads 'the Kharkov Jewish Community that has since August 1990 developed into a "
      f"warm and vibrant center of Jewish life'. {CP}Rabbi Moshe Moskovitz ({MOSK}) {F}: 'הגיע עם משפחתו לחרקוב בחודש "
      "אלול תש\"נ, עוד בתקופת ברית המועצות' (he came with his family to Kharkov in Elul 5750, still in the Soviet "
      f"period; Elul 5750 is Aug 21 to Sept 19 1990). {DNI_N}: 'The three couples first arrived in the Soviet Union in "
      "the summer of 1990'. CrownHeights.info, 19 Mar 2012 (" + ch(42487, 'simcha-galleries') + ", " + P + "): "
      "'Ezras Achim ... was active in helping the Moskovitz family come as shluchim of the Rebbe to Kharkov in 1990', "
      "and 18 Jun 2012 (" + ch(44792, 'chabad-news') + "): 'Moskovitz was sent to Kharkov from Venezuela in 1990'. " +
      FIRST + " MEDIUM (several later sources agreeing; none from the time).",
      [who('Rabbi Moshe Moskovitz', 'founder', 1990)], date='1990-08', hebrewYear=5750, hebrewDate='אלול תש"נ'),
    e('249329', 1992, 'stated', KH, 'medium',
      f"{KH_N}: 'In February 1992, the Moskovitzes opened Kharkov's Ohr Avner Jewish Day School together with Grigory "
      f"Shochet'. {CP}Rabbi Moshe Moskovitz {F}: 'בחודש אדר א' תשנ\"ב ייסד בעיר בית ספר יהודי' (in Adar I 5752 he "
      "founded a Jewish school in the city; Adar I 5752 is Feb 5 to Mar 5 1992). Its chabad.org listing went up Jan 6 "
      "2005, in a batch (not used). MEDIUM (two later sources agreeing, to the month).",
      [who('Rabbi Moshe Moskovitz', 'founder', 1992), who('Grigory Shochet', 'co-founder', 1992)],
      date='1992-02', hebrewYear=5752, hebrewDate="אדר א' תשנ\"ב"),
    # ---------------- Zhitomir ----------------
    e('117995', 1994, 'stated', WIL, 'high',
      f"{WIL_N}: \"'When my wife, Esther, and I came to Zhitomir in 1994 it was a desert, spiritually and materially,' "
      "says Rabbi Shlomo Wilhelm, director of Chabad of Zhitomir\". CrownHeights.info, 3 Mar 2022 (" +
      ch(764814, 'chabad-news') + ") calls Zhitomir 'the city he's called home since 1994'. " +
      f"{CP}Rabbi Shlomo Wilhelm ({cp('שלמה וילהלם')}) {F}: 'יצא בשנת תשנ\"ד לפעול בשליחות הרבי בעיר ז'יטומיר' (in "
      "5754 he went out to work on the Rebbe's mission in Zhitomir). CrownHeights.info, 16 Mar 2012 (" +
      ch(42399, 'something-jewish') + ") has him newly arrived when the Vizhnitzer Rebbe visited in 1994. Other "
      "date: CrownHeights.info, 4 Mar 2014 (" + ch(427693, 'chabad-news') + ") quotes his wife that he 'has served as "
      "Zhitomer's chief rabbi and Chabad emissary since the end of 1995' (maybe his appointment as chief rabbi). " +
      FIRST + " HIGH (the founder's own words).",
      [who('Rabbi Shlomo Wilhelm', 'founder', 1994), who('Esther Wilhelm', 'founder', 1994)], hebrewYear=5754),
    e('157826', 2000, 'news', lech(102, 'fede'), 'medium',
      f"{LN}Oct 2000 (no. 102, {lech(102, 'fede')}) {LP}, on a delegation's tour: 'Делегаты переместились в Житомир. 20 "
      "сентября в этом городе была торжественно открыта еврейская школа-интернат для девочек. В ней будут одновременно "
      "учиться 150 еврейских девочек.' (the delegates moved on to Zhitomir; on September 20 a Jewish boarding school "
      "for girls was formally opened in this city, for 150 Jewish girls). Taken to be this girls' school, Machon Chaya "
      "Mushka; the report does not give its name. " + ZHI + " Its chabad.org listing went up Aug 2 2004 (late 2004, "
      "not used). MEDIUM (a report of the time, but the identity is inferred).", date='2000-09-20'),
    rng('6373086', WIL,
        f"{WIL_N}: the Wilhelms built 'the Alumim Center for the Advancement and Welfare of Jewish Children in Western "
        "Ukraine', and 'already on the war's first afternoon the children of Alumim and their caretakers were heading "
        "to a safer location', so it was running by Feb 24 2022. When it opened is not said. " + ZHI + " " +
        listed('2024-03-21'), by=2022, listed='2024-03-21'),
    # ---------------- Lugansk ----------------
    e('118455', 1999, 'news', lech(87, 'feor'), 'high',
      f"{LN}July 1999 (no. 87, {lech(87, 'feor')}) {LP}, its report of the emissaries' conference: 'Раввин Шолом "
      "Гопин, Луганск, Украина (несколько недель в городе)' (Rabbi Sholom Gopin, Lugansk, Ukraine (a few weeks in the "
      "city)). CrownHeights.info, 6 Jun 2014 (" + ch(440260, 'chabad-news') + ", " + P + ") calls him 'the city's lone "
      f"rabbi and Chabad emissary since 1999'. {CP}Rabbi Sholom Dovber Gopin ({GOPIN}) says he was the Rebbe's emissary "
      "in Lugansk. " + FIRST + " HIGH (a report of the time).",
      [who('Rabbi Sholom Dovber Gopin', 'founder', 1999), who('Chana Gopin', 'founder', 1999)]),
    e('249645', 2000, 'stated', GOPIN, 'medium',
      f"{CP}Rabbi Sholom Dovber Gopin ({GOPIN}) {F}: 'משנת תש\"ס החלו להוציא לאור ירחון \"עולם האישה היהודייה\" "
      "המיועד לנשים דוברות רוסית' (from 5760 they began publishing the monthly 'World of the Jewish Woman' for "
      "Russian-speaking women). 5760 is Sept 1999 to Sept 2000. CrownHeights.info, 6 May 2016 (" +
      ch(532331, 'shlichus') + ", " + P + "): 'In the summer of 2014, Chana Gopin ... sat down to write the 150th "
      "editor's letter of The World of the Jewish Woman, a monthly Russian-language magazine she founded 15 years "
      "earlier' (about 1999). Its chabad.org listing went up Jan 6 2005, in a batch (not used). MEDIUM (one secondary "
      "source, with a rough second agreeing).", [who('Chana Gopin', 'founder', 2000)], hebrewYear=5760),
    # ---------------- Krivoy Rog ----------------
    e('249639', 2002, 'news', lech(135, 'fede'), 'high',
      f"{LN}July 2003 (no. 135, {lech(135, 'fede')}) {LP}: 'Около года назад сюда приехал раввин Лирон Эдри, который в "
      "короткий срок сумел объединить евреев разных поколений и взглядов' (about a year ago Rabbi Liron Edri came "
      "here, and in a short time he united Jews of different generations and views), so mid-2002. Its chabad.org "
      "listing went up Jan 6 2005, in a batch (not used). HIGH (a report of the time).",
      [who('Rabbi Liron Edri', 'founder', 2002)]),
    # ---------------- Simferopol ----------------
    e('3816785', 2017, 'news', ch(593868, 'chabad-news'), 'high',
      "CrownHeights.info, 9 Oct 2017, 'Son of Russian Chief Rabbi Moves to Annexed Crimea' (" +
      ch(593868, 'chabad-news') + ", " + P + "): 'Rabbi Yechezkel Lazar ... has moved to — and intends to lead the "
      "Jewish community of — Simferopol'. " + listed('2018-04-23') + " HIGH (a report of the time).",
      [who('Rabbi Yechezkel Lazar', 'director', 2017)], date='2017-10'),
    # ---------------- Zaporozhye, Kremenchug, Nikolayev ----------------
    e('118299', 1997, 'stated', cp('נחום חיים ערנטרויי'), 'medium',
      f"{CP}Rabbi Nochum Chaim Ehrentreu ({cp('נחום חיים ערנטרויי')}) {F}: 'בשנת תשנ\"ז יצא לפעול בשליחות הרבי בעיר "
      "ז'פרוז'ה' (in 5757 he went out to work on the Rebbe's mission in Zaporozhye). 5757 is Sept 1996 to Oct 1997. "
      + FIRST + " MEDIUM (one secondary source).", [who('Rabbi Nochum Chaim Ehrentreu', 'founder', 1997)],
      hebrewYear=5757),
    e('118460', 1998, 'stated', ch(40555, 'chabad-news'), 'medium',
      "CrownHeights.info, 3 Jan 2012, 'Synagogue Firebombed a Second Time in Two Months' (" + ch(40555, 'chabad-news') +
      ", " + P + "): 'Since coming to Kremenchug with his wife Dina Salamon in 1998'. " +
      f"{CP}Rabbi Shlomo Salamon ({cp('שלמה סלמון')}) {F}: 'בשנת תשנ\"ח החלו ראשי הקהילה היהודית בעיר קרמנצ'וג "
      "לעלות לארץ ישראל, ובשביל לשמור על גחלת היהדות של העיר קרמנצ'וג קבל הרב סלמון הצעה' (in 5758 the heads of the "
      "Jewish community of Kremenchug began emigrating to Israel, and to keep the city's Judaism alive Rabbi Salamon "
      "accepted an offer [to go]). " + FIRST + " MEDIUM (two later sources agreeing).",
      [who('Rabbi Shlomo Salamon', 'founder', 1998), who('Dina Salamon', 'founder', 1998)], hebrewYear=5758),
    e('117994', 1996, 'stated', GOTT, 'medium',
      "CrownHeights.info, 5 Aug 2020, 'New Book Spotlights National Treasure' (" + GOTT + ", " + P + "): 'According to "
      "Rabbi Gottlieb, who arrived in 1996'; and 15 Mar 2022 (" + ch(766583, 'chabad-news') + "): 'the city's rabbi "
      f"since 1996'. {CP}Rabbi Sholom Dovber Gottlieb ({cp('שלום דובער גוטליב')}) {F}: when he came there was 'תשתית "
      "בסיסית של שליחות שנוהלה על ידי בחורים צעירים' (a basic shlichus run by young yeshiva students), so Chabad "
      "work there began before him; the year is his arrival. " + FIRST + " MEDIUM (two later reports agreeing).",
      [who('Rabbi Sholom Dovber Gottlieb', 'founder', 1996)]),
    rng('119612', lech(90, 'fede'),
        f"{LN}Oct 1999 (no. 90, {lech(90, 'fede')}) {LP}: 'Стараниями Шолома Готлиба, под его руководством в Николаеве "
        "открыта школа \"Ор Менахем\"' (through Sholom Gottlieb's efforts and under his direction the Ohr Menachem "
        f"school was opened in Nikolayev), so it was open by autumn 1999. {CP}Rabbi Sholom Dovber Gottlieb {F}: "
        "'וכבר בתקופה הראשונה יסדו שם בית ספר חב\"ד' (already in the first period they founded a Chabad school there). "
        "He came in 1996 (117994). " + FIRST, [who('Rabbi Sholom Dovber Gottlieb', 'founder')], after=1996, by=1999),
    # ---------------- Donetsk ----------------
    e('118694', 1993, 'stated', ch(440260, 'chabad-news'), 'medium',
      "CrownHeights.info, 6 Jun 2014 (" + ch(440260, 'chabad-news') + ", " + P + "), of Rabbi Pinchas Vishedski: "
      "'Since arriving in Ukraine with his wife, NechamaDina, in 1993'; 10 Mar 2022 (" + ch(765788, 'chabad-news') +
      "): 'directed Chabad of Donetsk since 1993'. " + f"{CP}Rabbi Yitzchak Pinchas Vishedski ({VISH}) {F}: 'בשנת "
      "תשנ\"ד יצא הרב פנחס וישצקי עם רעייתו מרת דינה לשליחות בעיר דונייצק' (in 5754 Rabbi Pinchas Vishedski went out "
      "with his wife Dina on shlichus to Donetsk; 5754 is Sept 1993 to Sept 1994). Chabad Lubavitch of Donetsk "
      "(118266) has the same 1993 from chabad.org. " + FIRST + " MEDIUM (later sources agreeing).",
      [who('Rabbi Pinchas Vishedski', 'founder', 1993), who('NechamaDina Vishedski', 'founder', 1993)],
      hebrewYear=5754),
    e('118701', 1996, 'stated', VISH, 'medium',
      f"{CP}Rabbi Yitzchak Pinchas Vishedski ({VISH}) {F}: 'בשנת תשנ\"ו ייסד הרב וישצקי את בית ספר חב\"ד אור אבנר "
      "בעיר' (in 5756 Rabbi Vishedski founded the Chabad Or Avner school in the city). 5756 is Sept 1995 to Sept 1996. "
      + FIRST + " MEDIUM (one secondary source).", [who('Rabbi Pinchas Vishedski', 'founder', 1996)],
      hebrewYear=5756),
    keep('118266', f"Also (Dec 8): {CP}Rabbi Yitzchak Pinchas Vishedski ({VISH}) {F} gives 5754 (Sept 1993 to Sept "
         "1994); CrownHeights.info, 10 Mar 2022 (" + ch(765788, 'chabad-news') + "): 'directed Chabad of Donetsk since "
         "1993'.", hebrewYear=5754),
    # ---------------- Mariupol, Chernovtsy, Sumy ----------------
    e('249653', 2005, 'stated', ch(770908, 'chabad-news'), 'medium',
      "CrownHeights.info, 13 Apr 2022 (" + ch(770908, 'chabad-news') + ", " + P + "): Rabbi Mendel and Rivka Cohen "
      "'established Chabad-Lubavitch of Mariupol in 2005'; also 8 Jun 2015 (" + ch(486556, 'shlichus') + ") and 12 Sep "
      "2020 (" + ch(713994, 'chabad-news') + "). " + f"{CP}Rabbi Menachem Mendel Cohen ({cp('מנחם מענדל כהן (מריופול)')}"
      f") {F}: 'בשנת תשס\"ה יצא לבקשת השליח הרב יצחק פנחס וישצקי בשליחות הרבי לעיר מריופול' (in 5765, at the request "
      "of Rabbi Pinchas Vishedski, he went out on the Rebbe's mission to Mariupol; 5765 is Sept 2004 to Oct 2005). "
      "Its chabad.org listing went up Jan 6 2005, in a batch; if that listing was theirs they came by then, at the very "
      "start of 2005 or late 2004. MEDIUM (later sources agreeing).",
      [who('Rabbi Mendel Cohen', 'founder', 2005)], hebrewYear=5765),
    e('164454', 2003, 'stated', ch(833721, 'chabad-news'), 'medium',
      "CrownHeights.info, 3 Sep 2023, 'Ukraine Welcomes First New Rabbi Since War Began' (" +
      ch(833721, 'chabad-news') + ", " + P + "): Rabbi Mendel and Pnina Glitzenstein 'have directed Chabad of "
      f"Chernovtzy ... since 2003'. {CP}Rabbi Menachem Mendel Glitzenstein ({GLITZ})"
      f" {F}: 'בשנת תשס\"ג יצא לשליחות הרבי לעיר צ'רנוביץ'' (in 5763 he went out on the Rebbe's mission to "
      "Chernovtsy; 5763 is Sept 2002 to Sept 2003). Its chabad.org listing went up Aug 25 2004 (late 2004, not used). "
      "MEDIUM (two later sources agreeing).",
      [who('Rabbi Mendel Glitzenstein', 'founder', 2003), who('Pnina Glitzenstein', 'founder', 2003)],
      hebrewYear=5763),
    e('249774', 2004, 'stated', ch(427693, 'chabad-news'), 'medium',
      "CrownHeights.info, 4 Mar 2014 (" + ch(427693, 'chabad-news') + ", " + P + "): 'Rabbi Yechiel Shlomo "
      "Levitansky, a California native who with his wife, Rochie, has directed Chabad-Lubavitch of Sumy ... since "
      "2004'. CrownHeights.info, 1 Jan 2012 (" + ch(40490, 'chanukah') + "): 'Seven years ago was the first time Sumy "
      "Ukraine saw a public Menorah' (Chanukah 2004). Its chabad.org listing went up Jan 6 2005, in a batch (not "
      "used). MEDIUM (later sources agreeing).",
      [who('Rabbi Yechiel Shlomo Levitansky', 'founder', 2004), who('Rochie Levitansky', 'founder', 2004)]),
    # ---------------- Dneprodzerzhinsk ----------------
    e('249572', 2001, 'stated', ch(2120, 'general'), 'medium',
      "CrownHeights.info, 3 May 2006, 'Ukraine School Gets Murals on Biblical Theme' (" + ch(2120, 'general') + ", " +
      P + "): 'The Ohr Avner Chabad School of Dneprodzerzhinsk was inaugurated five years ago through the efforts "
      "Rabbi Levi Yitzchak Stambler and his wife Dina.' Its chabad.org listing went up Jan 6 2005, in a batch (not "
      "used). MEDIUM (one report, five years on).",
      [who('Rabbi Levi Yitzchak Stambler', 'founder', 2001), who('Dina Stambler', 'founder', 2001)]),
    rng('118637', ch(2120, 'general'),
        "Its school (249572) was inaugurated about 2001 'through the efforts Rabbi Levi Yitzchak Stambler and his wife "
        "Dina' (CrownHeights.info, 3 May 2006, " + P + "), so the Stamblers' work in the city had begun by 2001. " +
        FIRST, [who('Rabbi Levi Yitzchak Stambler', 'founder'), who('Dina Stambler', 'founder')], by=2001),
    # ---------------- Kherson ----------------
    rng('119602', ch(796273, 'chabad-news'),
        "CrownHeights.info, 15 Nov 2022, 'From Kherson to Hanover, How Two Sisters Shaped a Family's Life' (" +
        ch(796273, 'chabad-news') + ", " + P + "): Chaya Wolff taught seventh grade at the Or Avner Day School in "
        "Kherson '27 years ago', so the school was open by 1995. " + WOLFF_K + " " + FIRST, after=1993, by=1995),
    rng('119220', ch(36679, 'chabad-news'), WOLFF_K + " So the high school came after 1993. " + FIRST,
        after=1993, by=2004),
    rng('119296', ch(36679, 'chabad-news'), WOLFF_K + " So the kindergarten came after 1993. " + FIRST,
        after=1993, by=2004),
    # ---------------- Odessa ----------------
    e('117885', 1998, 'stated', cp('אברהם וולף'), 'medium',
      f"{CP}Rabbi Avraham Wolff ({cp('אברהם וולף')}) {F}: he and his wife went to Kherson on 5 Tammuz 5754, 'ובשנת "
      "תשנ\"ט ... עבר לעיר אודסה' (and in 5759 ... he moved to Odessa; 5759 is Sept 1998 to Sept 1999), sent jointly "
      "by Merkos and Ezras Achim. The Rebbe's Impact gives 1998, which is in 5759. " + LN + "Dec 1999 (no. 92, " +
      lech(92, 'fede') + ", " + LP + ") reports the Odessa Chabad community 'Шомрей Шабос' (Shomrei Shabos), the "
      "rabbi Avroom Wolff, and the opening of a Chabad school. Other date: CrownHeights.info, 15 Mar 2022 (" +
      ch(766586, 'chabad-news') + ") calls him Odessa's rabbi 'since 1992', which does not fit: the Wolffs were in "
      "Kherson from 1994 (and 7 Feb 2012, " + ch(41395, 'chabad-news') + ", has her moving to Ukraine 18 years "
      "before). " + FIRST + " MEDIUM (two sources agreeing).",
      [who('Rabbi Avraham Wolff', 'founder', 1998)], hebrewYear=5759),
    # ---------------- notes on entries kept ----------------
    keep('221062', f"Also (Dec 8): {CP}Rabbi Dov Axelrod ({cp('דב אקסלרוד')}) {F}: 'בחורף של שנת תשס\"ג יצאו "
         "לשליחות בעיר צ'רקאסי שבאוקראינה שם הקימו בית חב\"ד' (in the winter of 5763 they went on shlichus to "
         "Cherkassy in Ukraine, where they set up a Chabad house), which is winter 2002-03; it agrees with 2002.",
         hebrewYear=5763, hebrewDate='חורף תשס"ג'),
    keep('117952', f"Also (Dec 8): {CP}Rabbi Yonatan Binyamin Markovitch ({MARK}) {F}: "
         "'בשנת תש\"ס יצא לשליחות בעיר קייב, יחד עם זוגתו' (in 5760 he went on shlichus to Kiev with his wife; 5760 is "
         "Sept 1999 to Sept 2000); it agrees.", hebrewYear=5760),
    keep('118497', f"Also (Dec 8): the listing names Rabbi Shmuel Plotkin as the first emissary to Berdichev; {CP}Rabbi "
         f"Shmuel Plotkin ({cp('שמואל פלאטקין')}) {F} says that after the Iron Curtain fell the Rebbe sent him to "
         "the Soviet Union and he worked in Berdichev and Zhitomir, then went back to Crown Heights and later returned "
         f"to Berdichev (no years). {CP}Rabbi Moshe Shmuel Thaler ({cp('משה שמואל טאלר')}) {F}: 'בשנת תשס\"ג יצא "
         "לשליחות לעיר ברדיטשוב' (in 5763 he went to Berdichev); CrownHeights.info, 3 Aug 2017 (" +
         ch(586894, 'chabad-news') + ") has Thaler there 'since 2002'. So the 1999 may be Plotkin's time; the year "
         "stays LOW."),
    keep('249713', "Also (Dec 8): Rabbi Mendel Wilhelm came to Uzhgorod in Tishrei 5773 (Sept-Oct 2012; Shturem, "
         "88657) after a predecessor, and CrownHeights.info, 1 Dec 2017 (" + ch(599127, 'shlichus') + ") says 'five "
         "years ago'; so 2012 is the present rabbi's start, and the 2003 stays LOW for the first."),
    keep('249565', "Also (Dec 8): the present emissaries, the Silbersteins, moved to Chernigov in 2010 "
         "(CrownHeights.info, 9 May 2024, " + ch(865071, 'chabad-news') + "), so the Rebbe's Impact's 2000 is a "
         "predecessor's start; it stays as it is."),
])

# Every other listing: an entry made from its listing date, unless it already has one (those are kept as they are).
NOTES = {}
for i in L:
    if i not in B and i not in FY:
        B[i] = auto(i, NOTES.get(i, ''))[1]


missing = sorted(set(L) - set(B) - set(FY))
kept = sorted(i for i in L if i in FY and i not in B)
print(len(B), 'entries; listings without one:', missing, '; existing entries left as they are:', kept)
print(Counter(v['confidence'] for v in B.values()))
json.dump(B, open('work/founding-years/batches/ua-01.json', 'w'), ensure_ascii=False, indent=1)
