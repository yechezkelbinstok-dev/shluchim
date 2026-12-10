# Batch fb-01 (Dec 10): Facebook page creation dates (Page transparency, read with Apify's facebook-pages-scraper) for
# the listings with only a listing date (fallback) or none (open). Test first (test-01.json): on 20 centers founded
# 2009-2024 with a known year, the page's year was the same 16 times. 229 listings searched (Google "site:facebook.com
# <name> <city>" and each center's own site); the page had to be the center's own (its name and place), not a parent's
# or the town's. A page created before the chabad.org listing shows the listing is late: the probable year becomes the
# page's (kept as fallback, `fbCreated`). A page created after the listing says nothing (most did: older centers).
#   python3 -I work/founding-years/facebook/fb01.py -> work/founding-years/batches/fb-01.json, applied with add.py
import sys
sys.path.insert(0, 'work/founding-years/world')
from common import e, keep, dump, FY

R = "(Facebook's page transparency, read Dec 10 with Apify's facebook-pages-scraper)"
def fbnote(url, title, created, extra):
    return f"Its Facebook page {url} ('{title}') was created {created} {R}. {extra}"

B = dict([
    keep('4443863', fbnote('https://www.facebook.com/YoungYeshivah', 'Young Yeshivah | St Kilda East VIC: Yeshivah Shule '
         'is proud to present: Young Yeshivah, for young adults', '6 Sep 2011',
         "So it existed by 2011, eight years before its chabad.org listing (July 2019): probable year 2011, not 2019."),
         fbCreated='2011-09-06', fbPage='https://www.facebook.com/YoungYeshivah'),
    keep('7392497', fbnote('https://www.facebook.com/people/Mitzva-Tank-Brasil/100080048947592', 'Mitzva Tank Brasil',
         '4 Jul 2018', "So it existed by 2018, eight years before its chabad.org listing (July 2026): probable year 2018."),
         fbCreated='2018-07-04', fbPage='https://www.facebook.com/people/Mitzva-Tank-Brasil/100080048947592'),
    keep('6655643', fbnote('https://www.facebook.com/jeunesse.hadera', 'Jeunesse Hadera: Gan Israel, Club Tsivot Hachem',
         '28 Oct 2022', "So it existed by late 2022, two years before its chabad.org listing (Nov 2024): probable year 2022."),
         fbCreated='2022-10-28', fbPage='https://www.facebook.com/jeunesse.hadera'),
    keep('4576537', fbnote('https://www.facebook.com/HabadAshdod', 'Хабад Бэ Алия Ашдод - חב"ד בעליה אשדוד, Ha-Saifan 10',
         '8 Sep 2017', "So it existed by 2017, over two years before its chabad.org listing (Jan 2020): probable year 2017."),
         fbCreated='2017-09-08', fbPage='https://www.facebook.com/HabadAshdod'),
    keep('4249078', fbnote('https://www.facebook.com/100064716950276', 'École juive maternelle - Gan Menahem Levallois',
         '14 Aug 2019', "The same year as its chabad.org listing (Jan 2019): two separate dates agree on 2019."),
         fbCreated='2019-08-14', fbPage='https://www.facebook.com/100064716950276'),
    e('extra-fr-saint-maurice-plateau', None, 'listing', 'https://www.facebook.com/BethHabadSMauriceplateau', 'fallback',
      fbnote('https://www.facebook.com/BethHabadSMauriceplateau', "Beth Habad Saint-Maurice -Plateau, 24 Avenue du Maréchal "
             "de Lattre de Tassigny: Bienvenue sur la page officielle du Beth Habad de S. Maurice", '15 Sep 2017',
             "Not on chabad.org, so this is its first date: probable year 2017 (like a listing date, the page's year was "
             "the center's in 16 of 20 tested)."), fbCreated='2017-09-15',
      fbPage='https://www.facebook.com/BethHabadSMauriceplateau'),
    e('extra-brazil-rio-botafogo', None, 'listing', 'https://www.facebook.com/beitbotafogo', 'fallback',
      fbnote('https://www.facebook.com/beitbotafogo', "Beit Lubavitch Botafogo, Rua São Clemente 155: 'Agora o Beit "
             "Lubavitch está em Botafogo! Sob Coordenação do Rabino Israel Kaczala'", '3 Oct 2022',
             "Not on chabad.org, so this is its first date: probable year 2022."), fbCreated='2022-10-03',
      fbPage='https://www.facebook.com/beitbotafogo'),
])
dump(B, 'work/founding-years/batches/fb-01.json')
