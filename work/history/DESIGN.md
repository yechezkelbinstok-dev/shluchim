# The history layer: how it is built (owner, Dec 11)

The end product is the whole history of Lubavitch, from the Alter Rebbe's birth to today, told on a map: the camera
follows each Rebbe's life, lines animate for journeys and sendings, dots appear when an institution, community or
shliach starts and disappear when it ends. Not everything in the data is shown; every record says how it would be.
Owner: "think of it like how it's going to actually end up, and do the records that way".

## Files
- `data/history-records.json` (built by `build_records.py`): every record, each standing on its own.
- `data/history-lives.json` (built by `build_lives.py`): each Rebbe's life as an ordered line of stations (where he
  was, from when to when), so the camera always knows where to be.

## Every record carries (set by `classify.py`, called at the end of `build_records.py`)
- `type`: birth · death · marriage · leadership · release · arrest · exile · closing · founding · sending · journey ·
  move · publication · letter · rescue · family · institution · residence · yeshiva · shlichus · community · episode ·
  other. Events get theirs from the title's opening words, then from veyadata's category.
- `show`: how the video would draw it: `caption` (zoom in, a sentence on screen) · `line` (an animated line from
  `place` to `to`) · `dot` (a point that lives from `from` to `end`) · `none` (kept as data only).
- `tier`: 1 = a big moment (a Rebbe's birth, passing, marriage, leadership, arrest and release, and veyadata's main
  episodes) · 2 = background dots and lines · 3 = data only (letters, library items, small family events).
- `subject` (tier 1: whose moment it is), `rebbeim` (the Rebbeim the title names).
- `place` (and `to` for a line): `name` (modern), `name_he`, `lat`, `lon`, `coordHow`:
  - `veyadata`: its own place list, now also matched by its spelling variants (`name_doc_variants`);
  - `alias table`: old spellings and places veyadata lacks (classify.py `ALIAS`; looked up in OpenStreetMap);
  - `... a name inside a longer place`: "בית הסוהר שפאלערקע, לנינגראד" → Petersburg;
  - `named in the title`: no place given, so the place the title names with ב/ל/מ ("נעצר ... בפטרבורג");
  - `veyadata's record of the person`: a birth or passing with no place takes the person's born/died place;
  - `our research: ...`: set by hand, with the source.
  `coordFix` marks a veyadata point we corrected (Pena, where the Alter Rebbe passed away, was 27 km off).
  `region: true` is a country or region alone (never a caption there). `atSea: true` is a ship or a train.
- Several places: "X (הכותב); Y (הנמען)" is a letter from X to Y (`to`); "X → Y → Z" a journey (`to` = Z,
  `viaPlaces`); any other "X; Y" keeps X as `place` and the rest in `alsoAt`. `placeText` keeps the original string.
- `from`, `end` (ISO dates, as precise as known), `precision`, `certainty`, `sources`, `via` (where the record came
  from; veyadata is credited on everything it gave).
- People: `who` (names as the source gives them), `pids` (veyadata people ids; the first is usually the subject).

Dec 11 result: 4,671 of veyadata's 4,855 events have a point (3,790 before); 165 have no place at all and 9 a
place not found. Shown: 38 captions, 100 lines, about 3,000 dots; about 2,100 records are data only.

## Lives (the camera's spine): `data/history-lives.json`, built by `build_lives.py`
One entry per Rebbe: `born` and `died` (date, Hebrew date, place, source, and a `caption`, e.g. "Shneur Zalman is born
to Rabbi Baruch and Rebbetzin Rivkah in Liozna"), `leader` (from when, how), `seats` (where he lived, by hand from
Chabadpedia, for the years veyadata's log is thin), `stays` (veyadata's dated where-log merged into runs in one place,
within 20 km: from, to, number of sightings, sources), and the ids of his `moments` (tier 1), `events` shown on the map,
`routes` and `residences`. Captions use the names Chabad uses (Lubavitch, Nikolaev, Nezhin, Rostov, Petersburg).
Stays by Rebbe: Alter Rebbe 10, Mitteler Rebbe 46, Tzemach Tzedek 0, Maharash 0, Rashab 178, Frierdiker Rebbe 384,
the Rebbe 67 (veyadata's log ends in 1950; the Rebbe's own years are the next gap).

## Gaps to fill from single sources (veyadata's events by era: Alter Rebbe 431, Mitteler Rebbe 132, Tzemach Tzedek 68,
Maharash 76, Rashab 771, Frierdiker Rebbe 3,314, the Rebbe 46)
- 1800s communities and chassidim: תולדות חב"ד ברוסיה הצארית (Chabad Library section 6800000000, free search API).
- Poland, Lithuania, Latvia: תולדות חב"ד בפולין, ליטא ולטביא (section 7000000000).
- Eretz Yisroel (Hebron, Kollel Chabad, Jerusalem): תולדות חב"ד בארץ הקודש (section 5200000000).
- Each Rebbe's life: Beis Rebbi (1902), the Sefer HaToldos series, Chabadpedia's articles (API through Firecrawl).
- The Rebbe's years: our map data for the shluchim; his letters (rebbesletters corpus 5705-5737); Chabadpedia.
- America before 1950: Toldos Chabad B'Artzos HaBris (Otzar HaChochma only, as far as known).
