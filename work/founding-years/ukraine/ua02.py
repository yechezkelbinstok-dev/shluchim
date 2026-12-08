# Batch ua-02 (Dec 8): Ukraine, second round (owner, Dec 8: "Do the second Ukraine round now"). Same helpers as ua01.py.
#   python3 -I work/founding-years/ukraine/ua02.py  -> work/founding-years/batches/ua-02.json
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

FJC = "the Federation of Jewish Communities of Ukraine's own page"
def fjc(aid):
    return f'https://www.fjc.org.ua/templates/articlecco_cdo/aid/{aid}/jewish/page.htm'
def lf(no, art):
    return f'https://lechaim.ru/ARHIV/{no}/FEDE/{art}.htm'

B = dict([
    e('249716', 2002, 'stated', fjc(5524380), 'high',
      f"{FJC}, 'Винница: Шауль Горовиц' ({fjc(5524380)}) {F}: 'В 2002 году приехали в Винницу накануне Рош ха Шана. С тех "
      "пор рав. Шауль и Хани Горовиц руководят общиной в г. Винница и Винницкой обл.' (in 2002 they came to Vinnitsa on "
      f"the eve of Rosh Hashana; since then Rabbi Shaul and Chani Horowitz have led the community). {LN}March 2003 (no. "
      f"131, {lech(131, 'fede')}) {LP} already names 'раввин Винницы Шаул Гурвиц'. Its chabad.org listing went up Jan 6 "
      "2005, in a batch (not used). HIGH (the federation's own page, graded as FEOR's city pages are in Russia).",
      [who('Rabbi Shaul Horowitz', 'founder', 2002), who('Chani Horowitz', 'founder', 2002)], date='2002-09'),
    e('249625', 1992, 'stated', fjc(1443422), 'high',
      f"{FJC} on Korosten ({fjc(1443422)}) {F}: 'С 1992 раввин Коростеня – представитель М.-М.Шнеерсона Арон Бергер "
      "(родился в 1963, Израиль). В 1994 начала работать еврейская школа, в 1995 была открыта синагога' (since 1992 "
      "Korosten's rabbi has been the Rebbe's representative Aron Berger; in 1994 a Jewish school began, in 1995 a "
      "synagogue opened). Its chabad.org listing went up Jan 6 2005, in a batch (not used). HIGH (the federation's own "
      "page).", [who('Rabbi Aron Berger', 'founder', 1992)]),
    e('249549', 2001, 'news', lech(126, 'fede'), 'high',
      f"{LN}Oct 2002 (no. 126, {lech(126, 'fede')}) {LP}: 'посланников Любавичского Ребе в нашем городе – главного раввина "
      "Белой Церкви Меира Гольцберга и его супруги Браохи. Вот уже почти год, как они плодотворно работают в нашей "
      "общине' (the Rebbe's emissaries in our city, Belaya Tserkov's chief rabbi Meir Holtzberg and his wife Brocha; for "
      "almost a year now they have worked in our community), so late 2001. Its chabad.org listing went up Jan 6 2005, in "
      "a batch (not used). HIGH (a report of the time).",
      [who('Rabbi Meir Holtzberg', 'founder', 2001), who('Brochah Holtzberg', 'founder', 2001)]),
    e('221084', 2004, 'news', lf(143, 35), 'high',
      f"{LN}March 2004 ({lf(143, 35)}) {LP}: on 28 January a reception in the Nikolayev synagogue honored 'нового раввина "
      "Леви-Ицхака Перелштейна и его супруги Ханы, приехавших из Израиля. Раввин возглавит общину города Первомайск' "
      "(the new rabbi Levi-Yitzchak Perelshtein and his wife Chana, who came from Israel; the rabbi will lead the "
      "community of Pervomaisk). CrownHeights.info, 8 Jan 2026 (" + ch(933570, 'chabad-news') + ", " + P + "): the "
      "Perlsteins 'began their work in the city 22 years ago'. Its chabad.org listing went up Nov 11 2004 (late 2004, "
      "not used). HIGH (a report of the time).",
      [who('Rabbi Levi Yitzchak Perlstein', 'founder', 2004), who('Chana Perlstein', 'founder', 2004)], date='2004-01'),
    e('249617', 2001, 'stated', lf(143, 39), 'high',
      f"{LN}March 2004 ({lf(143, 39)}) {LP}: 'Школа «Ор Авнер» в Кировограде (Украина) была зарегистрирована в ноябре "
      "2000 года, и уже через два месяца дети сели за парты. Тогда в школе насчитывалось 26 учеников.' (registered in "
      "November 2000; two months later the children sat at their desks, 26 pupils). Its chabad.org listing went up Jan 6 "
      "2005, in a batch (not used). HIGH (the federation's own magazine, to the month).", date='2001-01'),
    e('249566', 2004, 'news', lf(144, '01'), 'high',
      f"{LN}April 2004 ({lf(144, '01')}) {LP}: 'выступили дети из школы «Ор Авнер», открывшейся в Черновцах всего два "
      "месяца назад' (children performed from the Ohr Avner school, which opened in Chernovtsy only two months ago). "
      "Its chabad.org listing went up Jan 6 2005, in a batch (not used). HIGH (a report of the time).", date='2004-02'),
    e('118460', 1998, 'news', lech(87, 'feor'), 'high',
      f"{LN}July 1999 (no. 87, {lech(87, 'feor')}) {LP}, its report of the emissaries' conference: 'Раввин Шлоймо "
      "Саломон, Кременчуг, Украина (8 месяцев в городе): \"Мы открываем детский сад и начальную школу\"' (Rabbi Shloime "
      "Salomon, Kremenchug (8 months in the city): 'we are opening a kindergarten and an elementary school'), so autumn "
      "1998. HIGH (a report of the time).",
      [who('Rabbi Shlomo Salamon', 'founder', 1998), who('Dina Salamon', 'founder', 1998)], hebrewYear=5758),
    e('249636', 1999, 'news', lech(87, 'feor'), 'medium',
      f"{LN}July 1999 (no. 87, {lech(87, 'feor')}) {LP}: Rabbi Salomon of Kremenchug, 'Мы открываем детский сад и "
      "начальную школу' (we are opening a kindergarten and an elementary school). Its chabad.org listing went up Jan 6 "
      "2005, in a batch (not used). MEDIUM (being opened at the time; the opening itself not reported)."),
    e('249634', 2003, 'stated', cp('שלמה סלמון'), 'low',
      f"{CP}Rabbi Shlomo Salamon ({cp('שלמה סלמון')}) {F}: 'בשנת תשס\"ג הקים בעיר קרמנצ'וג בית תבשיל המאכיל למעלה "
      "מ-400 יהודים נצרכים מידי יום' (in 5763 he set up a soup kitchen in Kremenchug feeding over 400 needy Jews a day). "
      "Taken to be this charity center, which is not named there. LOW (the identity is inferred).", hebrewYear=5763),
    e('118638', 2001, 'stated', cdo(6573068), 'medium',
      f"Chabad.org News, 3 Sep 2024 ({cdo(6573068)}) {F}: 'The rabbi, who has co-directed Chabad of Poltava with his "
      "wife, Dina, since 2001'. Chabadpedia's biography of Rabbi Yosef Yitzchak Segal gives no year. " + FIRST +
      " MEDIUM (one later source).", [who('Rabbi Yosef Segal', 'founder', 2001), who('Dina Segal', 'founder', 2001)]),
    e('249618', 1994, 'news', lech(110, 'fede'), 'medium',
      f"{LN}June 2001 (no. 110, {lech(110, 'fede')}) {LP}: '... 7 лет назад, благодаря усилиям главного раввина "
      "Днепропетровской области Шмуэля Каминецкого, началось возрождение еврейской общины Кировограда. А в августе 2000 "
      "года в городской общине появился духовный лидер – реб Дан Закута' (7 years ago, through the efforts of the "
      "Dnepropetrovsk region's chief rabbi Shmuel Kaminezki, the revival of Kirovograd's Jewish community began; in "
      "August 2000 the community got its own spiritual leader, Reb Dan Zakuta). The year is when it became Chabad's (as "
      "in Russia), about 1994; Zakuta, its first resident rabbi, came Aug 2000. Its chabad.org listing went up Jan 6 "
      "2005, in a batch (not used). MEDIUM ('7 years ago' is rough).",
      [who('Rabbi Shmuel Kaminezki', 'founder', 1994), who('Rabbi Dan Zakuta', 'director', 2000)]),
    e('249552', 2001, 'stated', 'https://lechaim.ru/ARHIV/167/VZR/D02.htm', 'medium',
      f"{LN}March 2006 (no. 167, https://lechaim.ru/ARHIV/167/VZR/D02.htm) {LP}: 'Пять лет назад, несмотря на почти "
      "юный возраст, рав Фишл и его жена Лея «поставили на ноги» общину Белгорода-Днестровского. Начинать им пришлось в "
      "буквальном смысле с нуля: в городе не было ни кошерной столовой, ни еврейского детского сада, ни школы' (five "
      "years ago Rabbi Fishl [Chichelnitsky] and his wife Leah put the Belgorod-Dnestrovsky community on its feet, "
      "starting from zero, with no kosher canteen, Jewish kindergarten or school). Its chabad.org listing went up Jan 6 "
      "2005, in a batch (not used). MEDIUM (one report, five years on).",
      [who('Rabbi Fishl Chichelnitsky', 'founder', 2001), who('Leah Chichelnitsky', 'founder', 2001)]),
    rng('249551', 'https://lechaim.ru/ARHIV/167/VZR/D02.htm',
        "Lechaim, March 2006 (" + LP + "): when the Chichelnitskys began in Belgorod-Dnestrovsky about 2001 there was "
        "no Jewish kindergarten, so this one opened after that. Its chabad.org listing went up Jan 6 2005, in a batch.",
        after=2001),
    e('251538', 1999, 'news', lech(92, 'fede'), 'medium',
      f"{LN}Dec 1999 (no. 92, {lech(92, 'fede')}) {LP}: an Israeli minister, in Odessa 'два с половиной месяца назад', "
      "visited the Chabad community 'Шомрей Шабос' and 'принял участие в торжественном открытии школы \"Хабад\"' (took "
      "part in the formal opening of the 'Chabad' school), so autumn 1999. Taken to be this Ohr Avner school; the "
      "report does not give its name. Its chabad.org listing went up Jan 6 2005, in a batch (not used). MEDIUM (a report "
      "of the time, but the identity is inferred)."),
    rng('119296', lech(87, 'feor'),
        f"{LN}July 1999 (no. 87, {LP}): Rabbi Yosef Yitzchak Wolff of Kherson: 'У нас действуют детские сады, "
        "общеобразовательная школа на 250 детей' (we have kindergartens and a school for 250 children), so it was open "
        "by mid-1999. " + WOLFF_K + " " + FIRST, after=1993, by=1999),
    rng('118549', lech(131, 'fede'),
        f"{LN}March 2003 (no. 131, {lech(131, 'fede')}) {LP} names 'раввин Хмельницкого Иеошуа Раскин' (Khmelnytskyi's "
        f"rabbi Yehoshua Raskin), so it had a Chabad rabbi by early 2003. Later rabbis: Alexander Faingold (Chabad.org, 5 "
        f"Feb 2013, {cdo(2126704)}) and Yosef Teitelbaum, 'В Хмельницком с 2018 года' ({fjc(1605604)}, search excerpt). "
        + FIRST, by=2003),
    keep('118455', f"Also (Dec 8): {LN}Sept 2004 ({lf(149, '03')}) {LP} says 'А в 1998-м в Луганск приехал посланник "
         "Любавичского Ребе Шолом Гопин' (in 1998 the Rebbe's emissary Sholom Gopin came to Lugansk); the July 1999 "
         "report of the time ('a few weeks in the city', after Lag BaOmer 1999) is kept."),
])
print(len(B), 'entries'); print(Counter(v['confidence'] for v in B.values()))
json.dump(B, open('work/founding-years/batches/ua-02.json', 'w'), ensure_ascii=False, indent=1)
