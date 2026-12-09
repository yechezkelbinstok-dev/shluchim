# History records (from Dec 9)

The aim is the complete, sourced history of Lubavitch from the Alter Rebbe to today: who, where, when, what. The
year-by-year map video of the networks (a Rebbe sends someone to a place, and he sends others across the country) is
one thing made from it at the end. Owner, Dec 8: "you're thinking of this too much in terms of like an interactive web
page with dots and less of the bigger picture." And: "Why does there have to be continuity? You know a dot can
disappear." So each record stands on its own, and a record that ended simply ends.

`data/history-records.json`, built by `python3 -I work/history/build_records.py`, has:

| Field | Meaning |
|---|---|
| `who` | the people, as the source names them (veyadata's Hebrew kept) |
| `sentBy` | the Rebbe (or person) who sent him or set it up |
| `sentByRecord` | the record that sent or started this one (e.g. a yeshiva's parent yeshiva, Eliezrov for Kaikov) |
| `sentFrom` | where he or it came from (with lat/lon where known) |
| `place` | where (name, Hebrew name, country, lat/lon, veyadata place id) |
| `from`, `end` | start and end (ISO dates or years) |
| `after` | the same man's previous stop |
| `successor` | the record that took over (veyadata yeshivas) |
| `studiedAt`, `teacher` | where he learned, or the record of his teacher (e.g. Abelsky learned in the Samarkand yeshiva) |
| `events` | later events at the same stop (veyadata route) |
| `listings` | today's chabad.org listings at the place, so the research page shows the record there |
| `via` | where the record came from: veyadata, or our research |
| `endIsPlaceholder`, `fromIsPlaceholder`, `endHow`, `revisit` | a guessed or missing date, to revisit |

Placeholder ends (owner, Nov 9: "give them an ending date because they have to have one but absolutely needs to be
noted somewhere that it needs to be revisited"): a veyadata stop with no end takes the same man's next stop in the
route, else his death; all flagged and in `revisit`.

## Sources
- veyadata.org (וידעת – מאגר מחקר ומפה לתולדות חב"ד), `data/veyadata`. Credit it wherever these records are used.
  - Its route "שליחי הרבי הריי"צ ברחבי רוסיה" (53 stops, 18 branches): 52 shlichus records (same-place follow-ups
    folded in as events).
  - Its Tomchei Tmimim yeshivas in the former Soviet Union: 70 records, with parent and successor links and staff.
- Chabad of Moldova's own site, chabad.md (WordPress JSON, plain fetch): Rabbi Zalman Abelsky's path (Samarkand's
  underground yeshiva; Romania 1948-1951 for the Rebbe Rayatz; Israel 1951-1989; Kishinev from the end of 1989) and
  Rabbi Mendel Gotzel in Bender (2022). The first network chain past 1950: Abelsky's Kishinev to Gotzel's Bender.
- Our own research (Dec 8-9): Chabadpedia (Samarkand, Uzbekistan, Kazakhstan, Georgia, Tashkent; Kaikov, Liberow,
  Nimotin, Pevzner, Klein, Eliyahu Levin, Gurevitch), Queens Jewish Link (Shimonov, 5 Feb 2025), Beis Moshiach
  (Kazakhstan, 2019). 12 records: Samarkand 6, Tashkent 2, Almaty 3, Georgia 1.

## Status (Dec 9)
- 131 records, the former Soviet Union (and Abelsky's path through Romania and Israel). 25 have a placeholder date
  (flagged); 12 have no end yet: Sasonkin in Pyatigorsk, Slavin in Kutaisi, the Derbent shliach, Naeh in Samarkand,
  and 8 veyadata yeshivas. `ongoing: true` marks one still running today (Gotzel in Bender).
- Linked to today's listings: Samarkand, Tashkent, Georgia, both Almaty listings, Chabad of Moldova and its synagogue,
  Bender.

## Next
- The earlier eras: the Alter Rebbe to the Rebbe Rashab (veyadata's events, letters and the Rebbeim's journeys).
- The Rebbe's shluchim from 1950, from our founding-years data (each center's year, who, and who sent him) and The
  Rebbe's Impact, so the networks (a head shliach and the shluchim he brought) can be followed.
- The ends still open, and the placeholders.
