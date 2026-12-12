# Founding years: the last 67 (Nov 11, late; usage ran out mid-way)

After the other session's listing-year fallback, 67 listings (36 dots) were left, all with 2004 chabad.org listings.
This session entered two (batch `last-01`: Mayan Yisroel 2003, Kesher Foundation Dallas 1998, both IRS rulings, low)
and collected the leads below. **Leads are not entered: check each quote on its page first.**

## A new tool: chabad.org's `mosad-id`
`api/v2/chabadorg/centers/<id>?format=jsonapi` has a second number, `mosad-id`, the old (pre-2004) directory's own
id. For listings made after 2004 it rises with the listing date. For the first-day (July 22 2004) listings:
ids up to about 1,400 are the original list (alphabetical by state, then departments); ids 3,250-4,030 were
given in order as entries were added in about 2001 to mid-2004 (median founding year of the dated ones:
3250-3500 → 2001, 3500-3750 → 2002, 3750-4000 → 2003, 4000+ → 2004). So for the open ones it says when the
directory entry was made (a lead, like a listing date; old centers were also entered late):
- about 2001: Chabad of Bay Ridge (3382), Chabad VSL (3375, but there by 1995), Chabad Lubavitch Education W. St. Paul (3387),
  Montreal's Chai Friendship Club / Torah Fax / Beth Hamedrash Lubavitch (3409-3418)
- about 2001-02: Hebrew School Marlboro (3456), Hebrew School Richmond Hill (3458), New York Hebrew (3511),
  Kolel Tiferet Zkanim LA (3525), West Coast Rabbinical Seminary (3594)
- about 2002-03: Mayan Yisroel (3660); about 2003: Chabad of Patchogue (3746)
- first half of 2004: The Living Legacy Paramus (3811), Chabad of Ridgefield (3813), Chabad CJL Hollywood /
  Emerald Hills (3816), Lubavitch of NW Philadelphia (3818)
- The rest are in the original list (no date from the number).
Not validated enough to enter as years; the owner has not been asked.

## The directory before 2001 (Dec 9: checked in the Internet Archive)
- chabad.org ("Chabad-Lubavitch in Cyberspace", "Copyright © 1991-current"; co-founder Rabbi Yosef Yitzchak Kazen)
  is archived from 25 Dec 1996. The directory is there from the first copy of `chabad.org/directory.html`, 7 Jun 1997:
  `directory-usa.html` ("Search directory of Chabad Institutions in the USA & Canada": city, zip, state, phone, first
  and last name) and `directory-world.html` (the same with country), both querying `cgi-bin/chabadir`; about 30
  copies each, Jun 1997 to Apr 2005. Home page links: "Looking for a Chabad Center?" (1998), "Directory" (1999),
  "Chabad-houses" (`shluchim.html`, 2000), "Centers" with "Find a Chabad Center near you" (2002).
- It was a search box, so the archive has no list: a result page exists only if someone linked a search. The bare
  `cgi-bin/chabadir` is archived (Nov 2000, `archive.org/wayback/available`, free from the container). The capture
  index (CDX prefix query) that would list saved searches timed out twice through Firecrawl and is refused here.
- `chabad.org/around/*.html` (from May 1997) is a list of Chabad websites, not centers (7 for Europe/Africa).
- So nothing before about 2001 can be dated from chabad.org's directory unless that index answers some day.
- One dated list did survive: the country menu of chabad.org's "Directory of Chabad Shluchim" (`shluchim.html`, archived
  24 Apr 1999): USA, Argentina, Armenia, Australia, Austria, Belarus, Belgium, Brazil, Canada, Chile, China, Colombia,
  Costa Rica, Czech Republic, Denmark, England, France, Germany, Holland, Hungary, Israel, Italy, Kazakhstan, Latvia,
  Lithuania, Moldova, Morocco, Panama, Paraguay, Peru, Puerto Rico, Russia, Scotland, Singapore, Slovakia, South Africa,
  Spain, Sweden, Switzerland, Thailand, Tunisia, Ukraine, Uruguay, Uzbekistan, Venezuela, Zaire. Mexico is missing
  although it had shluchim, so a country's absence proves nothing; its presence is an "existed by April 1999" for a
  country's only center. (The 2001 copy is an error page; `lubavitch.com/centers.html`, Aug 2002, is frames, not read.)

