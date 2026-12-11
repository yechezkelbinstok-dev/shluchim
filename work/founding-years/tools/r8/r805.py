# Round 8, batch 5 (Dec 11): start years for undated houses outside Israel (second world sweep)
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

def win(i, src, note, by=None, after=None):
    """Not a start year: narrows the window only (by = existed by; after = began after)."""
    e = copy.deepcopy(fy[i])
    if by is not None: e['by'] = by
    if after is not None: e['after'] = after
    if by is not None and e.get('confidence') == 'by2004' and by < 2004:
        e['confidence'] = 'range'; e['how'] = 'range'
    e['note'] = note + " (" + src + ") " + (e.get('note') or '')
    out[i] = e

put('118244', 1994, 'anniversary', 'low', 'https://www.lechaim.ru/ARHIV/92/fede.htm',
    "Lechaim (FEOR's magazine), issue 92, Dec 1999/Jan 2000, 'Праздник Хануки в Брянске' (read Dec 11 through Firecrawl, the quote checked on the page): "
    "'Для брянской еврейской общины 1999 год стал в какой-то степени юбилейным. Пять лет назад, когда в город приехал раввин Ицхак Ройтман, "
    "для нее началась новая жизнь' (five years ago, when Rabbi Yitzchak Roitman came to the city). Jewish.ru interview with Roitman, Aug 2003 "
    "(https://jewish.ru/ru/interviews/articles/11511/): 'После девяти лет жизни в этом городе' (after nine years living in this city), which also counts back to 1994. "
    "Roitman built the Chabad library site chassidus.ru, his school was paid for by Or Avner and FEOR, and his synagogue on Uritskogo Street was listed as "
    "'Lubavitch Synagogue of Bryansk' by 2000 (Jewish Travel Guide 2000); Menachem Mendel Zaklas replaced him in 2006 (REGNUM via yansk.ru, 7 Jun 2011, "
    "which says the community 'активно начала действовать в 2000 году благодаря раввину Ицхаку Ройтману'). Low: both years are counted back from "
    "'X years', and no source says outright that Roitman came as a Chabad rabbi.")

win('117774', 'https://chabadpedia.co.il/index.php?title=%D7%A9%D7%9E%D7%90%D7%99_%D7%A2%D7%A0%D7%93%D7%A2',
    "Not a start year (Dec 11): Chabadpedia, the article on Rabbi Shamai Ende (read Dec 11 through Firecrawl, the quote checked on the page): "
    "'בכ' טבת תשמ\"ו יצא בשליחות הרבי לפאולו, שם למד כשנה ב\"כולל\" ... ולאחר מכן פתח בית חב\"ד בעיר סנטו אנדרה' (on 20 Tevet 5746, "
    "Dec 1985/Jan 1986, he went to São Paulo, studied about a year in the kollel, and then opened the Chabad house in Santo André). "
    "No year is given for the opening, and the same article also has him in a kollel in Crown Heights for two years after his 5746 wedding, "
    "so the order is unclear. So it began after 1986.", after=1986)
win('119817', 'https://www.allodons.fr/incendie-beth-habad-noisy/c-3372-t-25558?locale=en',
    "Not a start year (Dec 11): AlloDons appeal after the Purim fire (about 2023; read Dec 11 through Firecrawl, the quote checked on the page): "
    "'Forty years ago, a young medical student got the revelation of his life when he met the Rebbe in Yechidus ... This man became Chabad and "
    "founded in his own house one of the first Beis Chabad in France ... Dr./Rabbi David Benchetrit' and 'the construction of a Mikve in their "
    "garden in 5748-1988'. No year for the founding itself; it was running by 1988.", by=1988)

json.dump(out, open(1, 'w'), ensure_ascii=False, indent=1)
