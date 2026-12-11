# Round 8, batch 6 (Dec 11): Chabadpedia full-text search pass (Nicosia corrected to 2016; Agadir window)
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

up('extra-cyprus-nicosia', 2016, 'news', 'high', 'https://chabad.info/news/130581/',
    "Chabad.info, 14 Mar 2016, 'חגיגה של קדושה: נחנך בית חב\"ד ניקוסיה, קפריסין' (read Dec 11 through Firecrawl, the quote checked on the page): "
    "'הכריז בליל ר\"ח אדר שני ה'תשע\"ו ... השליח והרב הראשי לקפריסין הרב אריה זאב רסקין על פתיחת בית חב\"ד החדש בקפריסין, בעיר ניקוסיה' "
    "(on the night of Rosh Chodesh Adar II 5776, March 2016, the chief shliach Rabbi Arie Zeev Raskin announced the opening of the new Chabad house in Nicosia), "
    "with 'השליח החדש לניקוסיה הרב יעקב דייטש' (the new shliach to Nicosia, Rabbi Yaakov Deitsch). HIGH (a report of the time). "
    "So its first Chabad rabbi was Deitsch in 2016; Rabbi Mendy Raskin came in 2019 to run its programs (CrownHeights.info, 29 Jul 2019), "
    "which was the year used before. Found Dec 11 through the Round 8 search pass (the house Chabad on Campus Nicosia, 7501580, Rabbi Chalom Benmoussa, is a separate listing and still has no year).",
    heb=5776)
out['extra-cyprus-nicosia']['people'] = [
    {"name": "Rabbi Yaakov Deitsch", "role": "founder", "from": "2016"},
    {"name": "Rabbi Menachem Mendel Raskin", "role": "director", "from": "2019"}]

win('119530', 'https://chabadpedia.co.il/wiki/%D7%90%D7%92%D7%90%D7%93%D7%99%D7%A8',
    "Not a start year (Dec 11): Chabadpedia, 'אגאדיר' (read Dec 11 through Firecrawl): the Chabad yeshiva in Agadir (from 5715, 1955) "
    "'נחרבה ברעידת אדמה בשנת תש\"כ' (was destroyed in the earthquake of 5720, Feb 1960), and 'בתקופה מאוחרת יותר בעיר אגאדיר שהוקמה מחדש, "
    "הוקמו מוסדות חב\"דיים חדשים' (later, in the rebuilt city, new Chabad institutions were set up). The 1955-1960 yeshiva, school and mikvah are on the "
    "map from the Morocco history records (mor-agadir-*). This listing is in the rebuilt city, so it began after 1960; no year for it.", after=1960)

json.dump(out, open(1, 'w'), ensure_ascii=False, indent=1)