## Old printed directories, searchable in the Internet Archive (Dec 9)
archive.org's full-text search (`https://archive.org/services/search/beta/page_production/?service_backend=fts&
user_query=..`, public, free, plain curl from the container; `work/founding-years/tools/archive_fts.py`) searches
inside lending-library books whose text can't be downloaded (401), and returns up to 5 matching lines per book.
A "near" query finds a city's Chabad line: `identifier:<book> AND ("Hove Lubavitch"~40 OR "Hove Chabad"~40)` gave
1990: "Lubavitch Chabad Hse., 15 The Upper Dr., Hove"; 1994: "PHOENIX Syn.: Chabad-Lubavitch Centre (O), 2110 E.
Lincoln Dr.". Books with Chabad lines (identifier, year):
- Jewish Travel Guide (London, yearly, worldwide incl. the US): jewishtravelguid0000ligh 1984,
  jewishtravelguid0000unse_y6f3 1990, the-jewish-travel-guide--1994-_1994, jewishtravelguid0000unse_m1a3 1996,
  isbn_9780872031593 and jewishtravelguide2000_0000 2000, jewishtravelguid0000mich_s8s0 2001,
  jewishtravelguid00zaid and jewishtravelguid0000unse_x8e7 2002, jewishtravelguid0000mich 2003,
  jewishtravelguid0000unse_a0d7 2005, jewishtravelguid0000unse 2007.
- Jewish Year Book (UK, yearly): jewishyearbook190000unse 1985, jewishyearbook190000step 1998,
  jewishyearbook190000unse_b8s6 1999, jewishyearbook200000unse_m3r3 2002.
- Oscar Israelowitz's US guides: oscarisraelowitz0000isra_t3n8 1987, oscarisraelowitz0000isra_j8s1 1991 (West),
  completeunitedst0000isra 1994, unitedstatesjewi0005osca 1999, unitedstatesjewi0000osca 2001,
  oscarisraelowitz0000isra_m1e5 2003.
- Others: travelingjewishi0000bloo 1991 and travelingjewishi00cher 1997 (Traveling Jewish in America),
  jewishtravelersr0000seid 2002, jewishtravelerha00tiga 1987 (Hadassah's The Jewish Traveler), travelguidetojew00fran
  1992 / travelguidetojew00fran_0 1996 / travelguidetojew0000fran 2001 (A Travel Guide to Jewish Europe),
  jewishdirectorya00till 1986 (Jewish Directory and Almanac), americanjewishor0000hfre 1978, isbn_9780968436240 2003
  (Canadian Jewish Directory). Newspapers in full text: Canadian Jewish News 1977-2003, Ottawa Jewish Bulletin.
Limits: a listing is "existed by" the edition, not a founding year (two editions can bracket it, but guides miss and
lag: Bangkok, Chabad from 1993, is in neither the 1994 nor the 1996 edition); a match deep in a big book can come back
with no line (not usable: the quote must be read); across all books the near query is noisy (a Moroccan football club
"Chabab", Allahabad), so restrict to the books above; a city match names the institution only in one-center cities.
The book reader's own search-inside for lending books was not used (refused as going past the lending controls).

## The old-directory sweep and batch od-01 (Dec 9)
Two sweeps over the books in `tools/olddir/books.py` (42 identifiers), one query per city (`sweep2.py`: the city
within 40 words of Chabad/Lubavitch/Habad/Jabad/Loubavitch, 60 hits), then `review.py` (keeps lines with a Chabad
word and the city; re-queries books whose hits came back with no line) and `flagB.py` (dated listings whose year is
after a book line in their city). Outputs: `olddir/undated-lines.txt` (sweep A, the 308 cities of the 882 listings
with no real year: 97 cities with lines) and `olddir/dated-flags.txt` (sweep B, 481 cities with a year: 102 flagged,
mostly other centers in the same city). A city line names the listing only where the address, phone or director
matches; most lines are a city's main or older center, not the undated department.

Batch od-01 (`batches/od-01.json`, from `tools/olddir/od01.py`), 12 entries:
- New years: Zurich, Chabad Lubavitch Switzerland 117900, 1982 medium (COLlive 2023: the Rebbe sent the Rosenfelds
  to Switzerland in 5742; guides 1985-2002 at Rudigerstrasse 10 with Rosenfeld).
- Successor years corrected (the owner's rule: the year the place became Chabad's): Marina del Rey 118543, 2003 to
  1987 medium (Jewish Journal 2002: Naparstek ran Shabbat services in the Marina from 1987; 2929 Washington Blvd was
  "Chabad of the Marina"; Yiftach-Hashem from 2003). Northridge 117561, 2004 to 1988 medium (Merkos's 1988; Kosher
  L.A. 1993: 17142 Devonshire, today's phone, Director Rabbi Menachem Bryski; the Rivkins from 2004).
- Ranges: Hamilton ON 117791, LOW 1994 (charity registration) to by 1984 (Jewish Directory and Almanac 1984: 87
  Westwood Avenue). Montpellier 117840 by 1996 (same phone at 10 Boulevard Berthelot). Bryansk 118244 by 2000
  ("Lubavitch Synagogue of Bryansk", 27a Uritskovo).
- Notes only, for the owner (an older Chabad in the same city that may be this listing's start; years not changed):
  La Plata 263782 (Beit Chabad, Calle 50 no. 463, by 1996; a Rebbe dollar "for the new Chabad house"), Lyon 6 808607
  (Oratoire Lubavitch, 3 impasse Cazenove 69006, by 1984), Creteil 117834 (727 rue Juliette Savar, by 1985), Recife
  117764 (Rua Prof. Julio Ferreira de Melo 756/401, by 1985), Tempe ASU 118615 (Chabad-Lubavitch Centre, 23 W. 9th
  St., 1990-96), West Palm Beach 118666 (Chabad House, 5335 N. Military Trail 1994, 4800 23rd St. N 1996-2003).
- Not entered: Morristown's Congregation Levi Yitzchak (119957, "LUBAVITCH SYNAGOGUE 226 SUSSEX AVE." 1978) and
  Zurich's Beth Chabad 339425 are not in the directory file (world-all.json). Bonita's 1994 line is Beth Torah's, not
  Chabad's. Livingston and Maplewood NJ (1985: "LUBAVITCH 12 BEVERLY ROAD", "12 WELLESLEY ROAD") are home addresses,
  leads only. La Jolla's 2000 "Chabad of La Jolla 3232 Governor Drive" is University City's address.
- Books found later, not yet in books.py: oscarisraelowitz0000isra_w6n3 (Israelowitz 1992, lists "Chabad of the
  Marina, 114 Washington Street").

## The 1984 and 1986 almanac lists and batch od-02 (Dec 9)
The owner sent screenshots of the "Lubavitch Centers / Chabad" list in The Jewish Directory and Almanac: the 1984
edition (pp. 80-81, about 195 lines, US first, then Canada, Australia, NZ and the rest of the world) and the 1986
edition (p. 82). Transcribed: `olddir/almanac-1984.tsv`; the 1986 changes: `olddir/almanac-1986-diff.txt` (3 new
lines: Laguna CA, Concordia and Tucuman). Matched city by city against our listings: most lines are a city's main
center with a year before 1984, which agrees (Vancouver, Winnipeg, Ottawa, Montreal, Melbourne, Sydney, Antwerp,
Brussels, Curitiba, Petropolis, Bogota, Aubervilliers, Brunoy, Yerres, Amersfoort, Amstelveen, Bologna, Rome,
Casablanca, Cape Town, Madrid, Glasgow, Zurich, Tunis, Birmingham, Leeds, Caracas; in the US Albany, Ann Arbor,
Berkeley, Beverly Hills, Boston, Buffalo, Charlotte, Cleveland, Commack, Denver, Encino, Evanston, Farmington Hills,
Houston, Indianapolis, Irvine, Kansas City, Long Beach, Longmeadow, Madison, Oak Park, Palm Springs, Palo Alto,
Philadelphia, Phoenix, Providence, Richmond, Rochester, Seattle, Skokie, St. Louis, Syracuse, Tarzana, Troy, Tucson,
Van Nuys (13079 Chandler, today's Chabad of North Hollywood), Virginia Beach, West Hartford, Worcester and more).

Batch od-02 (`batches/od-02.json`, from `tools/olddir/od02.py`), 26 entries:
- One year changed: Porto Alegre 117767, LOW 2005 to LOW 1980 (Merkos's Liberow record; the Camara Municipal calls
  Rabbi Mendel Liberow the founder; the 1984 list has a Beit Chabad there; 2005 was a later couple's year).
- Notes and an 'earlier' place, years NOT changed, for the owner (a Chabad house in the 1984 list in the same city
  before our year; same place or an earlier one that closed?): Belo Horizonte 117762 (1986), Windsor ON 1851659
  (2009; Chabad House, Rabbi Y. Hecht, 1059 Dougall), London ON 117792 (1986; Dr. Y. Block), Mexico City 6260059
  (2000; Rabbis C. Sued and S. Schabbes, Moliere), Rio 117760 (1988; Rabino R. Blumenfeld), Albuquerque 117962
  (1992), Des Moines 117609 (1992), Columbus OSU 349392 (1991; House of Tradition), Pittsburgh campus 117720 (1988),
  San Francisco 117571 (1985), Fairfax 117733 (1991), USF 1008423 (2009), Cincinnati 117703 (1990), Shaloh House
  117632 (1987; Milton), New London 118000 (2000 filing), Tempe ASU 118615 (also by 1984).
- Notes only: Sandton 118415 and Wellington 6776293 (a Chabad address in the city, not shown to be the listing),
  Coral Gables 118534 and UT Austin 536472 (the earlier campus houses still there in 1984), Concordia 3418334 and
  Tucuman 117748 (the 1986 lines), Chabad of Alabama 117538 (Mountain Brook by 1984, which agrees with the early
  1980s), Chabad of the Conejo 117541 and Friends of Lubavitch of Bergen County 117660 (early addresses: 741
  Lakefield Road, Westlake Village; 409 Grand Avenue, Englewood).
- Lines with no listing of ours: Anaheim, Laguna, Hyattsville, Morris Plains, Paterson, Wanamassa, Edison (Highland
  Park), Kingston PA, Santa Barbara, Santa Monica, Monsey, South Brookline, Rockville, Miami (13830 SW 73rd St),
  Hollywood FL (Congregation Levi Yitzchok, 1504 Wiley). Nashville's line is Congregation Sherith Israel (Rabbi
  Zalman Posner's shul, not a Chabad house).
- Seen on the way: Mahane Israel 5680747 (Yerres) has 1884, medium, from a Merkos record: impossible (Chabad
  reached France in the 1940s). Not changed; no source found (A.M.I. Association Mahane Israel registered 2003 in
  Val-de-Marne, not shown to be it). For the owner.

## Batch od-03 (Dec 9): the directory lines used as years
Owner, Dec 9, on the almanac: "if those things are in the fucking almanac at that point, that's not possible that the
almanac is wrong because it's a snapshot in time. So absolutely change that ... If anything later on you should
research it." So a directory line is a first mention (the file's rule: the year of the earliest mention, medium), not a
"by" range. `batches/od-03.json` (`tools/olddir/od03.py`), 26 entries:
- 1984 (first mention, medium): Lyon 6, Recife, Tempe ASU, Belo Horizonte, Windsor, London ON, Mexico City, Rio,
  Albuquerque, Des Moines, Ohio State, Pitt campus, San Francisco, Fairfax, USF, Shaloh House, New London, UT Austin's
  campus house, Wellington (was fallback) and Hamilton (was range by 1984).
- Montpellier 1996 and Bryansk 2000 (were ranges), La Plata 1996, West Palm Beach 1994 (first mentions).
- Creteil 1975 low (Merkos's Mellul record; the director still); Coral Gables (UM) 1973 medium (Eliezrie, Wikipedia).
- Left: Blue Ash 117703 (the 1984 Cincinnati houses were in Roselawn, Southern Ohio's old capital under Kalmanson, an
  asparagus by the owner's Nov 1 note, not the Mangels' Blue Ash), Sandton (two listings; the line names neither).
- Every one of these is a "the start may be earlier" year: research them later for the real start.

## Round 5 (Dec 9): news sweep, archived directories, batches r5-01 to r5-04 (7 start years)
UNDONE, batch r5-04 (`tools/r5/r504.py`): a directory line or an archived copy only shows a place existed by then, so
it is NOT a year (owner, Dec 9: "get rid of the ones that are not actually legit"; even a gap between two copies is
weak, "maybe they just didn't know about something in 1996, but they did in 2000"). The owner's Dec 9 almanac message
was about the 21 flagged listings whose years were later than the 1984 almanac, not a rule to date undated places. All
the first mentions below (37, Krefeld included) and the 4 od-03 listings that had no year before (Wellington, Hamilton,
Montpellier, Bryansk) are back to no year, the evidence kept in the note as a lead. Kept: Cambridge Hebrew School 2008,
Mayanot Women's Campus 2008, Corsica 2016, Chai Center Milano 2026 (openings); Kiryat Ata 1983, Dusseldorf ~2001 and
Kikar Hamedina 2017 (weaker).
- News sweep (COLlive, CrownHeights.info, ChabadInfo WordPress JSON `/wp-json/wp/v2/posts?search=`, Anash RSS, COL
  search): the director's surname with the city, for every undated listing outside the US and Canada. Most hits date
  the head shliach, not the undated department (rejected: no parent year for a department). Kept, `batches/r5-01.json`
  (`tools/r5/r501.py`), 7: Dusseldorf 2001 (counted back, medium), Kiryat Ata 1983 (medium), Cambridge Hebrew School
  2008 (high), Krefeld 2009 (first mention), Corsica 2016 (high), Mayanot Women's Campus 2008 (high), Kikar Hamedina
  2017 (medium).
- Archived directories, for listings not on chabad.org (no listing date): Beth Loubavitch's delegate list
  (loubavitch.fr/etude/delegues, 7-8 pages of 20). Its oldest copies (July-Aug 2018) gave `batches/r5-02.json`
  (`tools/r5/r502.py`, data in `tools/r5/loubavitch-fr-2018.json`), 29 first mentions: 26 Paris-region houses 2018,
  Aubervilliers-Karman 2019 and Chatillon 2022 (delegate profile pages), Aminadav 2016 (chabad.org.il branch page 67419).
  The Nov 2019 and Aug 2022 copies gave `batches/r5-03.json` (`tools/r5/r503.py`): Colombes 2019, Paris 19e Nord
  2019, Paris 16e Sud 2022, 17e Courcelles 2022, Le Bourget 2022; with Brooklin (Sao Paulo) 2008 (its own site's
  oldest copy), Bansko 2020 (Chabad Bulgaria's page, a ski-season house) and the Chai Center Milano 2026 (opened
  3 Tammuz, 18 June 2026; news, high).
- All first mentions are "the start may be earlier" years. To check next: the list's 2020-21 copies for 16e Sud,
  Courcelles and Le Bourget (the Feb 2020 copies are redirects; Aug and Oct 2020 copies of start=60 exist); the
  profile pages' own oldest copies (loubavitch.fr/delegues/profile/1140, 1144, 1147-1149).
- Still without a year in France (not on chabad.org): 19e Quai de Seine (Katan), 20e Monte-Cristo (Pachter),
  Villeneuve-la-Garenne, Sevran, Noisy-le-Sec, Villejuif, Saint-Maurice Plateau, Neuilly-Plaisance, Plessis-Trevise,
  Mandres, Sarcelles Flanades, Arnouville, Goussainville; Aix (its own site: "more than forty years"), Le Cannet,
  Marseille Mazargues, Aubagne, Canton Vert, Reims. Not in the 2019 or 2022 lists read so far.
- Checked, no year: Goa (the 2018 indiakoshertravel page is Palolem, Rabbi Roi Marili, not Anjuna); Berlin Steglitz
  (the 2011 Israeli center may not be Steglitz); Nagyfuvaros (the 2019 article is about the 13th district).
- The Jewish Travel Guide hit index the owner uploaded gives page numbers only, for 10 editions already searched; the
  public full-text search has no page filter (a book is one document), so it adds no text. It did show the city sweep
  stopped at 5 lines a book, so a per-listing sweep was started (`sweep3.py`, names, streets and surnames, 1,386
  searches): it was at about 1,190 when the session stopped and its results (scratchpad r6/out) are NOT reviewed or
  saved: rerun it next time.
- Tool: web.archive.org is blocked from the container's curl; Firecrawl reads `https://web.archive.org/web/<ts>id_/<url>`
  (proxy auto; a near timestamp redirects to the closest copy). Alexandria `web-archive-org` `captures/history`
  (5 credits) lists the oldest copies or the one closest to a date.

