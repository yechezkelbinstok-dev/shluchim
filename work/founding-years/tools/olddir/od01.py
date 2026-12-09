# Batch od-01 (Dec 9): what the old printed directories in the Internet Archive change.
# python3 -I work/founding-years/tools/olddir/od01.py > work/founding-years/batches/od-01.json
# then: python3 work/founding-years/add.py < work/founding-years/batches/od-01.json
# Each book line was read through archive.org's public full-text search (archive_fts.py); the books themselves are
# lending-library copies (https://archive.org/details/<identifier>).
import copy, json

fy = json.load(open('data/founding-years.json', encoding='utf-8'))['centers']
A = 'https://archive.org/details/'
BOOK = {
    'jewishdirectorya0000unse': 'The Jewish Directory and Almanac (1984)',
    'jewishdirectorya00till': 'The Jewish Directory and Almanac (1986 edition, printed 1985)',
    'travelguidetojew00fran': 'A Travel Guide to Jewish Europe (1992)',
    'travelguidetojew00fran_0': 'A Travel Guide to Jewish Europe (1996)',
    'travelguidetojew0000fran': 'A Travel Guide to Jewish Europe (2001)',
    'jewishtravelguid0000unse_y6f3': 'The Jewish Travel Guide (1990)',
    'the-jewish-travel-guide--1994-_1994': 'The Jewish Travel Guide (1994)',
    'jewishtravelguid0000unse_m1a3': 'The Jewish Travel Guide (1996)',
    'jewishtravelguide2000_0000': 'The Jewish Travel Guide (2000)',
    'jewishtravelguid0000mich': 'The Jewish Travel Guide (2003)',
    'jewishtravelersr0000seid': "The Jewish Travelers' Resource Guide (2002)",
    'travelingjewishi0000bloo': 'Traveling Jewish in America (1991)',
    'travelingjewishi00cher': 'Traveling Jewish in America (1997)',
    'kosherlacomplete0000dinn': 'Kosher L.A. (1993)',
    'jewishlosangeles0000vari': 'Jewish Los Angeles Guide (1982)',
}


def cite(book, line):
    return f"{BOOK[book]} ({A}{book}): '{line}'"


OLD = "Old printed directories (Dec 9; the Internet Archive's lending copies, read through its full-text search, " \
      "the line checked in the search's text): "
out = {}


def put(i, **kw):
    e = copy.deepcopy(fy[i])
    before = e.get('note') or ''
    note = kw.pop('note')
    keep_old = kw.pop('keep_old', True)
    if 'year' in kw and kw['year'] != e.get('year') or kw.get('confidence') != e.get('confidence'):
        was = e.get('confidence')
        was = f"{(was or '').upper()} {e.get('year')}" if e.get('year') else (was or 'none')
        note = note + (f" Before: {was}. {before}" if keep_old and before else '')
    else:
        note = before + ' ' + note
    for k in ('after', 'by', 'lead', 'hebrewYear', 'date', 'season', 'hebrewDate'):
        if k in kw and kw[k] is None:
            e.pop(k, None)
            kw.pop(k)
    e.update(kw)
    e['note'] = note.strip()
    out[i] = e


# --- undated -> a year ---
put('117900', year=1982, hebrewYear=5742, how='stated', confidence='medium',
    source='https://collive.com/regional-kinus-hashluchim-held-in-switzerland/', by=None,
    note="COLlive (30 May 2023, on the Swiss Kinus Hashluchim hosted by 'Head Shliach Rabbi Mendel Rosenfeld'): "
         "'the Rebbe sent Rabbi and Mrs. Devorah Rosenfeld to Switzerland in 5742' (Sept 1981 to Sept 1982; "
         "the quote checked on the page). Medium: one later report. " + OLD +
         cite('jewishdirectorya00till', 'LUBAVITCH PO BOX 565 ZURICH SW') + '; ' +
         cite('travelguidetojew0000fran', 'Beth Chabad Lubavitch, Rudigerstrasse 10, 8038, Zurich. Tel: 289-7050') +
         '; ' + cite('jewishtravelersr0000seid', 'Rosenfeld Chabad of Switzerland Rudigerstrasse 10 Zurich 8027 '
                     '| Tel: (1) 289-7050') +
         ", today's address and director. (Zurich's other Chabad listings, Chabad ESRA among them, are dated apart.)",
    people=[{"name": "Rabbi Mendel Rosenfeld", "role": "founder", "from": "1982"},
            {"name": "Devorah Rosenfeld", "role": "founder", "from": "1982"}])

