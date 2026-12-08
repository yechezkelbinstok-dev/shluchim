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

## Owner rule (Dec 8): the Rebbeim's earlier shluchim are part of the full history
"When I do the full history thing, absolutely, they are emissaries of the Rebbeim ... It just has to be done properly
if there was no Hemshech till today." So each earlier era is its own record, `eras` on today's listing for the place
(`work/founding-years/fsu/eras01.py`): what, where, people, sentBy, from, until, `hemshech` ("no": a known break, so
today's center keeps its own year; "unknown": to check, and if it ran on unbroken the center's year goes back),
sources, quote. The research page shows them under "Earlier eras".
- Georgia (237922): Levitin's network from Kutaisi, 1916-1946 (the Rebbe Rashab, then the Rebbe Rayatz). Hemshech: no.
- Tashkent (117887): the Chabad community 1941-1971/72. Checked: its rav Pevzner died in 1971 and its leaders left in
  1971-72; Gurevitch came back from Crown Heights in 1990. Hemshech: no; 1990 stands.
- Almaty (4936718): the post-war Chabad shul, Nimotin (left 1979), Liberow (rav, died 8 Cheshvan 5743, 25 Oct 1982).
  Checked: when Cohen came in 1994 there was no shliach and the shul had only a gabbai. Hemshech: no; 1994 stands.
- Samarkand (249317): four eras. The Ashkenazi refugee community (1941 to the early 1970s) and Gorodetsky (1926 to
  WWII) ended. But Eliezrov's line among the Bukharan Jews may run on: Eliezrov (settled about 1890, the Rebbe
  Rashab's shliach, to 1920), his students Kaikov (rav from 1920, died 1966) and Shakarov (yeshiva, underground from
  1930 through the Soviet period), and Shimonov, taught in that underground, the Rebbe's shliach and city rabbi in
  the 1990s (Chabadpedia; Queens Jewish Link, 2025). Hemshech: possible, owner to decide; 1997-2005 (before
  Jacobson) still to check. If it counts, Samarkand's year is about 1890 (it has no year now).

## Left
- No entry yet: Bukhara mikvah; Mogilev school and Sunday school; Minsk kindergarten and school; Riga mikvah;
  Vilnius mikvah; Beltsy, Bendery, Kishinev airport.
- No year: Tashkent departments (Bet Chana, Machon Chaya Mushka, yeshiva, Merkaz Britot, Bikur Cholim, kolels,
  kindergarten, library, Bukharian community); Bukhara school and community; Samarkand; Kishinev synagogue,
  kindergarten, meals; Riga Gan Israel; Bishkek school; Tallinn Yeladim.
- Fallbacks: Tashkent Beis Menachem; Kishinev newspaper and CYP; Tbilisi Or Avner school and kindergarten; Klaipeda.
