# Italy founding years (from Dec 8)

Owner, Dec 8: "Begin more Italian research", then: "have you done older shit or no? ... Like Gershon Mendel for
example". The `italy` shetach: 35 chabad.org listings plus Malta and the Chai Center extra dot (Slovenia is its own
sub-shetach, done). Before: 1 HIGH (Piazza Bologna), 14 medium and 4 low, all from the Rebbe's Impact
(therebbesimpact.com), and 17 listings with no entry at all.

## Sources that work from here
- **Chabad Italy's own history** (https://www.chabad.it/about, plain curl): dates most of the old centers (Milan 1958,
  Bologna 1975, Rome 1976, Enzo Modena 1980, Beit Chabad Milano 1988, Beit Menachem 1994). Its "Nel 2000" for
  Monteverde and Viale Libia is probably "in the 2000s" (Chabad Piazza Bologna's English page says that).
- **Chabad Piazza Bologna's about page** (chabadpbrome.com/about, curl): Rome's history in English.
- **Chabadpedia** `קטגוריה:שלוחים_באיטליה` (18 biographies), read through Firecrawl's rawHtml of api.php with all
  titles in one call (1 credit). Saved in the scratchpad only.
- **scuoladelmerkos.it/la-storia** (curl), **CrownHeights.info** (curl and its WordPress search), **chabadinfo.com**
  (WordPress search, curl; fuzzy), **chabad.org News** (Firecrawl), **lubavitch.com** (curl).
- chabad.org's centers API (`/api/v2/chabadorg/centers/<id>`, curl): records saved in `italy/api/`.
- Refused plain fetch: chabad.org-hosted sites (jewishtuscany.com etc.), naarisraelmilancenter.com, dansdeals,
  jewishitaly.org (Cloudflare). anash.org not used (refused by the safety check).

## Batch it-01 (Dec 8): `italy/it01.py`, batches/it-01.json (33 entries)
- **Corrected:**
  - Merkos 770 Milan, 1959 to **1958 HIGH**. Garelik arrived Dec 1 1958 (chabad.org obituary).
  - Sinagoga Enzo Modena (Central Station), 2004 low to **1980 HIGH** (Chabad Italy).
  - Naar Israel, 1997 to **1996 HIGH** (its own site).
  - Chabad of Bologna, 2025 to **1975 HIGH**. Rabbi Bornstein came in 1975 and served 50 years; the Brauns took over
    in Dec 2025 (CrownHeights.info, Chabad Italy).
- **Upgraded to HIGH:**
  - Beit Chabad Milan 1988.
  - Beit Menachem 1994.
  - Mamash 1994.
  - Malta 2012: the Segals came Dec 2012.
- **New:**
  - Camp Gan Israel Milan **1959 HIGH**, the first in Europe.
  - Rome (Chabad-Lubavitch of Rome) **1976 HIGH**.
  - Merkos day school 1959 MEDIUM ("end of the 1950s").
  - Ghetto Rome 2024 MEDIUM (dedicated Dec 15 2024).
  - Beis Chana seminary: range, running by 2009.
  - Fallback with the listing date kept: Hamakom, JIM, Central Milan, Hamerkaz Rome, Como, Napoli.
  - by2004: Rome computer center, Venice synagogue, Valenza.
  - Batch: Bet Hatalmud Rome (late-2004 backlog date).
  - Open: Chai Center.
- **Downgraded:** Beth Halevi, 1966 medium to LOW. 1966 is Rabbi Belinow's arrival in Milan; the synagogue is undated.
- **Notes only, years kept:**
  - Venice 1991 (only round "30 years" counts, and Chabad Italy also names 1995).
  - Trieste (named by the Rebbe, so by 1994).
  - Monteverde, Viale Libia, Parioli, Beit Hatalmud Milan, the Merkos Schools Dept.
  - Piazza Bologna (agrees).
- **For the owner:** Rabbi Yaakov Gansburg settled in Milan before 1950 at the Previous Rebbe's instruction. He was the
  community's shochet, called "the first emissary in the country", and is undated. Milan is kept at 1958.

- The Kinus 5787 roll call (added upstream the same day) says Italy was 'established 1958', which agrees with the Milan
  fix.

## Still open
- Tuscany 2012, Garda 2015, Porta Romana 2018, Parioli 2021: only the Rebbe's Impact so far.
- The six fallbacks (2023-2026 listings), Como's "newly opened" forum thread, and the Beth Halevi synagogue's own start.
