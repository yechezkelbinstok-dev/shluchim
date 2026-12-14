# rr1930: to fix next (owner, Dec 14, on the render sent Dec 14)

1. The Tel Aviv crowd (Tel Aviv, Yaffo, Bnei Brak, Petach Tikva, Mikveh Yisroel) is comically small while the camera is
   on the rest of Eretz Yisroel (screenshot: next to Lod and Rechovos at full size). Cause: rr1930 'name_scale' shrinks
   that box to full size only at zoom 90, so at zoom ~38 it is at ~0.4.
2. Eretz Yisroel names do a weird shrinking thing (they grow and shrink with the zoom). Cause: the same 'name_scale'
   entries for Eretz Yisroel (zref 90 and 38). Likely fix: drop name_scale in Eretz Yisroel, names at one steady size,
   and find another way to fit the Tel Aviv crowd (without any name fading in or out on screen).
   Keep the America name_scale only if it does not look the same way there; check.
3. Rome and Yugoslavia still clip in (fade while on the picture) in the Europe stretch after Eretz Yisroel. probeany.js
   said "none", so the check itself has a hole. Build a check from what is actually drawn each frame (every name drawn
   with alpha between 0 and 1 while any part is on the picture), not from the label timeline.
4. The dotted ship routes crawl back and forth along the line as the camera moves and zooms (goofy, worst once he is in
   America). The dashes must stay still on the map.
5. The Egypt border at Rafah (about 0:24-0:30) stops short of the coast and ends in a small T (a stub up, a stub left)
   (owner's screenshot, Dec 14). Find the broken border data; check every border on the map for loose ends like it.
6. Every name keeps one steady size, America too. Now the East-coast names grow on the approach (117-123 s), shrink and
   grow with the zoom (140-143 s, 165-174 s, 193-197 s), and sit tiny next to normal-size Midwest names (143-151 s).
7. Country names go in the middle of their country; if that is off screen, no name (owner, Dec 14, on CANADA placed at
   Toronto, 103-113 s). Same for UNITED STATES, now in Kentucky/Indiana (141-171 s). Where the middle is on screen the
   name must be there: LATVIA, POLAND, GERMANY, USSR are missing at 0-5 s and 213-227 s (only LITHUANIA shows).
8. Opening caption breaks as "...for Eretz Yisroel. In / Berlin the Rebbe joins him..."; break after "Yisroel.".
9. The route runs over names: LITHUANIA (3-5 s, 213-227 s), CZECHOSLOVAKIA with his dot on it (7 s), AUSTRIA (8 s),
   Battir (33-34 s).
10. The route runs behind the date text (173-191 s, the New York State loop through "15 June 1930") and behind the
    caption (220-227 s, the Berlin line through "He").
11. Name fades by the date/caption seen in the frames: Frankfurt 5 s, Paris 9 s, Athens, Naples, Brindisi, Rome,
    YUGOSLAVIA 86-92 s, Charleston 149-150 s, Montreal 197 s, FRANCE and ROMANIA 214-215 s. drawcheck.js finds 279 name
    fades or size changes on screen in all (out/drawcheck_rr1930.txt).

## Where it stands (Dec 14, build 21, 246.7 s), after a still every second from 0 to 246 s and drawcheck.js/dotcheck.py

Fixed: 1-8, 11 (no name fades, pops or changes size on the picture: drawcheck 0), the box behind the date and caption taken
off again (the owner), the route along Lake Ontario no longer through the date (the Northeast view west), Berlin and
Venice clear of the route, Berlin named on the way home too (above its dot), the last view east so the line south of Berlin
is left of the caption's "He", every border carried to the coast (main1929/fix_border_ends.py; the Rafah T gone).

Left as they are (say so when sending):
- The route still runs behind the caption's text with its glow in places: Galilee (47-53 s), Tel Aviv to Lod (64-80 s),
  Egypt's coast and the ship (94-105 s), coming home over Germany (232-239.5 s); and behind the date at 12-17 s (the
  dashed line at its edge), 95-100 s and 205-207.6 s (the camera moving). The camera could be moved for any of them.
- The route over a name: CZECHOSLOVAKIA (7.4-10 s) and AUSTRIA (8.5-11 s) at the start, a corner of Bnei Brak (73-78.5 s),
  and GERMANY, YUGOSLAVIA, GREECE and LITHUANIA for a second or so each at the right edge as the camera comes back over
  Europe (228-232 s).
