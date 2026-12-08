# Ukraine (batch ua-01, Dec 8)

Owner, Dec 8: "everywhere else, You're telling me it's at 61%? That's low as crap. We need to start research on some
places." Ukraine was first: 85 of its 109 listings had no entry, and only 2 were high.

**Worklist:** `ukraine/list.json`, Ukraine's 114 chabad.org listings (99 in the Ukraine shetach, 15 in Crimea and the
Donbas, which are in the Russia shetach). The counts below leave out the 5 mikvaot, as everywhere.

**Builder:** `ukraine/ua01.py` writes `batches/ua-01.json` (102 entries), applied with `add.py`. The 12 listings that
already had an entry and got nothing new are left as they are.

## Result (109 listings, no mikvaot)

| | before | after |
|---|---|---|
| high | 2 | 11 |
| medium | 18 | 30 |
| low | 4 | 3 |
| **real year** | **24** | **44** |
| range | 0 | 7 |
| fallback (listing year only, probably right) | 0 | 7 |
| by-2004 (no year) | 0 | 9 |
| batch (no year) | 0 | 42 |
| no entry | 85 | 0 |

**High (9 new):**
- Chabad of Dnipro and the Jewish Community of Dnipro: July 12 1990 (Tammuz 5750). The Kaminezkis' arrival, from the
  community's own site (djc.com.ua: June 1990), chabad.org (July 12 1990), Chabadpedia and Lechaim 2000.
