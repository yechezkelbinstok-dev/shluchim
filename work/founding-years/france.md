# France founding years (from Dec 8)

Owner, Dec 8: "please get started on France research". The `france` shetach: 296 listings (blue dots, no mushrooms;
248 chabad.org ids plus the extra dots). Before: high 8, medium 80 and low 48 (nearly all from therebbesimpact.com's
Merkos records), and 114 chabad.org listings with no entry at all. Of those 114, 44 went up on July 22 2004 (the first
online directory), and the rest from 2005 on.

## Sources that work from here
- **Chabadpedia** (chabadpedia.co.il, the Chabad wiki encyclopedia): a biography for about 40 French emissaries in
  `קטגוריה:שלוחים_בצרפת` (category of shluchim in France), often with the Hebrew year someone came or set something up.
  Read it through Firecrawl, with percent-encoded URLs. The api.php route timed out. The site's database sometimes
  answers 500 (DBConnectionError); retrying later with `maxAge: 0` worked. It is one secondary source, so MEDIUM at
  best, and LOW where the wording is unclear.
- **hassidout.org** (French Chabad news, dated posts, "Il y a 40 ans ..." photo posts): Firecrawl, with targeted searches.
- **COLlive** now answers curl with 403; use Firecrawl. **chabad.org news** gives curl only a 5 KB stub; use Firecrawl.
  **CrownHeights.info** answers plain curl.
- **Charidy** campaign pages: Firecrawl with `waitFor: 8000`.
- **Own sites**: most refused curl (403 or no answer). beth-menahem.fr read through Firecrawl.
- **France's association register** (RNA, tested Dec 7, see HANDOFF) and the company register (Firecrawl's
  `recherche-entreprises-api-gouv-fr` provider) give only weak "existed by" bounds; neither has been used.

## Batch fr-01 (Dec 8): the 114 chabad.org listings with no entry
- **HIGH:** Chabad on Campus Sceaux, July 2011. Source: CrownHeights.info/Chabad.org, 9 Nov 2011: "opened just four
  months ago"; its listing went up July 11 2011.
- **MEDIUM:**
  - Place des Fêtes, Cheshvan 5738 (1977), from Mergui's article.
  - Sarcelles, Lag BaOmer 5745 (1985), from Bitton's. Shmuel Azimov had started some activity there before.
  - Cannes, 5749 (1989), from Yehuda Leib Matusof's.
  - Montrouge, 5752 (1992), from David Mimoun's.
  - Camp Pardess Mamash in Toulouse, summer 5755 (1995), from Yosef Yitzchak Matusof's.
  - Beth Habad of Marseille, 1979. COLlive, Oct 2009: Labkowski "arrived 30 years ago".
- **LOW:** Beth Loubavitch Paris 16, 5753 (1993). Mendel Azimov's article says he "joined the Rebbe's emissaries ... in
  the 16th".
- **RANGE:**
  - Grenoble by 1978 (hassidout, July 2018: "Il y a 40 ans").
  - Strasbourg by 1985 (its Charidy page, 2025: "Depuis plus de 40 ans").
  - Beth Menahem, Fontenay, by 1986 (its own site: "Fondée il y a plus de 40 ans").
  - Lille by 1989 (hassidout, 2012: a TV interview "il y a 23 ans").
  - The Beth Haya Mouchka school complex by 1989 (Touboul was named to run it "at the end of the 5740s").
  - Camp Pardess 'Hanna, Toulouse, 1983–84.
  - Bounded below only, with no source year, so "by 2004" from the listing:
    - Ecole Gan Rachi, Toulouse, not before 1975.
    - Ecole Juive de Cannes, not before 1988.
    - Paris 5, not before 1994 (Marosow).
    - Heikhal Menahem crèche and gan, not before 1980 (Pevzner).
    - Kerem Menahem, Nice, not before 1976 (Pinson).
  - Mikve-Spa Seine-et-Marne, after 2001 and by 2010 (its listing).
- **BY 2004 (no year; only the first online directory):** 25, among them Choisy, Montpellier, Paris 1, 4, 13 (two),
  18 and 20, Massy, Épinay, Les Lilas, Noisy-le-Grand and Écully, plus schools, crèches and mikvaot under dated parents.
- **FALLBACK (no year; listing date kept in `listed`):** 68 later listings, among them Paris 2, 3, 6, 7, 10, 12, 14,
  15, 17 and 19 (all listed Sept 2006), Beth Loubavitch of Sceaux (listed Jan 2007), Marseille's newer houses, Nîmes,
  Corsica, Andorra and Menton.

