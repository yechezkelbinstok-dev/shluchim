# Former Soviet Union outside Russia and Ukraine: founding years (batch fsu-01, Dec 8)

The 70 listings in Kazakhstan, Uzbekistan, Kyrgyzstan, Belarus, Moldova, Latvia, Lithuania, Estonia, Georgia, Armenia
and Azerbaijan. Script: `work/founding-years/fsu/fsu01.py` (writes `batches/fsu-01.json`; run it before merging).

## Sources used
- **Lechaim**, the FJC's monthly (lechaim.ru/ARHIV, issues 83–265, 1999–2014). Plain fetch, free; tools in
  `work/founding-years/lechaim/` (`fetch.sh`, `scan.py`, `match.py`, `cities.py` has the non-RU/UA city patterns).
- **CrownHeights.info and ChabadInfo.com** through their WordPress JSON (`/wp-json/wp/v2/posts?search=`). Free.
- **Chabadpedia**: one Firecrawl call (its api.php, many titles at once). City articles for Almaty, Tallinn and
  Orsha came back empty.
- **The Rebbe's Impact** records (local copy in `.cache/therebbesimpact`; loader at the top of
  `work/founding-years/predecessors/earlier.py`).

## Outcome (70 listings)
| | before | after |
|---|---|---|
| real year (high/medium/low) | ~25 | 34 (8 high, 22 medium, 4 low) |
| fallback (listing year only) | 7 | 6 |
| no year (by2004 / batch) | | 19 (11 by2004, 8 batch) |
| range | 0 | 1 (Bobruisk, by 2005) |
| no entry at all | | 10 |

Changes: Almaty Or Avner 1999 high; Almaty camp 2001; Jewish Community of Almaty 1994 (Cohen); Shymkent 2019 high
(Aug 2019 news); Karaganda 2015 medium (a Segal couple was announced for 2008, not confirmed); Kostanay 2009 low;
Pavlodar 2002; Orsha 2004 high (Ershko, Jan 2004); Bobruisk range by 2005; Mogilev 2004; Riga café 2002, preschool and
school 1995, Chabad of Latvia 1992 high; Jurmala 2022 low (came summer 2023); Baku 2001 (Brook); Sumgait 2006 low.

## Owner rule (Dec 8): earlier eras don't set the year
Pre-Soviet and Soviet-era Chabad emissaries were separate periods, not necessarily continuous to today, like the
shadarim (shluchei derabanan) sent to places in Ukraine. So they go in the notes and don't set a place's year:
- Samarkand: the Rebbe Rashab's emissaries Eliezrov (by 1892) and Naeh (1911), the Rebbe Rayatz's Gorodetsky (1926).
- Tashkent: the Chabad community from 1941 (Rabbi Shneur Zalman Garelik, its rav in WWII).
- Georgia: Rabbi Shmuel Levitin to Kutaisi in 1916.
- Almaty: R' Hillel Liberow, rav and shochet until 1983.

## Left
- No entry yet: Bukhara mikvah; Mogilev school and Sunday school; Minsk kindergarten and school; Riga mikvah;
  Vilnius mikvah; Beltsy, Bendery, Kishinev airport.
- No year: Tashkent departments (Bet Chana, Machon Chaya Mushka, yeshiva, Merkaz Britot, Bikur Cholim, kolels,
  kindergarten, library, Bukharian community); Bukhara school and community; Samarkand; Kishinev synagogue,
  kindergarten, meals; Riga Gan Israel; Bishkek school; Tallinn Yeladim.
- Fallbacks: Tashkent Beis Menachem; Kishinev newspaper and CYP; Tbilisi Or Avner school and kindergarten; Klaipeda.