- The Ohr Avner Levi Yitzchak school, Dnipro: Sept 1991 (the community's own site; Lechaim 2001).
- The girls' boarding house, Dnipro: 1998. Beit Tzindlicht, Dnipro: 2003. Both are from the community's own site.
- Zhitomir: 1994 (Rabbi Shlomo Wilhelm's own words, 2023).
- Lugansk: 1999 (Lechaim, July 1999: Gopin "a few weeks in the city").
- Krivoy Rog: 2002 (Lechaim, July 2003: Edri came "about a year ago").
- Simferopol: Oct 2017 (Lazar's move, reported that week).

**Medium (new or changed):**
- Kharkov: Aug 1990 (Elul 5750). Kharkov's Ohr Avner school: Feb 1992 (Adar I 5752), which was 1993.
- Beit Chana seminary: 1995. The FJC of Ukraine: 1999. Both are from Chabadpedia (Stambler).
- Zaporozhye: 1997. Kremenchug: 1998. Nikolayev: 1996 (Gottlieb's arrival; yeshiva students ran it before him).
- Donetsk: the community 1993, the school 1996.
- Mariupol: 2005 (same year, better sources). Chernovtsy: 2003 (was 2004). Sumy: 2004.
- Odessa: 1998 (was low; Chabadpedia has Avraham Wolff moving from Kherson in 5759).
- The World of Jewish Woman magazine: 2000.
- The Dneprodzerzhinsk school: 2001.
- The Dnipro Holocaust museum: 2012 (the Menorah center's year).
- Machon Chaya Mushka, Zhitomir: Sept 20 2000. Lechaim reported a girls' boarding school opening that day; the name is
  inferred.

**Ranges:**
- Nikolayev school: 1996–1999.
- Kherson's day school: 1993–1995. Its high school and kindergarten: 1993–2004.
- Dneprodzerzhinsk community: by 2001.
- Ilana kindergarten, Dnipro: by 2003.
- Alumim, Zhitomir: by Feb 2022.

## Sources that worked

- **The Dnipro Jewish Community's site** (djc.com.ua, WordPress: `/wp-json/wp/v2/pages?per_page=100`, plain curl). It
  has a history page and a page for each institution, often with the year it opened.
- **Lechaim's archive** (lechaim.ru/ARHIV, 1999-2014; `lechaim/fetch.sh` and `scan.py`). Its FJC news pages
  (`<no>/fede.htm`) are reports of the time.
- **Chabadpedia biographies** (category שלוחים באוקראינה, through Firecrawl's MediaWiki API). These have the Hebrew year
  for nearly every head shliach.
- **CrownHeights.info's WP API**, for the shliach's own "since 19xx".
- **Chabad.org News:** 3542426 (Dec 2016, the first three couples of 1990) and 5414721 (Feb 2022, Kharkov).
- fjc.org.ua refuses plain fetch (403), and fjc.in.ua did not answer.

## Conflicts noted

- **Zhitomir:** 1994 (his own words, and Chabadpedia 5754) against "since the end of 1995" (his wife, 2014).
- **Odessa:** CrownHeights.info 2022 says "since 1992". It does not fit: the Wolffs were in Kherson from Tammuz 5754.
- **Berdichev:** the 1999 (the Rebbe's Impact, low) may be Rabbi Shmuel Plotkin's time; Thaler came in 2002/5763.
- **Uzhgorod:** Mendel Wilhelm came in Tishrei 5773 after a predecessor; 2003 stays low.
- **Chernigov:** the Silbersteins came in 2010, so the Rebbe's Impact's 2000 is a predecessor's.
- **Mariupol:** 2005 and 5765, while its listing went up Jan 6 2005 (a batch upload).

## Next

- **Batch listings:** 42 of the 109 are 2005-01-06 batch uploads with no year. Most are the schools, kindergartens,
  soup kitchens and camps of the cities above. Each city's community site or FJC page would date them.
- **Head shluchim's cities not yet dated:** Poltava, Vinnitza, Rovno, Ivano-Frankovsk, Kirovograd, Korosten, Belaya
  Tserkov, Belgorod-Dnestrovsky, Proskurov (Khmelnytskyi) and Pervomaisk. Chabadpedia has Segal (Poltava); read the
  others.

## Round 2 (batch ua-02, Dec 8; `ukraine/ua02.py`)

Owner: "Do the second Ukraine round now". Stopped partway, because the owner's usage was running out.

**Result:** 56 of 109 listings have a real year (18 high, 34 medium, 4 low), up from 44. There are also 9 ranges and 7
fallbacks. No year: 7 by-2004 and 30 batch.

**New years:**
- High: Vinnitza (Sept 2002) and Korosten (1992), from the federation's own pages on fjc.org.ua.
- High: Belaya Tserkov 2001, Pervomaisk (Jan 2004), the Chernovtsy school (Feb 2004) and the Kirovograd school (Jan
  2001), from Lechaim.
- Kremenchug went up to high (1998: "8 months in the city" in July 1999).
- Medium: Poltava 2001, Kirovograd 1994, Belgorod-Dnestrovsky 2001, the Kremenchug school 1999 and Odessa's Ohr Avner
  school 1999.
- Low: the Kremenchug charity center 2003.

**New sources:**
- **fjc.org.ua** (through Firecrawl, with onlyMainContent and nav/header/footer/img excluded, about 1-5 KB a page).
  - It has a page per city, with a history section and a page on each rabbi ("Винница: Шауль Горовиц", aid 5524380).
  - Graded high, like FEOR's city pages in Russia.
  - The communities index (aid 1181324) is paged.
- **Lechaim 140–152** (2003–04): the FJC news is split into `<no>/FEDE/<nn>.htm` pages, which the old fetch missed (283
  pages, now in the scratchpad). Later issues have pages like `167/VZR/D02.htm`.

**Still open:**
- **Rovno:** jewish.ru 113383 says the federation brought the Schneersohns "four years ago", but its date isn't known
  yet.
- **Ivano-Frankovsk:** Kolesnik is a local rabbi (born 1957); no year found.
- **Khmelnytskyi:** Raskin by 2003, Faingold 2013, Teitelbaum since 2018; the first year is not known.
- **Departments:** most still need the federation's city pages (Odessa, Zaporozhye, Lugansk, Izmail, Kiev).

## Round 3 (batch ua-03, Dec 8; `ukraine/ua03.py`)

Owner, Dec 8, passing on the lead: fjc.org.ua "should date most of the remaining schools and kindergartens."

**Result:** 70 of 109 listings have a real year (32 high, 34 medium, 4 low), up from 56. Also 7 ranges and 6
fallbacks. No year: 4 by-2004 and 22 batch.

**New years (all from the federation's own pages, read through Firecrawl):**
- High: Zaporozhye's Ohr Avner school 2000, Zhitomir's Ohr Avner gymnasium (Sept 1 1997), Nikolayev's Ohr Menachem
  1998, Cherkassy's school no. 770 (Sept 1 2003), Kherson's Chabad school 1993, Donetsk's Gan Menachem 1994, Lugansk's
  Beit Menachem kindergarten 1999, Cherkassy's kindergarten (June 2003), Nikolayev's Chaya Mushka kindergarten 1998,
  Poltava's Ohr Avner 2004, Kirovograd's kindergarten 2001 and the Dneprodzerzhinsk community 2001 (was a range).
- Lugansk's Beit Menachem school went from 1999 medium to 1999 high (the federation agrees with the Rebbe's Impact).
- Kherson's Ohr Chana kindergarten: 1996 medium. The timeline has its first group in 1996, but its own page has the
  complex's preschool department founded in 1999.
- Vinnitsa's day school: range 2002-05. It is the community's 1992 school (Yad Ve'ezer), Chabad's after the Horowitzes
  came in 2002.
- Kharkov's high school: range 1992-2004 (the school opened with three classes).
- Medium: Kiev's Perlyna kindergarten 2001 (the year is the school-and-kindergarten complex's).
- Kiev's Simcha School went from 1992 medium (the Rebbe's Impact) to 1991 high (its page: "created in 1991 on the
  Rebbe's instruction").
- Chabad of Kherson went from 1993 to 1992 high: the federation's timeline and Avraham Wolff's page both have him and
  David Mondshine arriving in 1992.
- Kherson's high school: range 1994-95 (classes 1-9 in 1994, first 11th-grade graduates in 1996).

**Where the years are on fjc.org.ua:**
- **The schools list** (aid 2835188, 2015): a page per Ohr Avner school (Article.asp?AID=44xxxxx), most opening with
  "С 19xx года ...". All 19 mapped in `ua03.py`'s notes; the Kiev ones are 299, 325 "Счастье" (Simcha), Мицва-613 and
  Perlyna.
- **The 2010 lists** of kindergartens (aid 1131908) and schools (aid 1131190): short pages, a few with a year.
- **The 2010 city pages** (page_cdo aids 1388xxx-1406xxx, found by searching `site:fjc.org.ua "Председатель общины"`):
  "История общины", "Образование", "Благотворительность". Kherson's (1394905) is a year-by-year timeline of the
  revival; the others are mostly prose.
- Rabbis' pages (aid 12376xx, e.g. Avraham Wolff 1237679) give arrival years.

**Read and no year:** Odessa (all its pages), Zaporozhye's kindergarten, social and activity pages, Kirovograd,
Nikolayev's and Poltava's kindergarten and school pages, Kharkov's school, Ivano-Frankovsk's school, Lugansk's charity
page (the Simcha boarding house, no year) and Sevastopol's charity page.

**Noted, not changed:** Nikolayev's history page says the Gottliebs came in 1995 (his own 1996 kept); Lugansk's says
1998 (the July 1999 report of the time kept); Kharkov's says its school opened in 1993 (Feb 1992 kept).

**How it was found:** by hand, plus one Firecrawl research agent run (633 credits) over the same site; every quote it
returned was read again on the page before use.

**Still open:** Odessa's six departments, Zaporozhye's charity, soup kitchen, kindergarten and women's club, the
Lugansk orphanage and camp, Kharkov's soup kitchen and Machon, Izmail's school and kindergarten, Kiev's Or-Avner
(which of the four Kiev schools it is isn't known), Rovno, Ivano-Frankovsk (the federation's page has only the old
community's history), Khmelnytskyi (its page dates the general community to 1989, not Chabad's), Sevastopol's charity
and the Dnipro departments.