## Still open (Dec 8, after fr-01)
- **Leads not yet read:**
  - Chabadpedia articles: Moshe Lahiany, Chaim Meloul, Eliezer Nisilevitch, Levi Yitzchak Matusof, Reuven Matusof, the
    Kalmensons, Shalom Ouaki, Benyamin Eliyahu Gorodetzky, Shneur Zalman Gershovitz, Mendel Deitsch, David Zaoui, Avraham
    Yehuda / Chanan / Yissachar Shlomo Levin, and the Normandy Levins.
  - hassidout's archive pages per Beth Habad. Its post of Oct 10 2026 puts Gan Israel France's start in 1976, at
    Aubervilliers.
- **The 136 years already entered:** they rest on therebbesimpact.com (Merkos) records, 80 medium and 48 low. Nothing
  else checks them yet.
- **The 57 extra dots** with no entry have no chabad.org listing date. They are mostly Paris-region houses, added in
  the Oct 11 sweep from Beth Loubavitch's delegate list and other French directories. They are not researched.
- **Beth Loubavitch of Sceaux (464530), listed Jan 2007:** the Mimouns came later (Chanukah 2007, or after 5769), so
  someone else ran it before them.

## Files (work/founding-years/france/)
- `list.json`: the worklist, one row per French listing (id, name, city, type, chabad.org listing date, site,
  personnel, parent). `ids.txt`: the 248 chabad.org ids. `api/<id>.json`: chabad.org's centers API answer per id.
  `sites.txt`: own-site URLs tried. `mklist.py` built list.json; `fr01.py` builds batches/fr-01.json (run from the repo
  root against data/founding-years.json *before* the batch is applied, or the notes get "Earlier note" doubled).

## How far to trust the 68 fallback listing dates (Dec 8 check; owner asked, nothing changed yet)
- US/Canada test of Nov 11: of 685 solidly dated centers listed after 2004, 71% listed the same year they began, 79%
  within a year, about 10% three or more years late.
- France looks worse. 18 of the 68 went up in batch uploads, so the date is when they were typed in: 12 Paris-region
  houses on Sept 26-29 2006 (Beth Loubavitch putting its network online; others in that same upload have Merkos years
  1985-2003, e.g. Versailles 1997, Courbevoie 1993, St-Ouen 1985), 3 mikvaot on July 20 2006, 3 listings on Nov 4 2025.
  29 of the 68 are branches (mikvaot, preschools, camps, schools), often listed years after they began. Of only 8
  French centers listed after 2004 with an independent year, 4 were within a year of the listing and 4 began 6-76
  years earlier.
- Rough guess: the ~23 listed 2005-2008 are probably much older than their listing; the ~45 from 2009 on are mostly
  close. Owner (Dec 8, then set aside for a later session): the ones likely wrong (batch uploads, branches, anything
  else suspect) should get their own category so that a later "just use what you have" never takes their listing year.

## Dec 23: The Rebbe's Impact matched again (batch world-01; tools work/founding-years/tools/world-shluchim/)
- 37 French listings with no year got a LOW one: 14 from the center's own record, 23 from the director's couple record.
  The arrondissement numbers made the difference: "Beth Loubavitch Paris 14" and its record now match by the number
  (Paris 1, 2, 6, 10, 12, 13 twice, 14, 17, 19; Marseille 1-2e, 5e, 6e, 10e, 11e). Also Ste-Geneviève-des-Bois twice (the
  record titles, with and without hyphens, pick each), Levallois, Gournay, Nîmes, and 17 extra dots (Verrières, Rosny,
  Pierrefitte, Créteil Nord, Kremlin-Bicêtre, Longjumeau, Colombes, Aulnay, Ivry, Villejuif, Sarcelles Flanades, Paris 9e
  Chaptal, 10e Lariboisière, 10e Est, 10e Ouest, 11e Ouest, 19e Nord, 19e Quai).
- Held back: Paris 4 (record 1962, before Rabbi Azimov came in 1968), Paris 5 and 5e (one house; records 2004 and 1996,
  so the range "not before 1994, by 2004" stays), Paris 3, Clichy, Château-Gombert, Biarritz (records later than the
  listing), Grenoble (couple 1979, but it existed by 1978), Paris 17e Monceau (Elmkies' 1995 record is Paris 17's),
  Alfortville Quai (Schoukroun's 1995 fits Bobigny's 1995 too), Juan-les-Pins Beth Sarah (the Sebags' 2001 is Antibes'),
  Arnouville and Goussainville (Habib's one record, 2009, went to Flanades, in Sarcelles, the town it names).

