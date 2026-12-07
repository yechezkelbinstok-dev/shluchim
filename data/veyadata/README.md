# veyadata.org (וידעת) — pulled Dec 7, 2026

**Credit: וידעת – מאגר מחקר ומפה לתולדות חב"ד, https://veyadata.org/** (beta). Its first collection, "חב"ד בדור השישי",
is the Frierdiker Rebbe's years (mostly 1920–1950), with events back to the Alter Rebbe's time. Every item rests on a
source (book and page; mostly Igros Kodesh and Sefer HaSichos), with its certainty, and disagreements between sources are
shown, not decided. Owner, Dec 7: "Pull its data into our project ... crediting is fine ... we're just gathering data".

Refresh: `bash scripts/fetch-veyadata.sh` (overwrites these files; `fetched.txt` has the time).

## Files
- `data.json` — the site's whole database (its `data.bin`, unzipped):
  - `events` (4,855): `id`, `title`, `heb_date`, `greg_date`, `greg_sort`, `precision` (day 3,187 · month · season · year
    · range · decade), `certainty` (גבוהה / בינונית / נמוכה), `category` (ישיבות ומוסדות, מאסר והצלה, משפחה, סיוע לרוסיה,
    מסע, ספרייה, מגורים, מזכירות, אחר), `place` (name), `people`, `pids` (people ids), `in_scope` (inside its 1920–1950
    collection or background). By decade: 1740s–1830s about 500, 1880s–1910s about 800, 1920s 762, 1930s 1,096, 1940s 1,442.
  - `places` (837): `name_he`, `name_period`, `name_modern`, `country_period`, `country_modern`, `lat`, `lon`,
    `coord_certainty`, `type`, `role`, `addresses`, `periods`, `gallery` (images below), and more.
  - `people` (1,826): `name_he`, `aliases`, `born`, `died`, `role_he`, `family`, `fate_he`, `photo`, `refs`, ...
  - `where` (5,077): who was where when (`p` place id, `ph` place name, `h` Hebrew date, `g` date, `ev` the source line,
    `weak` when uncertain).
  - `routes` (32): journeys stop by stop (the Rebbe's travels, the shluchim in Russia, ...).
  - `yeshivas` (111): Tomchei Tmimim branches, `opened` / `closed` with dates and sources, staff, students, fate.
  - `residences` (33), `orgs` (37), `collections` (8: the library and the like), `majors` (18 main episodes),
    `stories` (9 chapters), `news` (27), `letters` (3,715: an index of Igros Kodesh letters to the events they're on),
    `about` (39: the source books and how often each is cited), `geo`, `redir`.
- `text.json` — the long texts (its `text.bin`): `e[event id]` = `details`, `sources` (list), `conflict`;
  `p[person id]` = `bio_he`, `sources`, `flags`; `conn`.
- `text/*.txt` — the site's own full-text versions (events, people, places, routes, stories); `llms.txt` its summary.
- `geo/` — its map layers: borders by year (`b1880`, `b1900`, `b1914`, `b1920`, `b1930`, `b1938`, `b1945`), land, coast,
  lakes, rivers.
- `img/` — the 229 images its cards show (newspaper clippings, photos and portraits), named as on the site; captions are
  in `data.json` (places' `gallery[].cap`, people's `photo_cap`).

Nothing here is merged into our own data yet.