# --- a year that was a successor's -> the first one's ---
put('118543', year=1987, how='stated', confidence='medium',
    source='https://jewishjournal.com/community/5691/',
    note="The Jewish Journal of Greater Los Angeles (21 Mar 2002, 'Rabbi vs. Rabbi'; read through Firecrawl, the "
         "quotes checked on the page): 'the property at 2929 Washington Blvd. in Marina del Rey' (this listing's "
         "address), 'currently occupied by LJC and formally known as Chabad of the Marina'; Rabbi Shmulik Naparstek "
         "'arrived in California from Israel in 1984 ... In 1987, he worked part time for Cunin while running Shabbat "
         "services in the Marina on the weekends. He did so with Cunin's blessing, and eventually he left Cunin's "
         "employ to begin working full time setting up a community in Marina del Rey.' In January 2002 Rabbi Cunin "
         "dismissed him and claimed the property for Chabad; Rabbi Danny Yiftach-Hashem has directed Chabad of "
         "Marina del Rey there since 2003 (his LinkedIn), so 2003 was a successor's start, not the place's. " + OLD +
         cite('travelingjewishi0000bloo', 'Chabad of the Marina (O-Lubav), 714 Washington St, Marina del Rey, Ph: '
              '306-4649. Rabbi S. Naparstek') + '; ' +
         cite('kosherlacomplete0000dinn', 'CHABAD OF MARINA DEL REY | 113 Washington Boulevard | Marina del Rey, CA '
              '| (310) 306-4844') + '; ' +
         cite('travelingjewishi00cher', 'Chabad of the Marina (O-Lubav), 114 Washington Ave, Marina del Rey 90293') +
         '. Medium: one later report, with the guides agreeing that it was there by 1991.',
    earlier=[{"where": "714 Washington St, Marina del Rey (Chabad of the Marina)", "from": None, "until": None,
              "source": A + 'travelingjewishi0000bloo', "note": "listed 1991"},
             {"where": "113 Washington Boulevard, Marina del Rey", "from": None, "until": None,
              "source": A + 'kosherlacomplete0000dinn', "note": "listed 1993"}],
    people=[{"name": "Rabbi Shmulik Naparstek", "role": "founder", "from": "1987", "until": "2002"},
            {"name": "Rabbi Danny Yiftach-Hashem", "role": "director", "from": "2003"}])

put('117561', year=1988, how='list', confidence='medium', lead=None,
    source='https://therebbesimpact.com/',
    note="therebbesimpact.com, from Merkos L'Inyonei Chinuch's records, gives 1988 (set aside on Nov 9 for the 2004 "
         "report below). The old guides show Chabad of Northridge at this listing's address, with today's phone, "
         "years before 2004, so 2004 was the Rivkins' start, not the place's. " + OLD +
         cite('travelingjewishi0000bloo', 'Chabad of Northridge (O-Lubav), 17142 Devonshire St, Northridge, '
              'Ph: 784-9985. Rabbi M.') + '; ' +
         cite('kosherlacomplete0000dinn', 'CHABAD OF NORTHRIDGE 17142 Devonshire Street Northridge, CA | (818) '
              '368-3937 | Director: Rabbi Menachem Bryski') +
         " (818-368-3937 is the number chabadnorthridge.com gives today); " +
         cite('travelingjewishi00cher', 'Chabad of Northridge (O-Lubav), 17142 Devonshire St, Northridge 91325') +
         ". The Jewish Los Angeles Guide of 1982 lists Chabad of the Valley's houses and has no Northridge one. "
         "Medium: Merkos's year, with the guides showing it there by 1991.",
    people=[{"name": "Rabbi Menachem Bryski", "role": "director", "note": "Kosher L.A. (1993): 'Director: Rabbi "
             "Menachem Bryski'"},
            {"name": "Rabbi Eli Rivkin", "role": "director", "from": "2004"},
            {"name": "Tzippy Rivkin", "role": "director", "from": "2004"}])

# --- a registration year that a printed listing predates -> a range ---
put('117791', year=None, by=1984, how='range', confidence='range',
    source=A + 'jewishdirectorya0000unse',
    note="No start year found. " + OLD + cite('jewishdirectorya0000unse', 'Chabad Lubavitch 87 Westwood Avenue '
                                             '.... Hamilton ON L8S 2B1') + '; ' +
         cite('jewishdirectorya00till', 'CHABAD LUBAVITCH 87 WESTWOOD AVENUE HAMILTON ON') +
         ". Westwood Avenue and today's 177 Sterling Street are both in Westdale, by McMaster (postal area L8S), "
         "so it existed by 1984, ten years before the charity registration that gave the old year.",
    earlier=[{"where": "87 Westwood Avenue, Hamilton", "from": None, "until": None,
              "source": A + 'jewishdirectorya0000unse', "note": "listed 1984 and 1985"}])

