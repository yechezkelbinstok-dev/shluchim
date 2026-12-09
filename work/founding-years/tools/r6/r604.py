# Batch r6-04 (Dec 9): start years for undated listings outside Israel, the US and Canada (France first), from
# opening reports, the center's own statements and counted-back anniversaries. Each quote checked on its page.
# No directory lines, "there by" first mentions or listing dates.
# python3 -I work/founding-years/tools/r6/r603.py > work/founding-years/batches/r6-04.json
import copy, json
fy = json.load(open('data/founding-years.json', encoding='utf-8'))['centers']
out = {}
def put(i, year, how, confidence, src, note, heb=None):
    e = copy.deepcopy(fy[i])
    for k in ('by', 'after', 'lead', 'hebrewYear', 'date', 'season', 'hebrewDate'): e.pop(k, None)
    e.update(year=year, how=how, confidence=confidence, source=src)
    e['note'] = (note + " Before: no year (" + (fy[i].get('confidence') or '') + "). " + (fy[i].get('note') or '')).strip()
    if heb: e['hebrewYear'] = heb
    out[i] = e
put('extra-fr-montmagny', 2011, 'anniversary', 'medium', 'https://hassidout.org/montmagny-accueille-un-luxueux-mikve-et-un-centre-communautaire-dont-la-facade-est-inspiree-du-770/',
    "hassidout.org (French Chabad news), 10 July 2023, on the opening of its mikveh and community center (read Dec 9 "
    "through Firecrawl, the quote checked on the page): 'Le Mikvé est sous la direction des émissaires le Rav Michael "
    "Sitbon et de son épouse ... Les Sitbon sont arrivés à Montmagny il y a 12 ans, guidés dans leur mission par le Rav "
    "Chmouel Azimov' (12 years back from 2023: 2011). The same delegate as Beth Loubavitch's list ('Mickael Sitbon'). "
    "Medium (counted back). Not on chabad.org, so no listing date.")
put('extra-fr-paris-17e-courcelles', 2020, 'news', 'medium', 'https://hassidout.org/nouveaux-chlouhim-dans-le-quartier-de-courcelles-paris-17eme-arrondissement-de-paris-le-rav-mendy-habib-et-son-epouse-haya/',
    "hassidout.org, 26 Jan 2020 (29 Tevet 5780; a video report, read Dec 9 through Firecrawl, the title checked on the "
    "page): 'Paris 17ème : Le Rav Mendy Habib et son épouse 'Haya, nouveaux Chlou'him dans le quartier de Courcelles'. "
    "The same delegate as Beth Loubavitch's list ('Mendi Habib', Paris 17ème - Courcelles), who is not in the list's "
    "Nov 2019 copy. Medium: a report of the time calling them new, but the page has only the title, so the arrival "
    "could be late 2019. Not on chabad.org, so no listing date.")
print(json.dumps(out, ensure_ascii=False, indent=1))
