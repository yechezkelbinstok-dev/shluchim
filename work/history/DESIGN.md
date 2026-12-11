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
- `show`: how the video would draw it (Dec 11, after going through them by hand):
  - `caption` (68): zoom in; a headline (`caption`) and one or two specific sentences under it (`captionDetail`: who,
    why, what came of it). Only the moments in `captions.py`, each checked against Chabadpedia's article on that event
    and veyadata (date converted from the Hebrew, place, source and the words it rests on, `captionNote` where they
    differ). The title rules no longer make captions. Owner, Dec 11: the Alter Rebbe's road to founding Chabad was
    missing ("It's just straight to Tanya") and captions were "vague": every one now says what actually happened.
    Voice (owner: "I'm a bochur"): written for chassidim and bochurim, in their words (the Alter Rebbe, the Maggid, the
    Gra, nesius, histalkus, maamar, neshama chadasha, Yud-Tes Kislev, Chevron, Tzfas); no glosses, no parentheses
    explaining Chabad terms, no "what Chabad means" lines (captions.py `VOICE`). A plainer version for outsiders may come
    later as a separate field.
    Each caption is the event itself, said once, with its why when the why matters; no tacked-on second sentence of
    trivia (owner: "these weird disconnected sentence situations"). `captionDetail` is now empty. An event that happens
    in stages has `captionSteps`: each step its words and place (and `to` / `via` for a line), played in order, e.g.
    the Alter Rebbe setting out for Eretz Yisroel, turning back at Mohilev, Reb Menachem Mendel going on to Tzfas.
    Every step carries its own date and Hebrew date when it differs from the caption's (the informing on 4 Sivan 5558,
    the arrest on 24 Tishrei 5559; Yud-Tes Kislev and Geulas Chof Kislev). Words to avoid: "aliyah" for going to Eretz
    Yisroel in the Rebbeim's times (owner), "scholars" (gedolim / gedolei haMisnagdim), glosses of Chabad terms.
  - `chapter` (18): veyadata's main episodes, a title card; `phases` carry their dated, placed steps.
  - `line` (75): a person or group moving from `place` to `to` (and veyadata's journeys of a Rebbe, stop by stop).
    Not letters, money, books or parcels. Round trips go to their farthest stop (`roundTrip`).
  - `pin` (about 650): something that happened at that spot: a founding, closing, arrest, release, exile, a visit.
  - `dot` (about 280): something that is there for a while, from `from` to `end`: a yeshiva, institution, shliach,
    community, organization.
  - `stops` (8): veyadata routes that gather many people or things (shluchim, branches, emigres); their stops are
    records of their own.
  - `none`: data only, with `why` when a rule decided it: a Rebbe writing, instructing or deciding (placed where he
    sat, so not a mark on the map), rumors and plans, things sent, background before 1745, or the same moment as a
    caption. Most of veyadata's 4,885 events are this.
- `tier`: 1 = captions and chapters · 2 = lines, pins, dots · 3 = data only.
- `subject` (a caption's Rebbe), `rebbeim` (the Rebbeim the title names), `label` on places: the name Chabad used
  at the time (Petersburg / Petrograd / Leningrad, Yekaterinoslav / Dnepropetrovsk / Dnepr, Lubavitch, Liadi, Slavita).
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
  `viaPlaces`). veyadata also writes "X ← Y" in right-to-left text: it too reads from X to Y. Any other "X; Y" keeps X
  as `place` and the rest in `alsoAt`. `placeText` keeps the original string. A founding, closing, arrest or sending
  whose title names another city (more than 50 km away) is moved there (`placeVeyadata` keeps veyadata's).
- `from`, `end` (ISO dates, as precise as known), `precision`, `certainty`, `sources`, `via` (where the record came
  from; veyadata is credited on everything it gave).
- People: `who` (names as the source gives them), `pids` (veyadata people ids; the first is usually the subject).

Dec 11 result: about 4,680 of veyadata's events have a point (3,790 before).

## Lives (the camera's spine): `data/history-lives.json`, built by `build_lives.py`
One entry per Rebbe: `born` and `died` (date, Hebrew date, place, source, and the `caption` from captions.py, e.g.
"Shneur Zalman is born in Liozna to Rabbi Baruch and Rebbetzin Rivkah"), `moments` (his captions, by date), `leader` (from when, how), `seats` (where he lived, by hand from
Chabadpedia, for the years veyadata's log is thin), `stays` (veyadata's dated where-log merged into runs in one place,
within 20 km: from, to, number of sightings, sources), and the ids of his `moments` (tier 1), `events` shown on the map,
`routes` and `residences`. Captions use the names Chabad uses (Lubavitch, Nikolaev, Nezhin, Rostov, Petersburg).
Stays by Rebbe: Alter Rebbe 10, Mitteler Rebbe 46, Tzemach Tzedek 0, Maharash 0, Rashab 178, Frierdiker Rebbe 384,
the Rebbe 67 (veyadata's log ends in 1950; the Rebbe's own years are the next gap).

## Borders (for when the video is made)
Cliopatria (Seshat, github.com/Seshat-Global-History-Databank/cliopatria, CC BY 4.0, v0.2.2 Nov 2026): every polity's
polygons with FromYear/ToYear, 3400 BCE-2024, one GeoJSON. Good base for country borders year by year (the partitions
of Poland, 1815, 1918-22, 1939-45, 1991). It has no internal provinces (no guberniyas, no Pale of Settlement) and its
shapes are coarse; veyadata's own border layers (data/veyadata/geo: 1880, 1900, 1914, 1920, 1930, 1938, 1945) can
check it for Eastern Europe. Credit: "Cliopatria, Seshat Global History Databank, CC BY 4.0".

## Gaps to fill from single sources (veyadata's events by era: Alter Rebbe 431, Mitteler Rebbe 132, Tzemach Tzedek 68,
Maharash 76, Rashab 771, Frierdiker Rebbe 3,314, the Rebbe 46)
- 1800s communities and chassidim: תולדות חב"ד ברוסיה הצארית (Chabad Library section 6800000000, free search API).
- Poland, Lithuania, Latvia: תולדות חב"ד בפולין, ליטא ולטביא (section 7000000000).
- Eretz Yisroel (Hebron, Kollel Chabad, Jerusalem): תולדות חב"ד בארץ הקודש (section 5200000000).
- Each Rebbe's life: Beis Rebbi (1902), the Sefer HaToldos series, Chabadpedia's articles (API through Firecrawl).
- The Rebbe's years: our map data for the shluchim; his letters (rebbesletters corpus 5705-5737); Chabadpedia.
- America before 1950: Toldos Chabad B'Artzos HaBris (Otzar HaChochma only, as far as known).