## Round 6 (Dec 9): listings outside Israel, the US and Canada; batches r6-01 (9 start years), r6-02 (7), r6-03 (3), r6-04 (2), r6-05 (6), r6-06 (1), r6-07 (25)
Worklist: the 399 official undated listings outside Israel, the US and Canada (mushrooms left out). Sources: the
director's surname + city in COLlive, CrownHeights.info, ChabadInfo, Anash (WP JSON) and COL search; lubavitch.com
center pages for each house's own site, then that site's about page. `batches/r6-01.json` (`tools/r6/r601.py`):
- Andorra 6518150: 2024, high (CrownHeights 888680, 2 Dec 2024: the Kalmensons arrived in November to establish it).
- Pai 4923271: 2019, high (COLlive 3 Oct 2019: the Zayants arrived before Rosh Hashana 5780, a new permanent house).
- Stavropol 579606: 2007, high (CrownHeights 24 Sep 2008: Hershcovich "arrived in Stavropol last November").
- Shenzhen 358634: 2006, high (its own about page: "In 2006, Rabbi Shalom and Henny Chazan were invited...").
- Nagyfuvaros, Budapest (extra): 2010, high (EMIH, 22 Sep 2022: Glitzenstein took over the religious leadership in 2010).
- Sunny Beach 1324248: 2010, medium (COL 118872, June 2019: "the tenth year" it opens in summer; counted back).
- Yeshiva Chabad Berlin 7058361: 2024, medium (Anash, 2 Mar 2025: "established last year").
- SHAMIR Russia 1684327: 1984, medium (shamir.info: the Moscow center "has operated openly since 1984", Tsisin).
- Le Cannet (extra): 2014, medium (lubavitch.com 2018: "In 2014 the Matusofs appointed Rabbi Levi Gourevitch").
Rejected: years after the chabad.org listing (Sceaux 2011, Guangzhou 2005, Chateau-Gombert 2008, Marseille 5e 2026,
Sokolniki 2019, Khmelnytskyi 2018); another house's year (Amstelveen, Orei Hassode = Morumbi, Rome Shaikevitz =
Piazza Bologna, Budapest 13th district); no first-season evidence (Bansko); Dijon (joined a veteran couple; a school).
Mushroom hits left out (Siargao, BGC, Hiriketiya, Kyoto, Namibia, El Tunco, Anatevka, Manila).
On merging: another session's batch w-02 had Andorra 2024 and Le Cannet 2014 too; its entries were kept, so r6-01
adds 7 here.
Correction: Sefer HaShluchim online (Shturem) has only about 30 profiles, all used on Dec 7.

