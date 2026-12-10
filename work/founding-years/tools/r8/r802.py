# Round 8, batch 2 (Dec 10): start years for undated houses outside Israel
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

put('119957', 1980, 'anniversary', 'medium',
    'https://patch.com/new-jersey/morristown/hasidic-synagogue-awaiting-first-torah-in-30-years',
    "Congregation Levi Yitzchok, Morristown (the community shul at the Rabbinical College of America, 226 Sussex Ave.). "
    "Morristown Patch, 31 Aug 2010, 'Hasidic Synagogue Awaiting First Torah in 30 Years' (read Dec 10, plain fetch, the "
    "quote checked on the page): 'the first Torah scroll in Congregation Levi Yitzchok of Morristown's 30-year history'; "
    "CrownHeights.info, 17 Aug 2010, 'Morristown Shul Buys First Sefer Torah After 30 Years!': 'after thirty years in "
    "existence, the community Shul of Morristown, Bais Hamikdash, Bais Haknesset, Congregation Levi Yitzchok, is still "
    "without its own Sefer Torah' (Rabbi Zalmen Wilschanski, its rabbi). Counted back from 2010, a round number, so "
    "medium. COLlive, 22 Feb 2026: Rabbi Chaim Schapiro installed as its Rav after Rabbi Wilschanski, who led it 'for "
    "decades', died in 2024; the Rebbe gave his bracha to name the shul after his father. An older line, 'Lubavitch "
    "Synagogue, 226 Sussex Ave.' (American Jewish Organizations Directory, 1978), is at the yeshiva's address; whether that is this congregation or "
    "the yeshiva's own minyan is not said.",
    new={'name': 'Congregation Levi Yitzchak', 'city': 'Morristown', 'shetach': 'new-jersey'})

json.dump(out, open(1, 'w'), ensure_ascii=False, indent=1)