- Berlin slides in at the right edge over half a second at 228.3 s, letters cut while it comes in.
- Not named: Be'er Yaakov; Bremerhaven, Hannover and Marienbad on the way home (too far out); POLAND at the start and end
  (its middle is under the caption); LATVIA on the way home (it would meet Riga's name as the camera comes in).

## Owner, Dec 14 (on the render sent Dec 14): fixed in build 26 (233.6 s), not rendered yet

- Egypt and the Sinai too long and too close ("horrendous", "a quick thing from place to place"): the zooms over the sea to
  Egypt, over the Sinai to Eretz Yisroel's zoom, and out again on the way back now run at twice the usual camera speed (a
  fourth number on a camera entry, journey.py; the legs under way are held to that move's limit, not slowed back down). In:
  Alexandria to the border 8.7 s with the stop (was 14.8 s with no stop); the close desert coast about 3 s (was about 10 s).
  Back: the border to Alexandria 7.4 s with the stop (was 10.7 s); out from Eretz Yisroel's zoom only once the names round Tel
  Aviv are off the picture past El Arish ('sinai2' further west), or they crowd together and are left off for the whole stay.
- Alexandria a stop of its own (he met people there): named, 1.8 s on the way in (overnight), 1 s on the way back.
- The ship dashes' gaps: 0.6 to 1.2 dashes at every zoom (were up to twice a dash pulled out); the dash between grows in in
  full colour from a point (journey.html dashLeg).
- A name whose stretch starts or ends off the picture no longer fades there (with the faster camera Alexandria faded at the
  left edge).
- The caption "He goes on to Detroit and St. Louis": the owner's call (Claude's view: drop it; the map names the cities).

## Dec 14 (late) — where things stand
- DONE, not rendered: ocean crossings ~8 s each (journey.py leg key 'secs'; rr1930 both ways, pl1939, fr1940; crossing camera moves SPF 3; pl1939 harbour zoom moved to 1940-03-18T06:00). dotcheck 0 on all three; drawcheck rr1930 0 fades, fr1940 only the known VICHY FRANCE date fade; pl1939 drawcheck to re-run.
- IN PROGRESS: missing country names (#51). journey.py has a NICE table (polity -> map name), not wired in yet. Plan: in country_middles add names for every polity in NICE not already named (BELGIUM, NETHERLANDS, LUXEMBOURG, SWITZERLAND, DENMARK, SWEDEN, ESTONIA...), and alternate spots per name = middle of the part of the country on the picture (sampled every 0.5 s, box fits, off the route and his stops), output as C.countries_more / C.country_alts; journey.html adds them as country labels (alts rank 1+), with a rule that the same name is never on the picture twice. Keep CANADA unnamed (owner's earlier word); respect J labels_hide.
- 1947 trip research: flew NY->Paris around Purim 5707 (~18 Mar 1947, only flight of his life); left Paris 21 Sivan with his mother by ship; NY 28 Sivan (16 Jun 1947). Not found: airline, stops, ship, port. Gander was Newfoundland (not Canada) until 1949.
- Saar answer sent.
- 1947 research from another session (Dec 14): no source names the flight. Best fit: TWA 964, Mon 17 Mar 1947, LaGuardia 10:00 EST -> Gander (ar 16:05, lv 17:05) -> Shannon (ar Tue 04:30, lv 06:00) -> Orly Tue 18 Mar (26 Adar) ~09:30, about 3 h late. Close second: Air France, same stops, Tue 18 -> Orly Wed 19 Mar. Same map route either way. Sources: telegram Motzei Shabbos 23 Adar "in Paris next week" (Chabadpedia); Derher Adar II 5782 dates the reunion 26 Adar; R' Hirshel Slavin (Beis Moshiach): flight 3 h late, came by taxi to Rue Dieu; TWA Mar 1947 / Air France 1947 timetable scans. Return: train from Paris Mon 9 Jun 1947 11:00 to the port (Cherbourg inferred); RMS Mauretania with his mother; New York Mon 16 Jun (28 Sivan).
- Correction (other session, Dec 14): the port has no source (Cherbourg a guess). RMS Mauretania comes from Chabadpedia's Hebrew article on the visit, not checked against a primary source; chabad.org names neither ship nor port ("after Shavuot", NY 28 Sivan). Treat ship and port as unconfirmed; a June 1947 New York arrival passenger list would settle both. The "3 hours late" (Beis Moshiach / abc770.org) conflicts with Chabadpedia, which calls the 3-hour delay a mistaken rumour.
