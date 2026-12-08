# Batch it-01 (Dec 8): Italy (and Malta) founding years. The 17 listings with no entry, plus the 18 years that rested
# only on the Rebbe's Impact (therebbesimpact.com) checked against Chabad Italy's own history and other sources.
# Run from the repo root *before* merging batches/it-01.json, or the "Was ... Earlier note" parts get doubled.
import json

FY = json.load(open('data/founding-years.json'))['centers']
ROWS = {r[0]: r for r in json.load(open('web/data/research.json'))['rows'] if r[4] in ('ITA', 'MLT')}
LD = json.load(open('data/chabad-listing-dates.json'))['dates']
F = "(read Dec 8, the quote checked on the page)"
FC = "(read Dec 8 through Firecrawl, the quote checked on the page)"
FS = "(seen Dec 8 in a Firecrawl search result; the page refuses a plain fetch)"
CIT = ("Chabad Italy's own history page (https://www.chabad.it/about, the site of Merkos L'Inyonei Chinuch Italia, "
       "Chabad's national body in Italy) " + F + ": ")
CP = "Chabadpedia (the Chabad wiki encyclopedia), the article on "
PB = "Chabad Piazza Bologna's history of Chabad in Rome (https://chabadpbrome.com/about/) " + F + ": "
OBIT = ("Chabad.org News, Rabbi Gershon Mendel Garelik's obituary, Feb 2021 (https://www.chabad.org/news/article_cdo/aid/"
        "5045087) " + FC + ": ")


def e(i, year, conf, source, note, people=None, how='stated', **kw):
    old = FY.get(i)
    if old:
        d = dict(old)
        if old.get('note'):
            note = note + f" Was {old.get('year') or 'no year'} {old['confidence']}. Earlier note: " + old['note']
    else:
        r = ROWS[i]
        d = {'name': r[1], 'city': r[2], 'shetach': 'italy', 'people': []}
    d.update({'year': year, 'confidence': conf, 'source': source, 'how': how, 'note': note})
    d.update(kw)
    if people:
        d['people'] = people
    return i, d


def add(i, text):
    d = dict(FY[i])
    d['note'] = d['note'] + ' Checked Dec 8 (it-01): ' + text
    return i, d


def fallback(i, note):
    return e(i, None, 'fallback', f'https://www.chabad.org/jewish-centers/{i}',
             note + f" No start year found; its chabad.org listing went up {LD[i]}, kept as `listed`.",
             how='listing', listed=LD[i])


def by2004(i, note):
    return e(i, None, 'by2004', f'https://www.chabad.org/jewish-centers/{i}',
             note + " Its chabad.org listing is in the first online directory (July 22 2004), so it existed by then; "
             "by-2004 category, never a year (owner, Dec 8).", how='range', by=2004)


GAR = [{'name': 'Rabbi Gershon Mendel Garelik', 'role': 'founder', 'from': '1958'},
       {'name': 'Bassie Garelik', 'role': 'founder', 'from': '1958'}]

