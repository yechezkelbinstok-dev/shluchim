# The small territories (batch sm-01, Dec 8)

Owner, Dec 8: "go through all the small territories that have low research, because collectively they're probably
smaller than some of the big territories ... So why not get some of the small hitters out of the way?"

**Worklist:** `small-world/list.json`, 143 dots-with-no-entry in the small shetachim and countries outside the US,
Canada, Israel, France and the UK. Of them, 121 are chabad.org listings and 22 are extra dots. Martinique, coded FRA, is
included.

**Builder:** `small-world/sm01.py` writes `batches/sm-01.json`, which is applied with `add.py`.
- Every listing gets an entry.
- An extra dot gets one only when a source dates or bounds it.

## Result

34 got a real year (19 high, 15 medium) and 4 got a range. Of the others:
- 39 are fallback: the listing year only, probably right (see HANDOFF).
- 36 by-2004 and 21 batch have no year at all (owner, Dec 8: "very much a nothing burger").

That makes 134 entries in all.

**19 high:**
- Martinique 2010
- Ivory Coast 2018
- Rhodes 2017
- Tanzania 2024
- Ibiza 2017
- Tenerife 2022
- Jutland (Aarhus) Jan 2026
- Sapa Nov 2025
- Phuket's L'Kehilah 2023
- Sunshine Coast 2020
- Algarve 2024
- Beijing's Rohr centre 2006
- Chabad of the UAE (Dubai), Oct 2020
- Extra dots:
  - Girona 2017
  - Barcelona's Call shop, June 2010
  - Nicosia 2019
  - Latchi 2025
  - Budva 2022
  - Buda Castle synagogue, 6 Sept 2018

**15 medium:**
- Vienna HQ 1980
- Moldova 1989
- Jewish Community of Thailand 1993
- Beijing 2001
- Mumbai 2004 (5764)
- Tashkent 1990
- Puerto Plata 2025
- Phuket 2004
- Barcelona 1999
- Cayman 2013
- Extra dots:
  - Zanzibar 2023
  - ZSILIP 2019
  - Vienna seminary 2024
  - Brussels EJCC 2004
  - Chabad of New Zealand 2007

**4 range:**
- EJSN: by 2009
- Dharamsala: by 2023
- Central Madrid: 2017–2026
- Albania: 2010–2026

**36 by2004.** These include:
- 14 branches in Morocco
- 7 departments in Tashkent
- 3 in Riga and 3 in Kishinev
- 2 in Bangkok and 2 in Geneva
- Budapest's Chevra Shas (after 1989)
- Tasmania
- Zurich

**21 batch.** Their listing date is an upload date:
- The FSU batch of Jan 6, 2005
- Kazakhstan's batch of Nov 11, 2020
- Slovakia's two of Aug 13, 2026
- The late-2004 backlog (Antwerp's yeshiva and Judaica store, Guangzhou, Riga's café, Beijing's Ganeinu)
- Vienna's Doebling

**39 fallback.** These are later listings with no source; some have notes.

**Extra dots left without an entry (9):**
- Bansko
- Nagyfuvaros Street
- Goa
- Riyadh
- Bendery
- Beltsy
- Kishinev airport
- Crans-Montana
- Even Chen

In the small shetachim the batch covers, high went from 12 to 30 listings and medium from 100 to 115. Dots with no entry
went from 161 to 28 (9 extra dots, the rest mikvaot).

## Sources that worked

- **CrownHeights.info's WordPress API**, with plain curl:
  - The search query is `?search=<shliach> <place>&orderby=date&order=asc`.
  - The post itself is `/wp-json/wp/v2/posts/<id>`.
  - Searches take a minute or two each, so run the batch of 76 in the background.
  - The scratchpad's `sw/chpost.py <id> '<regex>'` prints the matching sentences.
- **Chabad.org News, through Firecrawl:** the articles each center's API record links in `news`.
  - "Caribbean Islands Offer Sand, Sea—and Full Access to Jewish Services" (2598706, May 2014) dates every Caribbean
    couple:
    - Zarchi 1999
    - Federman 2005
    - Pelman 2008
    - Nemni and Chanowitz 2009
    - Druk 2006
    - Goldberg 2010
    - Stein 2011
    - Pewzner, Rozmarin and Blasberg 2013

    It is worth reusing for those centers.
- **Chabadpedia biographies, through Firecrawl:** Biderman, Abelsky, Kantor, Freundlich, Holtzberg, Gurevitch,
  Oberlander.
- **Chabad-house template sites** (chabad-montenegro.com, chabadlatchi.com, chabadzanzibar.com) say "Founded by ... in
  the year ..." on their `/en/about/` page.
- **EMIH's synagogue page** (zsido.com) dates the Buda Castle synagogue.

## Conflicts noted

- **Martinique:**
  - The Nemnis arrived in 2003; the Chabad house formally opened in Jan 2010.
  - A 2014 story says founded 2009.
  - The roll call's 2024 is the Naparsteks.
- **Puerto Plata:** "late last year" (2024) in one report against "three months ago" (spring 2025) in another; the
  listing is Jan 2025.
- **Zanzibar:** its own site says 2023; Chabad Info has the Neemans there from Tishrei 5783 (Sept 2022), after an earlier
  house by Rabbi Shneur Shmulevitz.
- **ZSILIP:** opening set for 22 Sept 2019 (Kibic); EMIH's page says 2020; a 2021 "opened" after a renovation.
- **UAE:** the official appointment was Oct 2020, which the roll call also has. Rabbi Duchman was the UAE's rabbi before
  that, and the Abu Dhabi extra dot has 2015 from Merkos.
- **Cayman:** the move was in 2013 (2014 report), but the listing went up in Nov 2012.

## Roll-call questions this settles

- **Thailand:** the roll call's 1993 now matches Kantor's arrival (117964). It was "1995 vs 1993".
- **Martinique:** explained; 2010 is applied.
- **Albania:** now a 2010–2026 range. Kaplan was made chief rabbi in 2010, while living in Thessaloniki.
- **India:** still open. The roll call says 2001; Mumbai is 5764 (2003/4).

## Next

- Done in batch cb-01 (`small-world/cb01.py`): the Caribbean story is now the source for Puerto Rico, and it raised
  the Virgin Islands, the Dominican Republic, St. Maarten, Aruba and Grenada to high.
- Read Chabadpedia for:
  - Rosenfeld (Zurich)
  - Gordon (Tasmania), and who ran it before 2011
  - Rozenberg (Guangzhou)
  - Chazan (Shenzhen)
  - Salamon (Sunny Beach, Bansko)
- Read the fallback listings' chabad.org news (most have none).