# --- by 2004 -> an earlier bound ---
put('117840', by=1996, how='range', confidence='range', source=A + 'travelguidetojew00fran_0',
    note="No start year found. " + OLD +
         cite('travelguidetojew00fran_0', 'Beth Chabad, 10 Boulevard Berthelot, Montpellier, 34000, Tel: '
              '33-67-92-86-93') + '; ' +
         cite('travelguidetojew0000fran', 'Synagogue Lubavitch, 9 rue des Blampiers, Montpellier. Tel: 67-92-86-93') +
         " (this listing's 9 rue des Blanquiers; the same phone in both, so the same house, earlier on Boulevard "
         "Berthelot). Not in the 1984 or 1985 Jewish Directory and Almanac, the 1992 edition of the Europe guide or "
         "the Jewish Travel Guides of 1984-1994. So it existed by 1996.",
    earlier=[{"where": "10 Boulevard Berthelot, Montpellier", "from": None, "until": None,
              "source": A + 'travelguidetojew00fran_0', "note": "listed 1996"}])

put('118244', by=2000, how='range', confidence='range', source=A + 'jewishtravelguide2000_0000',
    note="No start year found. " + OLD +
         cite('jewishtravelguide2000_0000', 'Bryansk | Synagogues | Lubavitch Synagogue of Bryansk | 27a Uritskovo '
              'Street 241000') +
         " (the same line in the 2001, 2002 and 2003 editions; the 1994 and 1996 editions list only Klintsy in the "
         "region). Today's address is Fokina 108A, so it moved. So Lubavitch by 2000; FEOR's 1992 is the "
         "community's registration, not when Chabad's began. Before: by 2004. " + fy['118244']['note'],
    earlier=[{"where": "27a Uritskovo Street, Bryansk (Lubavitch Synagogue of Bryansk)", "from": None,
              "until": None, "source": A + 'jewishtravelguide2000_0000', "note": "listed 2000-2003"}],
    keep_old=False)

# --- notes only: an older Chabad in the same city that may be this listing's start (kept for the owner) ---
NOTE_ONLY = {
    '263782': cite('jewishtravelguid0000unse_m1a3', 'La Plata, Buenos Aires Prov., Calle 11 1426; Beit Chabad, Calle '
                   '50, no. 463') + '; ' +
              cite('jewishtravelguide2000_0000', 'Jabad Lubavitch La Plata | Calle 50 No. 463 1900 (21) 25-8304') +
              ". And lubavitch.com (24 June 2025): 'As a teenager, Pakman received a dollar from the Lubavitcher Rebbe "
              "for the new Chabad house in La Plata' (the Rebbe's Sunday dollars ended in 1992). So a Chabad house in "
              "La Plata was there by 1996 and probably by 1992; if it is this one's start (the same Chabad La Plata "
              "that the Serbers founded), Dec 2003 is a new start or a new building. Not changed; for the owner.",
    '808607': cite('jewishdirectorya0000unse', 'Chabad 3impasse Cazenove...... Lyon') + '; ' +
              cite('travelguidetojew00fran', 'Oratoire Lubavitch, 3, impasse Cazenove, 69006, Lyon. Tel: 78-60-54-33') +
              ". A Lubavitch prayer room in Lyon's 6th arrondissement (this listing's: 60 rue Crillon, 69006) by "
              "1984, and no Lyon listing in this file is older than 1996, so it may be this one's start. Not changed; "
              "for the owner.",
    '117834': cite('jewishdirectorya00till', 'LUBAVITCH 727 RUE JULIETTE SAVAR. 94000 CRETEIL FR') +
              ". A Lubavitch address in Creteil by 1985, which fits the Melluls' 1975 above. Not changed; for the "
              "owner.",
    '117764': cite('jewishdirectorya00till', 'CHABAD R PROF JULIO FERRIERA DEMELO 756/401, RECIFE PERNAMBUICO BZ') +
              ". A Chabad address (a flat) in Recife by 1985, fifteen years before the Mizrahis. Not changed; for the "
              "owner.",
    '118615': cite('the-jewish-travel-guide--1994-_1994', 'TEMPE Syn.: Chabad-Lubavitch Centre (O), 23 W. 9th St., '
                   '85281') + " (the same in the 1990 and 1996 editions). 23 W. 9th St. is by the ASU campus: an "
              "earlier Chabad house in Tempe, which may have closed before the Tiechtels came in 2003. Not changed; "
              "for the owner.",
    '118666': cite('the-jewish-travel-guide--1994-_1994', 'WEST PALM BEACH & VICINITY | Syns.: Chabad House, (O) 5335, '
                   'N. Military Trail, W. Palm Beach, Fl 33407. Tel. (407) 640-8111') + '; ' +
              cite('jewishtravelguid0000unse_m1a3', 'Syns.: Chabad House, (O) 4800 23rd St. N') +
              " (also in 2003). A Chabad House in West Palm Beach by 1994, at other addresses than 2112 North Jog "
              "Road; whether it is this one's start is not known. Not changed.",
}
for i, t in NOTE_ONLY.items():
    e = copy.deepcopy(fy[i])
    e['note'] = (e.get('note') or '').rstrip() + ' ' + OLD + t
    out[i] = e

print(json.dumps(out, ensure_ascii=False, indent=1))
