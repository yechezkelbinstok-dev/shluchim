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
"When I do the full history thing, absolutely, they are emissaries of the Rebbeim." And: "Why does there have to be
continuity? You know a dot can disappear." So there is no continuity question. Each earlier shlichus, yeshiva or
community is its own record, with who, sent by whom, from where, where, from, until and sources, in
`data/history-records.json` (built by `work/history/build_records.py`; notes `work/history/notes.md`). A record that
ended simply ends. Today's center keeps its own year. The research page shows the records linked to a listing under
"Earlier history here". (The `eras` field and `eras01.py` from earlier on Dec 8 are gone; their content is in the
records.)
- Georgia (237922): Levitin's network from Kutaisi, 1916-1946, and the Tomchei Tmimim branches there.
- Tashkent (117887): the Chabad community 1941-1971 (its rav Pevzner died in 1971 and its leaders left in 1971-72);
  Tomchei Tmimim Tashkent 1943 to the late 1960s.
- Almaty (4936718, 249353): the post-war Chabad shul; Liberow (rav, died 8 Cheshvan 5743, 25 Oct 1982; the same
  Hillel Liberow the Rebbe Rayatz sent to Orsha in 1921); Nimotin (left 1979).
- Samarkand (249317): Eliezrov (about 1890-1920, the Rebbe Rashab's shliach, from Hebron), Naeh (1911), Kaikov (rav
  1920-1966), Shakarov's underground yeshiva (from 1930), Gorodetsky (1926 to WWII), Tomchei Tmimim (1941-1946), the
  refugee community (1941 to the early 1970s), Shimonov (the Rebbe's shliach in the 1990s).

## Batch fsu-02 (Dec 9)
New source: Chabad of Moldova's own site, chabad.md (WordPress JSON, plain fetch; 2,148 posts and pages, 2008-2026).
COL now puts a bot check in front of plain requests, so it was not used. `work/founding-years/fsu/fsu02.py`.
- Bender (Chabad of Transnistria): 2022 low, first mention of Rabbi Mendy Gotzel as the rabbi there (Oct 2022); he
  came for holidays from Kishinev from 2019 and moved to Bender in Jan 2024.
- Kishinev's Chabad synagogue (119529): 1989 low, the Glazier Shul, Chabad's since the Abelskys came (end of 1989).
- Notes only: Chabad of Moldova (117940, its own site agrees on 1989), Istoki (created by Abelsky, no year), CYP, the
  airport Chabad house (no date, now closed), Beltsy (visits only), Tbilisi's Or Avner school and kindergarten (the
  Kozlovskys came in 2005; the school's start not stated), Tallinn's Yeladim (Kot from 2000; the 2013 children's
  center is a later building), Riga's camps (running by 2002).
- FSU outside Russia and Ukraine now: 38 of 70 with a real year (9 high, 23 medium, 6 low).

## Left
- No entry yet: Bukhara mikvah; Mogilev school and Sunday school; Minsk kindergarten and school; Riga mikvah;
  Vilnius mikvah; Beltsy, Bendery, Kishinev airport.
- No year: Tashkent departments (Bet Chana, Machon Chaya Mushka, yeshiva, Merkaz Britot, Bikur Cholim, kolels,
  kindergarten, library, Bukharian community); Bukhara school and community; Samarkand; Kishinev synagogue,
  kindergarten, meals; Riga Gan Israel; Bishkek school; Tallinn Yeladim.
- Fallbacks: Tashkent Beis Menachem; Kishinev newspaper and CYP; Tbilisi Or Avner school and kindergarten; Klaipeda.
