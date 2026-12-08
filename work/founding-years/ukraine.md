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
