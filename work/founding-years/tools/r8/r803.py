# Round 8, batch 3 (Dec 10): start years for undated houses outside Israel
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

put('5321982', 2022, 'opening', 'high',
    'https://www.chabadwestside.org/templates/articlecco_cdo/aid/5330336/jewish/The-Chabad-Annex.htm',
    "Chabad of the West Side's own page 'The Chabad Annex' (read Dec 10 through Firecrawl, the quote checked on the page): "
    "'Chabad of the West Side's Annex opened up in 2022.' (676 Amsterdam Ave., corner of 93rd Street). A report of the time "
    "agrees: West Side Rag, 22 Jan 2022, 'Openings: ... Chabad of the UWS ...': 'Chabad of the Upper West Side has opened an "
    "annex on the corner of 93rd and Amsterdam' (https://www.westsiderag.com/2022/01/22/openings-le-french-wine-shop-el-fish-shack-miriam-chabad-of-the-uws-just-food-for-dogs, "
    "seen in a Firecrawl search result). The same year as its chabad.org listing (2022-06-19), not after it.")
json.dump(out, open(1, 'w'), ensure_ascii=False, indent=1)