### Batch r6-02 (Dec 9, France first): 7 start years
`batches/r6-02.json` (`tools/r6/r602.py`). Sources that worked: lubavitch.com "New Center" galleries, Charidy campaign
pages ("depuis X ans", "fête ses X ans"; read through Firecrawl with a wait), Hassidout look-backs, Chabadpedia.
- Le Bourget (extra): 2019, high (lubavitch.com gallery, 17 Apr 2019: "New center opens in Le Bourget").
- Chabad on Campus Paris 2435282: 2012, high (its Charidy page, 2017: "Ouverture du centre dans le 5ème ... décembre 2012").
- Beth Haya Mouchka synagogue 118268: 2000, medium (Hassidout 2023 look-back: the complex opened Sept 2000).
- Arcueil (extra): 2013, medium (Charidy Dec 2023 "depuis 10 ans"; Dec 2025 "Depuis 11 ans" gives 2014).
- Paris 18 118466: 1999, medium (Charidy Sept 2017: "fête ses 18 ans cette année").
- Paris 12e Ouest (extra): 2014, medium (Charidy, Giving Day 20-21 Nov 2018: "depuis 4 ans").
- São Paulo Brooklin (extra): 2000, medium (Chabadpedia, Rabbi Gerenstadt: moved to Brooklin in 5760, founded it).
Rejected: years after the chabad.org listing (Paris 2 359459: COL 36680, Mar 2008, new Opéra/Bourse house of Rabbi
Danow, listed Feb 2006; Château-Gombert 289992: COL 35500, Jan 2008, Rosenthal, listed June 2005). COL's album of
121 Paris institutions "founded" Nissan 5782-83 (col.org.il/news/144829, its PDF): its "Beth Habad" lines include at
least 11 houses that existed years before (Clichy, Paris 2, Paris 3, Levallois, Arcueil, Montmagny, Rosny, Bondy,
Créteil Nord, Colombes, Paris 19e Nord), so it records new premises, not starts; kept only as a weak lead for Paris
17e Courcelles (Mendi Habib) and Paris 16e Sud (Keselman), 2022 (both first in the delegates list in 2022).
Albania: the Fridmans (announced at the Kinus, Nov 2026) are "the first permanent Chabad emissaries", but a Tirana
house under Rabbi Kaplan was reported in May 2025; which one the dot is stays open, so it keeps its range.
COL's France tag (col.org.il/feed?type=tags&id=1563, 130 pages, 1,941 items back to 2003) was read in full for
openings and arrivals; besides the above, its France opening reports are for houses already dated or not listed.

