# Russia founding years (from Dec 8)

Owner, Dec 8: "Run a round of research on Russia, please." The `russia` shetach: 155 listings (152 chabad.org ids
plus 3 extra dots). Before: high 19, medium 47 (nearly all from the Rebbe's Impact, therebbesimpact.com), low 5, and 84
with no entry. 60 of Russia's listings went up on Jan 6 2005 in one batch upload (Russia's network typed in at once),
so those dates mean nothing.

## Sources that work from here
- **FEOR's city pages** (feor.ru/administrative-units/<city>/, the Federation of Jewish Communities of Russia, Chabad's
  umbrella body there): about 140 cities, each with the community's history and its rabbi's bio, often with the year
  or month the rabbi came and when schools, kindergartens and camps opened. **They answer a plain curl** (no
  Firecrawl needed). Rabbis' own pages are at feor.ru/ravvins/<name>/; Moscow's communities are at feor.ru/moskva/.
  The dated paragraphs of all 138 pages are saved in `russia/feor-lines.txt` (`russia/feor_text.py` pulls them).
  Treated as the organization's own statement: HIGH when it plainly dates the Chabad rabbi's arrival or an opening.
- **Chabadpedia**: 52 biographies in `קטגוריה:שלוחים_ברוסיה` (read through Firecrawl's MediaWiki API route, 2 credits).
  One secondary source: MEDIUM at best.
- **vsesinagogi.ru** (a directory of Russian synagogues and rabbis), **jewish.ru** (FEOR's news site), **lechaim.ru**,
  **fjc-fsu.org**, **stmegi.com**: all answer plain curl.
- Firecrawl's research agent (3 runs, about 530 credits; two stopped at their 200-credit cap with partial answers)
  found the leads above; every quote used was re-checked with a plain fetch.

## How a Russian community's year is chosen
Many listings are city communities that existed before Chabad came (registered Jewish societies from 1989-92). The
year is when the community became Chabad's: its first Chabad rabbi, resident or visiting, when a source dates him.
When the listed rabbi is a successor, his arrival is not the start (Derbent, Krasnodar, Kostroma, Tula were entered
that way before and are corrected).

## Batch ru-01 (Dec 8): the 84 undated listings, the 3 extra dots, and 18 corrections
- **New HIGH (8):** FJC of the CIS, Nov 1998 (its own history page); Ezra fund 2000 (jewish.ru, 2004); Domodedovo
  airport synagogue, Sept 2016 (FJC news); Zhukovka, 6 Dec 2015; Mytishchi community 2003; Volgograd's Gan Israel camp,
  Aug 1999, and Or Avner school, 1 Sept 2000; Omsk kindergarten 2004 (all FEOR).
- **New MEDIUM (4):** Sokol-Airport 2003 (Chabadpedia, Kleinberg); Penza 2009 (vsesinagogi, Savinov); Rabbinical
  Alliance of the CIS 1992 (encyclopedia.com + Chabadpedia); Novosibirsk's Or Avner high school 2000 (FEOR).
- **New LOW (4):** Novosibirsk's elementary school and kindergarten 2000 (FEOR's lyceum "with a preschool group");
  Derbent kindergarten 2010 (the community center it is in opened March 2010); Kemerovo 2004 (first resident Chabad
  rabbi, A42.ru).
- **RANGE / OPEN:** Marina Roshcha (Chabad's by 1990: Lazar its rabbi from 5750; synagogue built 1928; center opened
  Sept 2000); Chabad-Lubavitch of Mytishchi (2003-2010); Chistye Prudy, Izmailovo and Tver (open).
- **BY 2004 (14):** Bryansk (the Zaklases came after its listing), Chelyabinsk's school, Derbent's Stars, Moscow's
  Bukharian community, Brit Yosef Yitzchak, Cheder Menachem, Shidduchim Club and South-West synagogue, Nizhny
  Novgorod's and Samara's schools, the Rebbe Rashab's mikveh in Rostov, two St. Petersburg kindergartens and its yeshiva.
- **BATCH (32):** listings from the Jan 6 2005 (and Dec 6 2004) uploads with nothing else, plus Shnei Ohr (Krasnogorsk,
  date reset). Several have notes: Malakhovka cemetery, Michurinsky Prospekt, St. Petersburg's Beit Chabad (Ash came
  after it was listed), Netzach, Lipetsk, Volgograd's soup kitchen.
