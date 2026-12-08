# United Kingdom founding years (from Dec 8)

Owner, Dec 8: "start on the Britain research". The `united-kingdom` shetach: 104 listings (blue dots, no mushrooms).
Before: high 2, medium 36 and low 23 (all but two from therebbesimpact.com's Merkos records), 43 with no year.

## Sources that work from here
- **JCR-UK** (JewishGen's Jewish Communities and Records UK): a page per Chabad congregation, from
  `https://www.jewishgen.org/JCR-UK/Affiliations/Chabad.htm` (62 links). Each has "When Formed", the rabbinic couples
  with years, charity and company numbers, and footnotes naming the source of each fact (the organisation's site,
  Jewish Year Books, the Jewish Chronicle, LinkedIn, the first Facebook post). Updated through Nov-Dec 2026. Plain curl
  works. A secondary source: MEDIUM alone; where its year comes from the center's own site, read that page for HIGH.
- **Own sites**: most are on chabad.org's platform and refuse curl (403), but the web-fetch agent reads them.
- **Charity Commission** (`register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/<no>/full-print`)
  and **Companies House** (`find-and-update.company-information.service.gov.uk/company/<no>`): plain curl works. A
  registration or incorporation date is only a "by" bound (most UK houses registered years after they began).
- chabad.org's centers API (`/api/v2/chabadorg/centers/<id>`) gives each listing's website and personnel.
- Firecrawl (connected later on Dec 8; owner: "Where web is bad use firecrawl") reads the chabad.org-platform sites,
  anash.org, thejc.com and the Internet Archive (`web.archive.org/cdx/search/cdx?url=<site>&...`, then
  `web.archive.org/web/<timestamp>id_/<url>`): a closed center's own old site, as for Yeshivas Lubavitch Manchester.
- **GIAS** (the Department for Education's register, `get-information-schools.service.gov.uk/Establishments/Establishment/Details/<urn>`):
  plain curl; an 'Open date' per school or children's centre (older schools often 'Not recorded').
- chabad.org's listing dates: `https://www.chabad.org/api/content/<id>/metadata?tid=7152` now returns HTML; take
  `"publicationDate":"YYYY-MM-DD"` from the dataLayer line (plain curl).
- The Charity Commission's page failed ("Sorry, there was an issue displaying this content") for some charities on Dec 8.

## Batch uk-01 (Dec 8): 16 entered
HIGH (own site): Leeds 1975, Edgware 1986, Belgravia Sep 2011, Hendon Oct 2004, Leeds Menorah School 1978.
MEDIUM: Solihull 1993 (its two pages say end of 1993 / 1994), Colindale 2025, Bromley 2026, Shul in the Park 2001,
Slager Centre Oxford 2006, Southend 2022, Hatfield 2024, South Wales 2024 (all JCR-UK).
RANGE: Beis Menachem by 1995 (declaration of trust), Chabad of Prestwich by 2018 (company, listed twice).

## Leads not yet entered
- Yeshivas Lubavitch Manchester: Elul 5742 (1982) per Anash and its site (not read yet); charity trust deed 17 Mar 1983.
- Lubavitch Manchester (62 Singleton Road, now 1993 medium from Merkos, likely the Winebergs'): the Lubavitch
  Foundation's work there began 1963 (the day camp, COLlive 2013 "50th year"); the Lubavitch Synagogue and Youth Centre
  opened April 1968 (chabad.org report of 26 April 1968); Rabbi Avrohom Jaffe from 1964.
- Chabad Lubavitch Centre, Woodford Green (Sufrin): JCR "Date Formed: 1983"; its own "Who are we" names the Mullers
  joining "in 1970" (to check).
- Chabad in the City Manchester and the Jewish Business Network: active by May 2017 (Jewish Chronicle 23 May 2017).
- JCR-UK years that differ from the Merkos years now entered: Cheadle 1996 (now 2000 low), West Hampstead 2010 (2011
  low), Golders Green Jan 2016 (2015 low), Hampstead Garden Suburb Jan 2019 (2018 low), Camden Town Dec 2018, Mill Hill
  East late 2020, Maida Vale late 2020 (2021 low), Bricket Wood 2020 (2021 low), Trafford Dec 2021 (news report),
  Hammersmith Dec 2022, Notting Hill 2017 (2016 medium), Crouch End 2017 (2016 medium), Brighton Jan 1987 (1986
  medium; the Efunes from 1979?), Lubavitch of Scotland 1969, Midlands 1975 (JC 2016, 40th anniversary), Bournemouth
  1989, Wimbledon 1988, Liverpool Aug 1992 (Liverpool Echo 2025), Oxford 1988 (Overlander) / re-established Sep 2001,
  Edinburgh Sep 2008, Nottingham Aug 2008, Ealing about 2000 (1995 medium), Whitefield by 2012 (2003 medium), Pinner
  by Nov 2021, Sheffield 10 June 2022 / operating Dec 2023 (now 1992 medium: a different, earlier Sheffield Chabad?),
  Newcastle about 2011 (inactive since about 2025), Surrey July 2025, Didsbury 2025 (2024 medium).

## Batch uk-02 (Dec 8): 18 entered, all from their own pages unless said
HIGH: Cheadle Mar 1996 (was 2000 low), Golders Green Jan 2016 (2015 low), Bournemouth 1988 (1989; the Alperowitzes
1989), South London/Wimbledon 1988, Brighton 1987 (1986), Sussex campus 2006, Islington 2011, Nottingham Sep 2008,
Edinburgh 2008, Cambridge 2003, Oxford Sep 2001 (1990; re-established; the 1988 Overlander centre at the same address
kept in `earlier`), Yeshiva Gedolah London Oct 1982 (1989 low), Chabad Research Unit 1985 (new).
MEDIUM: Ilford/Woodford Green 1975 (new; 1975 obituary vs 1976 COLlive; Aryeh Sufrin from 1983), Lubavitch Manchester
1963 (was 1993: the Winebergs'; the day camp 1963, the Youth Centre opened April 1968, the Rebbe's letter of 28 Nissan
5728), Lubavitch Boys School 1959 (the Lubavitch House schools), Yeshiva Ketana 5733 (1972), Trafford Dec 2021.

## Batch uk-03 (Dec 8): the 23 left
Owner: "Now start research on the UK pls" / "Where web is bad use firecrawl".
HIGH: Worthing Dec 2022 (COLlive, the opening announced at the Town Hall; closed April 2024 per JCR-UK), Beis Gavriel
Oct 2008 (own site), Yeshivas Lubavitch Manchester 1982 (own site, now gone, read in the Internet Archive; Anash: 5742;
trust deed March 1983; paused 2019, reopened Sept 2023 at Beis Menachem).
MEDIUM: Lubavitch Kollel 2015 (Anash 2019 "started four years ago"; Beis Medrash dedicated Dec 2014), Kingsley Way Beth
Hamedrash 1992 (JCR-UK, first in the Jewish Year Book), Lubavitch Children's Centre Feb 2008 (GIAS; its site the same
month), L'Chaim 2004 (JCR-UK from the director's LinkedIn), Chabad in the City 2017 (first mention: JC, 23 May 2017),
Surrey 2025 (JCR-UK's July 2025; but its listing went up 19 Feb 2025).
LOW: Newcastle 2011 (JCR-UK's guess from Rabbi Lipsey's term at the UHC; inactive since about 2025).
RANGE: OYY Boys by Jan 1984 (GIAS), OYY Girls by Dec 1994 (GIAS, 460 Bury New Road), Beis Chaya Mushka after 1988 / by
2017, the Greater Manchester umbrella and the Student Program by 2004 (first online directory).
FALLBACK (no year; listing date kept in `listed`): Jewish Business Network (JCR-UK's citation of the JC 2017 report is
wrong: the report doesn't name it), NEC/Birmingham Airport, C-teens of the schools, CTeen Birmingham, CTeen Manchester,
Ma'ayonei Hayeshuoh, Anash Community Programs, Cambridge Hebrew School.

## Still open (Dec 8, after uk-03)
- The 8 fallbacks and 8 ranges above; for the ranges, an older OYY school record (GIAS 105998, Water Park Road, no open
  date, closed 1996) suggests the Manchester schools are older than their registrations.
- 45 years still rest on therebbesimpact.com's Merkos records only (27 medium, 18 low); the JCR-UK years that
  differ (listed under "Leads not yet entered") are the next step.
- Airportrabbi.com (Ealing): "chaplain to Heathrow since 2000" unverified.

## Earlier list (Dec 8, before uk-03)
- No year: Chabad Student Program (Hallewelle Rd), C-teens of the schools, NEC/Birmingham Airport, Chabad in the City
  Manchester and the Jewish Business Network (by May 2017: find the JC report of 23 May 2017), Beth Hamedrash Kingsley
  Way, Yeshivas Lubavitch Manchester (Elul 5742 per Anash, which refuses fetching; trust deed 17 Mar 1983), Lubavitch
  Kollel, the Greater Manchester umbrella, OYY boys' and girls' schools, Lubavitch Children's Centre (building: stone
  laid 3 Mar 2007, opened 25 Sivan 5770 / 7 June 2010), Cambridge Hebrew School, L'Chaim (by 2004), Beis Chaya Mushka,
  Anash Community Programs, Newcastle (about 2011), Worthing, CTeen Manchester, Ma'ayonei Hayeshuoh, Surrey (July 2025),
  CTeen Birmingham.
- Airportrabbi.com (Ealing): its pages are long and the fetch cut them; "chaplain to Heathrow since 2000" unverified.
- The web-fetch agent has no search: give it exact URLs. anash.org answers it 403.
