# Builds work/founding-years/batches/ru-01.json (Russia, Dec 8). Run from the repo root against
# data/founding-years.json *before* the batch is merged, or the "Was ... Earlier note" parts get doubled.
import json
from urllib.parse import quote

FY = json.load(open('data/founding-years.json'))['centers']
LD = json.load(open('data/chabad-listing-dates.json'))
ROWS = {r[0]: r for r in json.load(open('web/data/research.json'))['rows'] if r[4] == 'RUS'}
SH = 'russia'
F = "(read Dec 8, the quote checked on the page)"
FC = "(read Dec 8 through Firecrawl's research agent, the quote re-checked on the page with a plain fetch)"


def cp(title):
    return 'https://chabadpedia.co.il/wiki/' + quote(title.replace(' ', '_'), safe='_()')


def feor(slug):
    return f'https://feor.ru/administrative-units/{slug}/'


CP = "Chabadpedia (the Chabad wiki encyclopedia), the article on "
FEOR = "FEOR (the Federation of Jewish Communities of Russia, Chabad's umbrella body there), its page for "


def e(i, year, how, source, conf, note, people=None, **kw):
    r = ROWS[i]
    old = FY.get(i)
    if old and old.get('note'):
        note = note + f" Was {old.get('year') or 'no year'} {old.get('confidence')}. Earlier note: " + old['note']
    d = {'name': r[1], 'city': r[2], 'shetach': SH, 'year': year, 'how': how, 'source': source,
         'confidence': conf, 'note': note}
    d.update(kw)
    d['people'] = people or (old or {}).get('people') or []
    return i, d


MON = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()


def day(d):
    y, m, dd = d.split('-')
    return f"{MON[int(m) - 1]} {int(dd)} {y}"


def listed(i):
    d = LD['dates'].get(i)
    if not d:
        return ''
    u = LD['unusable'].get(i)
    if u:
        return (f"Its chabad.org listing date ({d}) is an upload date, not an opening: {u['why']}. So it is never to be "
                "used as a year, not even at the end (owner, Dec 8: batch uploads in their own category).")
    if d == '2004-07-22':
        return "Its chabad.org listing is in the first online directory (listings published July 22 2004), so it existed by then."
    return f"Its chabad.org listing went up on {day(d)} (chabad.org's own record), so it existed by then."


BY2004 = (" By-2004 category (owner, Dec 8: \"the by 2004 should be its own category ... of basically that situation\"; "
          "\"by 2004 for the listing situation is never, ever ... considered enough to be finalized ... It's not even "
          "low\"): the only bound is that chabad.org listed it in 2004 (its first online directory went up July 22 2004), "
          "so it is kept apart, with no year, until a real source turns up.")
FALLBACK = (" Fallback category (owner, Nov 15: \"the fallback is meant to be only applied once the research is done and "
            "we haven't found anything ... for now they should be in their seperate category of being from the "
            "chabad.org fallback\"): no source found for its start yet, so no year; the date its chabad.org listing went "
            "up is kept in 'listed' ({d}), for when the research is finished.")


def chab(i):
    return f'https://www.chabad.org/jewish-centers/{i}'


def by2004(i, note=''):
    return e(i, None, 'range', chab(i), 'by2004', ('No start year found. ' + note + ' ').lstrip() + listed(i) + BY2004,
             by=2004)


def batch(i, note=''):
    return e(i, None, 'listing', chab(i), 'batch', ((note + ' ') if note else 'No start year found. ') + listed(i),
             listed=LD['dates'][i])


def fallback(i, note=''):
    d = LD['dates'][i]
    return e(i, None, 'listing', chab(i), 'fallback', ((note + ' ') if note else 'No start year found. ') + listed(i)
             + FALLBACK.format(d=d), listed=d)


def rng(i, source, note, people=None, **kw):
    return e(i, None, 'range', source, 'range', ('No start year found. ' + note + ' ' + listed(i)).strip(), people, **kw)


def opn(i, source, note, **kw):
    return e(i, None, 'not-found', source, 'open', note, **kw)


# Chabadpedia articles read (all in קטגוריה:שלוחים_ברוסיה, fetched Dec 8 through Firecrawl's MediaWiki API route)
KLEINBERG = cp('ברוך קליינברג')
KUPERMAN = cp('שמואל קופרמן')
LAZAR = cp('בערל לאזאר')
GORIN = cp('ברוך גורין')
KOGAN = cp('יצחק קוגן')
TAMARIN = cp('מאיר משה תמרין')
GURVICH = cp("אהרון גורביץ'")
ZAKLAS = cp('מנחם מענדל זקלס')
ASH = cp('דניאל אש')
KIRSH = cp('מאיר קירש')
NGORELIK = cp('נחום יצחק גורליק')
YGORELIK = cp('ירחמיאל גורליק')
BERGMAN = cp('שמעון ברגמן')
DEUTCH = cp('שלמה דייטש')
KUBITSHEK = cp('יעקב מאיר קוביטשעק')
WAGNER_A = cp('אהרון ווגנר')
MARKOVITZ_B = cp("בנימין קלמן מרקוביץ'")
WAGNER_Z = cp('זאב ווגנר')

