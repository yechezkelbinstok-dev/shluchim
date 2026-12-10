# Batch fb-02 (Dec 10): the deeper Facebook pass (owner: "And you're telling me you looked at every single one?").
# 470 more Google searches (Hebrew/French names, the rabbi's name, the local spelling), the 69 sites opened in a real
# browser, every likely page read by hand. Same rule as fb-01: a page created before the chabad.org listing moves the
# probable year earlier (kept as fallback, `fbCreated`); for listings not on chabad.org it is the first date.
# Apify's free monthly allowance ran out during this pass (Dec 10), so ~5 pages found were not read (see HANDOFF).
#   python3 -I work/founding-years/facebook/fb02.py -> work/founding-years/batches/fb-02.json, applied with add.py
import sys
sys.path.insert(0, 'work/founding-years/world')
from common import e, keep, dump, FY

R = "(Facebook's page transparency, read Dec 10 with Apify's facebook-pages-scraper)"
def fbnote(url, title, created, extra):
    return f"Its Facebook page {url} ('{title}') was created {created} {R}. {extra}"
def upd(i, url, title, created, iso, extra):
    return keep(i, fbnote(url, title, created, extra), fbCreated=iso, fbPage=url)
def first(i, url, title, created, iso):
    return e(i, None, 'listing', url, 'fallback', fbnote(url, title, created, "Not on chabad.org, so this is its first "
             "date: probable year " + iso[:4] + " (like a listing date, the page's year was the center's in 16 of 20 "
             "tested)."), fbCreated=iso, fbPage=url)

B = dict([
    keep('4576537', "A second, older page of its own: " + fbnote('https://www.facebook.com/cba.israel',
         'Хабад беалия חבד בעליה', '6 Apr 2016', "Probable year now 2016 (not 2017 or the 2020 listing)."),
         fbCreated='2016-04-06', fbPage='https://www.facebook.com/cba.israel'),
    upd('5692670', 'https://www.facebook.com/CTeenManchester', 'CTeen Manchester | Prestwich, 128 Downham Crescent (the '
        "listing's own address)", '9 Dec 2011', '2011-12-09', "So it existed by 2011, eleven years before its chabad.org "
        "listing (Nov 2022): probable year 2011."),
    upd('5763992', 'https://www.facebook.com/100087621903085', 'Hamakom Chabad Center | Milan', '3 Nov 2022', '2022-11-03',
        "Two months before its chabad.org listing (Jan 2023): probable year 2022."),
    upd('7238434', 'https://www.facebook.com/chabadcampusbudapest', 'Chabad for Students Budapest חב"ד לסטודנטים בודפשט',
        '20 Sep 2015', '2015-09-20', "Taken to be this listing's (Rabbi Yakov Blesofsky's Center for Jewish Students; the "
        "page gives no address). So it existed by 2015, over ten years before its chabad.org listing (Apr 2026): "
        "probable year 2015."),
    upd('6660250', 'https://www.facebook.com/chabadbacampus.netanya', 'חב"ד בקמפוס - נתניה', '28 Aug 2013', '2013-08-28',
        "So it existed by 2013, eleven years before its chabad.org listing (Nov 2024): probable year 2013."),
    first('extra-fr-paris-10e-lariboisiere', 'https://www.facebook.com/bethloubavitchlarib',
          'Beth Loubavitch Lariboisière, 34 avenue de Verdun, Paris 10', '31 May 2016', '2016-05-31'),
    first('extra-fr-alfortville-quai', 'https://www.facebook.com/BethHabadAlfortville',
          "Beth Habad Alfortville, 30 Quai d'Alfortville", '10 Jun 2019', '2019-06-10'),
    first('extra-fr-colombes', 'https://www.facebook.com/Habad.Loubavitch.Colombes', 'Beth Loubavitch Colombes',
          '6 May 2020', '2020-05-06'),
    first('extra-fr-sarcelles-flanades', 'https://www.facebook.com/139085730189828',
          'BETH HABAD des Flanades / Sarcelles, 18 Place de France', '22 Nov 2017', '2017-11-22'),
])
dump(B, 'work/founding-years/batches/fb-02.json')
