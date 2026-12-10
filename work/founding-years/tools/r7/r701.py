# Batch r7-01 (Dec 10): Round 7, the undated houses, France and Russia first (owner, Dec 10: "France is a big priority.
# as well as Russia"), plus one Thailand house found on the way. Start years only: the center's own "founded"/"since",
# a report of the opening or arrival, or a counted-back anniversary. No directory lines, archived "there by" copies,
# registrations, new premises or listing dates. Every page read through Firecrawl unless the note says otherwise.
# python3 -I work/founding-years/tools/r7/r701.py > work/founding-years/batches/r7-01.json
import copy, json
fy = json.load(open('data/founding-years.json', encoding='utf-8'))['centers']
out = {}
NEW = {}
def put(i, year, how, confidence, src, note, heb=None):
    base = fy.get(i) or NEW[i]
    e = copy.deepcopy(base)
    for k in ('by', 'after', 'lead', 'hebrewYear', 'date', 'season', 'hebrewDate'): e.pop(k, None)
    e.update(year=year, how=how, confidence=confidence, source=src)
    before = ("Before: no year (" + (base.get('confidence') or 'no entry') + "). " + (base.get('note') or '')).strip()
    e['note'] = note + " " + before
    if heb: e['hebrewYear'] = heb
    out[i] = e

# France
put('117844', 1987, 'stated', 'high', 'https://www.allodons.fr/couronnes2024/c-4596-t-38856',
    "Its own AlloDons campaign page, Beth Habad Couronnes, 82 rue des Couronnes (read Dec 10): 'Fondé en 1987, le Beth "
    "Habad Couronnes est l'un des tout premiers Beth 'Habad de Paris'. Its AlloDons organisation page "
    "(https://www.allodons.fr/couronnes) says the same: 'fondé en 1987'.")
put('430349', 1993, 'stated', 'high', 'https://habadxv.fr/',
    "Its own site, Beth Habad du 15e, 62 rue Sébastien Mercier (read Dec 10): 'Envoyés par le Rabbi, Rav Yossef et "
    "Rahel Djian ont fondé le Beth Habad du 15e en 1993' (heading 'Depuis 1993').")
put('5776866', 2020, 'stated', 'high', 'https://habad-charenton-smaurice.com/beth-habad-montgolfier/',
    "The Habad Charenton–Saint-Maurice site, its page for this house (read Dec 10): 'Le Beth Habad de Montgolfier, est "
    "un Centre Communautaire qui a ouvert ses portes en 2020'. Its chabad.org listing went up Jan 31 2023.")

# Russia
put('extra-moscow-izmailovo', 2013, 'news', 'high', 'https://stmegi.com/article/pravednyy-rostok-priglashaet-8366',
    "STMEGI, 25 Oct 2013, 'Праведный росток приглашает' (read Dec 10): 'Полгода назад мы писали об открытии новой "
    "общины «Цемах-Цедек» в Измайлово' (half a year ago we wrote about the opening of the new Tzemach Tzedek community "
    "in Izmailovo), at ul. Tkatskaya 46. So it opened about April 2013.")

# Thailand
put('7108089', 2023, 'news', 'high', 'https://col.org.il/news/156075',
    "COL, 25 Jan 2023 (ג' שבט ה׳תשפ״ג) (read Dec 10 on col.org.il): Rabbi Dovi Deitsch and his family are setting up a "
    "new Chabad house on Koh Phangan, getting ready to open. Its chabad.org listing went up Nov 10 2025.", heb=5783)

print(json.dumps(out, ensure_ascii=False, indent=1))
