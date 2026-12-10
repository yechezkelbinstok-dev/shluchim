# Round 8, batch 1 (Dec 10): start years for undated houses outside Israel
import copy, json
fy = json.load(open('data/founding-years.json', encoding='utf-8'))['centers']
out = {}
def put(i, year, how, confidence, src, note, heb=None):
    base = fy[i]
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

put('6712481', 2024, 'anniversary', 'medium',
    'https://www.jewishpuertorico.com/templates/articlecco_cdo/aid/7305322/jewish/Strengthening-Jewish-Life-in-Puerto-Rico-and-Across-the-Caribbean.htm',
    "Chabad of Puerto Rico's own site, 'Strengthening Jewish Life in Puerto Rico and Across the Caribbean', published "
    "26 Mar 2026 (read Dec 10 through Firecrawl, the quote checked on the page): 'Two years ago, Chabad opened a second "
    "satellite location in Dorado which hosts weekly Shabbat minyanim.' Counted back from the article's date, so medium. "
    "Its chabad.org listing went up 1 Jan 2025.")

LILLE_PDF = 'http://www.judaismenord.com/media/pdf/892/jyux8926471.pdf'
put('1952181', 1989, 'stated', 'medium', LILLE_PDF,
    "Synagogue de Lille, 5 rue Auguste Angellier (Lille's main community synagogue; on chabad.org a department of "
    "Beth Habad & Communauté Juive de Lille, 117837). The Beth Habad de Lille's own activity report, 'Bilan d’activité "
    "... juillet 2013 / juin 2014' (read Dec 10 through Firecrawl, the quote checked in the PDF): 'En 1989, le Rav "
    "Eliahou Dahan, président du Beth Habad se voit proposer la fonction de Rabbin pour la région Nord-Pas de Calais.' "
    "A community shul served by the shliach, so its year is when he started there (successor rule). Medium: the report "
    "names the regional rabbinate, not the synagogue by name. Its chabad.org listing went up 6 Sep 2012.")
up('117837', 1986, 'stated', 'high', LILLE_PDF,
    "The Beth Habad de Lille's own activity report, 'Bilan d’activité ... juillet 2013 / juin 2014' (read Dec 10 "
    "through Firecrawl, the quote checked in the PDF): 'Le Beth Habad du Nord a vu le jour en Octobre 1986 à la demande "
    "du Rabbi de Loubavitch'. The center itself, so high (same year as before).")

put('7298128', 2026, 'news', 'high', 'https://www.instagram.com/chabad.crete/',
    "Chabad Crete in Hersonissos (Rabbi Shneor Zalman and Chaya Mushka Turnheim). Its own Instagram (@chabad.crete, "
    "the post list read Dec 10 through Firecrawl): its oldest post, 10 June 2026, 'אנחנו נרגשים ומאושרים לבשר לכם על "
    "פתיחתו הקרובה של בית חב\u201dד החדש בכרתים!' (we are excited to announce the upcoming opening of the new Chabad "
    "House in Crete), then 27 June 2026, 'שבת ראשונה בבית חב״ד' (first Shabbat at the Chabad House). Its own site "
    "(chabadcrete.com, About page): the Turnheims came after nine years in Beijing 'to establish and develop a Chabad "
    "House in Crete'. Opened 2026, the same year its chabad.org listing went up (25 Mar 2026).", heb=5786)

print(json.dumps(out, ensure_ascii=False, indent=1))