B = dict([
    # ======================= the 84 undated listings (and 3 extra dots) =======================
    # --- a year from a dated source ---
    e('249250', 1998, 'stated', 'https://fjc-fsu.org/about/history/', 'high',
      f"The FJC's own history page {F}: 'In November 1998, recognizing the need for a united and efficient umbrella "
      "organization, leaders of these dispersed communities pooled their professional, financial and technical "
      "resources and created the Federation of Jewish Communities.' " + listed('249250'), date='1998-11'),
    e('249435', 2000, 'stated', 'https://jewish.ru/ru/news/articles/70002/', 'high',
      f"jewish.ru (FEOR's news site), on the fund's fourth birthday (2004) {FC}: 'Еврейский благотворительный фонд "
      "\"Эзра\", действующий при московском еврейском общинном центре в Марьиной Роще отпраздновал свой четвертый день "
      "рождения. Начиная с момента основания в 2000 году ...' (the Ezra fund at the Marina Roshcha community center "
      "celebrated its fourth birthday; since its founding in 2000 ...). " + listed('249435')),
    e('6961191', 2016, 'news', 'https://fjc-fsu.org/new-synagogue-dedicated-moscow-airport/', 'high',
      f"FJC news, 12 Sept 2016 {FC}: 'In a simple, yet impressive ceremony last week, a beautiful new synagogue was "
      "dedicated in Moscow's international Domodedovo airport for the benefit of the many Jewish travelers', with Chief "
      "Rabbi Berel Lazar; so early Sept 2016. Its chabad.org listing went up much later, on Jul 28 2025.",
      date='2016-09'),
    e('3195039', 2015, 'stated', feor('zhukovka'), 'high',
      f"{FEOR}Zhukovka {F}: 'ЕРКЦ «Жуковка» открыт 6 декабря 2015 года.' (the Zhukovka Jewish religious-cultural "
      "center opened on 6 Dec 2015) and 'Первая синагога в районе Рублевки появилась в 2007 году' (the first synagogue in "
      "the Rublyovka area appeared in 2007; not said to be this one). " + listed('3195039'), date='2015-12'),
    e('249442', 2003, 'stated', feor('mytischi'), 'high',
      f"{FEOR}Mytishchi {F}: 'Еврейская община Мытищ была основана в 2003 году группой активистов ... Первым раввином "
      f"Мытищ был назначен Аарон Гуревич.' (founded in 2003; its first rabbi was Aaron Gurevich). {CP}Rabbi Aharon "
      f"Gurevich {F}: 'בשנת תשס\"ג התמנה לשמש כרב ושליח בעיר מעטישי' (in 5763, 2002-03, he was made rabbi and emissary "
      "in Mytishchi). " + listed('249442'),
      [{'name': 'Rabbi Aaron Gurevich', 'role': 'first rabbi', 'from': '2003'}], hebrewYear=5763),
    e('251397', 1999, 'stated', feor('volgograd'), 'high',
      f"{FEOR}Volgograd {F}: 'В августе 1999 года Центром был открыт детский лагерь «Ган Исраэль».' (in August 1999 the "
      "community center opened the Gan Israel children's camp), the summer the Yoffes came. " + listed('251397'),
      date='1999-08'),
    e('249523', 2000, 'stated', feor('volgograd'), 'high',
      f"{FEOR}Volgograd {F}: '1 сентября 2000 года была открыта средняя общеобразовательная школа «Ор Авнер».' (the Or "
      "Avner school opened on 1 Sept 2000). " + listed('249523'), date='2000-09'),
    e('251692', 2004, 'stated', feor('omsk'), 'high',
      f"{FEOR}Omsk {F}: 'В 2004 году начал функционировать еврейский детский сад' (in 2004 the Jewish kindergarten began "
      "working). " + listed('251692')),
    e('251069', 2003, 'stated', KLEINBERG, 'medium',
      f"{CP}Rabbi Baruch Kleinberg {F}: 'וייסד בשנת תשס\"ג את בית חב\"ד בשכונת סוקול-איירפורט' (and in 5763, 2002-03, "
      "he founded the Chabad house in the Sokol-Airport neighborhood); it got its own building in 5777. " + listed('251069')
      + " MEDIUM (one secondary source, a wiki biography).",
      [{'name': 'Rabbi Baruch Kleinberg', 'role': 'founder', 'from': '2003'}], hebrewYear=5763),
    e('1019042', 2009, 'stated', 'https://vsesinagogi.ru/ravviny/penza/savinov-dan/', 'medium',
      f"vsesinagogi.ru (a Russian directory of synagogues and rabbis) {FC}: 'Главный раввин России Берл Лазар предложил "
      "ему стать раввином Пензы. Дан Савинов приехал в Пензу в 2009 году.' (Rabbi Lazar offered him the post of rabbi of "
      "Penza; Dan Savinov came to Penza in 2009). Whether a Chabad rabbi served Penza before him is not said. "
      + listed('1019042') + " MEDIUM (a directory's bio; the listing agrees).",
      [{'name': 'Rabbi Dan Savinov', 'role': 'founder', 'from': '2009'}]),
    e('249253', 1992, 'stated',
      'https://www.encyclopedia.com/places/commonwealth-independent-states-and-baltic-nations/cis-and-baltic-political-geography/russia',
      'medium',
      f"Encyclopedia.com (Countries and Their Cultures, 'Russia') {FC}: 'Berel Lazar of Chabad was chief rabbi of Russia "
      f"and chairman of the Rabbinical Alliance, founded in 1992'. {CP}Rabbi Berel Lazar {F}: 'בשנת תשנ\"ג נבחר ליו\"ר "
      "איחוד הרבנים של מדינות חבר העמים' (in 5753, 1992-93, he was elected chairman of the Rabbinical Alliance of the "
      "CIS). " + listed('249253') + " MEDIUM (two secondary sources that agree; neither from the time)."),
    e('249460', 2000, 'stated', feor('novosibirsk'), 'medium',
      f"{FEOR}Novosibirsk {F}: 'С 2000 года при еврейской общине работает специализированный еврейский лицей «Ор Авнер» "
      "с дошкольной группой для детей 3-6 лет' (since 2000 the community has run the specialized Jewish lyceum 'Or "
      "Avner', with a preschool group for ages 3-6). MEDIUM: a lyceum is a high school, but FEOR names one school and "
      "chabad.org lists an elementary school, a high school and a kindergarten. " + listed('249460')),
    e('250830', 2000, 'stated', feor('novosibirsk'), 'low',
      f"{FEOR}Novosibirsk {F}: 'С 2000 года при еврейской общине работает специализированный еврейский лицей «Ор Авнер» "
      "с дошкольной группой для детей 3-6 лет' (since 2000, the Or Avner lyceum with a preschool group). LOW: FEOR "
      "names one school; that this elementary school is part of it is likely but not stated. " + listed('250830')),
    e('251635', 2000, 'stated', feor('novosibirsk'), 'low',
      f"{FEOR}Novosibirsk {F}: 'С 2000 года ... лицей «Ор Авнер» с дошкольной группой для детей 3-6 лет' (since 2000, "
      "the Or Avner lyceum with a preschool group for ages 3-6). LOW: that this kindergarten listing is that preschool "
      "group is likely but not stated. " + listed('251635')),
    e('1365870', 2010, 'stated', feor('derbent'), 'low',
      f"{FEOR}Derbent {F}: 'В марте 2010 года был открыт Еврейский общинный центр.' (the Jewish community center opened "
      "in March 2010), and Rabbi Ovadya Isakov's bio there: 'В 2010 году занимался строительством нового общинного центра "
      "в Дербенте (на месте прежней синагоги), в котором находится детский сад' (in 2010 he built the new community "
      "center, which houses a kindergarten). LOW: the kindergarten probably opened with the center; no date of its "
      "own. " + listed('1365870')),
    e('237932', 2004, 'stated',
      'https://gazeta.a42.ru/lenta/articles/18399-zapret-na-rabotu-i-uehavshii-ravvin-kak-zhivyot-kemerovskaya', 'low',
      f"A42.ru (Kemerovo news) {FC}: 'с 2004 по 2008 год, когда тут жил раввин Довид де Брессер – посланник "
      "Любавичского Ребе' (from 2004 to 2008, when Rabbi Dovid de Bresser, the Lubavitcher Rebbe's emissary, lived "
      f"here). {FEOR}Kemerovo {F}: 'В 2001 году была создана Еврейская религиозная община.' (the Jewish religious "
      "community was set up in 2001). LOW: the first resident Chabad rabbi came in 2004; the religious community of "
      "2001 may have been Chabad's before him. " + listed('237932'),
      [{'name': 'Rabbi Dovid de Bresser', 'role': 'rabbi', 'from': '2004', 'until': '2008'}]),
    # --- bounded, no year ---
    rng('249438', LAZAR,
        f"{CP}Rabbi Berel Lazar {F}: 'בשנת תש\"נ ... נשלח ... כשליח הרבי למוסקבה ... הוא התמנה לרב בית הכנסת החב\"די "
        "ההיסטורי במרינה רושצ'ה' (in 5750, 1989-90, he was sent to Moscow and became rabbi of the historic Chabad "
        f"synagogue in Marina Roshcha). {FEOR}Moscow {F}: 'построенная в 1928 году синагога в Марьиной Роще' (the Marina "
        "Roshcha synagogue, built in 1928, one of two that survived the Soviet era). The present community center there "
        "opened on 18 Sept 2000 (Russian Wikipedia, 'Московский еврейский общинный центр', as quoted by Firecrawl's "
        "agent). Which of these counts as this listing's start is open; Chabad ran it by 1990.", by=1990),
    rng('1319416', feor('mytischi'),
        f"{FEOR}Mytishchi {F}: 'В 2010 году раввином Мытищ был назначен раввин Йоханан Косенко.' (in 2010 Rabbi Yochanan "
        "Kosenko was appointed rabbi of Mytishchi). The Mytishchi community itself began in 2003 (249442), so this listing "
        "is either that community re-listed under its new rabbi or a house he opened on arriving; between 2003 and 2010.",
        [{'name': 'Rabbi Yochanan Kosenko', 'role': 'rabbi', 'from': '2010'}], after=2003, by=2010),
    # --- extra dots (not on chabad.org) ---
    opn('extra-moscow-chistye-prudy', KUPERMAN,
        f"No dated source found yet (Dec 8). {CP}Rabbi Shmuel Kuperman {F}, now its rabbi: 'בשנת תשס\"ד הוזמן ע\"י הרב "
        "בערל לאזאר לשמש כשליח במוסקבה' (in 5764, 2003-04, Rabbi Lazar invited him to Moscow) and he 'runs the synagogue "
        "and Chabad house at Chistye Prudy', with no year; chabad.org still lists him at the Michurinsky Prospekt house "
        "(251617, in its Jan 2005 batch upload). So not before 2003 if he began it. Firecrawl's agent found nothing "
        "dated.", after=2003),
    opn('extra-moscow-izmailovo', 'https://feor.ru/moskva/',
        "No dated source found yet (Dec 8): FEOR's Moscow page lists it with no year, and Firecrawl's agent found nothing "
        "dated."),
    opn('extra-russia-tver', feor('tver'),
        f"No year for its Chabad start found (Dec 8). {FEOR}Tver {F}: 'В августе 2001-го здание Тверской синагоги решением "
        "областной администрации ... было передано Тверской еврейской общине.' (in Aug 2001 the synagogue building was "
        "handed to the Tver Jewish community), so the community was running by then; when a Chabad rabbi first served it "
        "is not said."),
    # --- in the first online directory (July 22 2004), nothing more ---
    by2004('118244', f"{FEOR}Bryansk {F}: the community 'была официально зарегистрирована в 1992 г.' (was officially "
           f"registered in 1992). {CP}Rabbi Menachem Mendel Zaklas {F}: married in 5765 (2004-05), 'זמן קצר לאחר החתונה הם "
           "יצאו בשליחות הרבי לבריאנסק ... לפתוח שם בית חב\"ד' (shortly after the wedding they went to Bryansk to open a "
           "Chabad house), which is after this listing went up, so someone else, or FEOR, ran it before him."),
    by2004('118866', f"Chelyabinsk's school; {CP}Rabbi Meir Kirsh {F}: 'בשנת תש\"ע הביא את משפחת ר' יחיאל לויטין לשמש "
           "כשלוחים בעיר' (in 5770, 2009-10, he brought the Levitins, now named on this listing, as emissaries), after "
           "the listing; the community dates from Aug 1996 (118243)."),
    by2004('118869', f"A program of Chabad of Derbent (118307, whose first Chabad rabbi came in 1994); {FEOR}Derbent {F} "
           "dates a Sunday children's club to Jan 2004 ('В январе 2004 года при содействии ФЕОР начал работу воскресный "
           "детский клуб'), not said to be this."),
    by2004('118752'),
    by2004('119567'),
    by2004('118753', "Moscow's Cheder Menachem; no year found (Firecrawl's agent found none either)."),
    by2004('118755', "A program of the Marina Roshcha community (249438)."),
    by2004('118751'),
    by2004('118864', f"The Nizhny Novgorod community's school; the community's first Chabad emissary came in 1996 "
           f"(118301), Rabbi Shimon Bergman at Purim 1999 ({FEOR}Nizhny Novgorod)."),
    by2004('119575', "The mikveh linked to the Rebbe Rashab, who died in Rostov in 1920; no year for its Chabad use."),
    by2004('119572', "A kindergarten of the St. Petersburg community (117980, Rabbi Pewzner from July 1992)."),
    by2004('119869', "A kindergarten of the St. Petersburg community (117980, Rabbi Pewzner from July 1992)."),
    by2004('118920'),
    by2004('118865', f"Samara's school; {CP}Rabbi Shlomo Deutch {F}: he came to Samara in 5757 (1996-97) at Rabbi "
           "Lazar's invitation, so probably not before then."),
    # --- batch-uploaded listing dates, with notes ---
    batch('251063', f"No start year found. {CP}Rabbi Meir Moshe Tamarin {F}: 'בסוף שנת תשע\"א הרב תמרין פתח חלקת "
          "יהודית חדשה בבית עלמין במלחובקה' (at the end of 5771, 2011, he opened a new Jewish section in the Malakhovka "
          "cemetery, where the old one had been), after this listing went up, so the listing is the older cemetery."),
    batch('251617', f"No start year found. Now listed under Rabbi Shmuel Kuperman; {CP}him {F}: Rabbi Lazar brought him to "
          "Moscow in 5764 (2003-04), so not before then if he began it; he now runs the Chistye Prudy house."),
    batch('251256', f"No start year found. Now listed under Rabbi Daniel Ash; {CP}him {F}: he joined the St. Petersburg "
          "emissaries in 5767 (2006-07) and 'בשנת תשע\"א ייסד את בית חב\"ד ברובע פרומורסקי' (in 5771, 2010-11, founded "
          "the Chabad house in the Primorsky district). Both are after this listing went up, so the listing began under "
          "someone else (probably the city's Chabad house for Hebrew speakers, which he now runs)."),
    batch('249432', "No start year found. Lechaim (Oct 2005, Elul 5765) "
          f"(https://www.lechaim.ru/ARHIV/162/VZR/f05.htm) {FC}: 'Федерация еврейских общин СНГ открывает новый "
          "молодежный проект «Нецах».' (the FJC is opening a new youth project, Netzach), months after this listing "
          "went up, so the listing may have been edited later."),
    batch('249424', f"No start year found. {FEOR}Lipetsk {F}: 'С конца 1990-х в Липецке действует религиозная община.' "
          "(a religious community from the late 1990s) and 'В 2001 году создана молодежная еврейская организация. Открыта "
          "синагога.' (2001: a Jewish youth group set up; a synagogue opened). When a Chabad rabbi first served it is not "
          "said."),
    batch('249524', f"No start year found. {FEOR}Volgograd {F}, written about 2004: 'с реставрацией синагоги намечается "
          "открытие благотворительной столовой' (a charity canteen is planned once the synagogue is restored)."),
    batch('251701', "No start year found. The rabbi.ru site of Rabbi Avraham Grozman's Global Jewish On-line Center "
          "(249436, 2000 in the Rebbe's Impact)."),
    batch('251237', "No start year found. Rostov's community dates from the 1990s (117886); FEOR's Rostov page has "
          "Rabbi Chaim Friedman coming in 2003, not tied to this listing."),
    batch('6211984', "No start year found."),
    # --- later listings: sources say who came when, but not this listing's start ---
    fallback('2104600', f"No start year found. {FEOR}Ivanovo {F}: 'С февраля 2019 года, семья Шаламовых являются "
             "посланниками главного раввина России Берл Лазара в городе Иваново' (the Shalamovs, now on this listing, "
             "are emissaries in Ivanovo from Feb 2019), after the listing went up; the community 'с 1999 года – "
             "религиозная община' (a religious community from 1999)."),
    fallback('1018094', f"No start year found. {CP}Rabbi Yerachmiel Gorelik {F}: he went to Tyumen in 5771 (2010-11); "
             "his interview with STMEGI, 17 Nov 2021 (https://stmegi.com/article/ravvin-tyumeni-sogrevat-evreyskie-serdtsa-v-sibiri) "
             f"{FC}: 'Когда мы приехали в Тюмень в 2011 году, мы начали с малого.' (when we came to Tyumen in 2011, we "
             "started small). Both are after this listing went up. Earlier, Rabbi Aharon Gurevich was 'רב הראשי של מערב "
             f"סיביר והעיר טיומן' (chief rabbi of West Siberia and Tyumen) for about two years from 5761, 2000-01 ({CP}"
             "him)."),
    fallback('436791', f"No start year found. {FEOR}Ulyanovsk {F}: 'В 2009 силами Игоря Дабакарова, раввина Йосефа "
             "Марозова ... была открыта первая после 1932 года cинагога' (in 2009 the first synagogue since 1932 opened, "
             f"with Rabbi Yosef Marozov). {CP}Rabbi Binyamin Kalman Markovitz {F}, now on the listing: he came in 5783 "
             "(2022-23)."),
    fallback('6597990', f"No start year found. {FEOR}Naberezhnye Chelny {F}: 'Еврейская община существует с 2001 г.' "
             "(the Jewish community has existed since 2001), with no Chabad rabbi named or dated."),
    fallback('6764367', f"No start year found. {FEOR}Taganrog {F}: 'Еврейская община была образована в 1996 году на базе "
             "общества еврейской культуры «Лехаим».' (the community was formed in 1996 from the Lechaim cultural society); "
             "when a Chabad rabbi first served it is not said."),
    fallback('7085241', "No start year found. The Moscow community center's news (mjcc.ru, Jan 2025) reports a new "
             "synagogue building opened in Zelenograd at Chanukah; not its start."),
    fallback('579606'),
    fallback('266625'),
    fallback('5276354'),
    fallback('2638778'),
    fallback('7041399'),
    fallback('1684327'),
    fallback('7056188'),
    fallback('417748'),
    fallback('5688581'),
    fallback('4935712'),
    fallback('6671666'),

    # ======================= corrections to years already entered =======================
    e('118456', 1999, 'stated', feor('volgograd'), 'high',
      f"{FEOR}Volgograd {F}: 'Раввин Залман Иоффе приехал в Волгоград с семьей в мае 1999 года в качестве посланника "
      "Любавического ребе' (Rabbi Zalman Yoffe came to Volgograd with his family in May 1999 as the Rebbe's emissary); "
      "'12 июля 1999 года Волгоградская еврейская религиозная община во главе с раввином З. Иоффе была зарегистрирована' "
      "(the community was registered on 12 July 1999); 'До 1999 года структурированной еврейской общины в Волгограде "
      "фактически не существовало' (before 1999 there was in effect no organized community). His bio on the same page: "
      "'В 1996 году ... поехал в «шлихут» в Россию, в Нижний Новгород. Через три года ... в 1999 году стал раввином в "
      "Волгограде' (in 1996 he went on shlichus to Nizhny Novgorod; three years later, in 1999, he became rabbi in "
      "Volgograd). So the 5756 (1995-96) in Beis Moshiach's interview is when he came back to Russia, to Nizhny "
      "Novgorod. Corrected Dec 8.",
      [{'name': 'Rabbi Zalman Yoffe', 'role': 'founder', 'from': '1999'}], date='1999-05'),
    e('118301', 1996, 'stated', feor('volgograd'), 'medium',
      f"{FEOR}Volgograd, Rabbi Zalman Yoffe's bio {F}: 'В 1996 году по приглашению раввина Берл Лазара поехал в «шлихут» "
      "в Россию, в Нижний Новгород. Через три года работы в Нижнем Новгороде ...' (in 1996, at Rabbi Lazar's invitation, "
      "he went on shlichus to Nizhny Novgorod; after three years there he moved to Volgograd). FEOR's Nizhny Novgorod "
      "page: Rabbi Shimon Bergman 'В Пурим 1999 г. он переехал в Нижний Новгород' (moved there at Purim 1999), and the "
      "city's Jewish community has existed since 1989 (not said to be Chabad's then). MEDIUM: the first Chabad emissary "
      "known there, but nothing says no one came before him."),
    e('118307', 1994, 'stated', feor('derbent'), 'high',
      f"{FEOR}Derbent {F}: 'В 1994 году раввином города стал посланник Любавического Ребе Авраам Ильягуев. На смену "
      "раввину Ильягуеву пришел раввин Овадья Исаков.' (in 1994 the Rebbe's emissary Avraham Ilyaguev became the city's "
      "rabbi; Rabbi Ovadya Isakov, now on the listing, succeeded him). Isakov came in 5764 (2003-04, Chabadpedia), "
      "which is where the 2004 came from: a successor's arrival, not the start. Corrected Dec 8.",
      [{'name': 'Rabbi Avraham Ilyaguev', 'role': 'first rabbi', 'from': '1994'},
       {'name': 'Rabbi Ovadya Isakov', 'role': 'rabbi', 'from': '2004'}]),
    e('249762', 2002, 'stated', feor('malahovka'), 'high',
      f"{FEOR}Malakhovka {F}: 'В 2002 году в общину был направлен раввин Мойше Тамарин.' (in 2002 Rabbi Moishe Tamarin "
      f"was sent to the community; it had re-registered on 27 Apr 2001). {CP}Rabbi Meir Moshe Tamarin {F} agrees: "
      "'בשנת תשס\"ב יצאה משפחתו לשליחות במלחובקה' (in 5762 his family went on shlichus to Malakhovka). Corrected Dec 8.",
      [{'name': 'Rabbi Moshe Tamarin', 'role': 'founder', 'from': '2002'}], hebrewYear=5762),
    e('118303', 1997, 'stated', TAMARIN, 'medium',
      f"{FEOR}Kostroma (https://feor.ru/administrative-units/kostroma/) {F}: Rebbe's emissaries came to the city 'с начала "
      "1990-х' (from the early 1990s); the religious community's founding meeting was on 16 May 1994; 'Первым духовным "
      "наставником возрождающейся общины стал рав Мойше Тамарин, приезжавший из Москвы дважды в месяц на шабаты ... В "
      "2002 году раввином костромской общины стал р. Нисон Руппо.' (its first spiritual guide was Rav Moishe Tamarin, "
      f"who came from Moscow twice a month; in 2002 Nison Ruppo became its rabbi). {CP}Rabbi Meir Moshe Tamarin {F}: "
      "'בשנת תשנ\"ז הרב תמרין התחיל לשמש כשליח בעיר קוסטרומה, עד להגעתו של ר' ניסן רופו בשנת תשס\"ב' (in 5757, "
      "1996-97, he began serving as emissary in Kostroma, until Ruppo came in 5762). So the 2002 was Ruppo's arrival. "
      "MEDIUM: the year rests on Chabadpedia; FEOR names Tamarin first but gives no year. Corrected Dec 8.",
      [{'name': 'Rabbi Moshe Tamarin', 'role': 'first rabbi (visiting)', 'from': '1997'},
       {'name': 'Rabbi Nison Ruppo', 'role': 'rabbi', 'from': '2002'}], hebrewYear=5757),
    e('118300', 1997, 'stated', 'https://feor.ru/ravvins/gorelik-iczhak/', 'high',
      f"FEOR's page for Rabbi Yitzchak Gorelik {FC}: in 1996, at Rabbi Lazar's suggestion, he 'принимает на себя "
      "обязанность Главного раввина Татарстана и г. Казани, куда и переезжает ... сразу же после свадьбы. С 1997 г. и по "
      "настоящее время является Главным раввином Татарстана и г. Казани' (takes on the post of chief rabbi of Tatarstan "
      "and Kazan and moves there right after his wedding; chief rabbi from 1997). "
      f"{CP}Rabbi Nachum Yitzchak Gorelik {F}: 'בשנת תשנ\"ז יצא לשליחות בעיר קאזאן' (in 5757, 1996-97, he went to "
      "Kazan). FEOR's Kazan page: the religious community was registered in March 1990, before any Chabad rabbi. "
      "Corrected Dec 8 (the Rebbe's Impact had 2000).",
      [{'name': 'Rabbi Yitzchak Gorelik', 'role': 'founder', 'from': '1997'}], hebrewYear=5757),
    e('118554', 2001, 'stated', feor('omsk'), 'high',
      f"{FEOR}Omsk {F}: the old synagogue 'с сентября 2001 по ноябрь 2018 года здесь находилась резиденция Главного раввина "
      "Омска и Омской области Ошера Кричевского, с приездом которого еврейская жизнь оживилась' (from Sept 2001 to Nov "
      "2018 it was the residence of Omsk's chief rabbi, Osher Krichevsky, whose arrival revived Jewish life). Merkos's "
      "records also give 2001.",
      [{'name': 'Rabbi Osher Krichevsky', 'role': 'founder', 'from': '2001', 'until': '2018'}], date='2001-09'),
    e('118640', 2003, 'stated', feor('tolyatti'), 'high',
      f"{FEOR}Togliatti, Rabbi Meier Fischer's bio {F}: 'Приехал в Тольятти в 2003 году. ... Раввин открыл общинный "
      "центр, школу и детский сад' (he came to Togliatti in 2003 and opened the community center, a school and a "
      "kindergarten; before that he helped in Nizhny Novgorod). The page also has the Or Avner school and kindergarten "
      "opening in Sept 2004. Corrected Dec 8 (the Rebbe's Impact had 2000).",
      [{'name': 'Rabbi Meier Fischer', 'role': 'founder', 'from': '2003'}]),
    e('118286', 1998, 'stated', KUBITSHEK, 'medium',
      f"{CP}Rabbi Yaakov Meir Kubitshek {F}: rabbi of Saratov 'החל משנת תשנ\"ח' (from 5758) and 'לקראת סוף שנת תשנ\"ח "
      "יצאו לשליחות בעיר סראטוב' (toward the end of 5758, summer 1998, they went to Saratov). vsesinagogi.ru "
      f"(https://vsesinagogi.ru/ravviny/saratov/kubitshek-yaakov-meir/) {FC}: 'В 1998 году ... занял должность Главного "
      "раввина саратовской общины'. MEDIUM (two secondary sources that agree). the Rebbe's Impact had 1997.",
      [{'name': 'Rabbi Yaakov Meir Kubitshek', 'role': 'founder', 'from': '1998'}], hebrewYear=5758, season='summer'),
    e('249485', 2001, 'stated', feor('saratov'), 'medium',
      f"{FEOR}Saratov {F}: 'В 2001 году в Саратове открыты еврейская школа и еврейский детский сад.' (in 2001 a Jewish "
      "school and kindergarten opened in Saratov). MEDIUM: the Rebbe's Impact give 2006 for this school (perhaps a later "
      "move or its Or Avner name); FEOR's year is the opening."),
    e('234347', 2003, 'stated', feor('irkutsk'), 'high',
      f"{FEOR}Irkutsk {F}: Rabbi Aharon Wagner 'с 2003 он является главным раввином Иркутской области' (from 2003 he is "
      f"chief rabbi of the Irkutsk region). {CP}him {F}: 'ובחודש תשרי תשס\"ד ייסדו בית חב\"ד באירקוצק' (in Tishrei 5764, "
      "Sept-Oct 2003, they founded the Chabad house in Irkutsk). the Rebbe's Impact also give 2003.",
      [{'name': 'Rabbi Aharon Wagner', 'role': 'founder', 'from': '2003'}], hebrewYear=5764, date='2003-10'),
    e('118302', 1997, 'stated', feor('ekaterinburg'), 'high',
      f"{FEOR}Yekaterinburg {F}: 'В сентябре 1997 г. Зелиг Ашкенази был назначен на должность Главного раввина г. "
      "Екатеринбурга' (in Sept 1997 Zelig Ashkenazi was appointed chief rabbi) and 'В 1997 г. по инициативе раввина "
      "Ашкенази был открыт «Екатеринбургский еврейский общинный центр «Синагога»' (in 1997 the community center opened "
      "on his initiative). Chabadpedia (5757) and the Rebbe's Impact also give 1997.",
      [{'name': 'Rabbi Zelig Ashkenazi', 'role': 'founder', 'from': '1997'}], date='1997-09'),
    e('249533', 1999, 'stated', feor('ekaterinburg'), 'high',
      f"{FEOR}Yekaterinburg {F}: 'В 1999 г. по инициативе раввина Ашкенази впервые в истории Урала открылся еврейский "
      "общеобразовательный комплекс по ул. Рассветная 13б, в который входят: гимназия, детский сад и ясли.' (in 1999 the "
      "Jewish school complex opened: gymnasium, kindergarten and nursery). the Rebbe's Impact also give 1999."),
    e('4163520', 2003, 'stated', feor('krasnodar'), 'high',
      f"{FEOR}Krasnodar {F}: 'В сентябре 2003 году в Краснодар – впервые в постреволюционной истории города – приехал "
      "раввин, чтобы осуществлять деятельность духовного лидера общины. Было арендовано здание, которое сегодня является "
      "синагогой.' (in Sept 2003 a rabbi came to lead the community, the first since the revolution; the building then "
      "rented is today's synagogue); in Aug 2008 the community, led by Rabbi Shneor Segal, moved to its own building. "
      "Rabbi Mendel Lazar, on this listing, came in Dec 2018 (his bio there), which is where the 2018 came from: a "
      "successor's arrival. Corrected Dec 8.",
      [{'name': 'Rabbi Shneor Segal', 'role': 'rabbi', 'from': 'by 2008'},
       {'name': 'Rabbi Menachem Mendel Lazar', 'role': 'rabbi', 'from': '2018'}], date='2003-09'),
    e('118309', 1991, 'stated', KOGAN, 'low',
      f"{CP}Rabbi Yitzchak Kogan {F}: 'בשנת תשנ\"א, בברכת הרבי חזר לרוסיה, שם גאל את בית הכנסת בלשייא ברונייא לקהילה "
      "היהודית, והקים מרכז יהודי ענק בבית כנסת' (in 5751, 1990-91, with the Rebbe's blessing he returned to Russia, "
      "where he won back the Bolshaya Bronnaya synagogue for the community and set up a large Jewish center in it). "
      "LOW: the year is his return; the synagogue's handover may be a little later. Merkos's 1880 is the building's era "
      "(a private synagogue then), not Chabad's center. Corrected Dec 8.",
      [{'name': 'Rabbi Yitzchak Kogan', 'role': 'founder', 'from': '1991'}], hebrewYear=5751),
    rng('249344', GORIN,
        f"{CP}Rabbi Boruch Gorin {F}: he founded the Lechaim magazine about 5751 (1990-91) and 'בשנת תשנ\"ד סיים את לימודיו "
        "בישיבה ... ובהמשך, ייסד גם בית הוצאה לאור תחת אותו שם' (finished yeshiva in 5754, 1993-94, and later also "
        "founded a publishing house of the same name). Lechaim's note on Knizhniki (https://lechaim.ru/events/80709/) "
        f"{FC} calls him in 2007 'директором одноименного издательства' (director of the publishing house of the same "
        "name). So not before 1994; Merkos's 1992 is too early.", after=1994, by=2007),
    rng('extra-russia-tula', feor('tula'),
        f"{FEOR}Tula {F}: 'В феврале 2000 года в Туле была создана, а 31 марта того же года зарегистрирована Тульская "
        "еврейская община (ФЕОР).' (the Tula FEOR community was set up in Feb 2000) and 'Раввин Зеев Вагнер занимал пост "
        "раввина общины с 2012 по 2015 годы' (Rabbi Zeev Wagner was its rabbi 2012-15); Rabbi Shimshon Romanovsky from "
        "Nov 2015, which is where the 2015 came from: a successor's arrival. Between 2000 (FEOR's community) and 2012 "
        "(its first named rabbi). Corrected Dec 8.",
        [{'name': 'Rabbi Zeev Wagner', 'role': 'rabbi', 'from': '2012', 'until': '2015'},
         {'name': 'Rabbi Shimshon Romanovsky', 'role': 'rabbi', 'from': '2015'}], after=2000, by=2012),
    e('118305', 1998, 'stated', feor('orenburg'), 'medium',
      "FEOR's Orenburg page has two years: Rabbi Goel Meyers's bio 'В 1998 году, в возрасте 24 лет приехал с семьей на "
      "постоянное место жительство в Оренбург' (in 1998, aged 24, he moved to Orenburg) and the city history 'В 1999 г. "
      "в город приехал раввин Гоел Майерс' (in 1999 Rabbi Goel Meyers came to the city). MEDIUM while they disagree. "
      "Lowered Dec 8."),
])

# Batch-uploaded on Jan 6 2005 (Russia's network typed in at once), nothing found: schools, kindergartens, camps,
# soup kitchens and Moscow programs under dated communities.
B.update(dict(batch(i) for i in [
    '249409', '249421', '249439', '249466', '249510', '249766', '250895', '250897', '250901', '250918', '250966',
    '251070', '251071', '251073', '251078', '251128', '251161', '251184', '251257', '251268', '251344', '251393',
    '251669']))

und = [i for i, r in ROWS.items() if i not in FY]
missing = sorted(set(und) - set(B))
print(len(B), 'entries; undated without an entry:', missing)
from collections import Counter
print(Counter(v['confidence'] for v in B.values()))
json.dump(B, open('work/founding-years/batches/ru-01.json', 'w'), ensure_ascii=False, indent=1)