### Batch r6-03 (Dec 9, France): 3 start years
`batches/r6-03.json` (`tools/r6/r603.py`), all from the houses' own Charidy campaigns:
- Paris 7 430323: 2002, high (Beth Loubavitch Giving Day, Sept 2017, the Merguis: "Envoyés par le Rav AZIMOV dans le
  7ème arrondissement en mai 2002").
- Marseille 8ème 1017875: 2004, medium (charidy.com/bh8, ended 24 May 2023: "After 19 years of service").
- Marseille 9ème 1848628: 2011, medium (charidy.com/bh9, late 2022: the Assoulines "installés depuis onze ans").
Rejected: Paris 2 359459 again (charidy.com/paris217, Sept 2017: "existe depuis 10 ans" = 2007, after its Feb 2006
listing); Grenoble 117836 ("Fondée il y a plus de quarante ans", the school, vague); Biarritz (charidy.com/
HabadBiarritz, 2023, is the Cheins' new Chabad of Biarritz, not Matusof's Bayonne-Biarritz 1574050); Paris 3 Est
(Nov 2018 "à peine un an") and 11e Bastille (Arnauve, 2017) are not on the undated list. Checked with nothing usable:
the rest of the 2017 and 2018 Beth Loubavitch giving days (charidy.com/bethloubavitch2017, bl2018), Chabad in Europe
2022 (charidy.com/chabad-europe22: only Grenoble and Créteil among ours), Paris 1 and Paris 6 pages, Chabadpedia's
39 bios of shluchim in France (category שלוחים בצרפת; none gives a year for an undated house), chabad.info's France
news (its 2015 "two more families" item names no cities).

### Batch r6-04 (Dec 9, France): 2 start years
`batches/r6-04.json` (`tools/r6/r604.py`), from hassidout.org (read through Firecrawl; its WordPress search, run
by town and by phrase, finds the articles):
- Beth Loubavitch Montmagny (extra-fr-montmagny): 2011 medium. July 2023, on its new mikveh: "Les Sitbon sont arrivés
  à Montmagny il y a 12 ans".
- Beth Loubavitch Paris 17e Courcelles (extra-fr-paris-17e-courcelles): 2020 medium. Jan 26 2020: "Le Rav Mendy Habib
  et son épouse 'Haya, nouveaux Chlou'him dans le quartier de Courcelles" (title only; arrival could be late 2019).

Not used: Paris 14 430347 (Rav Chalom Dovber Mergui; AlloDons, May 2024, "Depuis 13 ans", so 2011, after its 2006
listing); Grenoble ("Chlou'him à Grenoble depuis plus de 40 ans", vague); Noisy-le-Grand (AlloDons fire appeal: "forty
years ago" he met the Rebbe, no founding year); Place des Fêtes 45th anniversary (Oct 2023; already dated 1977);
Juan-les-Pins (Nov 2020 article, "there by" only). Checked with nothing usable: hassidout searches for Bondy, Antony,
Chaville, Montpellier, Rennes, Menton, Gournay, Montgolfier and the rabbis Matusof, Gansburg, Elgrishi, Bueno;
AlloDons pages of Chaville, Ivry and the 2025 Beth Loubavitch campaign; Charidy bh5, bh6, bh10, bh11 (no such pages);
bhm6.fr; the Nîmes chabad.org page; loubavitchfrance.fr's Marseille list (directory only). Lead not yet read:
hassidout's "Nouveaux Chlou'him à Marseille 8ème Prado" (June 2018, Rav Menahem Mendel and Nehama Dina Cohen), not
matched to an undated listing.

### Batch r6-05 (Dec 9, all territories): 6 start years, 1 upgrade
`batches/r6-05.json` (`tools/r6/r605.py`). New sources swept this time: Anash.org (WordPress search through
Firecrawl), Lubavitch.com and ChabadInfo (WordPress search, plain curl works), every undated house by director
surname + city and by city.
- Katowice 6556094: 2024 medium, heb 5784 (Chabadpedia, Rabbi Yehuda Leib Popack: his son Refael "in 5784 moved to
  Katowice and opened a Chabad House" for the Israeli medical students).
- Chabad of the Central Coast, Australia 7226526: 2026 high (Lubavitch HQ on X, 30 Apr 2026: the Kornhausers "moved
  there this year to establish Chabad of the Central Coast"; Anash the same day).
- Beth Habad Strasbourg 117850: 1975 medium (ChabadInfo, 29 Nov 2015: a dinner "celebrating 40 years of Chabad in the
  city"; counted back).
- Yeshiva Tiferet Bachurim, Sarcelles 2675205: 2011 medium, heb 5771 (ChabadInfo, 26 May 2025, the yeshiva's own
  announcement: "Since 5771 (2011), the yeshiva has offered daily shiurim").
- Chabad Young Professionals Slovakia 7463715: 2022 low (Anash and ChabadInfo, 28 Nov 2022: the Myerses "are moving
  on Shlichus to expand Chabad activities in Bratislava"; the arrival, not the program itself).
- Beth Habad Marseille 9e Mazargues (extra, not on chabad.org): 2018 medium (AlloDons 2023: "depuis déjà 5 ans").
- Upgrade: Marseille 9ème 1848628 stays 2011, now high (Anash, 9 Dec 2019, the Assoulines' own text: "In September
  2011 ... left Crown Heights").

Counting: mushrooms are out; every other house on the map counts, with or without its own chabad.org listing (owner,
Dec 9, on Cincinnati, "Cincinnati is not official merkoz", meaning not mushrooms; the two Cincinnati yeshivas have been
mushrooms since Nov 23). Round 6 so far: 24 new start years by this session (Andorra and Le Cannet were entered first by
the other session), plus Bratislava (medium since r6-06, so 25) and St Petersburg Nevsky (low).
Not used: Cincinnati Yeshiva Gedolah (a mushroom). Also found, not entered: Yeshivas Lubavitch Cincinnati (a mushroom;
2022 from the Merkos directory): Rabbi Avtzon himself, ChabadInfo 6 Mar 2025, "(re)establish the Yeshiva in
Cincinnati in 5766", so 2006, and its new Yeshiva Gedolah "recently opened" (Anash, 5 Apr 2026). Kerem Menahem, Nice
118976 (1979 from hassidout): Lubavitch.com, 20 Dec 2018, says the school started "two years after" the Pinsons came
in 1976 (1978) and marked forty years in Nov 2018; left at 1979. Chabad of Beverly-Salem 402434: Lubavitch.com, 28 Oct
2024, the Barbers "moved to the North Shore in August 2023 to establish Chabad of Beverly-Salem", but the listing
went up July 2006 (then "Chabad of Beverly", Rabbi Shmuel Greene), so 2023 is after the listing; open question for
the owner whether the listing was reused. Naberezhny Chelny 6597990 already 2024 (Anash, 10 Dec 2024, same news).
Checked with nothing usable: Bercy (a new house, no undated listing matches), Place des Fêtes (no number), Grenoble
("over 45 years"), Noisy-le-Grand ("forty years ago"), Highland Lakes ("late 1980s"), Vineland (obituary, no year),
Amstelveen, Tirana, Tasmania, Venice ("nearly three decades"), Kinshasa yeshiva (Central Africa only), Lyon/Ecully,
Paris 12 430344 (a new building in 2021, Martinez already there), Portland Bais Menachem (the 36th anniversary is
Chabad of Oregon's), Sokolniki ("about 15 years ago", and the house came after the school), Juan-les-Pins Beth
Sarah (Nice-Matin, Sept 2026: "depuis peu"), Strasbourg's own site ("depuis plus de 50 ans"), Antibes (already 2001);
Lubavitch.com/ChabadInfo hits for the other 200 or so official rows (lists in the session scratchpad).

### Batch r6-06 (Dec 10): Merkos's new-shluchim grants
`batches/r6-06.json` (`tools/r6/r606.py`). Keren Hashluchim's New Shluchim Initiative: its own page
(https://nsi.kerenhashluchim.org/, 225 couples with their center and how much of the grant is paid) and the grant
lists on Anash (20 Jan 2022, 2 Jun 2022, 19 Nov 2022 "Sixty New Shluchim Grants", 4 Dec 2024 "100 New Centers",
9 Apr 2025 "35 New Shluchim"), matched by surname and by city to the 282 undated rows (scratchpad nsi.json,
grants-2022-11.txt). A grant is for a couple starting out, not an opening report, so low unless something else backs it.
- Chabad Nevsky District, St Petersburg 5688581: 2022 low (the Gershovitzes in the Nov 2022 list; the NSI page names
  their grant "Chabad of Nevsky District"; listing Nov 2 2022). No arrival report found (Anash, ChabadInfo,
  Lubavitch.com, Russian web; only a VK group).
- Upgrade: CYP Slovakia 7463715 stays 2022, now medium (the NSI page names the Myers' grant "Chabad Slovakia Youth and
  Young Professionals"; they are in the Nov 2022 list too), so the program is their 2022 shlichus.
Matched but not usable: Lidingö 7113762 (the Deutches' grant is "Chabad of Stockholm", 8% paid; no report), CKids
Budapest 6607537 (the Greenbergs, 67% paid; no year), Wellington 6776293 (the Kupermans' grant is now "Chabad of
wellington", but the 2022 list has them in Whangarei), Chabad of Bosques 6342563 (a CTeen grant for the son, not the
house). Same surname, other houses: Naparstek (Bordeaux, Martinique, Maple Grove vs Montgolfier), Attal (Grenoble vs
Marseille 10e), Pink, Gurewitz, Spiero, Katzman, Schochet, Bernstein, Blesofsky.
Also done: Anash searched by rabbi surname for the 66 houses without their own listing (62 queries, then the rare
surnames alone): nothing new (Aubervilliers: Nisilevitch "over 4 decades"; Fréjus mikvah 2019 only).

### Batch r6-07 (Dec 10): the 84 undated houses in the rest of the world, by country
`batches/r6-07.json` (`tools/r6/r607.py`). Owner, Dec 10: "Go through the 84 ones in the rest of the ... world by
country" (houses outside Israel, the US/Canada, France and Russia with no year; worklist in the scratchpad, rw84.json).
25 start years, plus Hobart (120143, 1984), which the research page files with the mikvahs because of its name.
- High: Rovno 2004, Zhitomir Small Communities 1997, Tasmania 1984, Neutral Bay 2025, Sant Cugat 2026, Shaarei
  Tsedek Curaçao 2017, Crans-Montana 2022 (the community's own 2024 application to the Swiss federation, on Scribd).
- Medium: Campinas 2006, Dnepr Levy Yitzchok 2020, Ivano-Frankivsk 1989 (a local rabbi), The Hague 1986 (permanent
  house between 1986 and 1994), Haarlem 1996 (Digibron excerpt only), Amersfoort 1982, Chassidim Shul 2006, Campus
  Johannesburg 2015, Guadalajara 1997, Buda Mountains 2024, Lidingö 2025, Montego Bay welcome center 2017 (matched by
  address), Riyadh 2021 (Herzog; ynet Aug 2022 "a year ago"), Tirana 2022 (Or Yitzhak synagogue, a travel guide),
  Goa Anjuna 2005 (Chabad.fm's 2007 list of India's houses: 5765).
- Low: Kecskemét 2022 ("since 2022" may be when he joined EMIH), Ukrainian Community Budapest 2023 (matched by
  inference), Bucharest Yeshua Tova 1999 ("shortly after" 1999).
No year found: Itaim (CNPJ 2000, a bound only), Como ("newly opened" Jul 2025, after its listing), Hamakom (there by
2011-12), Mainz, Prestwich (Companies House 2018, a bound), Pilar, Yerba Buena, Avellaneda, Córdoba Centro, Vicente
López, the other UK, Germany, Victoria, Uzbekistan and Italy houses, Doebling, Cascais, Silver Coast, Northland,
Wellington, Queens Park (Treitel's Moriah date is the shul's), Crete Hersonissos (came after nine years in Beijing,
not dated), Bosques, Nicosia campus, Berchem, Koh Phangan, Nichada, Dorado, Even Chen Bangkok, Khmelnytskyi, Odessa
University, Agadir, Bansko, both Moldova houses, Central Madrid.

## Round 7 (Dec 10): undated houses, France and Russia first
Owner, Dec 10: "Find the Italian ones, please. But not just Italy, all those other ones too ... France is a big
priority. as well as Russia." Order: France and Russia, then the rest of the world, North America, Israel last.

### Batch r7-01 (Dec 10): 5 start years
`batches/r7-01.json` (`tools/r7/r701.py`).
- High: Paris 20 Couronnes 1987 (its AlloDons page, "Fondé en 1987"), Paris 15 1993 (habadxv.fr, "ont fondé le Beth
  Habad du 15e en 1993"), Montgolfier, Saint-Maurice 2020 (the Charenton–Saint-Maurice site, "a ouvert ses portes en
  2020"), Moscow Izmailovo Tzemach Tzedek 2013 (STMEGI, Oct 2013: opened half a year earlier), Koh Phangan 2023 (COL,
  Jan 2023).
- Candidate not entered: Beit Chabad Sokolniki (251070), 2002 from vsesinagogi.ru (unconfirmed), which is the year
  the Machon Chamesh women's institute opened (chabad.org files the house as its department), so a parent's year.
- Checked, not used: Paris 12 Martinez (the 2024 Bercy opening is Ohayon's 6519411), Paris 14 Mergui 2010 and
  Marseille 5ème Gansburg 2026 (after their listings), Grenoble (photos of 40 years ago: running by 1978, no start),
  Paris 2 (2018 new premises), Paris 14 Nord (2020 new premises), Paris 4 Rosiers (Chabad-tradition before WWII;
  1963 is ownership), Paris 10 (no year), Chaverim Moscow (2012, after its 2005 listing), Brit Yosef Yitzchak (1989
  is the Israeli body), Bryansk (Rabbi Roitman, a Tomchei Tmimim graduate, rabbi since 1994 per chassidus.ru, 1992
  per jewish.ru, not said to be sent by Chabad; Zaklas 2006), Nizhny Novgorod (Reuven Sverdlov, local youth leader,
  no year).
- No year found: Choisy, Massy, Épinay, Paris 1/3/6/13 (both)/17/19, Ecully, Les Lilas, Noisy, Sainte-Geneviève
  (both), Clichy, Levallois, Montreuil, Cergy, Nîmes, Biarritz, Lille, Montpellier, Château-Gombert, Marseille
  1-2/6/10/11, Gournay, Rennes, Menton, L'Union, Juan-les-Pins (a Firecrawl research agent over all of them, plus
  searches); Moscow Leninsky, Bukharian, VDNH, SW District; Tver; Kursk.

### Batch r7-02 (Dec 10): 73 start years
`batches/r7-02.json` (`tools/r7/r702.py`).
- High: Aix-en-Provence 1986 (its own site: Rabbi Asher Geribi "Depuis 1986"), Neuilly-Plaisance 2019 (Lubavitch.com,
  Apr 2019, "New Chabad center opens"), Chisinau airport 2022 (ChabadInfo, Sep 2022).
- Medium: Napoli 2016 (COLlive, Oct 2020: the Pihas running the Amalfi coast center "for the past 4 years"), Cascais
  2013 (Portuguese Jewish News, 2022: Chabad Portugal "Starting in 2013 ... based in a beautiful Villa in Cascais").
- The Rebbe's Impact matched by hand (68), entered medium, then low the same day with all its years (owner, Dec 10: "I think it should probably be low if it's from that website"): its records were captured again (`therebbesimpact-capture.mjs`)
  and set against every undated house (`tools/r7/tri/`: `near.py`, `ilmatch.py`, `decide7.py`, run from the scratchpad, the rules of
  `tools/tri-merkos/decide.py`). Used: a 'Chabad Center' record with the house's own name, or the director's own
  couple record (his only house, at its place); none after the house's listing or outside what was known; no 2026
  records (2026 there means unknown). Where the first director's couple is earlier than a later one's, the first
  (owner: a place's year is its first Chabad rabbi's). France: Écully 2001, Épinay 1982, Les Lilas 1981, Montpellier
  1980, Lille 1986, Cergy 2010, Rennes ACCI 2025, Nanterre 2011, Fresnes 2010, Ermont 2010, Aubagne 2010, Annemasse
  2015. Russia: Nizhny Novgorod 2022, Brit Yosef Yitzchak 1996, Leninsky 2014. North America: Hamilton 1980, Ottawa
  Congregation Lubavitch 1992, NW Philadelphia 2003. World: Pilar 2023, Cheltenham 2009, Silver Coast Zurich 2019,
  Nonthaburi 2022. Israel 46, mostly 2020s houses whose couple came the year of the listing or a year or two before.
- Checked, not used: Córdoba "Centro" (the AMIA page's 1989 is the main Beit Jabad Córdoba's, 117746, which has it;
  Centro is its downtown annex), Paris 5 (the students' place opened 1 Jan 2013 is new premises; the house is by
  2004), Annemasse's Le Messager "depuis 2016" (him at its head; The Rebbe's Impact 2015 used), Marina Roshcha (1935
  record: the old synagogue, Chabad's by 1990), Wellington (the Kupermans' 2022 is their Northland post), Kochav
  HaTzafon Be'er Yaakov (the 2005 record is Tel Aviv's), Smadar's couple 2022 (the house's own record, 2010, used),
  Chesed B'Kehila Netanya (a program), Bobruisk, Choisy, Noisy, Sokolniki, St Petersburg Ash, Clichy, Nîmes,
  Château-Gombert, Ein Kerem, Cardo and other Israeli ones (records after the listing), Shoham, Kiryat Yam and
  Krayot (one couple, two houses), Nofim Modi'in (two listings), Alfei Menashe (two records, 2004 and 2014), B'Aliya,
  Megiddo, Sha'ar Ha'aliya, Migdal HaEmek shul, Haifa Spanish, Neve Ilan, Migdal Ashkelon (couple years long before
  a recent listing).

## Round 8 (Dec 10): the 158 undated houses outside Israel
Owner, Dec 10: "Start doing the rest, please." and "Stop with the 78 count. This is a new round." Worklist: France 76,
rest of the world 50, North America 17, Russia 15 (Israel, 179, later). Five Firecrawl research agents (France
provinces, Paris, Paris suburbs, rest of the world, North America and Russia), then searches by hand.

### Batch r8-01 (Dec 10): 3 start years
`batches/r8-01.json` (`tools/r8/r801.py`).
- High: Chabad Crete, Hersonissos 2026 (its own Instagram: 10 June 2026 "the upcoming opening of the new Chabad House
  in Crete", 27 June 2026 "first Shabbat at the Chabad House").
- Medium: Chabad Dorado 2024 (Chabad of Puerto Rico's own site, Mar 2026: "Two years ago, Chabad opened a second
  satellite location in Dorado"), Synagogue de Lille 1989 (the Beth Habad de Lille's 2013-14 activity report: Rabbi
  Dahan offered the post of rabbi for the Nord-Pas de Calais region in 1989; successor rule).
- Better source, same year (not counted): Beth Habad & Communauté Juive de Lille 1986, low to high (the same report:
  "Le Beth Habad du Nord a vu le jour en Octobre 1986").
- Checked, not used: Como (DansDeals, July 2025 "newly opened", after its 2024 listing), Chabad Israeli Center Berlin
  (Jüdische Allgemeine, 2012: the Alexanderplatz center a year old, after its 2005 listing), NEC and Birmingham
  Airport (1994 is Solihull's, the parent), Venice Chabad House (jewishvenice.org, Dec 2014: "25 years", but the same
  site said 30 years in 2021; the parent's anyway), Château-Gombert (Habone 198, 2018: the rabbi came ten years
  earlier, after its 2005 listing), Grenoble (photos of 40 years ago again), Paris 3, Clichy, Levallois, Paris 2 and
  Paris 17 (in Beth Loubavitch's list of 121 new institutions, Apr 2022 to Apr 2023, all after their 2006 listings),
  Paris 16e Sud, 19e Nord, Quai de la Seine, Colombes, Créteil, Rosny, Villejuif, Goussainville (on that list, but
  the list is a range across two years and Goussainville had a YouTube video in 2018, so it is not a founding),
  Paris 5 Marasow (Chabadpedia: married 1995, then shliach in the 5th; no year), Chai Center of Greater Seattle (the
  1991 found is Rabbi Mendy Bogomilsky's Chai Center Chabad, another center), Bryansk (Zaklas 2006, an earlier
  rabbi), Lipetsk (Stiefel 2012, after the 2005 listing), Hamerkaz Rome (Chabad Piazza Bologna: opened "in recent
  years").
- No year found: the other 34 Paris-suburb houses, the other Paris houses, the other French provinces, the other 26
  houses of the rest of the world, the other North American and Russian houses (the agents and searches).

### Batch r8-02 (Dec 10): 1 start year
`batches/r8-02.json` (`tools/r8/r802.py`). Firecrawl's credits ran out, so web searches and plain fetches.
- Medium: Congregation Levi Yitzchak, Morristown 1980 (Morristown Patch, 31 Aug 2010: "Congregation Levi Yitzchok of
  Morristown's 30-year history"; CrownHeights.info, 17 Aug 2010: "after thirty years in existence"; counted back from
  2010, a round number). It had no entry before. A 1978 directory line, "Lubavitch Synagogue, 226 Sussex Ave.", is at
  the yeshiva's address; whether that is this congregation is not said.
- Checked, not used: Beit Chabad Sokolniki, Moscow (mos.ru: the community center opened 6 March 2019, a new building
  after its 2005 listing; Lubavitch.com 2016: Rabbi Bekerman moved there "about 15 years ago" for Machon Chamesh, not
  the house), Michurinski Prospekt (JTA 2013: a synagogue opened two months before May 2013, after its 2005 listing),
  Even Chen, Bangkok (the congregation from 1984; Rabbi Hadad's start not found), Chabad Steglitz, Berlin (Steglitz
  district office, June 2026: "der 2025 eingeweihten Steglitzer Synagoge"; but the Jüdische Allgemeine, 24 Feb 2025,
  already counts Steglitz among Chabad Berlin's seven synagogues, and an undated Anash report has a Torah for the
  Steglitz shul; to check whether it was there before 2025), Synagoge Potsdam (the Synagogengemeinde Potsdam,
  founded June 2010 with Chabad's Rabbi Pressman as its rabbi, met in Chabad's house on Hans-Thoma-Straße; the
  listing is 65 m from Chabad Brandenburg's, but that it is this congregation is not shown yet), Chabad of Queens Park
  (Rabbi Mendel Treitel is Kehillat Moriah's "new spiritual leader"; his start not found; the Internet Archive is
  blocked here), Chabad Shul of Potomac ("more than a decade", no year).

### Batch r8-03 (Dec 10): 1 start year
`batches/r8-03.json` (`tools/r8/r803.py`). Firecrawl working again.
- High: Chabad of the West Side Annex, New York 2022 (Chabad of the West Side's own page "The Chabad Annex": "Chabad
  of the West Side's Annex opened up in 2022"; West Side Rag, 22 Jan 2022: "Chabad of the Upper West Side has opened
  an annex on the corner of 93rd and Amsterdam"). The same year as its 2022 listing.
- Checked, not used: Chabad Steglitz (Anash, 5 June 2025: a new Torah for the Steglitz shul led by Rabbi Segal, "one
  of seven active Chabad communities"; the Bergstraße synagogue was dedicated in 2025, but services were held before
  that in the Hotel International Steglitz, so 2025 is new premises, not the start), Synagoge Potsdam (chabad.org: "A
  department of Chabad-Lubawitsch Brandenburg", Kiezstr. 10; no year), Chabad of Queens Park (chabad.org: Rabbi Mendel
  Treitel, 10 Henrietta St, Waverley; no year), Chabad at Odessa University (chabad.org: a department of the Jewish
  Community of Odessa, Bunina 12, with a teachers' seminary; no year), Melbourne Hebrew Congregation (chabad.org lists
  no rabbi; its Chabad rabbi not found), Habad Bayonne-Biarritz (hassidout, May 2025, on 50 years in Toulouse, names
  Biarritz among the region's houses, no year).
- Not done yet: Instagram and Facebook, house by house. Only single posts found by web search were ever read. The
  owner is adding Apify's Facebook and Instagram post scrapers; then the newer houses (listed from about 2016) first.

## Leads per listing (to verify, then enter)
- **Chabad of Canton MA (4881009, now 2020 by listing, low):** its 2022 campaign page
  (jewishcanton.com/c/double-light2022): 'This Chanukah we are celebrating 20 years of Chabad Chai Center's Light!'
  → 2002; IRS 'CHAI CENTER OF CANTON INC' ruling March 2007. (Firecrawl research agent; not checked on the page.)
- **Chabad of the South Shore, Plymouth (164086):** Patriot Ledger, 11 Dec 2015 (on southshorechabad.com 'In the
  News'): 'Chabad Rabbi Levi Lezell moved to Hingham from New York six months ago to establish a cultural center
  for the Jewish community of the South Shore' → 2015 (agent; not checked). The 2004 listing was an earlier
  center: IRS has 'CHABAD-OHR SHALOM OF THE SOUTH SHORE INC', Weymouth, ruling Oct 2001; Lezell's own
  'SOUTH SHORE CHABAD LUBAVITCH INC' (4 Court St, Plymouth) ruling April 2016.
- **Gan Israel Day Camp, Merrick (119471):** campgi.com archived April 2003 (Wayback): 'Mrs. Chanie Kramer – Camp
  Director', camp grounds 40 Kings Park Road, Commack, office in Kings Park; archived May 2006: 'Gan Israel Day
  Camps, Suffolk County • 178 Cedar Road • East Northport'. Domain registered 17 Jan 2003. So the listing was the
  Suffolk County camp; the Kramers took it to Merrick after moving there (Aug 2006). Its start is still open.
- **Ganeinu Day Camp, West Bloomfield (119944):** Detroit Jewish News, 1 Feb 2018, 'Summer Smiles – Ganeinu Day
  Camp Celebrates 30 Years' → 1988 (headline only; read the article).
- **Hebrew School, Richmond Hill ON (118781):** CJN (CrownHeights.info, 17 May 2006): 'The rabbi and his wife,
  Toby, moved to Richmond Hill in 1997, and got the local Chabad off the ground in their home, using it as
  synagogue and preschool' (the listing's address, 112 Stave Crescent, is that home). The school's own year open.
- **The Living Legacy, Paramus (150723):** CrownHeights.info, 22 July 2010: 'The Paramus-based organization,
  established seven years ago' (→ 2003; check which organization the sentence means).
- **Chabad of Ridgefield (150725):** in Oct 2004 at 10 Sarah Bishop Road (archived site); now 27R West Lane (a move).
- **Chabad CJL Hollywood / Emerald Hills (150728):** in April 2005 at 3250 Stirling Road #3 (archived site); now
  4001 N Park Road (a move). Domain registered 16 July 2004.
- **Lubavitch of NW Philadelphia (155891):** in Feb 2006 at 7009 McCallum Street #A (archived site); now 7334 Rural Lane.
- **Chabad of the Catskills (117700):** an old directory has it in Woodridge under Rabbi Yitzchok Taubenfliegel.
- **Chabad of St. Louis Park:** Chabadpedia (via agent): Shagalow went out in 5746 (1985-86).
- IRS rulings found by name (bounds or leads): Chabad of the Farmington Valley Sept 2002; Chabad Shul of Potomac
  Feb 2005; Chabad Lubavitch of Greater Orlando Feb 1988; Semach Sedek RIAS Synagogue March 1994; Lubavitch
  Center (Pittsburgh) March 1973.
- Other agent finds for listings already dated by listing year (could replace the low year after checking):
  Chabad Aurora CO 'established in 2014' (its About page; listing 2006); Beit Chabad Sunrise 'established in
  2016' (chabadisraelim.org; listing 2006); Chabad in South Beach 'In the vibrant year of 2005...' (check it is
  listing 4120344); Center for Jewish Life Arlington-Belmont, formed 2016 (Cause IQ; listing 2014).

## Still running when the session stopped
Three Firecrawl research-agent jobs (results kept by Firecrawl until about Nov 12-13; read with
`firecrawl_agent_status`): NYC `01a1ccd8-4edf-7534-acfa-a070d3f26bf6`, Florida
`01a1ccd8-4eb7-719c-8b02-72d229641123`, Pennsylvania `01a1ccd8-4eb5-760f-aa91-b0a38f304b7d`.

## Tools that worked
- Firecrawl reads the Wayback Machine (`web.archive.org/web/<ts>id_/<url>`, 1 credit; `formats: ["query"]` gives
  a short answer for 5). The container reaches `http://archive.org/wayback/available?url=..&timestamp=..` free
  (closest capture of one URL). WebFetch cannot read web.archive.org.
- IRS files by state: `https://www.irs.gov/pub/irs-soi/eo_<st>.csv` (name and address search, free).
- Not yet tried, per listing: regional paper archives with full text (Pittsburgh Jewish Chronicle at CMU,
  American Jewish World at MNHS, Jewish Transcript Seattle, Jewish Review on Historic Oregon Newspapers,
  Canadian Jewish News at SFU, Ottawa Jewish Bulletin, Jewish Floridian at UF, Washington Post archive for Potomac).
Firecrawl this session: roughly 70 credits of searches and page reads, plus six research-agent runs (their cost
is not shown here).

### r8-04 (Dec 10): Israel, 8 start years, and Antibes
- Chabad of Luzit 2026 high: chabad.info/news/1320852 (18 May 2026), the Adlers "פתחו את הבית חב"ד הראשון במושב".
- Chabad Einav 1994 high: Rabbi Uzi Shinan in YouTube eDBPyamvuos (transcript read through Firecrawl): "עלינו לישוב
  עינב ... חודש תמוז תשנ"ד"; kafool.com/einav/uzi: "ל״ב שנים לבית חב״ד ענב".
- Chabad Gidona 2023 medium: chabad.info's 2023 roundup of new houses (1025688), the Greenwalds "יצאו לשליחות".
- Low, from Chabadpedia's list "בתי חב"ד בארץ הקודש" (the director's arrival year): Alfei Menashe 2005 (Rabbi Yitzchak
  Steinmetz, its first; the Raskins came 5775), Oranit 1992, Efrat 1991, Aderet 1986, Ariel University campus 2004.
- Antibes 2001 up from low to medium: Nice-Matin, 7 Sep 2026, the Sebags sent "en 2001".
- Checked, no year: Menucha, Ofra, Adora, Megiddo, Sha'ar HaAliya, Harish BiTsotva, Alon Shvut, Neve Rasko, Nahariya
  HaYeruka, Ramat Navon, El'azar, Avnei Hefetz, Kfar Etzion, Yad Binyamin, Chagor, Peduel, Kidron, Achisamach, Kfar
  Achim, Hashmonaim, Bat Hefer, Neve Ilan, Ein Kerem, Yitzhar (there by 5763), Olesh (5784 is a building), Bansko.
  chabad.info's yearly "new shluchim" roundups (2022, 2023) have none of the others. Chabadpedia's 50 settlement
  pages (kfar Achim to Bnei Yehuda) give nothing for the houses left.

## Batch il-03 (Dec 12): Eretz Yisroel houses matched to their own shliach's record
Owner, Dec 12: "do a founding year pass ... in Israel places that have a shliach in the Rebbe's impact that maybe just
hasn't been matched to a center" (his idea of the same day: many centers may be undated only because they were never
matched to their shluchim). `tools/il-shluchim/` (recs.py flattens the site's bulk arrays, match3.py matches, build.py
writes the batch; run from the scratchpad, paths as arguments). 72 start years, all LOW.
- The Rebbe's Impact read again Dec 12: 1,550 Shliach (couple) records in Eretz Yisroel. 321 Israeli listings had no year.
- Why earlier rounds missed them: Round 7 wanted the exact spelling, a record within 20 km, and dropped every couple year
  5 or more years before the chabad.org listing. Here: the listing's director (or its first person when none is marked)
  by first name and surname through a consonant skeleton (Kurtzvail/Kurzweil, Leviev/Leviov, Tiechtel/Taichtel,
  Oirechman), anywhere in the country, kept only when the record names the listing's own town. The site's coordinates
  in Eretz Yisroel are often wrong (Kidron placed at Eilat, Otniel and Hashmona'im far off), so distance is not used.
- Rules: houses only (36 schools, preschools, shuls, kollelim, mikvaos and programs have their director's record, but a
  couple's year is not when a school opened); not after the listing (by2004: 2004 at the latest); no 2026 records;
  not when the couple's record already dates another house of theirs; the town's own founding checked (Wikidata).
- Each note says what the record is and its doubts: a couple's year can be when they began as shluchim, not when this
  house opened (Akko: the Oirechmans' record says 1973, Chabadpedia has him coming to Akko in 5740); for 21 the record is
  5+ years before the listing (Amirim 2005 listed 2025, Yad Binyamin 2005 listed 2025, Bar Giyora 2008, Kidron 2007, Nir
  Israel 2006, Haifa activities 1977 listed 2022 ...); 25 neighborhood or campus houses whose couple is also listed at
  the city's main house (the year may be when they joined the city's shluchim).
- Kiryat Yam 1978 fits Chabadpedia (by 1978). Chevel Azza 1983 (the Kirshnzafts; the record is at Nitsan, where Gush
  Katif's families moved in 2005). Nofim Modi'in is listed twice on chabad.org; both get 2025.
- Not used: Bat Khefer (the Karasiks' 1990; Bat Hefer was founded in 1996), Akko Shichun (the 1973 is Natan Oirechman's
  Akko year; listed 2026), Netivot Maarev HaChodesh (the Yidgars' 2018 already dates their Chabad Youth), Migdal (the
  Gruzmans' record is at Tiberias), Kiryat Shmuel (Oirechman's names Kiryat Yam), Kiryat Chaim (2007, after 2004), Ein
  Kerem (2011, after its 2007 listing), the Cardo (2010, after 2004), Safed Oranim (the namesake's record is Mevaseret
  Zion's), Torat Chaim Tel Aviv (only a non-director's record).
- Left: 216 Israeli listings with no year at all (184 by2004, 25 batch, 7 open; only 18 of them Chabad houses), and 33
  fallbacks, whose listing year stands (owner, Dec 8: a probable year, not nothing). 178 of the 321 listed no people at all (mostly shuls, preschools, kollelim
  in cities with dozens of shluchim), so nothing can tie a couple to them; 204 had no record of their director.
- Seen on the way, not fixed: three of our own dots look misplaced: Chabad of Emanuel (32.089, 34.776, in Tel Aviv),
  Chabad Adora (32.771, 35.03, by Haifa) and Chabad of Chof HaZahav (31.864, 34.737, by Ashdod, not Netanya).