B = dict([
    # ---------------- Milan ----------------
    e('117862', 1958, 'high', 'https://www.chabad.org/news/article_cdo/aid/5045087',
      OBIT + "the Rebbe 'sent them to establish and direct Chabad-Lubavitch of Milan in December of 1958' and 'On Dec. 1, "
      "that year corresponding to the 19th of Kislev, ... the Gareliks arrived in Milan to begin their work.' The Merkos "
      "school's history page (scuoladelmerkos.it/la-storia) and Chabad Italy's own history agree: the first shluchim "
      "came 'nel dicembre del 1958'. Chabadpedia: he left New York on 11 Kislev 5719. The Rebbe's Impact had 1959, a "
      "year late. Earlier still, Rabbi Yaakov Gansburg, a shochet, settled in Milan at the Previous Rebbe's instruction "
      "after 1946 (before 1950) and is called 'the first emissary of our Rebbes in the country' (Chabadpedia, Chabad "
      "Italy), but he served as the community's shochet and no source dates him; 1958 is when Chabad of Milan itself was "
      "set up.", GAR, date='1958-12-01', hebrewYear=5719),
    e('119524', 1959, 'high', 'https://www.chabad.org/news/article_cdo/aid/5045087',
      OBIT + "'When she sought to open a Jewish summer camp in the summer of 1959 ... that summer the first Camp Gan Israel "
      "in Europe opened its doors' (at a house on Lake Lugano bought by Carlo Zippel; 10 campers). Lubavitch.com's "
      "obituary: 'by that summer, they had established a camp'. Chabadpedia: the Rebbe spoke of it at the 13 Tammuz "
      "5719 farbrengen. Since 1976 the camp has been at Villa Bozio in Tuscany.", GAR, date='1959-07'),
    e('117861', 1959, 'medium', 'https://scuoladelmerkos.it/la-storia/',
      "The Scuola del Merkos's own history page " + F + ": 'La Scuola del Merkos nasce a Milano alla fine degli anni "
      "’50' (the school was born in Milan at the end of the 1950s): Bassie Garelik, who came in Dec 1958, opened a "
      "preschool 'prima nel salotto di casa, poi in Via Poerio, prima sede della Scuola del Merkos' (first in her living "
      "room, then in Via Poerio). The Rebbe's Impact gives 1959 for the Merkos Schools Dept. (119521). 'End of the "
      "1950s' with a Dec 1958 arrival means 1959, but no source gives the year itself, so MEDIUM.", GAR),
    add('119521', "The Scuola del Merkos's history page (scuoladelmerkos.it/la-storia) " + F + " says the school was born "
        "'alla fine degli anni ’50', from Bassie Garelik's preschool (the Gareliks came Dec 1958). That agrees with "
        "1959; left MEDIUM."),
    e('117860', 1988, 'high', 'https://www.chabad.it/about',
      CIT + "'Nel 1983, fu il turno di Rav Shaikevitz ... Alla morte di Rebbetzin Chaya Mushka Schneerson [Feb 1988] ... "
      "fondò Beit Chabad Milano in via Luigi Soderini.' " + CP + "Rabbi Chaim Moshe Mordechai Shaikevitz: the couple "
      "began work in 5744 (1983-84), 'שהתמסדה באופן מלא בשנת תשמ\"ח עם הקמת הבית חב\"ד המרכזי בעיר' (made fully "
      "formal in 5748 with the founding of the central Beit Chabad, dedicated to Rebbetzin Chaya Mushka). The Rebbe's "
      "Impact also gives 1988.",
      [{'name': 'Rabbi Moshe Shaikevitz', 'role': 'founder', 'from': '1988'}], hebrewYear=5748),
    e('118915', 1980, 'high', 'https://www.chabad.it/about',
      CIT + "Rabbi Avrohom Hazan 'assunse la direzione dell'Organizzazione Giovanile Lubavitch nel 1980 e nello stesso "
      "anno fondò il centro Enzo Modena' (took over Lubavitch Youth in 1980 and the same year founded the Enzo Modena "
      "center). The Rebbe's Impact had 2004, which is wrong.",
      [{'name': 'Rabbi Avrohom Hazan', 'role': 'founder', 'from': '1980'}]),
    e('118507', 1994, 'high', 'https://www.chabad.it/about',
      CIT + "Rabbi Avrohom Hazan 'nel 1994 aprì il centro Beith Menachem' (opened the Beit Menachem center in 1994). The "
      "Rebbe's Impact also gives 1994.", [{'name': 'Rabbi Avrohom Hazan', 'role': 'founder', 'from': '1994'}]),
    e('279275', 1994, 'high', 'https://www.freeebrei.com/home/gli-editori/editori-specializzati-in-cultura-ebraica/mamash-edizioni-ebraiche',
      "Free Ebrei's publishers' directory, its page on Mamash " + F + ": 'Nel 1994 il Centro DLI ... ha deciso di "
      "estendere la propria attività pubblicando libri di studio ... Nasce così la casa editrice MAMASH Edizioni "
      "Ebraiche' (in 1994 ... so the Mamash publishing house was born). Rabbi Shlomo Bekhor's own bio (mamash.it/"
      "biography) has him coming to Italy in 1990 and then founding Mamash. The Rebbe's Impact also gives 1994.",
      [{'name': 'Rabbi Shlomo Bekhor', 'role': 'founder', 'from': '1994'}]),
    e('831709', 1996, 'high', 'https://www.naarisraelmilancenter.com/',
      "Naar Israel's own site " + FS + ": 'Founded in 1996 by Rabbi Shalom Elmaleh z\"l, Naar Israel is a Chabad House, "
      "Cultural Center and Synagogue ... in Piazza Castello n°5.' The Rebbe's Impact had 1997.",
      [{'name': 'Rabbi Shalom Elmaleh', 'role': 'founder', 'from': '1996'}]),
    e('637844', 1966, 'low', FY['637844']['source'],
      CP + "Rabbi Yitzchak Belinow: in 5726 (1966) the couple settled in Milan at the Rebbe's instruction and worked "
      "in education under Rabbi Garelik; he is the rabbi of the Beit HaLevi synagogue. So 1966 is his arrival in "
      "Milan; nothing dates the synagogue itself, which is at Via Soderini 21, the street where Beit Chabad Milan was "
      "set up in 1988. LOW until the synagogue is dated."),
    add('118254', "Chabad Italy's history (chabad.it/about) says Rabbi Moshe Shaikevitz also 'Fondò inoltre una Yeshiva "
        "locale', and Chabadpedia lists the yeshiva and 'בית התלמוד' among his institutions, with no year. Left MEDIUM."),
    e('1422814', None, 'range', 'https://chabadpedia.co.il/wiki/' + 'שמואל_אלכסנדר_סנדר_וילשאנסקי',
      CP + "Rabbi Sender Wilschansky: 'מונה בשנת תשס\"ט להנהלת הסמינר החב\"די לבנות' (in 5769, 2008-09, he was "
      "appointed to the management of the Chabad girls' seminary); Chabad Italy's history has Rabbi Moshe Shaikevitz "
      "as the Beth Hanna seminary's administrator. So it was running by 2009, before its Jan 2011 listing. No start "
      "year.", how='range', by=2009, listed=LD['1422814']),
    fallback('5763992', "Hamakom Chabad Center (Rabbi Levi Yitzchok Hazan, Milan): no dated source found (Dec 8)."),
    fallback('6659014', "JIM (Rabbi Michael Nazrolai, Milan): no dated source found (Dec 8)."),
    fallback('6963272', "Beit Chabad Central Milan (Rabbi Joel Bassali): its site (beitchabadcentralmilan.com) gives no "
             "year (Dec 8)."),
    e('extra-italy-milan-chai-center', None, 'open', 'https://www.chabad.it/about',
      "No dated source found yet (Dec 8). Chai Center Milano (Rabbi Sender Wilschansky) has no chabad.org listing, so "
      "there is no listing date either.", how='not-found'),
    # ---------------- Rome ----------------
    e('118623', 1976, 'high', 'https://www.chabad.it/about',
      CIT + "'Nel 1976, il Rebbe, inviò il rabbino Itzchak Hazan a stabilire una presenza ufficiale di Chabad a Roma' "
      "(in 1976 the Rebbe sent Rabbi Yitzchak Hazan to establish Chabad's official presence in Rome), at first to help "
      "the Soviet Jewish refugees waiting in Italy. " + PB + "'In 1976, the Lubavitcher Rabbi sent Rabbi and Mrs. "
      "Yitzhak Hazan to establish the official presence of Chabad in Rome.' " + CP + "Yitzchak Hazan: began in 5737 "
      "(Sept 1976 to Sept 1977). Earlier, in 1963, the Rebbe sent Rabbi Eliyahu Ouazana to Rome as a shochet and "
      "teacher, at Chief Rabbi Toaff's request; he served the Jewish community, not a Chabad center.",
      [{'name': 'Rabbi Yitzchak Hazan', 'role': 'founder', 'from': '1976'},
       {'name': 'Sarah Hazan', 'role': 'founder', 'from': '1976'}]),
    by2004('119257', "Rome's Computer Center and Torah Lessons, a branch of Chabad of Rome (1976). Chabadpedia lists "
           "'a computer center for Chassidus studies' among Rabbi Yitzchak Hazan's institutions, with no year."),
    e('224356', None, 'fallback', 'https://www.chabad.org/jewish-centers/224356',
      "Bet Hatalmud, Rome (a branch of Chabad of Rome) at Via Cesare Balbo 33, the Ashkenazi Agudah synagogue of via "
      "Balbo that Rabbi Yitzchak Hazan served from 1976 (Chabad Italy's history); the learning institute itself is not "
      f"dated. Its chabad.org listing went up {LD['224356']}, kept as `listed`.", how='listing', listed=LD['224356']),
    add('117863', PB + "'In the 2000s, Rabbi Shalom and Mrs. Hazan founded Chabad Monteverde with a synagogue'. "
        "Chabad Italy's Italian page says 'Nel 2000' for both Monteverde and Canarutto's house, probably a rendering of "
        "'in the 2000s'. Neither gives a year; left LOW."),
    add('222991', PB + "Rabbi Ronnie Canarutto 'became the Rabbi of a synagogue in the Viale Libia area' in the 2000s. "
        "Chabadpedia: ordained in 2001, then a year of kollel in Paris; first rabbi of the via Garfagnana synagogue, "
        "and about 2010 of the new via Tripolitania synagogue (Viale Libia area). Consistent with 2004; left MEDIUM."),
    add('854992', CIT + "Chabad Piazza Bologna was founded 'nel dicembre del 2008, Chanukkà 5769' by Rabbi Menachem and "
        "Rivkie Lazar; its own about page says the same. Agrees."),
    e('6660106', 2024, 'medium', 'https://chabadpedia.co.il/wiki/' + 'אהרן_מיכאל_קנרוטו',
      CP + "Rabbi Aharon Michoel (Ronnie) Canarutto: 'בשנת 2024 פתח בית חב\"ד בגטו היהודי של רומא' and its dedication was "
      "on 'יום ראשון, י\"ד בכסלו תשפ\"ה (15 בדצמבר 2024)' (Sunday, 14 Kislev 5785, Dec 15 2024). Chabad Italy's news "
      "(chabad.it/en/news/inaugurazione-bet-chabad-ghetto-roma, undated) reports the inauguration. Its listing went up "
      "Jan 1 2025. One dated source, so MEDIUM.",
      [{'name': 'Rabbi Aharon (Ronnie) Michoel Canarutto', 'role': 'founder', 'from': '2024'}],
      date='2024-12-15', hebrewYear=5785),
    fallback('7214805', PB + "'In recent years ... Rabbi Meir and Mrs. Shaikevitz opened Chabad Hamerkaz in the center "
             "of Rome', with no year."),
    add('5418539', PB + "'In recent years also Rabbi Zalmen and Mrs. Springer joined the team of Chabad in Rome as "
        "Rabbi of the synagogue in the Parioli area', with no year. Left MEDIUM."),
    # ---------------- elsewhere ----------------
    e('7085908', 1975, 'high', 'https://crownheights.info/chabad-news/937145/a-new-chapter-for-jewish-life-in-historic-bologna/',
      "CrownHeights.info, Feb 12 2026 " + F + ": 'Chabad activities in Bologna began in 1975, when Rabbi [Eliyahu "
      "David Bornstein] arrived there to reach Jewish students at the university. Just before Chanukah this year, Rabbi "
      "[Levi Braun] moved to the northern Italian city to continue that mission'; a reader's comment: 'They served "
      "selflessly for 50 years until appointing The wonderful Rabbi & Mrs Braun.' " + CIT + "'Nel 1975, arrivò a "
      "Bologna Rav Borenstein per aiutare ed avvicinare gli studenti'. Chabadpedia has the Bornsteins opening a Chabad "
      "house and kosher restaurant in Bologna near 10 Shevat 5736 (Jan 1976). The community's year is its first Chabad "
      "rabbi's (owner's rule), not the Brauns' arrival in Dec 2025, which the Rebbe's Impact gave.",
      [{'name': 'Rabbi Eliyahu David Bornstein', 'role': 'founder', 'from': '1975'},
       {'name': 'Rabbi Levi Braun', 'role': 'director', 'from': '2025'}]),
    add('118209', "Patrick Comerford's blog, Nov 2021 (patrickcomerford.com/2021/11/the-beit-chabad-stands-beside.html) "
        + F + ": 'The Chabad of Venice is celebrating 30 years'; its own site (jewishvenice.org/chabad-of-venice) "
        "speaks of 'the past 30 years'; Chabad Italy's history: 'Nei primi anni ’90, si stabilirono a Venezia Rav Rami "
        "Banin e la Rebbetyzin Banin per fondare il Beit Chabad di Venezia' (in the early 1990s). These agree with "
        "1991, but the same page also says Rabbi Avrohom Hazan 'nel 1995 fondò il Beit Chabad nel Ghetto di Venezia' "
        "(probably the Ghetto premises). Round anniversaries only; left MEDIUM."),
    by2004('119525', "Venice's Chabad House synagogue, a branch of Chabad of Venice (early 1990s, see 118209); "
           "Chabadpedia: the yeshiva that serves as its shul opened in 5758 (1997-98)."),
    add('118457', CIT + "Rabbi Ariel Haddad 'fu nominato Shliach per Chabad Trieste dal Rebbe Menachem Mendel "
        "Schneerson' (named by the Rebbe, so by 1994) and became chief rabbi of Slovenia's Jewish community in 2003. "
        "No year for Trieste; left MEDIUM."),
    by2004('119290', "Beit Daniel, a synagogue in Valenza under Merkos L'Inyonei Chinuch (Milan); no personnel listed and "
           "no source found."),
    e('2015539', 2012, 'high', 'https://crownheights.info/shlichus/392264/chabad-on-the-harbor-a-visit-to-malta/',
      "CrownHeights.info, July 8 2013 " + F + ": 'The Segals ... moved to Malta in December with their three children. "
      "They specifically asked to go to a country in which Chabad did not already have a presence' and 'until the "
      "Segals arrived, there was no rabbi'. December 2012; the listing went up Oct 23 2012, just before. The Rebbe's "
      "Impact also gives 2012.", [{'name': 'Rabbi Chaim Segal', 'role': 'founder', 'from': '2012'},
                                  {'name': 'Chaya Mushka Segal', 'role': 'founder', 'from': '2012'}], date='2012-12'),
    fallback('6519995', "Chabad Como (Rabbi Yosef Yitzchak Labi, who also runs Chabad of Garda): a DansDeals forum "
             "thread calls Chabad of Lake Como 'newly opened', but it could not be read (403)."),
    fallback('7106206', "Chabad Napoli & South Italy (Rabbi Yisroel Piha): its site (kosherinnapoli.com) gives no year "
             "(Dec 8)."),
])
for k, v in B.items():
    if v.get('year') is None and 'year' in v and v['confidence'] in ('fallback', 'by2004', 'open', 'range'):
        v['year'] = None
print(len(B), sum(1 for v in B.values() if v.get('year')))
json.dump(B, open('work/founding-years/batches/it-01.json', 'w'), ensure_ascii=False, indent=1)
