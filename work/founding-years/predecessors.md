# Earlier people (predecessors), Dec 8

The owner asked whether the research looked for earlier people, the ones who ran a center (or a town's
Chabad) before the couple we credit. Mostly it had not. This is the first pass. The scripts and their output are in
`predecessors/`.

## Step 1: The Rebbe's Impact, free (no year changed)

These run on the local copy of therebbesimpact.com's records (`.cache/therebbesimpact`, made by
`therebbesimpact-capture.mjs`). They list leads only and change nothing.

- `same.py` → `same.json` (69): The Rebbe's Impact has a center with the same name, within 15 km, two or more
  years before our year (35 medium, 27 high, 7 low). Examples:
  - UC Berkeley 411885: 1972 against our 2007.
  - Hamptons 119792: 1987 against 2004.
  - Mineola 117685: 1960 against 1990.
  - Northridge 117561: 1988 against 2004.
  - Oxford 118523: 1990 against 2001.
  - Oryol 2367194: 1999 against 2013.
  - San Francisco 117571: 1975 against 1985.
  - Austin 117727: 1972 against 1980.
  - Beachwood 117537: 1970 against 1981.
  - Hamilton ON 117791: 1980 against 1994.
  - Brest 237912: 1991 against 2003.

  Many of these are The Rebbe's Impact dating a center by an earlier couple of the same town. Each needs reading.
- `towns.py` → `towns.json` (42 towns): a couple in The Rebbe's Impact two or more years before every year we have in
  that town, whose surname runs nothing nearby today. Examples:
  - Tekoa: 1982 against 2000.
  - Solon: 1979 against 1991.
  - Southfield: 1978 against 1990.
  - Salzburg: 1989 against 2022.
  - Simferopol: 1970 against 2017.

  `towns_c.py` → `towns_c.json` (43) does the same with its center records.
- `earlier.py` → `flags_3.0.json` (424): every earlier couple within 3 km of a dated center whose surname is on no
  staff within 15 km. This is noisy: 359 of the 424 are in places with five or more listings within 3 km.

## Step 2: old chabad.org pages through the Internet Archive (batch pr-01)

web.archive.org is blocked from this container, so these copies were read through Firecrawl. That costs 1 credit to
list a page's captures and 1 to read a capture, so about 27 credits in all. The old directory pages (from Dec 2007 on)
name the people running each center at the time.

The 19 dated centers whose chabad.org listing went up two or more years before our year were checked:

| Center | Was | Archive shows | Now |
| --- | --- | --- | --- |
| Beverly-Salem 402434 | 2023 high (Barber) | Dec 2007: Chabad of Beverly, Shmuel and Esther Greene | fallback, listed 2006-07-12 |
| Rice University 157731 | 2016 medium (Slonim) | Aug 2012: Chabad On Campus Houston, Yitzchok and Malky Schmukler; listing from 2004 | by2004 |
| West Davie 1479894 | 2014 high (Spalter) | Nov 2011: Adi and Malky Goodman (now Chabad at Monterra) | 2011 low |
| Chabad of Yardley 1618146 | 2015 medium (Blecher) | Oct 2011: under Yehuda Shemtov, with Beryl Frankel as program coordinator | 2011 low |
| The Shul at Yardley 1618143 | 2015 medium | listing from the same day in 2011 | range, by 2011 |
| South Shore 164086 | 2015 high | Dec 2007: Chabad of Quincy (the Bronsteins), later Hingham-Quincy Chabad | kept: a different town |
| Rio Grande Valley 397245 | 2010 medium | Dec 2008: Camp Gan Israel South Padre Island | kept: the listing was a camp |
| Kauai 594376, Mineola 117685, Merrick 118566, Dutchess 312343 | | the same couple as ours | kept, note added |
| Chabad at Monterra 2706607 | 2013 high | the Goodmans were in West Davie from 2011 | kept, note added |

Some could not be checked:
- No copy from before our year: Richardson 4158975, Coastal Bend 2581956, Kiryat Bialik 119200, Or Sinai 119276.
- The lookup failed or timed out: Georgetown 3077645, Shenzhen 1886895, River North 2155232.
- Not tried: Lake Arrowhead 4893477 and the Rockaway mikvah 405402.

## Next (step 3)

Read the 69 in `same.json` and the 42 towns one by one. For each, find who the earlier couple or center was, and
whether our center continues it. The archive pages are worth their 2 credits only where the listing is older than
our year.