- **FALLBACK (17):** later listings with no source. In Ivanovo, Tyumen and Ulyanovsk the listed rabbi came after the
  listing went up, so someone ran it before him.
- **Corrections to years already entered:**
  - Volgograd 1996 -> 1999 HIGH (FEOR: Yoffe came in May 1999; his 1996 was Nizhny Novgorod).
  - Nizhny Novgorod 2000 -> 1996 MEDIUM (Yoffe went there in 1996; Bergman at Purim 1999).
  - Derbent 2004 -> 1994 HIGH (FEOR: emissary Avraham Ilyaguev from 1994; Isakov succeeded him).
  - Krasnodar 2018 -> 2003 HIGH (FEOR: first rabbi Sept 2003; Mendel Lazar took over Dec 2018).
  - Kazan 2000 -> 1997 HIGH (FEOR's bio and Chabadpedia: 1996-97).
  - Togliatti 2000 -> 2003 HIGH (FEOR: Fischer came in 2003).
  - Malakhovka 2000 -> 2002 HIGH (FEOR + Chabadpedia).
  - Kostroma 2002 -> 1997 MEDIUM (Tamarin visited from 5757; 2002 was Ruppo).
  - Saratov 1997 -> 1998 MEDIUM; Saratov school 2006 -> 2001 MEDIUM (FEOR).
  - Bronnaya synagogue 1880 -> 1991 LOW (Kogan won it back in 5751; 1880 was the building, not Chabad).
  - Publishing House Lechaim 1992 low -> range 1994-2007 (Gorin founded it after 5754).
  - Tula 2015 high -> range 2000-2012 (2015 was a successor's arrival).
  - Orenburg 1998 high -> medium (FEOR's own page says 1998 in one place and 1999 in another).
  - Upgraded to HIGH: Omsk 2001 (Sept), Irkutsk 2003 (Tishrei 5764), Yekaterinburg 1997 (Sept) and its school 1999.
- **After:** high 33, medium 43, low 9, range 4, open 3, by-2004 14, batch 32, fallback 17 (155 listings; before: high
  19, medium 47, low 5, none 84).

## Batch ru-03 (Dec 8): research on the 70 left without a year (ru03.py, batches/ru-03.json)
- **19 got years, 1 a range:** Ulyanovsk 2006 HIGH (FJC), Zelenograd 2024 HIGH, Skolkovo 2021 HIGH (fond770),
  NN Gan Menachem 2000 HIGH, NN Or Avner 2000 HIGH, Krasnogorsk 2022 HIGH, Volgograd Gan Geula 2001 HIGH, NN yeshiva
  ktana 2001 HIGH, Orenburg school + kindergarten 2000 HIGH, Chistye Prudy 2020 HIGH; Tyumen 2001, Naberezhnye Chelny
  2024, Taganrog 2021, SPb Moskovsky 2010, Samara Or Avner 2002, SPb Chaya Mushka 1991 MEDIUM; Ivanovo 2007 and Bryansk
  kindergarten 1995 LOW; SPb Vasilyevsky range 2010-2011.
- **Corrections:** Novosibirsk Or Avner high and elementary school 2000 -> 2001 (Zaklos: first pupils Sept 1, 2001).
- **Notes only:** Stavropol, Bryansk (Roitman from 1992, Chabad unconfirmed), Lipetsk, Sokolniki, Chaverim, SPb Ash
  center, Khabarovsk school, Izmailovo, Novosibirsk kindergarten, Ufa.
- **Russia now:** 51 without a year (26 batch, 11 by2004, 7 fallback, 5 range, 2 open). About 62 Firecrawl credits.

## Still open (Dec 8, after ru-01)
- **The years from the Rebbe's Impact, checked against FEOR (batch ru-02, Dec 8, free: the pages were already
  saved).** 34 Russian medium/low years rest on it. Upgraded to HIGH: Ufa 1999 (Rabbi Dan Krichevsky's bio) and
  Samara 1997 (Rabbi Shlomo Deutch's bio). Notes added, left MEDIUM: Dzerzhinsk (both listings; FEOR: synagogue opened
  2005, but the listing was up in Jan 2005), Astrakhan (Melamed from 2010, no earlier rabbi dated), Birobidzhan
  (religious community 'Freid' July 1997), Vladivostok (joined FEOR 1999), Veliky Novgorod (registered 2002),
  Novokuznetsk (2019 is Rabbi Rabinovitz's arrival; the community joined FEOR in 1999), St. Petersburg's School 224
  (1991, before Pewzner came in 1992), Rostov (Kaplun, no year). FEOR has nothing on the other 22: the 17 Moscow
  institutions (FEOR's Moscow page lists communities only), Pushkino, Sochi, Malakhovka's yeshiva, Maor and Chabad of
  Moscow City. Moscow's institutions need other sources (jewish.ru, lechaim.ru archives).
- **Novosibirsk** stays HIGH 2000 (Lubavitch.com, 2002: "settled here in January, 2000"); FEOR's city page says 1999.
- **Kollel Shaarei Menachem** (the Rebbe's Impact: 2001): Chabadpedia has Rabbi Marzel coming to Moscow only in 5763 (2002-03).
- The 17 fallbacks and 32 batch listings: FEOR's pages name no year for them; Russian news sites (jewish.ru,
  lechaim.ru archives) are the next place to look.

## Files (work/founding-years/russia/)
- `ru01.py` builds batches/ru-01.json (run from the repo root against data/founding-years.json *before* the batch is
  merged, or the notes get "Earlier note" doubled). `feor-lines.txt`: every dated paragraph from FEOR's 138 city pages
  and the Moscow page (Dec 8). `feor_text.py` extracts them from saved pages.

## Batch ru-04 (Dec 8): Lechaim's archive (work/founding-years/russia/ru04.py, tools in work/founding-years/lechaim/)
- **Lechaim** (FJC's monthly; lechaim.ru/ARHIV, issues 83-265, March 1999-May 2014, plain curl, free): its monthly
  "Новости Федерации еврейских общин", "Возрождение" and "Хроника" pages report openings across the former USSR.
  `lechaim/fetch.sh <dir>` saves 416 pages (20 MB); `scan.py` pulls 1,038 opening sentences naming our cities
  (`cities.py`: Russian stems for all 127 FSU cities); `match.py <dir> undated|weak RUS,UKR,...` lists them per listing by
  kind of place. Moscow is noise (every article mentions it).
- Entered: Khabarovsk Or Avner school 2000-09-01 HIGH (Lechaim Sept 2000: first bell; the jewish.ru copy alone was
  not trusted); Novosibirsk lyceum 2001 -> 2000 HIGH (Lechaim Jan 2001: Lazar opened its new building Dec 25 2000;
  FEOR "since 2000"); St. Petersburg yeshiva (Tomchei Tmimim, "opened nine years ago", Aug 2001) 1992 MEDIUM, was by-2004.
  Notes: Tula (center opened autumn 2001), Ivanovo (community set up ~2000), Kostroma (Tamarin at Purim 1999),
  Novosibirsk elementary (keeps 2001).
- Not a listing of ours but found: Perm's Or Avner school opened Sept 2002 (Lechaim Nov 2002).
- **Next: the same tool for Ukraine (114 not high, most never researched), Belarus, Moldova, Kazakhstan, Uzbekistan, the
  Baltics**: `python3 -I work/founding-years/lechaim/match.py <dir> undated UKR`.
