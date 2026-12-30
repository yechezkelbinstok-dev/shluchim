# Handoff (current as of Dec 28)

Read this whole file before doing anything. It is kept short on purpose: only what is true now. Older notes are in
`docs/HANDOFF_HISTORY.md` (an archive, much of it out of date; this file wins where they differ).

## 0. Dec 19 (read first)

## STATE Dec 29 2026, evening (v7) (the newest; it overrules what differs below)

- Test clip v7 is good (307): Parts 1 and 2 are done again the same way, ONE short stretch at a time, each sent before the next one is begun. The first stretch (alter_rebbe 0 to 5400) is on its eleventh version, Part1_piece1_v11.mp4 (notes 308 to 330), sent Dec 30. APPROVED Dec 30 (332): leave it alone. **Then the next stretch (frame 5400 on: Vilna, Horodok, setting out for Eretz Yisroel).**
- **How much on the map (318):** at every far view judge towns, regions and the distance of the camera together: is it too much for the eye? Nine lesser towns of the south are out of the far views (Ludmir, Lutzk, Dubno, Zamoshtch, Reisha, Pinchov, Berditchev before 1785, Belaya Tzerkov, Koretz). Not empty either (305, 310).
- **How close (308, 309):** the view shows what the scene is about. All the way in only for a short ride; where nothing moves, stay at the view one has, with the land around in sight. Never in only to come out again seconds later. Judge it, do not push a note to its far end.
- **film.py SEE** (clip: [(from, to, px a km, town, x, y)]) sets those views; camera.glide(see_=) uses them, and between two of them the zoom goes one way only. SEE is set by judgment up to frame 10170 (clip 2).
- **film.py REGION and spread() (311 to 317):** White Russia, Little Russia, Little Poland, Ukraine, Volin, Podolye. Thin, grey (RAL 180), no colour, each on ONE line spread over its land letter by letter; width and letter size are given at 1 px a km and grow a little with the camera; the last number is the gap between two words. **One name = its words close together, letters not far apart either (320, 322)**; a road may pass between the words only if the gap stays small. Spellings only from the Rebbeim's writing, never from the owner's typing (315): Volin = the Alter Rebbe's וואלין. Years and sources: docs/REGIONS.md (Little Poland to 1815; White Russia, Little Russia, Ukraine to March 1917; Volin, Podolye to 1925). Only alter_rebbe 0 to 6600 so far. whole.py keeps the towns off the regions word by word; fit.py finds a region's place; w1.json 'near' = two towns that may stand close; film.py LOWER = a name a few px lower beside its dot.
- **The year stands still while a caption is up (328, 329):** film.py stand(), switched on by YEARS (clip: frames; so far alter_rebbe 0 to 10170: widen it with each stretch), and MOVED sets a caption to other frames with its day. Look at the dates beside the captions with dates.py CLIP FROM TO before each stretch: no year may change inside a caption, none may stand for many seconds with nothing told.
- **A caption that tells of a ride comes up as his dot starts to move (330),** not about a second before (the old cues had it so): film.py setout(), RIDES (clip: where the ride starts on his way, its new frame). Look at every ride with setout.py CLIP FROM TO before each stretch.
- **The whole film goes clip by clip, about 90 s each, about 22 clips (331).** An approved clip is left alone; if a later fix would change it, tell the owner first.
- **SENT Dec 30 (again after note 345), waiting for the owner's word: clip 1 (Part1_clip1_v13, frames 0 to 5400; camera as approved, only names changed), clip 2 (Part1_clip2_v6, 5400 to 10160), clip 3 (Part1_clip3_v2, 10160 to 14520; new).** One code for all three: test_dec27/film.py; names plan part1_c3.json / ways1_c3.npz (= names_plan/part1.json); clips 1 and 2 were drawn from the same code with part1_c2b.json / ways1_c2b.npz. In the scratchpad: ex (code), mapz (map pieces), ex_out4 (names over map: pieces/, and the three videos). Next is clip 4, from frame 14520 (the ride back, the second arrest, Peterburg, Liadi), the same way, after the owner has seen these.
- **Regions' names (336 to 343):** never switched off or faded by the zoom; they grow with the land (film.py grown()), stay lighter than a country, have one fixed place. WHITE RUSSIA lies ACROSS the 1772 border (345: Russia took its east then, its west in 1793). A name NEVER moves the camera (296): when one does not fit, its place is looked for on the land, or it stays out of the picture.
- **T'chum:** atlas/east/tchum.pkl is made from the state borders: after any change of these run tchum.make(), then `modal_map.py data`. A line that would stand under 90 frames is skipped (film.py s.tq).
- **CLIP 2 (alter_rebbe 5400 to 10160: Vilna, Horodok, setting out for Eretz Yisroel, the vikuach in Minsk, the nesius, the Tzemach Tzedek's birth) is drawn, Dec 30: Part1_clip2_v4.mp4 (scratchpad ex_out2).** Wait for the owner's word on it; clip 3 (10160 to about 14520: 1793 and 1795, the Tanya in Slavita, the informers, the arrest, Yud-Tes and Chof Kislev) may be made meanwhile. How it is made, all in test_dec27/: film.py (SEE views, RIDES, PACED a ride evenly over given frames, ENDS2 a caption's end, PINS the month a caption stands in, KNOTS and LATER the clock between captions, LOCK = what is before it is approved), mk2.py -> w2.json (towns), st2.sh (countries' spots; PL="690 104" RU="1412 98" AU="205 760" OT="800 845"), whole.py -> o2.json (then by hand: Polotzk's second stretch on side 5), frames.py, putw.py, chain2.sh and chain3.sh (Modal and the join). Checks: same1.py (clip 1 unchanged), pace.py, path2.py, dates.py, setout.py, edges.py, under.py (names going by under the date or a caption), spk.py, seam.py.
- **Fewer towns (326):** 25 in the far view of 1745 and 1764, not 40; a town left out of the far view stays out of the closer views of that stretch. **White Russia (323, 327):** a region's name has ONE fixed middle on the land and never slides (v8 tied it to Liozna by a distance on the screen: wrong). To 1772 it stands at 28.75 E 54.85 N, between Polotzk, Vitebsk and Minsk, and leaves at the edge in the close views; the border of 1772 runs through there, so from the partition on (frame 4030) it stands at 30.0 E 54.86 N, coming up softly with the land Russia takes. The gap between a name's words is .42 of a letter's size plus the small spacing. Regions in slanted letters with small, even spacing. The map behind a caption is softened (film.py CALM, only with under=, so st.py draws the map first). The steppe's yellow is calmed in atlas/colour.npy.
- **Borders (320):** Russia and Poland 1772 to 1793 from the act of 1775 (border1775.json) and west of the Dnieper from Kabuzan 1976 (border_vys.json), both used by snap.py HAND; all states 1745 to 1793 of the east rebuilt. **Rivers** now fade toward their spring (prep.py rivers, classes in quarter steps); done for the east only. For the west run `prep.py west rivers`, then `prep.py west along again`, before its next map pass. After any change of states or rivers: `modal_map.py data`.
- **The red dot (320):** a name at a town where he stops stands 15.5 px from the dot's middle (film.py boxes()).
- **Sizes (310):** a town that mattered to chassidus in that year is 'chabad' (dark, a step bigger); a big kehilla without that is 'known' (dark, but ordinary size); the rest 'town'.
- **Then the names:** plan/w1.json (towns) -> whole.py -> frames.py -> plan/st1.sh (putw.py, setland.py) -> edges.py must say 0 and 0 -> stills -> modal_map.py map, top -> spk.py -> join -> look at the finished video.

## STATE Dec 27 2026, 23:35 UTC (older)

- The six copies of 21:49 UTC were turned down (notes 294 to 297 in FILM_CORRECTIONS.md): the camera stayed too far out. **"Zoom way 1 or 2" is answered: the close one (295). A country's name does NOT have to be in the picture (296). Use own judgment for each scene, copy no old version; a ride keeps its real road, only the long very bumpy ones are somewhat smoothed (297; answers 269).** Captions: "founds", never "has founded" (294).
- **Last chance, one test only:** Test_3_scenes.mp4 (44.5 s, 60 fps) sent: the birth and Lubavitch; the arrest, 1798; New York, 1929. NOTHING else is drawn until the owner says it is good. Second version sent Dec 28, 00:30 UTC (Test_3_scenes_v2.mp4, note 298): no name comes up in the middle of a zoom; faster zoom at the birth (film.py QUICK, REST). Third version sent Dec 28, about 02:00 UTC (Test_3_scenes_v3.mp4, notes 299, 300): RUSSIAN EMPIRE off the border, T'CHUM HAMOSHAV in its real middle and so out of the picture in October 1798. Fourth version sent Dec 28, about 02:55 UTC (Test_3_scenes_v4.mp4, note 301): no town comes or goes inside the picture; the towns of a scene are chosen for its widest view (check: test_dec27/strict.py). Fifth version sent Dec 28, about 05:05 UTC (Test_3_scenes_v5.mp4, notes 302, 303): Worcester and Boston apart, Dubrovna and Horodok added, Novgorod, Reykjavik, St. John's and Helsinki out (check: test_dec27/behind.py). Sixth version sent Dec 28, about 14:35 UTC (Test_3_scenes_v6.mp4, note 304): many more towns in White Russia by test_dec27/pack.py, Mezhibuzh no longer clips. Seventh version sent Dec 28, about 20:40 UTC (Test_3_scenes_v7.mp4, notes 305 and 306): the great Jewish towns all over the map, dark and light by how much a town mattered in that year. THE OWNER: "Seems fine" (note 307): now the rest of Parts 1 and 2 the same way, one short stretch at a time from the start of Part 1, each sent before the next. First stretch (alter_rebbe 0-5420) sent Dec 28, about 22:15 UTC, as Part1_piece1.mp4; waiting for the owner's word before the next (5420 on). How it is done: note 307.
- **The code of the test is in work/video/design/journey/test_dec27/ (not yet in work/video/atlas):** put those files over the ones in atlas to go on.
  - flow.py: style(): 'real' (default), 'wagon' (old roads, corners rounded a little), 'mid' (20 or more sharp turns: Riga to Vienna, Vienna to Paris, Berlin to Riga, the ride to Tzfas, Vichy to Nice and so on). short_roads.json: real roads for short rides (Liozna to Lubavitch).
  - Rides got longer, so clips changed length (alter 22377 to 22497, rr1930 15881 to 16005 ...). tools/scratch/carry.py carries room.json, HOLD and so on, names_plan and ways over to the new frame numbers.
  - camera.py: ease2 (REST: sets out at once, comes to rest long), TRIP (out once, in once, by hand), INTO (straight in on one town). film.py has the tables.
  - The names in the three stretches were set by hand (hand.py): towns that names_plan.py brings in in the middle of a zoom and that go out again at once were taken off there. The planner should be taught that before the whole film is done.
- **After a yes:** the 25 views that room.json made wider (list: alter 946, 1524, 3086, 5678, 7428, 8656, 9291, 11279, 12737, 15811, 18355; tzemach_tzedek 2007; rashab 3529; rr1930 0, 8614, 9100, 10526, 11589, 12142; france 3270, 6188; chicago 0; frierdiker 5638, 7125, 10418; old frame numbers) go back close, scene by scene by own judgment, then the names, in short pieces.

## STATE Dec 27 2026, evening UTC (the newest; the older blocks below hold only where they do not differ)

**Dec 27, ~22:00 UTC: new copies of Parts 1 and 2 (note 293, names plan h4) sent to the owner: Part_1a_new_zoom_1/2, Part_1b_new_zoom, Part_2a_new_zoom_1/2, Part_2b_new_zoom. They are zoom way 1. Open with the owner: zoom way 1 or 2 of the first 75 seconds; the Part 3 caption list (sent in the same message; Part 3's review copy is drawn only after their yes).** Known and told: RUSSIAN EMPIRE off the middle Sept-Oct 1812, SPAIN high in June 1941 (the line runs through the middle), a few lands without a name at the edge of the picture.
**Note 293 (the "goofy zooming"):** the camera of Parts 1 and 2 was built again, the map under it drawn again (map16 in the scratchpad, 188 pieces) and the names set again for it (plan h4). RULE: one move of the camera is one smooth zoom, in or out, never both (only a long trip goes out once and in once), no stall, no tiny zoom; the camera comes before the names.
- **How it is done:** `camera.glide()` takes the standing views from film.room() and makes one zoom from each to the next. By hand in film.py: HOLD (from, to, view: the picture stands still there), SKIP (views it passes without stopping), STRAIGHT (rides that do not go out first), THRU (a ride through at a given scale), LEAST (how far out a move may go while the place moves along with the dot: the Tzemach Tzedek's ride of 1843). Part 3: part3.fly has no small step out before a zoom in any more, and the picture stands still 1974 to 1977.
- **Names after a change of the camera** (landways.py is not run from scratch: names are mended by hand): tools/scratch/cams.py PART; mend.py; looks files made again (landways.py with LOOKS=); recentre.py (then nameless.py before and after: it can move a name out of a neighbouring view); runs.py and place.py (one name's place), back.py (a name as in an earlier file); then towns.sh and take Velizh's extra span after 43000 out of part1.json; then shoot.py, calmness.py, overlap.py, halfcut.py, capcross.py PART .6; newtop.py for still views over the map pieces, and LOOK at every country. Freeze, cam/goall.sh for the clips, vsheet.sh of every clip, filmspikes.py, join, send with new file names.
- **Asked, no answer yet (Dec 27, 19:11 UTC):** the first 75 seconds with a small zoom (way 1, names stay in the picture) or a close zoom (way 2, the names go out at the edge and the close view has none; my choice). The code is way 1. For way 2: room.json of the scratchpad's frozenB (alter views 946 [0,0,.88], 1524 and 3086 [0,0,1]) and HOLD (946,1683,1000), map pieces 500 to 3999 again, names there again.
- **Part 3:** small maps of Paris, South Florida and Los Angeles are in for the last minute (292: yes). Its review copy waits for the owner to go through its captions.

## STATE Dec 27 2026, 10:28 UTC (the block of Dec 25 below is out of date where they differ)
**New review copies of Parts 1 and 2 (names plan k46) were sent to the owner on Dec 27 2026, 10:28 UTC, with the try-out still of the small maps; no answer yet**: Part_1a_Dec27_1_Alter_Rebbe, Part_1a_Dec27_2_Mitteler_Rebbe, Part_1b_Dec27_Tzemach_Tzedek_to_1929, Part_2a_Dec27_1_1929-1930, Part_2a_Dec27_2_1930-1940, Part_2b_Dec27_1940-1947 (joined by tools/scratch/cam/send27.sh from the scratchpad's rev20; code frozen as frozenN; map map16). With them one still with small maps of Paris, South Florida and Los Angeles as a try-out (note 288; tools/scratch/minitry.py): not in the film, waits for their yes or no. What was done and what is known to be still off: FILM_CORRECTIONS.md, the block after note 291. Notes 285 to 291 all say one thing and hold for all three parts: the name of EVERY country on the picture, small ones too, stands in the middle of what one sees of its land. No excuse counts. Part 3's review copy still waits for the yes on its captions (note 164).
- **After the plan, by hand and by measure (tools/scratch):** offcentre.py PART LOOKS WAYS [LEAST] (how far off the middle), recentre.py, where.py (where a name stands or would stand in given views), best.py (the one place that suits several views best), nameless.py (lands without a name in still views), cutoff.py (names cut by the edge; two-line names give false hits), crosses.py (stills with a cross in each land's middle: it draws names only as names_plan/partN.json says, so run towns.sh first), cam/pin.py (moves a name over its whole stretch), cam/pinseg.py (from one frame to another; a + forces the name up). Part 3: offcentre3.py, nameless3.py, cam/pin3.py, cam/pinseg3.py; these pins are lost when part3_names.py runs again.
- **Before anything is sent:** shoot.py PART (names that shoot across or jump in the picture; must say 0), halfcut.py PART .9 (names that hang cut on the picture's edge; what stays must all be with a moving camera), overlap.py PART (names touching), capcross.py PART .4 and capcross3.py /dev/shm/own3.pkl (names lying in a caption or under the date; none may stand still there) and cam/filmspikes.py on every finished clip, and look at whatever it marks with more than 12 fields at once.
- **Watch out:** ways1.npz and ways2.npz have different origins (Part 2 = Part 1 + about (5696.34, -7023.73)): carry a move over as a difference, never as a place. After every towns.sh take Velizh's extra span that starts at 43668 out of names_plan/part1.json.
- **The rule:** a country's name stands on the land as if printed on the map. It stands in the MIDDLE of what one sees of its land, small countries too. It leaves and comes only at the picture's edge. No slides, and no fading inside the picture, unless the country itself begins, ends or changes its name (in Part 3 a small country's name may grow in with the zoom). A name may stand at two different places of its land only if the first is out of the picture at least 40 frames before the second comes in.
- **How it is done (landways.py):** `middle()`/`centre()` the middle of the whole land and of what one sees; `middling()` what a place costs for being off it; `whole()` and `WHOLE`: where one sees the whole land the middle counts three times as much; `SEEN` .3 how far off is good enough; `PX, PY` places outside the picture, so a name is followed until the last of it has gone out; `BAND` by hand: clip, from, to, name, y from, y to, x from, x to. In names.py: `SET` a town's side by hand, `FLIP` another side until a frame at which the town is out of the picture (Riga in Part 2).
- **The camera helps (room.json, read by film.py HAND):** [from, to, x, y, k] for a view: x and y move the picture in px (y minus = content goes up), k zooms (under 1 = shows more). About 25 views were moved or zoomed so that one place on the land is near the middle in each of a row of views; k over 1 during a trip makes the gap between two places larger. Top speed must stay near 300 px/s (spd3.py).
- **Part 3 (part3_names.py):** `small()`, `grown()`: a name getting large enough to read because the camera comes nearer costs little; big lands keep their names all the time.
- **Order after a change:** if the camera, NAMES in countries.py or costs() changed, delete looks1.pkl and looks2.pkl (scratchpad cam) and /dev/shm/cams*.pkl; `t5.sh TAG PART pass` for both parts (4 to 6 minutes); `namecheck.py PART LOOKS WAYS`; `towns.sh TAG` (puts the plan in place and sets the towns round it); `spd3.py` old and new, `pieces.py OLD NEW` (which map pieces have another camera), delete those from map16, `modal_map.py map`; `kchk.py`; `scenes.sh DIR` (17 sheets, every scene) and LOOK at every country on every sheet, small ones first; then freeze, `top26.sh`, sheets of the finished clips, `filmspikes.py`, `send26.sh` with new file names.
- **Tools:** tools/scratch: namecheck.py (every still view, every country however small: missing, off the middle), views3.py and p3fades.py (Part 3), fades.py, calmness.py, newtop.py, p3stills.py. tools/scratch/cam holds the helpers that were only in the scratchpad (paths inside them point to that scratchpad: change S at the top): cands.py and onecost.py (what each place costs, after dump.sh PART 'NAME|1919'), where.py (where every name stands at a frame), one3.py (the same for Part 3), spd3.py, pieces.py, t5.sh, towns.sh, scenes.sh, top26.sh, send26.sh.
- **Open with the owner:** Part 3's captions (164); more small maps (288: a still with Paris, South Florida and Los Angeles is promised, nothing goes in without their yes); line style (269); caption E; Cairo's name in August 1929; the Nazi shades; Volyn and Podolye.

## STATE Dec 25 2026, 23:50 UTC
**New review copies of Parts 1 and 2 were sent at about 23:42 UTC** (six files, Part_1a_NEW_1 ... Part_2b_NEW; drawn with commit 553a3d78, frozen in the scratchpad as frozenN; clips in rev20, the map under them in map16). The owner had stopped their review because country names slid over the land (note 283); they can review now. Nothing is drawn again before their notes, except what they ask for.
- **The rule for country names:** a name stands on the land like a town's name. It goes out and comes in at the picture's edge with its land. It moves over the land as good as never. In a picture that stands still it is not at the edge of its land (275), nor close to the picture's edge, nor over a lake, a sea, a border (274) or a front line. It never hangs into the sea or over a neighbour while the map moves either, UNITED STATES not over New England. No land is long without its name where there is room (177).
- **Where:** landways.py (`way`, `calm`, `edge`, `offland`, `even`; values at its top: FADES, PULL, STILL, MILD, OKAY, AWAY, WETS), names_plan.py (towns round the names), part3_names.py (the same for Part 3; WETS there only for the big lands). Slides now: Part 1 2, Part 2 2 (each under 40 px, with a war's front), Part 3 0; before, over 400 and 164.
- **Measuring (tools/scratch):** calmness.py PART [FILE] [all] [plan] (slides, comings and goings inside the picture), p3calm.py (Part 3), offland.py (names off their own land), unsaid.py (room but no name), atedge.py and offmid.py (still pictures), whygone.py, newtop.py (pictures with the present code over the kept map). In the scratchpad's cam folder: final0.sh PART (whole names run), try3.sh "TAG=VALUES" (try-outs), rows.sh and vsheet.sh (sheets), top26.sh (draws all eleven clips' upper layer on Modal, about 7 minutes), send26.sh (the six files).
- **Also in the copies:** note 284, NAZI GERMANY in dark letters; captions B and D; Gander and Shannon not named; mountains under the last minute of Part 2.
- Part 3: names planned, code ready; its review copy still waits for the yes on its captions.
- Open with the owner as below, plus: Cairo's name in August 1929 stays or goes.

## STATE Dec 25 2026, 10:17 UTC ( the block of 10:15 below still holds for everything else)
Mountains under Part 3's map: the owner said yes, and they are in (note 282 in FILM_CORRECTIONS.md: relief.py, prep_relief.py, world.py). The elevation is in the scratchpad (atlas/world_shade, made in about two minutes by `python3 prep_relief.py`; needed also on Modal for the end of Part 2, `modal_map.py data` sends it).
Order for Part 3 now: names of Part 2 (both.sh) -> `python3 part3.py join` -> `python3 part3_names.py` -> prep_relief.py only if a camera changed -> stills -> film. Part 3's review copy still waits for the yes on its captions. Parts 1 and 2: nothing is drawn before the owner's review.

### STATE Dec 25 2026, 10:15 UTC (newest first)
- **The owner will review the Dec 25 copies later, at the computer. Nothing is rendered before that** (their words: "no point of re-rendering now"). Their first answers are notes 276 to 282 in FILM_CORRECTIONS.md: Gander and Shannon not named; caption A no (the old one stays), B yes for now, C no, D yes, E undecided (film stays "escape the city"); the political map of Part 3 looks bland to them, perhaps a hybrid with soft mountains: not decided.
- **The code is now ahead of the copies**: B, D and the two names out are in cues.py, names.py, names_plan.py; the names' plan was NOT run again. The copies they are watching were drawn with commit eddf331e. With the next round of fixes run the names (`both.sh`) before drawing.
- Still open with the owner: line way (269), caption E, whether Cairo keeps its name (1929), Part 3's captions, the hybrid map, the Nazi shades, Volyn and Podolye.

### STATE Dec 25 2026, 09:35 UTC
- **SENT to the owner, 09:30 UTC: new copies of Parts 1 and 2 for notes 274 and 275**, 60 fps, six files: Part_1a_Dec25_1_Alter_Rebbe, Part_1a_Dec25_2_Mitteler_Rebbe, Part_1b_Dec25_Tzemach_Tzedek_to_1929, Part_2a_Dec25_1_1929-1930, Part_2a_Dec25_2_1930-1940, Part_2b_Dec25_1940-1947 (scratchpad send_dec25; made by `tools/scratch/send25.sh` from rev19, and from rev18 for alter_rebbe, mitteler_rebbe, maharash). Code of these copies = the repo as committed after them (scratchpad frozenI); map map16. Their answer is awaited.
- **Names, added after 08:15**: RUSSIAN EMPIRE until March 1917, then RUSSIA until RED ARMY (the owner's decision of Dec 20, lost when the names were reworked, now back in countries.py and landways.py); Gander and Shannon named on the March 1947 flight only (`OFF`); landways.py `NUDGE` (ESTONIA, Dec 1939, moved by eye). At a join, the dot of somebody who stays behind goes small over 45 frames (film.py `s.small`).
- **Checks**, in tools/scratch: unnamed.py CODEDIR PART [SHARE] (every stretch in which a big land has no name; it asks the finished map, not the plan), changed.py OLD NEW (which 500-frame pieces look different under another plan: draw only those), ends.py (last frame of a clip against the first of the next), spots.py / strip.py / crops.py (frames of the finished clips on one sheet).
- **Order that must be kept**: names (`both.sh`) -> wait for `both.done` -> only then copy the code into a frozen folder -> `modal_map.py data`, `top`. The logs keep the words of the run before, so look at the file times of names_plan/part*.json. A clip that is already joined has no pieces left: to change one piece the whole clip is drawn again (2 to 6 minutes). modal_map.py asks again for a piece that hangs for 7 minutes.
- **Part 3's names measured again (`part3_names.py check`)**: 18 of 1988 name-seconds off the best place, looked at, nothing to change: ISRAEL stays on Israel itself in June 1967, not in the Sinai; UNITED STATES is off for the few seconds the camera flies from Los Angeles to New York (1970). Its review copy waits for the captions (note 164).
- **Waiting for the owner**: which line style (note 269; the copies use way 2); the five captions of Parts 1 and 2; Part 3's captions; the Nazi shades; Volyn and Podolye. Nothing gets a final render before they approve.

### STATE Dec 25 2026, 08:15 UTC
- **New copies of Parts 1 and 2 for notes 274 and 275**: names measured all through; being drawn (Modal, `tools/scratch/top23.sh`; code scratchpad frozenF, map map16, clips rev19; alter_rebbe, mitteler_rebbe and maharash are final in rev18). Then: lengths, `tools/joins.py`, `filmspikes.py`, joined (`send17.sh` pattern) and sent, each file under 400 MiB.
- **Names, the last pieces**: names_plan.py `OFF` (a town not on the map in a range of frames: Vichy before 1940, Gander and Shannon before the 1947 flight), `HAND` (a label's side set by hand: Vichy under its dot); names.py `THERE` (stops too short to count as "here", named all the same); landways.py `SIDE` (FRANCE beside Vichy, 1940). Whole order: `both.sh` (both parts) or `onetwo.sh` (Part 2 alone); logs lwPART, npPART, chkPART, jumpPART in scratchpad cam.
- **New measuring**, all in tools/scratch: overlap.py PART (every moment two names touch), firstseen.py PART (every town, when it first shows and how long), flowjump.py FLOW.pkl (how far any front goes in 3 frames), ringsheet.py (who stands where, a plain sketch), drawn.py (frames drawn afresh, map and all, before Modal draws them), filmspikes.py CODEDIR DIR CLIP (what changes in one frame of the finished clip).
- **The Civil War's fronts** (warflow.py): `STEP`: no side's land grows by more than 20 km a look, and only from its own edge; before, 80 looks jumped over 30 km. civil.py `snap`: until spring 1918 the fronts by Galicia and Bessarabia lie on the rivers they really lay on (Zbruch, Dniester), no double line; the last Russian strip in Galicia goes over June and July 1917. After a change of the war: `kchk.py`, `warflow.py rashab` ALONE (memory), `warnames.py`, then the names.

### STATE Dec 25 2026, 05:35 UTC
- **Notes 274 and 275**: the ways of all country names are done for all three parts; last run of Parts 1 and 2 (names never over a town's name; SOVIET UNION October 1939) at 05:26 UTC. After it: `tools/scratch/two.sh PART...` reads chkPART.txt and jumpPART.txt (scratchpad cam), commit, a fresh copy of the code (scratchpad frozenD), `top21.sh` (Modal: names, dots, lines, captions over map15 -> rev18), a look at the finished clips, joined and sent as new copies of Parts 1 and 2.
- Findings: FILM_CORRECTIONS.md, the two paragraphs after 275.

### STATE Dec 25 2026, 04:10 UTC
- **Notes 274 and 275 (top priority, in work)**: country names were not in the middle of the land one sees. Promised to the owner: every name in the middle of what can be seen of its land, at every moment; it shifts only while the camera moves; every name in the whole film measured; new copies of Parts 1 and 2 after that.
- **How country names work now**: `landways.py PART` finds each country's way through the whole part (own land as drawn, minus lakes, fronts, armies; round towns, captions, date, his way) -> names_plan/ways{PART}.npz; `names_plan.py` then sets the towns; `landways.py PART check` measures every name at every look. All of it: `tools/scratch/ways.sh PART ROUNDS`. The places in countries.py now only say which land a name belongs to. Part 3 the same with `part3_names.py [check]` -> names_plan/part3.npz.
- **The map itself is unchanged** (map15): after the names only `modal_map.py data` and `top` are needed.
- Looking: `tools/scratch/nsheet.py CODEDIR MAPDIR PREFIX STEP CLIP...` (Parts 1, 2), `tools/scratch/p3sheet.py CODEDIR PREFIX FROM TO STEP` (Part 3).

### STATE Dec 25 2026, 03:05 UTC
- **SENT to the owner, 03:00 UTC**: new copies of Parts 1 and 2, 60 fps, six files, in order: Part_1a_new_1_Alter_Rebbe, Part_1a_new_2_Mitteler_Rebbe, Part_1b_new_Tzemach_Tzedek_to_1929, Part_2a_new_1_1929-1930, Part_2a_new_2_1930-1940, Part_2b_new_1940-1947 (scratchpad send_new; made of rev17/CLIP.mp4 by stream copy). A file may be at most **400 MiB** to be delivered. Their answer is awaited; the questions are below.
- **LATVIA** has its own place in Part 1 (countries.py PART1), another in Part 2. Code of the sent copies: the present one (frozen19).
- **Next**: Part 3 looked through for the same faults (names, lines, one-frame changes); its review copy only once the captions have their yes.

### STATE Dec 25 2026, 02:35 UTC
- **Where it stands**: the whole map of Parts 1 and 2 is drawn (map15 in the scratchpad, 188 pieces). Every sheet of all 11 finished clips was looked at, faults fixed, and the names, dots, lines and captions are drawn once more over the kept map (rev17, code frozen17), on Modal: `modal_map.py top CODEDIR MAPDIR OUTDIR CLIP...` (all 11 clips in about 8 minutes; no more than four clips at a time, else the machine here runs out of memory). Then: checks, join, send Parts 1 and 2.
- **Dates (note 201)**: film.py days(): before a histalkus every day is counted, no month or year flashes right before a full date. tools/scratch/dates2.py lists every date shown, with its length.
- **Lines**: the Rebbe's line Berlin-Riga stays until he is back in Berlin (it vanished in one frame, November 1928 and January 1929).
- **Names**: names.py SET = sides given by hand (now truly kept, before the search undid them); tools/scratch/online.py PART lists every town whose name lies on a journey's line and which sides are free; whynot.py shows what stands in a name's way.
- **Germany 1933**: the colour turns together with the name NAZI GERMANY (film.py hue, inked). 1939: the arm toward Lemberg slower (fronts.py). The Nile's arms join (prep.py).
- **Waiting for the owner**: which of the three ways the lines go (Lines_three_ways.mp4; built with way 2), Civil_War_2.mp4, the five captions (187, 205, 225, 226, 254), the shades of Nazi colour, Part 3's captions, Volyn and Podolye as regions, the hidden shuls and chadorim of the Soviet years.

### STATE Dec 25 2026, 01:10 UTC
- **Going on now**: the look-through of Parts 1 and 2 before new copies are sent. Every 100th frame of every piece was looked at (tools/scratch/qsheet.py); the faults found are fixed as below; then: names planned, code frozen, the WHOLE map drawn again on Modal (new shade, new pace), layers.py top for all 11 clips, the moving video watched, Parts 1 and 2 sent as single 60 fps files.
- **Map**: shade.py takes today's open-pit mines and the height data's bad points out (mines.py finds them -> mines.json); lakes no longer pop when the map changes its level (atlas.py).
- **Civil War pace**: civil_pace.json from tools/scratch/repace.py (land moves at most about 420 px/s): rashab is 10320 frames, frierdiker_rebbe 10613. mapfronts.py measures it on the drawn map.
- **Country names**: countries.py AGAIN = a big country's name a second time for a close view its own place is outside of (Peterburg, the south, the Ottoman border 1777, Leningrad); names_plan.py lands() never lets the two be up together. OTTOMAN EMPIRE, SOVIET UNION, (NAZI) GERMANY, FINLAND, ESTONIA have places that fall inside the long views.
- **Town names**: a town a caption speaks of has its name while the caption is up (s.said); names keep off rivers and borders (tools/names_lines.py -> names_plan/lines.json); the small places of Eretz Yisroel only close up (town_years.py NEAR).
- **Checks**: kchk.py, captowns.py, bigmiss.py, nonames.py (long views with no country named), twoplaces.py, short.py, hop.py, camjerk2.py, joins.py, offdot.py.

### STATE Dec 24 2026, 23:35 UTC (newest first)
- **Notes 268-273** (FILM_CORRECTIONS.md). 273: the caption about the Ukrainians is OUT; no new wording goes in, not even into a review copy, before the owner has read it and said yes. The five other proposed wordings (187, 205, 225, 226, 254) are not in the film.
- **Civil War** reworked for 270-272: a line round every side (also against the old Russia of 1917, and in Crimea; 3.6 px), the winter 1917-18 has 900 frames instead of 620 (warflow.py pace), the south falls January-March as it did, no yellow south of the Azov, WHITE ARMY / UKRAINIAN NATIONALISTS drift with their land (warnames.py -> war_names.json; run after warflow.py, before names_plan.py). rashab is 9993 frames now.
- **Names**: none is up for less than 4 s (IN_ = 40 looks; 36 of them flashed for 1.5 s before), coming or going in a still picture costs 60, but a country's name comes at the very day the land changes hands for next to nothing (s.ev). film.py HAND: views moved by hand (the wedding in Warsaw; Lubavitch 1829-1897).
- **Note 269 OPEN**: three ways of the lines sent (Trieste-Paris). They have not answered; their last words ("keep the bumpy shape of the roads, but do it more smoothly") are way 2, so the next copies are drawn with it (flow.py WAYS default 'mid'; 'curve' = 3, 'real' = 1). If they choose another: change the default and go through the order below.
- **Civil_War_2.mp4** sent 23:41 (no answer yet).
- **The order after a change of the lines, camera or timing** (all in work/video/atlas; about 15 minutes): kchk.py; if a key fails `python3 warflow.py CLIP 3` (both war clips) and `warnames.py`; `names_plan.py` with NOROOM=1 for both parts; `tools/room.py` by clip -> room.json; `names_plan.py` again for both; `modal_map.py data`; a copy of the code folder (frozenN); `modal_map.py map frozenN $S/map CLIPS`; then `layers.py top`. Checks: tools/joins.py, tools/offdot.py, tools/scratch/camjerk2.py, short.py, hop.py, STILL lines in names_tell1/2.txt.
- **Part 3**: part3_names.py plans the countries' names of the whole part (names_plan/part3.json); run again after any change of captions, camera or timing.
- After any change of the camera or timing: `bash $S/cam/names.sh` whole (plan, room, plan).

### STATE BEFORE Dec 24 2026, 21:45 UTC (newest; read first)
- **The owner's review of Parts 1 and 2 is finished** (notes 165-265), then 266 (Nazi colour) and 267 (Volyn, Podolye). Every note is in work/video/design/journey/FILM_CORRECTIONS.md: the only authority. A note is an example: the same fault is looked for everywhere in all three parts. No new copy is sent before the moving video has been watched from end to end.
- **Sent**: the 1929 ride through Europe (no answer yet), two stills of the lighter Nazi shades (asked: good, or still too dark?). **Next to send, alone**: the Civil War (rashab 5950-9673 + frierdiker_rebbe 0-2330; scratchpad cam/war1.mp4 and war2.mp4, joined); say in the caption that the name GERMAN AND AUSTRIAN ARMIES is new.
- **Waiting for the owner**: five captions (notes 187, 205, 225/226 twice, 254; wording under those notes), Part 3's captions (note 164), the Soviet red, the hidden shuls and chadorim, the Nazi shades.
- **How a change is taken through**: change of camera, timing or lines -> `tools/scratch/names.sh quick` (both parts' names planned again, about 4 minutes; `full` after the last change) -> `warflow.py rashab 3` / `warflow.py frierdiker_rebbe 3` if film.py says the dates have changed -> stills (`tools/scratch/stills.py OUT.jpg CLIP FRAME...`) or a moving stretch (`tools/scratch/ride.py CLIP FROM TO OUT.mp4 3`, 60 fps).
- **Done and coded**: names never blink (names_plan.py walk(): away at least 4.5 s, there at least 1.5 s), one place and one side each; camera.py (no jerks), cues.py ONE_VIEW (a needless nearing taken out); flow.py (curves, a ride back lies on the ride there); fronts of 1812, 1915, 1939, 1940 and the Civil War each as one moving line; colours; Nile and delta; Part 3's finer map comes in softly (part3.py details()).
- **Still to do**: watch everything in the moving video (list in FILM_CORRECTIONS.md and in the task list), draw all map pieces again on Modal (layers.py map; the data folder has new files), new copies of Parts 1 and 2 as single files, then Part 3's captions and a new Part 3 copy.
- Owner's rules for messages and captions, and the security rules: sections below; nothing of theirs (videos, photos of the screen) goes into this public repo.

### NEXT SESSION, Dec 21 (read first; a NEW machine on another account)
**Rebuild the work folder (WORK = any folder; scratchpad recommended):**
1. `pip install shapely pyproj numpy scipy pillow opencv-python-headless pyshp`; `git lfs fetch https://github.com/yechezkelbinstok-dev/shluchim`
   then `git lfs checkout` (LFS objects live with shluchim, NOT shetachim).
2. `bash work/video/design/journey/setup_workdir.sh WORK`; in WORK/design: `tar xf <repo>/work/video/design/journey/built/maps_1745_1813.tar -C out`,
   `tar xf .../built/workdir_regen.tar -C WORK` (w1813 map, zones, film.json, land.json), and `tar xf .../built/workdir_regen2.tar`
   (Dec 21: design/ = g1947 world canvas + g1947_world.json + world_dots.json + zones1940_d + lakes/rivers/states jsons; extra/ =
   DeepStateMap snapshots dsm/ and tint_all.json): extract it in WORK and move design/* into WORK/design.
3. Water masks: for every out/*_wateralpha.png without *_water.png, write its alpha channel as *_water.png (exact; see Dec 20).
4. Edit the hard-coded paths: chain.sh (S=...), planclip2.sh / buildchain2.sh (W=...) point at /tmp/claude-0/s/744041121381/...;
   change them to the new WORK. Push only to https://github.com/yechezkelbinstok-dev/shluchim (chain.sh does it by address;
   the checkout's origin keeps getting reset to shetachim, which has no LFS objects and refuses pushes).
5. Building a piece: in WORK/design `python3 -I journey.py PIECE` (copy the repo's journey.py/html/journeys/*.py and
   journeys/names/*.json in first, as planclip2.sh does). Checks: `CLIP=PIECE node drawcheck.js`, `node whys_all.js`.

**Where things stand (Dec 21, ~01:00):** ALL name plans done and pushed for Part 1 (alter..frierdiker) and Part 2 (rr1930,
poland, france, chicago, paris). World clip (Part 3) builds (346.8 s) after paris. NOTHING rendered yet.
- Owner's latest decisions: captions "histalkus of ..." for all EXCEPT the Mitteler Rebbe's ("on the way back, the Mitteler
  Rebbe is nistalek in Niezhin"); RUSSIAN EMPIRE to 15 Mar 1917 then RUSSIA to 30 Dec 1922 (then SOVIET UNION); Bychov
  carry-fade in tzemach: owner doesn't care (left as is); OTTOMAN at Mohilev and ROMANIA in rashab stay unnamed.
- RENDER: LOCAL here or on a NEW Modal account the owner is making (key: owner may paste it in chat; never print/commit it;
  put it only in ~/.modal.toml or env; owner sets a spend limit first; delete the token after rendering). Old Modal account
  (yechezkelbinstok-dev) was abused via a token leaked in this public repo: refunded $130; owner told to stop modal-fleet-kb.
- **To do before rendering Part 1** (owner approved rendering once done): rebuild alter_rebbe, mitteler_rebbe, tzemach_tzedek,
  maharash with the new captions and check (whys_all: no planned stretch refused; drawcheck: only the event fades). Then
  render Part 1 (render_journey.js per piece; join as before) and push the videos (LFS) to shluchim.
- Part 2 before rendering: checks (invasion camera, Riga, SPAIN by the Serpa Pinto, BRITISH MANDATE fit); france's
  UNITED STATES 80-87 s refused by the page (left: france's end carries into chicago).
- Part 3: world drawcheck shows 58 zoom-based group name fades (55.5 s, 124.4 s): owner to decide (keep zmin fades, or all
  names at a smaller size); stills.
- Owner asked about Russian Civil War shifting borders (1917-22, end of rashab / start of frierdiker). Found so far: CShapes
  (recognised states only, day dates: outer border only); Cliopatria in data/ (yearly: Russian Republic, Russian State
  (Kolchak), UPR 1919, Caucasus); an ArcGIS Online item "Russian Revolution and Civil War 1917-1922" (snapshot layers, e.g.
  Bolshevik control Oct 1919); mapsofhistory.com "Russian Revolution" atlas (monthly; data/licence unknown); militera.org
  scans. Owner believes a day-by-day dataset must exist: search properly (academic GIS, Russian sources) before building.
- Owner rules (hard): never restart a running pipeline; never lose work (push everything); short plain messages; no
  render without the owner's go; no tokens in the repo.

### STATE Dec 20, night
- Name runs DONE for all 11 pieces (Part 1 + Part 2, pushed). alter_rebbe got 2 extra passes (pass4 log in journeys/names):
  the page had left POLAND–LITHUANIA off 0-110 s (a clash with Vitebsk) and RUSSIAN EMPIRE 0-266 s (2 frames by Peterburg).
  Every planned stretch is now shown by the page (whys_all) except france's UNITED STATES 80-87 s (left: france's end carries
  into chicago). Drawcheck: no pops except events on their day (T'chum 1791 / 1915, POLAND–LITHUANIA 1795, SOVIET UNION 1922,
  NAZI GERMANY 1933, NAZI-OCCUPIED POLAND 1939, VICHY/NAZI-OCCUPIED FRANCE 1940) and tzemach's Bychov carry-fade 0.7-1.75 s
  (under a caption at 24 s, so the page drops it for the scene and lets it go with mitteler's line).
- Page (journey.html): planned names run on until wholly off at a window's edge (no edge fades); may brush another name for
  <= 0.2 s. zones1940_d regenerated (france needed it: `zones_dated.py 1940`).
- World clip BUILT (346.8 s, 3852 dots). Its drawcheck: 58 name fades, mostly zoom-based group fades at 55.5 s and 124.4 s
  (names shown only from the zoom they fit): a design question for the owner.
- Gaps left in alter: POLAND–LITHUANIA between its stretches (12.9-28.4, 43-53, 80-85, 94-101, 111-122, 139-153 s), AUSTRIA
  62-67 s, RUSSIAN EMPIRE 266-282 s; OTTOMAN (owner: leave), ROMANIA in rashab (sliver).

### STATE Dec 20, evening
- **Renders: LOCAL only, never Modal** (the owner, Dec 20; the Modal token leaked from this public repo and was abused).
  Never store any token in the repo. No render until the owner says so.
- **Never restart the name chain** (owner, furious, Dec 20). Changes go straight into the repo files: pieces the chain has not
  reached pick them up (planclip2.sh copies the piece and journey.py/html at each piece's start); pieces already done are rerun
  alone at the end. Chain: `setsid nohup bash journey/chain.sh alter_rebbe ... paris` (11 pieces, ~4-5 h); a failed build
  stops that piece and is not pushed (planclip2.sh); logs $S/pc_CLIP.log.
- Planner (nameplan2.py) now: state() incremental; finer spots where a name is left off (2nd round); hand-overs across camera
  moves (both off, or slide past at opposite edges <= 0.5 s), glides ('moves') when neither works, in time order; START from
  the previous piece's glide end; off-picture with 30 px margin; centre() cached per frame.
- Owner decisions Dec 20: OTTOMAN EMPIRE stays unnamed at Mohilev (no camera change); ROMANIA in rashab unnamed (sliver);
  Moscow (not Moskva), Breslov, Mezhibuzh kept, Ostroh kept (Chabad.org spelling), Posen in alter_rebbe only (rename);
  caption "The Alter Rebbe is born in Liozna ..."; T'chum name glides to its 1794 spot.
- CHABAD_TOWNS in journey.py (researched on Chabadpedia): Nevel (from 1777 in alter, owner OK), Shklov, Polotzk, Dokshitz,
  Yanovitch, Disna, Bychov, Dubrovna, Zhlobin, Kremenchug, Shchedrin, Rudnia, Klimovitch, Horodishtch, Rakshik, Malachovka;
  rank 2, style ST.chabad (500 26.5px, a touch over plain towns; plain towns unchanged); no end dates (1941); start dates
  moved off the picture where needed. No offshoot courts (Kopust, Rechitza, Bobruisk-Kopust).
- Part 3 rebuilt: g1947 canvas, $S/worldsets (148 + 6 Ukraine days from DeepStateMap $S/dsm), tint_all.py (recipe now saved),
  world_borders.py (257 pieces, 158 names), world_dots (3852). The world clip builds after paris (it carries from paris).
- Still open: alter gaps (POLAND–LITHUANIA 110-124 s, 138-155 s; RUSSIAN EMPIRE 266-282 s; AUSTRIA 62-67 s); stills vs the
  old renders (fetch with `git lfs fetch https://github.com/yechezkelbinstok-dev/shluchim`); checks list; nistalek question.

### STATE Dec 20 (new machine)
- The old machine's disk was lost. Rebuilt: setup_workdir.sh + built/maps_1745_1813.tar + built/workdir_regen.tar (pip installs
  listed in section Building). WORK = /tmp/claude-0/s/744041121381/scratchpad/jw (one build folder, design/).
- Name runs: `bash journey/chain.sh PIECES...` (planclip2.sh per piece, pushes journeys/names/CLIP.json + log_CLIP.txt when done).
  Started Dec 20: Part 1 (alter..frierdiker) and Part 2 (rr1930, poland, france, chicago, paris). Done and pushed so far:
  alter_rebbe, mitteler_rebbe, rr1930. Known gaps: OTTOMAN EMPIRE at the Mohilev scene (no spot), mitteler_rebbe last view
  52-73 s (RUSSIAN EMPIRE), SWITZERLAND in rr1930. Next: stills of each piece vs the old renders, fix gaps, render Part 1.
- Not rebuilt yet: the Part 3 world map (world_sets.py + ukraine_sets.py with DeepStateMap history + world_borders.py; needs
  tint_all.json, the old pieces' TINT dicts merged); the Modal login for renders (gone with the old machine).

### STATE Dec 19 night (read first)
- Name pipeline: $S/jw/planclip2.sh CLIP (build, dumpdraw, plan, build, whys_all, plan again, buildchain2, namegaps).
  nameplan2.py now: camera turn (rot) in all mapping; PAD 7.5; hand-over = one spot leaves (off for its fade) while the next
  comes (off for its fade), never both on; exact frame windows ('showf' + 'nf'); small last-resort size; per-name 'end':'none'.
  Part 1 pass 1 done (alter..maharash ok, gaps: Ottoman at the Mohilev scene, mitteler last view, tzemach Peterburg); pass 2
  queued ($S/jw/chain_again.sh, logs of pass 1 in $S/pass1). Part 2 chain ($S/jw/chain_p2.sh: rr1930, poland, france,
  chicago, paris; configs journeys/names/cfg/*.json, generated by namecfg.py and hand-fixed: no CANADA, NAZI GERMANY 1933).
- Done Dec 19 night: 1915 Russian-held corner of Galicia (fills_add 'Held by Russia' clipped to Austria, per-name clip_to);
  period lines for the 1929-39 European rides (rr1930 BRENNER/EGER/LEHRTE/Bremen, poland NORD/POSEN); poland camera wide before
  the invasion; Riga years shorter; Ottoman-border caption hold 8.0; mohclose quicker (0.8, 2.0); Ukraine de facto sets
  (work/video/design/ukraine_sets.py, DeepStateMap history in $S/dsm, sets in $S/worldsets, backup $S/worldsets_bak_cshapes;
  world_borders.py rerun: 257 pieces); ISRAEL/BRITISH MANDATE named over the sea at ZEY 1.35; heb_sunset in rr1930, france.
- Still to do: render Part 1 after pass 2 + stills; Part 2 after its chain + stills (and a 2nd pass after Part 1's end
  changes); world piece build + checks; Chassidishe spellings (ask the owner on unsure names); Tomchei Tmimim branches; sizing.
- Tomchei Tmimim branches (backlog, after renders): sources chabadpedia.com/Tomchei_Temimim_Lubavitch (Lubavitch 15 Elul 5657;
  left 5678 by Orel, Kremenchug to Rostov), branch pages Yeshivas_Tomchei_Temimim_Shchedrin (from 1909), Zembin, Batum (Georgia),
  770 Brooklyn (1940); scraped copies in $S/tt. Plan: small dots by founding year, no names, low-key (owner Dec 19).
- Open question to the owner: "is nistalek" for all, or "histalkus of" with only the Mitteler Rebbe's wording fixed.

### COUNTRY NAMES OVERHAUL (Dec 19, the owner: "You really need a name label systemic overhaul"; "make Poland Lithuania work")
- journey/nameplan2.py plans EVERY country name of a piece at once: spots in the middle of the country's part on the picture,
  inside it (letters' line, at each frame's zoom), clear of drawn names, route, date and standing captions; never cut off still;
  hand-overs between spots ONLY while both are off the picture (no fades/pops); smaller (21px) and two-line forms
  (POLAND–\nLITHUANIA, RUSSIAN\nEMPIRE...) where the full name does not fit. Config per piece: journeys/names/cfg/CLIP.json
  (names, fills, from/until, two-line form, min share of picture). Output journeys/names/CLIP.json, read by journey.py
  with_names() (replaces the piece's own labels_add for those names, hides the map's own); each entry carries 'show' windows =
  the only stretches journey.html may name it in (L.wins).
- Pipeline: bash $S/jw/planclip.sh CLIP (build, dumpdraw, plan, buildchain2, dumpdraw, namegaps). Pieces in order
  (the start of each follows the end of the one before: 'prev' in the config). Part 1 run Dec 19: alter_rebbe first, then
  $S/jw/chain_rest.sh for mitteler..frierdiker (logs $S/pc_CLIP.log).
- Alter Rebbe first result: POLAND–LITHUANIA 130 of 162 s named (was ~96), RUSSIAN EMPIRE 247/339. Mohilev views lowered so
  the OTTOMAN EMPIRE fits over Moldavia (owner asked). Next: the same configs for part 2 and part 3 pieces.


- **This round only (owner, Dec 19; not a standing rule):** the owner allowed rendering each part once all of that part's
  backlog is fixed (part 1, then 2, then 3), so something is done if usage runs out. Otherwise:
  **NOTHING IS TO BE RENDERED until the owner says so** (owner, Dec 19: "DON'T RENDER ANYTHING TILL I FUCKING SAY").
  Builds, checks and stills are fine. When rendering resumes: the film is **three videos** now (owner: "from now on yud
  shevat to today is the third video"): part 1 alter_rebbe..frierdiker_rebbe, part 2 rr1930..up to Yud Shevat 5710, part 3
  Yud Shevat 5710 to today (cut the world piece at the Yud Shevat caption, 1950-01-28T08:00).
- **Done Dec 19 (committed, built, not rendered):** Hitler ימ״ש in the caption (poland); the 1940 crossing: flight Riga to
  Stockholm, train to Göteborg, ship Göteborg-Bergen-New York through the water (veyadata routes.txt; tools
  $S/tools/seascan.py and searoute.py: points of a ship line on land; least-cost water path), caption now "He flies from Riga
  to Sweden, and sails from there for New York" (owner: just say Sweden); the Morocco shluchim as dots, no lines (others
  'grow'); Reb Mendel Horodoker (not Menachem Mendel of Vitebsk) in every caption; POLAND–LITHUANIA shows in every wide view
  of alter_rebbe in the current build (the v3 video was older).
- **The world piece (task in progress):** `journeys/world.py` replaces nesius..today with ONE clip on g1947, the whole world:
  captions/spans/dates read from the twelve old pieces; camera harbor0 → nyout → atl (America to Eretz Yisroel, 0.67) →
  world (0.2396) from 1953 → usa (1969) → world → ey (1975-76) → world → usa (2016) → world.
  - `work/video/design/world_borders.py SETS NE_ADMIN1 FONT TINTS` (run in WORK/design): out/g1947.json 'events' (242
    pieces), 'bpool'/'bver' (55 versions), 'states' (US); out/g1947_world.json 'tint' + 'labels' (each name the biggest size
    that fits inside its country at the world zoom, else at 0.67 (zmin), else over its own sea (UK, Ireland, Japan, Cuba,
    Morocco), else closer; NAMES_ONLY=1 redoes only the names). Inputs: $S/worldsets (148 CShapes day sets),
    .cache/ne_10m_admin_1_states_provinces.geojson, fonts/plex/...SD2FlzAA.ttf (Plex Sans Medium), $S/tint_all.json (the
    old pieces' TINT dicts merged).
  - `journey/world_dots.py REPO out/world_dots.json`: 3,852 spots, each from its first center's day; high/medium years as
    they are, low as they are (low before 1940 outside Eretz Yisroel = no year), no year → drawn from its shetach's (else
    country's) dated years, >= 1940 and >= its country's first dated year, <= 'by'/'listed'. Meknes 1950-05-01 and
    Casablanca 1951-02-04 fixed to the captions; no Morocco dot before 1950-05-01.
  - journey.py/html: 'dots' (C.dots [x, y, f0], grow 18 frames, r 2.2-4.6 px by zoom, blue #2d5f8a with a light ring),
    'states_style' [alpha, width], labels_add's 7th item {size, ls, zmin} (L.fit style).
  - g1947 base: the Dec 17 build stopped at one missing DEM tile (5_29_8, fetched Dec 19); `base.py g1947` + wateralpha.
  - Next: build world (`python3 -I journey.py world` in WORK/design), drawcheck, stills every few seconds and at every
    caption; check names, dots, borders (Ukraine de facto after 2019 still to add: see the plan below); then show the owner
    stills (no render).
- **Owner's Dec 19 review list (sent to the owner for confirmation; done = in the build, nothing rendered):** done: POLAND–LITHUANIA
  in alter_rebbe; Reb Mendel Horodoker; turn-back "At the Ottoman border, Reb Mendel Horodoker and Reb Avraham Kalisker send him
  back..." + OTTOMAN EMPIRE label; Peterburg captions shorter/quicker; release caption without "wherever he wishes"; Lubavitch
  without date; no "maamarim in town after town"; Shklov/Homel passed through 1827; "is nistalek" (Gimmel Tammuz and Rebbetzin
  Chaya Mushka left as histalkus: asked); asifa "house arrest 22 times", trip at plain pace; no "at 48", no Avrutch; T'chum ends
  1 Jan 1915 (rashab); 1915 holes fixed (journey.html zmask 'outside', 'own' under the held areas); Rostov move one shot
  ('move' view); Kostroma and Riga trips start with their captions; Riga line once; 1924 names (POLAND, LATVIA, GERMANY,
  CZECHOSLOVAKIA, SWEDEN); journey.py auto_tint (every country coloured, no neighbours alike; 'tint_same' for German/Italian
  states in rashab and frierdiker_rebbe). To do: the Rebbe's own moves 1909-1929 (task: from Yekaterinoslav; Warsaw wedding);
  names in other views of part 1; the stopped rr1930 notes (Brindisi, Riga freeze/flash, POLAND); the world piece checks.
- **Later Dec 19 (owner):** turn-back caption back to "...tell him not to continue, but to go back and lead the chassidim in
  Russia" (with both names and "At the Ottoman border"); asifa caption keeps "each time held a few days and let go"; T'chum back
  to 19 Aug 1915; "is nistalek" for the Rebbeim (Gimmel Tammuz and Chof-Beis Shevat left as "histalkus of"; owner asked why all
  were changed: asked whether to keep, no answer yet); the state of Israel named ISRAEL on the world map (owner: "You can use
  Israel for modern day Israel"; 1947-48 Mandate still ERETZ YISROEL); Brindisi unnamed in rr1930 ('unlabelled').
  ISRAEL/ERETZ YISROEL's sea-room placement in world_borders.py (SEA_N) did not take for ERETZ YISROEL (fit only from zoom
  5.3): check $S/wb8.log for ISRAEL; if it still fails, debug fit_scale with own= (room polygon validity, the search radius RX).
  Owner at ~87% usage: small jobs first. Still to do (owner's list): the Rebbe's own movements 1909-1929 (research veyadata);
  names in every part 1 view; rr1930 Riga freeze 1930-33 + the flash by the date + POLAND at the top (label_xy (21.4, 53.08),
  kept for poland.py's line of 1933); world piece checks (town_win, ey zoom 1.4, Ukraine de facto after 2019) and stills of
  every change (1915 holes, Rostov move, Kostroma/Riga timing, 1924 names, colours).
- **Backlog (owner, Dec 19):** "continuously show the tomchei tmimim branches branching out but not to do it in a way that
  makes it like the main thing over the Rebbeim": research the branches and their founding years (1897 Lubavitch on), then
  propose a low-key look (small marks) before building.
- **Owner, Dec 19, on the Oct 1915 view (Galicia circled, "Da fuck is goin on here"):** three things mix there: Austria-Hungary's
  own Galicia (light khaki), the Russian Poland land Austria took in 1915 (darker, hatched khaki, Lublin), and the strip of east
  Galicia Russia still held (green, 'Held by Russia', by Tarnopol), plus the 1815 map's old Kingdom of Poland line. Done: GALICIA's
  name hidden in rashab. Proposed, waiting for the owner: drop the old 1815 lines inside the held areas, make the two khakis
  clearly different (own land plain, held land hatched), keep or drop the Russian-held strip.
- **Owner, Dec 19 (late):** the Mandate is BRITISH MANDATE on every map (labels.py w1929il, w1929me, w1929il2, m1950 relabelled in
  the work folder; the world map 1947-48 too), then ISRAEL from 14 May 1948; captions keep "Eretz Yisroel". Rebuild the 1929-47
  pieces and check the longer name fits. The 1915 fix the owner stopped (red: 'Held by Russia' drawn over Russia itself and cut at
  the w1915 map's edge; pink: the Austrian-held area overlapping Galicia because the w1915 border differs from w1813's): plan was
  to clip fills_add to the base map's Russian land ('clip_to') and drop 'Held by Russia'. APPROVED by the owner: do it first next session, with the Galicia cleanup (own land plain, held land hatched, no 1815 lines inside).
- **Still open from the owner's Dec 19 notes (stopped mid-way, offer once):** Brindisi named in 1929 (not needed), the Riga
  freeze 1930-33 and something flashing by the date, POLAND placed at the top in rr1930.

- **FIRST AFTER THE RESET (owner insists):** the w1813 map's borders stay as 1815 from 1815 to 1914 in the west: Germany's and
  Italy's states (unified 1866-71) still have their old lines in rashab and frierdiker_rebbe; the 1915 war shot shows the old
  Kingdom of Poland/Galicia line inside the occupied land. Add the 1866-1871 (and any other 1815-1914) changes as dated events
  from the historical data (dated_borders/dated_clio machinery), then the approved 1915 Galicia fix.

- **Owner, Dec 19: routes on period roads and rails EVERYWHERE possible** ("all possible places you can use accurate to the
  time roads and stuff u do it"): research historical rail/road networks by year and re-route. **Train routes.** Every train trip is routed on Natural Earth's railways (today's lines), not the railways
  of the year; the owner asked. To do: check each train route against the network of its year (and use historical rail
  data where it exists). Wagon trips in the Russian Empire use the 1820s GARE atlas (historical); 1812/mit partly today's
  main roads where the atlas has none; Eretz Yisroel 1929 the 1933 motor map; ships drawn water routes. The owner is in
  EST (not Pacific).

- **Part 2 backlog (owner, Dec 19, while watching part 2):** (a) DONE in code: Germany's war colour and NAZI GERMANY from
  30 Jan 1933 (poland.py tint_at, labels_until), not suddenly on the eve of the war; (b) TO DO: the camera wide when the
  Nazis invade (1 Sep 1939, poland.py), not zoomed in on Otvotsk/Warsaw; the move to Warsaw inside the wide shot.
- **The Rebbe's movements (research so far, Chabad.org timeline):** Yekaterinoslav to 1927 (Tishrei 5688 there); 1923 a trip
  to Rostov to meet the Frierdiker Rebbe; after Sukkos 5688 with his mother to Kursk and Leningrad; to Riga (veyadata: five
  days after the Frierdiker Rebbe, 25-26 Oct 1927); before Pesach 1928 to Berlin; wedding 14 Kislev 5689 (27 Nov 1928) in
  Warsaw; Shevat 1929 back to Berlin with the Rebbetzin. To build in frierdiker_rebbe 'others' with short captions (no second
  line drawn on the Frierdiker Rebbe's Riga line).

- **Country names everywhere (owner, Dec 19: "the country name placing has just been sooooooo goddamn sloppy like Spain is
  shit for example by the serpa pinto thingy"):** go through every piece of every part: each name in the middle of the part of
  its country on the picture, fitting inside (size as world_borders.py's fit rule), never cut off, never over a neighbour.
  France 1941 (SPAIN by the Serpa Pinto, Lisbon) is one example.
- France 1940 caption DONE: "As the Nazis close in on Paris, the Rebbe and Rebbetzin escape the city" (no train, no Vichy).

## 1. The basics

- **The project:** the owner's Chabad shetachim map (the live site, `web/`, data in `data/`) and, the current work,
  **a film of the Rebbeim's journeys**: one continuous map animation, the Alter Rebbe through the Frierdiker Rebbe.
- **Repo:** `yechezkelbinstok-dev/shluchim`. The cloud environment sometimes resets `origin` to `.../shetachim`; before
  pushing: `git remote set-url origin https://github.com/yechezkelbinstok-dev/shluchim`.
- **Branches:** the newest work is on `ccr-af8db310-68mmhz` (the last session's branch; it merged
  `claude/bold-albattani-aqfnj9`, the live site's branch, in first). Start from it. The owner switches between two
  Claude accounts when usage runs out, so always commit and push before stopping, and update this file.
- **Videos** (`*.mp4` under `work/video/design/journey/`) and `work/video/design/journey/built/*.tar` are Git LFS.
- Commit messages: no model names.

## 2. How to talk to the owner

- Short, plain, phone-friendly messages. No tables. Never state a guess as a fact: say what is checked and what isn't.
- They/them for the owner. "Eretz Yisroel" in full. Old Russian city names (Kiev, Kharkov). Chassidishe spellings
  (Liozna, Lubavitch, Niezhin, Haditch), not over-applied.
- Don't make visual changes without showing stills first. Look at your own stills/frames at full size before sending
  anything; the owner catches every flaw and is angry at repeated sloppiness.
- Don't do more than asked (adding things nobody asked for has made the owner furious: the Mitteler Rebbe's travels).
- Research: WebSearch/WebFetch first; Firecrawl (paid) only when a page is blocked. Don't use anash.org,
  web.archive.org, COL/actuj, chabad.info or chabadinfo.com.

## 3. The film: where it stands

Pieces so far (one continuous film; each clip opens on the last picture of the one before, 'carry'):
- `work/video/design/journey/journeys/alter_rebbe.py` → `alter_rebbe.mp4` (6:02, 1745-1812, sent Dec 15, third version)
- `work/video/design/journey/journeys/mitteler_rebbe.py` → `mitteler_rebbe.mp4` (1:15, the Mitteler Rebbe, only the necessary
  journeys; `mit` until Dec 15)
- `work/video/design/journey/journeys/tzemach_tzedek.py` → `tzemach_tzedek.mp4` (1:20, 1827-1866, the one journey of
  1843 to the asifa in Peterburg). Owner, Dec 16: the asifa caption now runs while he travels (not before he leaves); the
  quote about the king is out; the caption on the gezeira being dropped comes while he is still in Peterburg (Av 1843; no
  source gives the exact day; the secular crown schools still opened in 1844); Pskov, a short stop on the way home
  (chabad.org: "after a brief stop in the city of Pskov"), drawn small ('small'). Asked why the Kingdom of Poland and
  Courland were outside the T'chum: answered with sources (JVL, YIVO, Jewish Encyclopedia): the Kingdom of Poland was
  legally outside it, with its own Jewish population and rules; Courland too, except for the Jews already registered
  there. Then (Dec 16) "If it's the Kingdom of Poland, then why the fuck does it look like it's the same country?" and "It's
  fine to be Russia's color, just a bit of a different shade": the Kingdom of Poland (the Duchy of Warsaw's land that went to
  Russia on 9 June 1815) is now an area of its own in tzemach_tzedek and rashab (the only clips where it is ever on the
  picture: TT 22-60 s, rashab's 1915 war view), '#d3e3c6' against Russia's '#b9d2ac', with its own border with Russia, named
  KINGDOM OF POLAND in TT (55-60 s; at 22-34 s it is under the caption); not named in rashab's war view (the front and GERMAN
  EMPIRE are there; easy to add). New clip key 'own': [(date, from, to, name, until)] (journey.py own_from): the area is the
  face the map's border version of that day and the piece's own far edge close (the piece's edge runs up to 26 px off the
  drawn Prussian and Austrian lines, and has two sliver holes), drawn over the pieces and the 1915 areas, under the
  occupier's colour. Asked again "are you sure the Pale didn't apply to it?": officially no (YIVO, JVL, Jewish Encyclopedia);
  in practice much the same for Jews (they could not live in inner Russia either; moving between the two was limited until
  1868, sources differ). The T'chum line stays where the law put it; offered to draw it round the Kingdom too.
- `work/video/design/journey/journeys/maharash.py` → `maharash.mp4` (0:31, 1866-1882, no journey: his dot stays in
  Lubavitch; the timeline's four captions. His trips then (France 1868, Peterburg, spas) are not the kind the film shows,
  and he did not go to the Rashab's wedding in Avrutch (his health). Easy to add one if the owner wants)
- `work/video/design/journey/journeys/rashab.py` → `rashab.mp4` (1882-1920; 1:34 as sent Dec 16, ~1:43 after the Dec 16
  fixes): the timeline's captions 37-43; one journey, the 1915 move Lubavitch → Orel → Rostov (the same legs and days as
  ru1915). Still on the w1813 map, with the 1915 occupation borrowed from the w1915 map ('fills_add', zones1915 with
  'canvas': w1915; same projection and scale, so only shifted). The war is on the map only in 1915 (zones 'show': in on
  1 March 1915 with Galicia off the picture, out once the camera is on Rostov). RUSSIAN EMPIRE glides, off the picture, to
  the middle of the war view and back east. Known: the line from Lubavitch to Rudnia (NE) runs through Lubavitch's name for
  ~2 s as he leaves (as in ru1915); Rostov's name grows to capital size as he settles there (1 s, intended).
  Owner, Dec 16, on the sent version: (1) "Why didn't you go to by where the Rebbe is born and when the family moved when
  father became rabbi": the camera now goes out wide and down to Nikolaev for the birth caption (1902), on to
  Yekaterinoslav for the 1909 one, then out to the war (views nik, yek and the wide in-betweens swide, ewide; 'safe_at'
  lets his dot, in Lubavitch, be off the picture then). No line is drawn (the dot is the Rebbe Rashab's; easy to add one).
  Nikolaev and Yekaterinoslav are map towns from 1897 (TOWN_FROM), middle size. w1813 was 20 px too short for Nikolaev:
  extend_south.py made it 400 px taller at the bottom without moving anything (older pieces keep 'clamp_h': 2656).
  (2) "why when it zooms in the German color disappears": the October 1915 areas ('fills_add') were painted under the
  map's own dated pieces, which covered them once the advance ended (the zone masks stop then); journey.html now paints
  them after the pieces. (3) "make the pale disappear when it was de facto gone": the T'chum's outline and name now go on
  19 Aug 1915 (the wartime permit for Jews to live in towns outside it; design/README.md had settled this for the 1915
  map), as the front comes east, in the war view.
  Going south showed old faults of the map there, now fixed (fix_south.py): the coast from the Dniester to the Dnieper
  still Ottoman and a patch between the Bug and the Dnieper in no country (both Russian from 1792), bits of Moldavia and
  the Ottomans inside Bessarabia (Russian from 1812), border lines along them; and the T'chum now has Bessarabia (in it
  from 1812; pale_dated.py had left it out).
  Sent Dec 16 (rashab.mp4, 1:43, commit 20101e20). The owner's second round, Dec 16, done the same day:
  (1) "why don't you show physically the Rebbe moving from Nikolaev to Yekaterinoslav": a new clip key 'others' (journey.py
  and journey.html): someone else's dot and line. The Rebbe's dot is at Nikolaev from before the camera gets there, rides by
  rail (Nikolaev-Dolinskaya-Krivoy Rog-Yekaterinoslav, the lines of the day; not recorded) during the 1909 caption, in a view
  of both towns ('ny'), and goes with its line in Feb 1915, off the picture (back on it only at 82 s). journey.py cuts an
  in-and-out spur where the way comes back within 4 km of itself (the junction short of Dolinskaya).
  (2) "the Russian Empire label jumps": its glide to the war view's middle ran as the camera pulled out to the war; now at
  1905 (camera in the south), and the move east in two glides round the south of the Lubavitch view; each glide checked to be
  300+ px off the picture (scratchpad glidesearch.py/glide2.py logic: simulate the 48-frame glide against the camera).
  (3) "Why does the path to orel disappear once he gets there it's one continuous journey": the three legs are one 'trip'.
  The Orel view moved east (Orel on the left) so the line, now up while he is there, comes in below the date, not behind it.
  (4) Captions: "...the Frierdiker Rebbe among them" (no "for Orel") and "The community of Rostov invites him to come live
  there, at its expense, and he accepts" (no "In Orel,"): changed in work/history/captions.py and data/history-lives.json
  and history-records.json too (the owner's wording now).
  Sent Dec 16 (rashab.mp4 v3, 1:42, commit 5da5d11b).
- journey.html capLayout: balanced line breaks now for 2 to 4 lines (the Frierdiker Rebbe's Yud-Beis Tammuz caption had
  "Tammuz" alone on its 4th line). Clips with 2-3 line captions are unchanged.
- `work/video/design/journey/journeys/frierdiker_rebbe.py` → `frierdiker_rebbe.mp4` (1:56, Beis Nissan 5680 in Rostov to
  22 Tammuz 5689 in Riga, the day he sets out for Eretz Yisroel; rr1930 starts there): the timeline's captions 45-51 with
  their steps; journeys: Rostov to Leningrad 1924 (only the month shown), Leningrad to Kostroma and back 1927, Leningrad to
  Riga 1927, Riga to Varsha and back for the Rebbe's wedding 1928. On w1813 with the 1920s borders (dated_1920s.py: CShapes
  1929 from 30 Dec 1922, while the camera is close on Rostov). Country names its own (labels_add); USSR moves only while
  off the picture. Checks Dec 16: drawcheck clean (Leningrad and Riga grow to capital size, 1 s each, intended), capnames,
  dotcap and carrycheck none, no camera move under a caption; datenames only names sliding under the date while the
  camera moves. The join with rashab is the same picture. Sent Dec 16 (commit bdb125a5), with the 4-line caption fix.
  Dec 16, later: Mitau hidden in it ('towns_hide'): on its last picture Mitau went on into rr1930, where it could only fade
  out on the picture (its name in the way of Riga's as the camera pulls out). Re-rendered; otherwise frame for frame the same.
- **The join at Riga, frierdiker_rebbe (w1813, conic) → rr1930 (m1929, Mercator), Dec 16.** rr1930 opens on frierdiker_rebbe's
  last picture: 'carry' now works across maps of other projections (journey.py carry_from: the camera's zoom turned so the
  picture has the same km to the pixel where it looks; both north up). The names of that picture are rr1930's too:
  'towns_add' (Dvinsk, Pskov, Shavel, Memel at w1813's spots and size classes), LATVIA at the same spot ('label_xy'), Riga
  capital size ('hq'), each name on its side (lastsides). It holds still 1.8 s; `morph_join.py` blends the two renders there,
  on the video: each point of the picture glides from where the conic map has it to where Mercator has it (40 px at the
  corners at most, ~0 at Riga), each name whole with its dot (`joinboxes.js` gives the boxes), none under the date, over 1.5 s,
  as the one look gives way to the other. Then the camera pulls out over the Baltic about the point that stays put ('carry'
  'pivot'), 2.6 s, and only then the first caption (its 'from' 7:00; 'holds' 4.4 s at 6:00). rr1930 is 197.2 s (was 193.9).
  journey.py: the camera's flow during a carry no longer slows the first trip (it had made it 4 times slower; the earlier
  joins were under cam_speed, so they build as before). LITHUANIA at (24.7, 55.3): at frierdiker_rebbe's spot the line to
  Tilsit ran through it and it was left off the whole Baltic part. Checks: drawcheck 0 fades (the rest as before: Alexandria
  cut off, Bnei Brak, the route behind the caption in Eretz Yisroel and over the sea, as in the version the owner saw);
  carrycheck clean. Steps: build frierdiker_rebbe, `CLIP=frierdiker_rebbe node lastnames.js`, build rr1930,
  `CLIP=rr1930 node joinboxes.js`, render both, then in WORK/design `python3 -I REPO/work/video/design/journey/morph_join.py
  frierdiker_rebbe rr1930 out/frierdiker_rebbe.mp4 out/rr1930.mp4 REPO/work/video/design/journey/rr1930.mp4` (it encodes
  as the clips are compressed). Colour: ffmpeg's default RGB round trip darkened the blended clip by ~2 levels, so the cut
  from 6a showed (mean difference 2.2 against 0.0-0.2 between frames). morph_join.py now decodes and encodes with
  `-sws_flags accurate_rnd+full_chroma_int+bitexact`, BT.601 TV range, tagged bt470bg/smpte170m; the round trip is then
  0.05 of a level. 6a (frierdiker_rebbe.mp4) re-rendered with Mitau hidden (it faded on screen at the start of rr1930
  as the camera pulled out, under Riga's name).
- **In progress Dec 16: 6c "poland" (Riga Sept 1930 → Poland 1933 → Otvotsk 1935 → the war → New York 1940), to replace
  pl1939.** Done and pushed (not yet in a video): (1) `dated_borders.py` goes back to March 1938 (Austria, Munich, the
  Polish and Hungarian bites of Czechoslovakia, Slovakia and the Protectorate, Memel), each from a month-to-month diff of
  the CShapes maps; w1939/w1939eu/w1939pl now start 1938-03-01. Europe's borders did not change 1930-Feb 1938 on 6c's
  picture (the Saar, 1935, is off it). (2) journey.py/journey.html 'tint_at': {country: [(date, colour)]} — a country's
  colour from a date on (planned: Germany rr1930's blue until the eve of the war, then the war's steel grey, the change made
  with the camera close on Otvotsk). (3) rr1930: LATVIA and LITHUANIA were off its last picture (Riga's capital-size name
  took LATVIA's spot, the Berlin line ran through LITHUANIA), so both now glide while the camera is over Eretz Yisroel
  (15 Aug 1929) to (27.0, 56.2), Latgale, clear of Riga's name even as the camera comes in far out, and (24.5, 55.18), the
  middle of Lithuania just east of the line (the owner, Dec 16, of it at (25.0, 55.45) against the border: "Why is this to
  the side"), with LITHUANIA spaced closer ('labels_tight') so the line misses its L at 186-188 s. Its last picture is then
  Berlin, Dvinsk, GERMANY, Königsberg, LATVIA, LITHUANIA, Leipzig, Memel, POLAND, Pskov, Riga, SOVIET UNION, Vilna, WHITE
  RUSSIA (Vilna in place of Kovno). Spots were tried on copies of the built clip (patch the last glide in
  out/rr1930_clip.json, run labdbg and shootj on the copy) rather than rebuilding for each; rr1930 is rebuilt with this but NOT re-rendered: re-render it, re-run the
  morph from frierdiker_rebbe, then the 6a→rr1930 join is as before (their start spots are unchanged). Plan for poland.py:
  canvas w1939, layers as pl1939 but w1939pl at (3.9, 5.0); carry from rr1930 (towns_add Dvinsk, Pskov, Memel, Leipzig);
  same colours as rr1930; captions 54 (Paris, caption only), 55's three steps, then pl1939's five as the owner approved
  them Dec 13; Warsaw→Marienbad drawn by Katowice, Oderberg, Prague, Pilsen (the route isn't recorded; the Rebbetzin came
  back by Prague). rr1930 leftovers judged and left: Alexandria's padding touches the caption box (the name is whole);
  the Yaffo→Petach Tikva line grazes the top of "Bnei Brak" (every other side hits a name or a line).
- **6c "poland", built Dec 16 (journeys/poland.py; 109.9 s), replacing pl1939.** Canvas w1939 (0.8 × m1929's scale; the
  zoom there is rr1930's / 0.8). It opens on rr1930's last picture: rr1930's end view 'home2' (9.74, 52.77, 30.96, 59.433 at
  3.25) has its foot at 52.78 N, just north of Warsaw and Otvotsk, so their names (Warsaw's upper left, side 3) come in as
  6c opens rather than standing on the picture unnamed (on frame 0 a name 'on' but not carried can never come in).
  rr1930's last caption ends 1930-09-07T16:00, as the camera comes to rest (POLAND sits where it was). Country spots, the
  same in both clips ('label_xy'): POLAND (21.4, 53.08) (at 53.2 East Prussia's border ran through its P at 9 s),
  SOVIET UNION (29.0, 53.15), ESTONIA (26.0, 58.75), GERMANY (11.6, 53.25). rr1930: LATVIA glides (15 Aug 1929, off the
  picture) to (25.65, 57.15), LITHUANIA to (23.95, 55.25), both in the middle of their country on the last picture
  (owner, Dec 16: "THEY'RE STILL NOT BOTH IN THE MIDDLE OF THE COUNTRY!!!"). poland: SWEDEN, ESTONIA, LATVIA, LITHUANIA
  start where rr1930 leaves them and glide on 1 Jan 1937 (the camera close on Otvotsk) to their spots for the war views:
  SWEDEN (15.0, 59.4), ESTONIA (26.0, 58.3), LATVIA (26.1, 56.6), LITHUANIA (24.7, 55.45). (At (27.0, 56.5) and
  (24.5, 55.18) LATVIA met the right edge and LITHUANIA the flight caption in the 'baltic' view, 88-97 s, and a cut anywhere
  in a stretch drops the whole stretch: neither was named 52-98 s.) Camera: out from rr1930's picture to 'trip' while the
  years in Riga go by, so it is still under the first caption (Paris); 'safe_at' lets Riga stand near the top until he
  leaves for Poland in 1933. Names on the trip of 1933 (owner, Dec 16, with a screenshot at 5 July 1933: "Why can't you
  just fucking get the names right"): POLAND stood in Poland's north by the line from Riga, SOVIET UNION's S stood inside
  Poland, VOLHYNIA's A on the Soviet border. Now: after the morph (still to 3.35 s) the camera eases up 100 px to centre
  Riga ('riga' view, 3.35-5.55 s), so GERMANY, POLAND and SOVIET UNION (at the foot of rr1930's last picture) slide off
  the bottom; on GLIDE (1 Aug 1931, ~5.9 s, off the picture) they move ('labels_add' with glides; the map's own names
  hidden): GERMANY (10.2, 51.7), POLAND (22.3, 50.88) just under Otvotsk's name (at 51.15 it stood under the 1935 caption
  in the close Otvotsk view and was dropped for the whole stretch), SOVIET UNION becomes two lines 'SOVIET\nUNION' at
  (30.1, 52.3), wholly in the Soviet Union and 120 px in from the right edge; then the pull-out to 'trip' (7.2-10 s)
  brings them back up from the bottom. VOLHYNIA and PODOLIA hidden; Oslo hidden ('towns_hide': it stood just over the
  date after the pan). First span 5 → 7 s (clip now ~112 s). POLAND glides once more on 1 Jan 1937 (camera close on Otvotsk) to (21.78, 50.959), and
  NAZI-OCCUPIED POLAND starts on 28 Sep 1939 at (21.78, 51.09) without a glide: its second line POLAND stands exactly on
  the old POLAND, so on that date only NAZI-OCCUPIED fades in above it (the old way it glided on 26 Oct, on the picture).
  The 'otvotsk' view moved north (51.82-52.70) so POLAND is off the close view (40-52 s), where it would stand under the
  1935 caption and be dropped. Arrival in New York on Tuesday 9 Adar II 5700, 19 March 1940, in the morning (his letter that day; it had been
  the 18th, as in pl1939). Checks: drawcheck only the POLAND → NAZI-OCCUPIED POLAND change on its date (66.6 s, intended),
  four capital-size changes (intended), the route behind the flight caption 88-97 s (as pl1939); carrycheck clean. The
  joins: frierdiker_rebbe → rr1930 and rr1930 → poland are map changes, made with morph_join.py (`out/poland_joinboxes.json`
  from `CLIP=poland node joinboxes.js`). Build order: rr1930, `CLIP=rr1930 node lastnames.js`, poland.
- **6d, france (journeys/france.py, Dec 16), made from fr1940.py:** the Rebbe and Rebbetzin flee Paris (timeline 58-60,
  and 59, the Frierdiker Rebbe moves into 770). Opens on 6c's last picture (New York harbor, 19 March 1940, 'carry' from
  poland, trip 'war'), holds 3 s, then one move out over the Atlantic and into France (2-10 s; 'over' and 'france' overlap,
  so it never stops out at sea: a stop there had FRANCE's name cut off at the right edge, and the page dropped it until the
  armistice). 'safe_at' turns off the pull towards his dot in Paris until the camera is over France (from 2 s it dragged
  the camera, still close on New York, across the ocean in a second). Philadelphia added ('towns_add': 6c's map has it, this
  one not). FRANCE at (1.2, 47.3) (at the map's spot it met Vichy's name coming in); ITALY at (12.5, 43.0) (in the north it
  stood cut off in the Spain view's top corner and was never shown). 770's caption 22 Sep-15 Nov 1940 gets a 3 s span (at
  the plain pace it was up 0.7 s). The carried line keeps its leg's way of going: journey.py's carry segs carry 'mode', and
  journey.html draws a sea or air leg dashed (dashPts, the same dashes as dashLeg's on that clip's last picture). Checks:
  drawcheck only FRANCE going as VICHY FRANCE and NAZI-OCCUPIED FRANCE come on 28 June (34.5 s, intended); carrycheck
  clean. Same projection and scale as 6c (w1939/w1940, k=0.2), so the join (morph_join.py poland france) only blends the
  looks. Build order: poland, `CLIP=poland node lastnames.js`, france.
- **6e, chicago (journeys/chicago.py, Dec 16), from chi1942.py:** opens on 6d's last picture (New York harbor, 23 June 1941,
  'carry' from france, trip 6, the Serpa Pinto's line). The timeline's 61, Merkos and Machne Israel, word for word, with the
  date showing the month only (Tammuz 5701: the timeline has no day), while the camera holds on New York; then the camera
  pulls out to the whole line to Chicago (after the caption, before the first Chicago one) as the months to the winter go by;
  then chi1942's visit and captions. Each train ride 2.5 s ('ride': at the plain pace 5.3 s, and the captions over them stood
  8.7 and 13 s). The last caption ends on his return. UNITED STATES over West Virginia (chi1942's spot), CANADA unnamed.
  Map m1929 + m1930us (the same look as 6d's last picture there), so the join (morph_join.py france chicago, after
  `CLIP=france node lastnames.js` and `CLIP=chicago node joinboxes.js`) only blends.
- **6f, paris (journeys/paris.py, Dec 16), from pa1947.py:** opens on 6e's last picture (same map, m1929: nothing to blend);
  the five years to 1947 go by in 6 s with the year alone on the date ('full_dates'), the camera closing in on New York
  (6d's last picture) so the inland towns slide off before the flight's pull-out (from the whole Chicago line they crowded
  together, the flight's line ran through Boston, and the page let them all go at the start, fading). Then pa1947 as it was.
  'named': ['Chicago'] keeps Chicago a stop, bold, until the camera leaves it (as a plain town the join blended its bold name
  into the town's smaller one); 'country_alts': False (UNITED STATES's second spot was drawn on the first frame too, and
  faded). Checks clean (drawcheck's 'Chicago not named while he is there' is the 'named' stop, which he is not at).
- **6g, nesius (journeys/nesius.py, Dec 16), the timeline's 62-67 (1947-1952):** opens on 6f's last picture (New York
  harbor, 16 June 1947, 'carry' from paris, trip 2, the ship's line). The Rebbe makes no journeys here, so the clip has no
  legs: journey.py and journey.html now take a clip with `'legs': []` (his dot stays at 'hq'; the clock runs on 'spans').
  The camera pulls straight out over New York to zoom 1.25 ('nyout'), then out to one steady wide view ('world') from New
  York to Eretz Yisroel, and stays there to the end. Going for the wide view in one move, the camera slid east while still
  close in, New York went off the picture and the coast came up blurred. The wide view is just wide enough for "New York"
  (left of its dot from 6f on) and Kfar Chabad. Seven captions, word for word from the timeline. The two shluchim's lines
  are 'others' in blue, drawn as plain bows (`_bow`), because how they travelled isn't recorded: Reb Michoel Lipsker Paris
  to Meknes (Feb-Iyar 5710) and Reb Shlomo Matusof Marseille to Casablanca (Feb 1951). The bows are set so the lines clear
  FRANCE, SPAIN and the Meknes dot. FRANCE is placed a little south ('label_xy') so Lipsker's line misses its F. New
  'others' options: a via may be a (lon, lat) tuple, and `'nodot': True` draws no dot at the line's head.
  - Map m1950 (new; Mercator, the same projection as m1929, set C1950 = CShapes on 1 June 1950, H 2200 so the camera can go
    out to 0.49). To build it: `python3 -I cshapes_sets.py /home/user/shetachim land.json ../film/film.json
    C1950=1950-06-01`, the m1950 entry in frames.json, `bash build_canvas.sh m1950`, then
    `python3 -I journey/main1929/fix_border_ends.py m1950`. Its country names are in labels.py 'm1950'; the old region
    names stop after 1945.
  - Names: the small countries are unnamed ('labels_hide') and the middle-sized ones are in the small type
    ('labels_small'); Casablanca's name is over the ocean so Meknes has room. Boston and Philadelphia leave with 6f's ship
    line as the camera pulls out (the 'carry' fade; drawcheck lists them). Everything else is clean.
  - 'carry' takes all three of paris's trips (`'trip': [0, 1, 2]`; 'trip' may now be a list): its last picture has both the
    flight's line and the ship's line. With the ship's line alone, the flight's line faded out in the join's blend.
  - The join is from m1929 to m1950: `CLIP=paris node lastnames.js`, then `python3 -I journey/morph_join.py paris nesius
    out/paris.mp4 out/nesius.mp4 journey/nesius.mp4`.
  - The next piece (68 on, from 1967) opens on this wide view. If it starts there, it must redraw the two blue lines as
    'others', with dep and arr before its start.
- **6h, mivtzoim (journeys/mivtzoim.py, Dec 16), the timeline's 68 (June 1952 to 10 June 1967):** opens on 6g's last
  picture (the wide view, 1 June 1952; 'carry' from nesius with `'trip': None`: nesius has no path, so carry_from now puts his
  dot at its 'home') and redraws 6g's two blue lines as 'others' (dep and arr before the start). journey.html now draws such
  lines whole from frame 0 (it was `f <= sg.fa`, which hid them on the first frame). The clock runs 1952 to 1967 in 8 s, then
  caption 68 (Mivtza Tefillin), and ends on 10 June 1967, the end of the Six-Day War. The first version (sent Dec 16) ran on to
  1969 on the 1 June 1967 borders; CShapes has Israel's borders after the war from 10 June 1967, so it was cut there and 6i
  goes on on the new borders.
  - Map m1967 (new; the same projection and k as m1950, W 5275 H 2800, reaching Los Angeles; Constantinople is Istanbul;
    Los Angeles added). Set C1967 = CShapes on 1 June 1967. The repo's CShapes cut stopped at units that started by 1950,
    so there is now a second cut, data/history-borders-cshapes-late.geojson (1951-2019, `python3 -I
    work/history/cut_cshapes.py cshapes2.geojson data/history-borders-cshapes-late.geojson 1951 2019 -180 -60 180 84`),
    and cshapes_sets.py names states after 1950 with `late_name` (colonies under their empire until independence, INDEP
    and PORT; renamed states in its dict L). To build: `cp bak/film_before_c1967.json ../film/film.json` (or any film.json
    without C1967), `python3 -I cshapes_sets.py /home/user/shetachim land.json ../film/film.json C1967=1967-06-01
    BOX=-170,5,75,80` (BOX= is new; the default box stops at -130), `bash build_canvas.sh m1967`, then `python3 -I
    journey/main1929/fix_border_ends.py m1967`. Names in labels.py 'm1967' (m1950's plus MEXICO and four Sahel states).
  - TUNISIA is pinned ('label_xy' (9.5, 34.0)): on m1967 its default spot is 42 px higher than 6g's, and it showed twice
    in the join's blend. Every other carried name lands on the same spot in both clips.
  - Join: `CLIP=mivtzoim node joinboxes.js`, then `python3 -I journey/morph_join.py nesius mivtzoim out/nesius.mp4
    out/mivtzoim.mp4 journey/mivtzoim.mp4`.
- **6i, chabad_house (journeys/chabad_house.py, Dec 16), the timeline's 69-74 (10 June 1967 to 26 May 1979):** opens on 6h's
  last picture ('carry' from mivtzoim, trip None). Map m1967w: m1967 with set C1967W (CShapes 11 June 1967: Israel with Sinai,
  Gaza, Yehuda and Shomron and the Golan; West Bank and Gaza are no longer units). To build: `python3 -I cshapes_sets.py
  /home/user/shetachim land.json ../film/film.json C1967W=1967-06-11 BOX=-170,5,75,80`, the m1967w entry in frames.json
  (m1967's with set C1967W) and frames_m1967w.json, labels.py `L['m1967w'] = L['m1967']`, `bash build_canvas.sh m1967w`,
  fix_border_ends. The new borders come in in the join's blend (the year alone on the date, so it stands still). Eight
  captions word for word: 69 Mivtza Chanukah, 70 the Chabad House near UCLA (the camera to the United States, 'usa' zoom
  1.17, and back, moves of 2.9 s between captions), 71 Nachalat Har Chabad, 72 the mivtzoim after Maalot (Sivan 5734, the
  month), 73 the shluchim of 5736 (11 Shevat, the day; then "over the next years", the month), 74 Shemini Atzeres 5738 (the
  night of 3 October 1977 after sunset: 22 Tishrei) and Rosh Chodesh Kislev. It ends on 26 May 1979, when CShapes gives
  Sinai back to Egypt: the next piece starts there on a set of that day.
  - UNITED STATES was half off the left edge of the wide view, and a name half on an edge while the camera stands is
    dropped for the whole stretch, so it never showed. It is now on two lines ('rename' to 'UNITED\nSTATES'), placed in
    Kansas. 'label_xy' (and every other key) takes the name as renamed.
  - LIBYA is placed west and a little north ((14.5, 28.0)): coming back from the United States it took the place first and
    EGYPT (named since 6g) was left off; at 27.0 the three-line captions of 6j reached up over it, and it was dropped there. Kfar Chabad's side is pinned ('sides' 1, left): the carried side held only until the camera left.
  - Not marked: Assaf HaRofeh, Kiryat Malachi, Maalot, Yerushalayim, Tzfas: at this distance they sit on Kfar Chabad's dot.
    Naming them needs a closer view, and m1967 is sharp only to about zoom 1.2, so that means a detail layer ('layers').
  - Not on the map: Spanish Sahara to Morocco and Mauritania (Feb 1976) and Cape Verde (1975), small changes at the bottom
    of the view; C1967W keeps June 1967 there.
  - Join: `CLIP=chabad_house node joinboxes.js`, then `python3 -I journey/morph_join.py mivtzoim chabad_house
    out/mivtzoim.mp4 out/chabad_house.mp4 journey/chabad_house.mp4`.
- **6j, hakhel (journeys/hakhel.py, Dec 16), the timeline's 75-82 (26 May 1979 to 3 October 1990):** opens on 6i's last
  picture and stays on that view. Map m1979 (m1967 with set C1979 = CShapes 26 May 1979: Sinai Egypt's again; built as
  m1967w, with `L['m1979'] = L['m1967']`). In CShapes Greece, Spain and Portugal have new names after 1967 (Hellenic Republic,
  Kingdom of Spain, Portuguese Republic): TINT has them in the same colours. Eight captions word for word; the year alone for
  Tzivos Hashem (5741) and the seforim (winter 5745), the month for Chanukah 5740, the day for the other five. Washington is
  not marked (a few px from New York at this distance). Not drawn: Mauritania's part of the Western Sahara going to Morocco
  (5 Aug 1979). It ends on 3 October 1990 (Germany one again).
  - Join: `CLIP=hakhel node joinboxes.js`, then `python3 -I journey/morph_join.py chabad_house hakhel out/chabad_house.mp4
    out/hakhel.mp4 journey/hakhel.mp4`.
- **6k, tut_altz (journeys/tut_altz.py, Dec 16), the timeline's 83 (3 October 1990 to 6 September 1991):** map m1990
  (CShapes 3 Oct 1990: Germany one). GERMANY is new on the map, so the carry has a new option, `'add': ['GERMANY']`: names
  listed there are drawn from frame 0 and come in during the join's blend, as the old names (WEST GERMANY) go. GERMANY at
  label_xy (10.5, 50.0): at its middle it pushed out UNITED KINGDOM. This is the template for the pieces after it.
- **6l-6r (Dec 16-17), from 6 September 1991 to today, all on the steady 'world0' view, one map per piece (borders change
  only at joins):** p1991a (6l, m1991s: Belarus, Moldova, the Baltic states, Georgia; adds BELARUS), stroke (6m, m1991d: the
  USSR's end, Ukraine, Russia, Macedonia; adds UKRAINE; caption 84), p1992 (6n, m1992: Slovenia, Croatia, Bosnia, the rest of
  Yugoslavia), gimmel_tammuz (6o, m1993: the Czech Republic and Slovakia; captions 85-87), p2006 (6p, m2006: Serbia and
  Montenegro; adds SERBIA), p2008 (6q, m2008: Kosovo), today (6r, m2014: Crimea in Russia, as CShapes has it; captions 88-89,
  the camera goes to 'usa' for 88 and back). The pieces were written from tut_altz.py by a small script (the scratchpad's
  gen/gen_pieces.py; not kept): edit the .py files themselves now.
  - Names: the small new states are unnamed (labels_hide); BELARUS, UKRAINE, SERBIA in the small type. RUSSIA's middle and
    Moscow are off the view (its east edge is 37.5 E); Moscow is not marked for 87. YUGOSLAVIA (from 6n) and SERBIA at
    label_xy (20.6, 44.3), a little north of the middle: at the middle it met BULGARIA. In labels.py, m1991s moves the SOVIET
    UNION's spot to (45.0, 56.0): at (31.5, 53.6) it fell in Belarus, the two names shared one piece and both were dropped.
  - CShapes quirk: from 2006 its Serbia and Montenegro are called 'Kingdom of Serbia' and 'Kingdom of Montenegro' (internal
    only, for TINT; on the map they are SERBIA and MONTENEGRO).
  - His dot stays at New York (770) after Gimmel Tammuz ('hq'); nothing else marks it.
  - Joins as before: `CLIP=X node joinboxes.js`, then `python3 -I journey/morph_join.py PREV X out/PREV.mp4 out/X.mp4
    journey/X.mp4`; `CLIP=PREV node lastnames.js` before building X.
- **The whole film (Dec 17): `python3 -I journey/film.py OUT.mp4`** (from work/video/design) checks every seam (a piece's
  first picture must be the last of the piece before) and joins the 23 pieces' joined videos into one. Re-rendering a piece
  after the next was joined to it breaks that seam: re-run `lastnames.js` on it, rebuild, render and join the next piece, and
  the one after if the next one's ending changed. Dec 17: tzemach_tzedek (rendered again for the asifa captions) had come to
  end with Minsk and Shklov instead of Orsha; Minsk is now hidden there ('towns_hide': no place of his, and maharash's
  captions ran over it), and maharash and rashab were rebuilt, rendered and joined again on the new ending (rashab still ends
  on Rostov alone, so frierdiker_rebbe's join holds).
- Still to make: the rest of rr1930 is as the owner last saw it (Dec 14), on the older rules in places (moves under
  captions on the long journeys). Older WW2 clips exist in `journeys/` — us1930, pl1939, fr1940, chi1942, pa1947 — made
  before the current rules; they will need redoing to the same standard when the film reaches them.

### Dec 18: the owner's notes while watching the whole film from the start (two batches)
The owner is watching `film_part1` / `film_part2` from the start and sending notes as they go ("Just keep those noted").
First batch (commit "Film: owner's Dec 18 notes, first batch"): 1924 Rostov→Leningrad wide and one line with the caption
as he leaves; arrest captions slower; no Warsaw wedding trip; "Warsaw"; the Rebbe's own moves (Leningrad→Riga, Riga→Berlin
with the Rebbetzin; 'others' with line_until); the family's line to Yekaterinoslav goes once they are there; 1801 Peterburg
→Liadi wide then in; the Haditch Rosh Hashana caption no longer repeats; no "prays at kevarim", no list of places in
Eretz Yisroel. Second batch:
- **Captions too fast** ("Why do they go by so fast? I've never seen captions go by so fast before"): `capspeed.py CLIP`
  lists captions over 3.6 words/s and the time each needs for 3.3; holds, spans and leg 'ride' lengthened in alter_rebbe,
  mitteler_rebbe, tzemach_tzedek, rashab, il1929, poland, chicago, paris, nesius until none is over 3.6.
- **"He should only leave Eretz Yisroel caption AFTER he departs lod for the final time"**: il1929's Tel Aviv caption
  runs to 22 Aug 09:45, the leaving caption from then (the train leaves Lod 09:30).
- **"why do I never see the words Russian Empire, like, ever?"**: RUSSIAN EMPIRE at (33.55E, 55.83N), east of Lubavitch,
  top right of the close picture of Lubavitch, from mitteler_rebbe (glides there off the picture in May 1813) through
  tzemach_tzedek, maharash and rashab's first part (rashab's moves after that kept). Checked with `spotsearch.py` (no
  other name under it) and `namescan.js` (where it is drawn). The first spot (32.93E) had the 1843 road to Peterburg
  through its first letters. mitteler_rebbe's 1827 view l1 moved a little south (it stood half over the top edge there and
  so was left off everywhere); Lutzk hidden there (only ever half under the bottom edge).
  **Lesson: each piece starts with only the names on the last picture of the one before (`out/PREV_lastnames.json` from
  `lastnames.js`); a name added to the end of a piece needs `lastnames.js` run again and the next piece rebuilt, or the
  next piece leaves the name off for its whole first stretch.** Re-run `lastnames.js` after every rebuild and compare.
- The Rebbe's own moves, 1929: his dot waits in Berlin, under the Frierdiker Rebbe's from Berlin to Brindisi, and back to
  Berlin by rail (rr1930 'others'); 1933: Berlin→Paris with the Rebbetzin (poland 'others', caption "After Hitler comes to
  power, the Rebbe and Rebbetzin move to Paris"). poland's view 'paris33' (7.2E 49.9N, zoom 3.62) found with a search
  for a center where no name stands cut at the edges or under the date; 'safe_at' frees the camera from the Riga dot
  1931-07-01 to 1933-06-15.
- Joins re-checked: poland now ends without Philadelphia (it would stand on New York's name), so france was rebuilt
  ('sides' New York 0: chosen afresh it went left and stood cut off at the left edge in 1941); nesius now ends with SUDAN,
  so mivtzoim and chabad_house were rebuilt. tut_altz and gimmel_tammuz rebuilt for the Dec 17 wording of captions 83, 87.
- Kept, easy to change: the kriah/Kosel caption and the Tel Aviv caption in il1929 (the owner's "un cringe a lot of the
  Israel stuff" was met by dropping "prays at kevarim" and the list of places).
- Open from these notes: PRUSSIA in the middle of Prussia was done in alter_rebbe; check tzemach_tzedek/mitteler_rebbe's
  PRUSSIA if the owner raises it.
- **Wider shots (#111), third batch:** 1915 (rashab): wide 'lo' over Lubavitch-Orel as he leaves (the leaving caption over
  the whole ride: 'ride' 5.6 s on the first leg of the run, since a run's time comes from its first leg, not 'spans'), in on
  Orel, wide 'or' over Orel-Rostov before he leaves, in on Rostov as he comes to it (camera moves with speedmult 1.5-2: at
  the usual pace the long zoom out and back in overlapped and never went out). RUSSIAN EMPIRE now stays at 33.55E 55.83N
  through the war view and 'lo', then goes in four off-picture glides round the east of the Orel picture to 40.6E 51.0N
  for 'or' (its old 1905 and Oct 1915 moves glided across the picture once 'lo' showed both spots). Lutzk hidden in
  rashab (on the bottom edge). 1927 (frierdiker_rebbe): wide 'kos' before the Gimmel Tammuz caption, 'kosc' after, 'kos'
  before the return, 'len' as he comes to Leningrad, 'exit' before the expulsion caption, 'riga' after it has gone; each
  move with speedmult 1.5, between captions, never under one (checked with scratchpad capmoves.py on out/CLIP_clip.json).
- **"USSR should rather be Soviet Union"** (owner, Dec 18): frierdiker_rebbe's USSR is now SOVIET UNION (every later piece
  already had it), at 41.0E 52.3N in 1924 (three times as long: at 38.6E the 1924 line ran through it).
- frierdiker_rebbe's end changed (Dvinsk, Shavel, Memel stand under the expulsion caption in 'exit', so are left off from
  then), so rr1930 was rebuilt with the new carry and given 'sides' Dvinsk 1, Memel 1, so its end (names and sides) is as
  before and poland on is unchanged.
- Side folder for building while renders run: scratchpad jw/design2 (symlinks to jw/design, with its own out/ files for
  the clips being built; delete a clip's linked out/ files before building there, as writes through a link land in
  jw/design). scratchpad jw/buildchain2.sh builds there and runs drawcheck, capspeed and lastnames.
- **Third batch (Dec 18, later):** Liadi grows to capital size off the picture ('hq' Liadi from 1801-03-25, the camera on
  Peterburg), New York in poland.py from 1940-03-11 12:00 (mid-Atlantic); the 1812 flight after Moscow about 1.6x
  quicker (alter_rebbe PACE1812 from 09-02, waits halved); **captions up only as long as it takes to read them**
  (journey.py `'cap_read': (words per s, pad s, least s)`, used as (2.8, 1.5, 3.5) in rr1930 and poland: "He leaves Eretz
  Yisroel..." was up 34 s); **no roads in lakes** (journey.py `'dry': [(canvas, margin px, (lon0, lat0, lon1, lat1))]`
  moves land-route points within the margin of the canvas's water mask out onto land: the Kinneret, the Vistula Lagoon,
  Lake Erie at Buffalo; scratchpad wetscan.py lists route points in water per clip).
- **Proper roads in Eretz Yisroel** (owner: "What did you even use for the roads in Israel? ... I want you to use proper
  data"): before, Natural Earth's present-day world-scale roads. Now the 1929 car rides run on the motor roads of the
  Survey of Palestine Motor Map, 2nd ed. 1933 (Stanford scan), traced and georeferenced on its printed Palestine Grid:
  data/roads_1933_palestine (README tells how; tools/ re-make it from the scan, which is not kept in the repo). WORK
  name ne_roads/roads_il1933.geojson. The Tel Aviv-area hops (Rechovos-Mikveh Yisroel, Yaffo-Petach Tikva and so on)
  were drawn curves ('lane', 'bow'): now on the roads too. Searched for ready-made historical road data first (Palestine
  Open Maps has 1940s map sheets, no vector roads of the time). The traced roads come as chains broken at every junction,
  so roads.py Net got options, set per network in a journey's `'net_opts'` (journey.py passes them): `true_ends` (only
  real dead ends get linked to towns, not every junction), `ends_km`, `gap_km` (bridging gaps), `hub_km` (town links).
  rr1930 uses {'true_ends': True, 'ends_km': 1.5, 'gap_km': 2.0, 'hub_km': 1.2}; other clips keep the old defaults.
  Name sides that changed with the new routes (rr1930 'sides'): Rechovos 3, Migdal Eder 1, Tzfas 5.
- **Waiting on the owner's yes** (asked; not started): "Reb Menachem Mendel of Vitebsk" → Reb Mendel Horodoker in the
  captions (alter_rebbe.py lines ~164-170, history-lives.json, history-records.json, captions.py), and POLAND–LITHUANIA
  shown in the 1772 founding shot (alter_rebbe holds it off at 43.3-53.2 s and 86.55-92.63 s where it meets the caption:
  needs a spot per wide view, as RUSSIAN EMPIRE/PRUSSIA have).

### NOW (Dec 17): 1947 to today redone as ONE clip on a WORLD map (task in progress)
**Why (the owner, Dec 17):** "FREEZING ON EACH YEAR FOR LIKE 5 SECONDS" (6g-6r were 12 pieces; each border change was a
join, with a 1 s tail and a 1.6 s hold, so the clock stopped at every one); "the whole world needs to be shown for the rest
of it as we see the expansion of the dots ... But then zoom in on New York when things happen, like the first Kinus"; the
blue Paris->Meknes and Marseille->Casablanca lines stayed on the map 1952-today (copied into every later piece: a mistake);
street level inside cities "isn't a priority right now". Then: **"Use de facto tho like when Russia annexes Ukraine parts"**
and **"THERE IS NO PALESTINE!!!"**.
The plan (all defaults, easy to change; the owner has not seen it in detail):
- **One clip from 6f's end (16 June 1947, New York harbour, 'carry' from paris) to today**, replacing nesius (6g) through
  today (6r). Captions 62-89 word for word from data/history-lives.json (83 and 87 were reworded Dec 17, see below). No joins
  inside, so no freezes: the clock slows only to read a caption. Camera: the whole world (full width, about lat -57..78),
  going in to New York (the m1930us layer, 1.3-1.9) for the New York events (Yud Shevat 5710 and 5711, the heart attack,
  Sunday dollars, Didan Notzach, the first Kinus HaShluchim, Chof-Beis Shevat, Tut altz, the strokes, Gimmel Tammuz; close
  ones in one visit) and back out. Eretz Yisroel, Morocco, Los Angeles, Washington, Moscow: marked on the world view (no
  zoom planned there yet).
- **Chabad House dots by founding year** (data/founding-years.json 'centers' x web/data/centers.geojson: 3,680 with a year
  and a spot, lat -43..67, lon -159..175; 27 before 1948, which grow in at the start). A dot grows in over ~18 frames from its
  day (the year only: a fixed day within the year from its id; 'date' YYYY-MM where known). To add: journey.py passes
  `C.dots` = [[x, y, f0], ...] sorted by f0; journey.html draws them in screen space right after `// ---- screen space from
  here` (two passes: light outlines, then fills; radius ~2.6 px at the world view, a little bigger closer in). Colour not
  chosen yet (the web growth map uses #163e74 dark blue / #c8952a gold).
- **The Morocco lines go after their captions:** 'others' now take `'until'` + `'fade'` (seconds): journey.py passes
  `fade` frames, journey.html draws the line until f1+fade with its alpha going down (done Dec 17, not yet used).
- **Borders change on their own days while the clock runs** (the dated-change machinery of dated_borders.py: out/NAME.json
  'events' [{d, from, to, base, p}] and 'bver' [{d, b}], journey.html paints each piece in its new holder's colour over EVF
  frames and cross-fades the border versions). New: 'bpool' (one list of lines) with each version's 'b' a list of indices
  into it (journey.html reads either form; done Dec 17), so 150 world versions don't repeat every line.
- **De facto borders** (owner). CShapes 2.0 (to 2019) already has Crimea Russian from 18 March 2014. After 2019 (and
  CShapes stops at 2019): Russia's annexation of the occupied parts of four Ukrainian regions on 30 Sept 2022, as the area
  held then, then Kherson's west bank back on 11 Nov 2022, then the line at the start of each later year and today. Data:
  **already in the repo** (the owner, Dec 17: "you already have deep state map API data in there"): the website's
  `data/shapes/ukraine-occupied.geojson` (today's line, from DeepStateMap's API `deepstatemap.live/api/history/last`, made
  by `node scripts/occupation-line.mjs`, which also keeps the areas held since 2014 and Crimea and gives stranded bits of
  Ukraine to the held land; see docs/HANDOFF_HISTORY.md "OCCUPIED UKRAINE AND CRIMEA"). Use it for today. For the earlier
  dates use the same API's history (`deepstatemap.live/api/history/...`, reachable from the sandbox) and the same script's
  rules. DeepStateMap.live's licence allows use with a text credit or link (add "Front line: DeepStateMap.live" to the
  film's credits). Default: Donbas held by the separatists
  2014-22 (not annexed) stays Ukrainian until 2022 (easy to change). Other de facto areas (N. Cyprus, Transnistria,
  Abkhazia, Karabakh) are a few pixels at the world view: not done.
- **No Palestine anywhere** (owner). CShapes' 'Palestine' unit is only the British Mandate, 1923 to 13 May 1948: named
  'British Africa|Palestine' (coloured as Britain's), and if it is ever named on the map it is ERETZ YISROEL, as in the
  earlier pieces. 'Gaza' and 'West Bank' units (1948-67) are coloured as Egypt and Jordan (as 6g did) and never named.
  From 10 June 1967 CShapes has it all as Israel (Sinai back to Egypt 26 May 1979). The label code must never print
  PALESTINE, GAZA or WEST BANK.
**Done so far (Dec 17):**
- `data/history-borders-cshapes-world.geojson` (committed): CShapes units alive 1946-2019, whole world.
- `work/history/cshapes_sets.py`: `Sets(repo, land, world=True)` uses the world file for every day and names units with
  `world_name` (late_name on every day, so nothing is renamed at the turn of 1951, plus COLONY: the 1947 colonies late_name
  does not know, under their empire until independence; Allied-occupied Germany until Sept/Oct 1949). CLI flag `WORLD=1`.
  make_set is much faster (bounding-box checks; checked: C1950 comes out identical).
- `work/history/world_sets.py REPO LAND OUT [workers]`: one border set per change day (147 days: 16 June 1947, each day a
  CShapes unit starts or the day after one ends, plus 15 Sept 1947 and 29 Oct 1956 for the hand fixes) into OUT/DAY.json;
  restartable (skips days done). Running Dec 17 into `$S/worldsets` (3 workers, ~100 s a day each: about 1.5 h). TO ADD
  to its day list: the rename days (INDEP, PORT, COLONY dates; late_name's L dict dates such as 1958-10-04, 1991-12-21),
  so independence names flip on the right day; then run it again (it only makes the missing days).
- Map **g1947** (frames.json, frames_g1947.json; labels.py `L['g1947'] = []`): Mercator lon_0=0 (the seam on the
  antimeridian, where Natural Earth splits), k 0.2, W 8015 (exactly 360 degrees) x H 5150 (lat -62..82), center
  [0, 34.35175578598779], SS 1, **Z 5** (base.py now takes 'Z': the DEM zoom; the default would be z7, a 3 GB mosaic),
  river_rank 5, set G1947 (made: `python3 -I cshapes_sets.py /home/user/shetachim land.json ../film/film.json
  G1947=1947-06-16 BOX=-180,-60,180,82 WORLD=1`, 171 fills, 300 lines). Canvas build (`bash build_canvas.sh g1947`) was
  **built Dec 17** in the work folder ($S/jw/design/out/g1947*; the work folder is not kept: rebuild it there). Then
  `python3 -I journey/main1929/fix_border_ends.py g1947`. Its towns: New York, Boston, Washington, Philadelphia only (the
  clip adds the others).
**Still to do, in order:**
1. `world_borders.py` (to write, in work/video/design, run in the work folder): from `$S/worldsets/*.json` make
   out/g1947.json's events, bpool/bver and the country names. Per day: each name's fills to map px (pyproj, simplify
   ~0.25 px, drop parts under 2 px2 and slivers thinner than ~1.5 px); events = for each name whose fills changed, the
   pieces it took from each other name (prev ∩ new), 'base' = the 1947 owner; border lines from the day's 'b' (reuse a
   line if unchanged), simplified ~0.3 px. Add the de facto Ukraine changes after 2019 (above).
   Tints: keep the colours paris ends with for the United States and Canada (the join is at New York harbour) and 6g's
   TINT for the rest; one colour per country across renames (Fourth/Fifth Republic, USSR/Russia, Egypt ...); all British
   colonies one colour; colonies take their empire's colour (tintOf does 'Empire|Unit') and their own at independence;
   new states coloured so no two neighbours match.
   Names: the clip names every country itself with 'labels_add' [name, lon, lat, from, moves, until]: only those whose name
   fits inside the country at the world view (zoom 1920/8015 = 0.2396; the usual type 25 px with 10 px spacing, else the
   small type 20/6 → 'labels_small'; about 0.7 em a letter), at the country's middle (polylabel of its biggest piece),
   from the day it exists to the day it ends; a move (glide) when its middle shifts a lot. CANADA never named. Dated names:
   ZAIRE 1971-97, TANGANYIKA→TANZANIA 1964, RHODESIA→ZIMBABWE 1980, BURMA→MYANMAR 1989, CEYLON→SRI LANKA 1972,
   GOLD COAST→GHANA 1957, BELGIAN CONGO→CONGO 1960, DUTCH EAST INDIES→INDONESIA 1949, USSR→RUSSIA (SOVIET UNION/RUSSIA) ...
2. journey.py/html: the dots (above). Then journeys/world.py (from nesius.py and today.py: canvas g1947, layers m1930us,
   carry from paris, views: harbor0 as paris ends (zoom 6.272 on m1950 = 7.84 on g1947), out to the world, NY in and out),
   the captions 62-89, the two Morocco 'others' with until/fade.
3. Build (`bash out/chain.sh paris world`), checks, stills, render on Modal, join from paris (`morph_join.py paris world`),
   then journey/film.py with PIECES ending ... paris, world; send.
**Caption fixes Dec 17 (committed):** 83 is now `Chof-Ches Nissan: "Tut altz vos ir kent." The Rebbe tells every one of
us to do all we can to bring Moshiach` (the owner: "It isn't a shlichus"); 87 is now "5760: Berel Lazar, the Rebbe's
shliach to Russia, becomes Chief Rabbi of Russia" (the owner called the old ending "cringe"). Promised the owner: go
through the other captions for the same kind of extra commentary or wrong words and list what is found.
**Caption 64 (owner, Dec 17, angry): "what the fuck, as the Friedrich Rebbe had wanted? We had another wording locked down
before."** History: Dec 11 first version (commit 65128e8c) "Chof Shevat, ten days after Yud Shevat: the Rebbe writes to Reb
Michoel Lipsker in Paris that the Frierdiker Rebbe wanted him in Morocco"; the same day's second review (9c3b2b84) made it
"... the Rebbe sends his first shliach, Reb Michoel Lipsker, from Paris to Morocco, as the Frierdiker Rebbe had wanted";
6g (Dec 16) dropped "Chof Shevat,". The owner then said the locked one was the first ("he was sent there ... how the
Frierdiker Rebbe wanted him there"): now everywhere "Ten days after Yud Shevat, the Rebbe writes to Reb Michoel Lipsker in Paris that the Frierdiker Rebbe wanted him in Morocco" ("Chof Shevat" left off: no dates but yomei d'pagra).
**Checking frames (owner, Dec 17: "Do you not look at a frame and analyze it like a human would and just say, what in this
frame is wrong?").** Before sending anything: stills every few seconds and at every caption, and for each one list
everything on it (every line, dot, name, colour) and ask whether it belongs there on that date. Matching the piece before
is not enough: the Morocco lines matched at every join and were wrong for 40 years.

### OPEN (Dec 15)

1. (Done Dec 15, on defaults after the owner said to keep going: "Fuck you why did you stop".) The Mitteler Rebbe's clip cut
   to the necessary journeys: 1813 Kremenchug to Lubavitch, the 1825 arrest (Lubavitch to Vitebsk and back, now on a
   stand-in road by Liozna), and 1827 Lubavitch-Shklov-Homel-Haditch-Niezhin. Out: the ~30 maamarim trips and the 1825
   Königsberg/Karlsbad journey, with their captions. Renamed `mit` → `mitteler_rebbe`. Told the owner both are easy to undo.
2. (Done) the rename, above.
3. **Names sliding under the date** (found Dec 15 with the new `datenames.js`, the date's twin of capnames.js): in
   alter_rebbe 25 times, 0.2-1.1 s each, all while the camera zooms (names leave or come in through the top-left corner,
   where the date is): e.g. Danzig under "September 1777" (~123 s), Borodino and Mozhaisk under the October 1812 date
   (~337 s), LITHUANIA under the year several times. Asked the owner (Dec 15) whether to put a soft paper-coloured patch
   behind the date (a prototype: journey_proto.html in the work folder, the same as journey.html with a blurred
   rgba(244,239,228,0.72) rounded box from dateBoxAt drawn before the date; it changes width with the date) or leave it.

4. **The Tzemach Tzedek's piece: built Dec 15 (journeys/tzemach_tzedek.py), on defaults.** It opens on mitteler_rebbe's
   last picture (Tes Kislev 5588); captions word for word from the approved timeline (data/history-lives.json 29-33):
   the nesius 3 Sivan 5589 = 4 June 1829 (NOT 5588 / 1828, as first written below: the timeline has 5589), the Rebbe
   Maharash born 2 Iyar 5594, the four steps of the 1843 asifa, the Rebbe Rashab born 20 Cheshvan 5621, the histalkus
   Yud-Gimmel Nissan 5626. The journey: Lubavitch by Liozna (his mother's kever) and Vitebsk to Peterburg, after Shavuos
   5603 (only the month shown); home Tuesday 26 Av by Pskov to Lubavitch Thursday 5 Elul. As first proposed: only the necessary journeys, as the
   owner wants: the 1843 (5603) journey from Lubavitch to Peterburg for the government's rabbinical commission (first
   meeting 6 May 1843; held under arrest some 22 times; leaves Tuesday 26 Av 5603 by way of Pskov, home in Lubavitch
   Thursday 5 Elul), and nothing else on the road. Captions: the nesius accepted 3 Sivan 5588 (15 June 1828) in Lubavitch;
   the histalkus 13 Nissan 5626 in Lubavitch, buried there (the first Rebbe buried in Lubavitch). Sources: chabad.org (the
   1843 conference, the timeline), Chabadpedia, jewish-history.com, Dubnow. Dates (checked Dec 15): the way home is sure
   from its Hebrew days, which fall on the weekdays given: Tuesday 26 Av 5603 = 22 August 1843, Thursday 5 Elul = 31 August
   (Gregorian). The commission's "6 May to 27 August" is not marked old or new style anywhere found; 6 May new style is a
   Shabbos and 27 August new style is after he had left, so it is very likely old style (6 May O.S. = 18 May, 18 Iyar;
   27 Aug O.S. = 8 September): use the Hebrew days and show only the month for the way there (his day of leaving
   Lubavitch is not known).

### Done Dec 15 (third session)
- **Roads:** every journey of his on the 1820s atlas roads (GARE: main, provincial, district post roads and carriage roads,
  `built/roads_gare_1820s.tar`, unpacked by setup_workdir.sh to WORK/roads), the shortest way on them; the w-* bend points
  are no longer used. journey.py tidies the link from a town to the road (the atlas roads stop some 7-10 km out of a town:
  it joins the road where the way on is shortest, so no in-and-out spur). Moskva is a join point ('w-msk'), so the ride to
  Vladimir goes straight east. `ROADDBG=1` prints each road's length against the straight line.
- **Vitebsk-Liozna:** the atlas has no road there; a stand-in winding through real villages, with small bends
  (`roads_extra/make_standin_roads.py` writes it, and since Dec 15 the Lubavitch-Liozna one for the 1825 arrest; owner: "do fake just make it look like a road as realistic as possible",
  then "a tad bit too smooth in the waviness"). Owner asked whether the road ran along the river: no, Liozna's river (the
  Moshna) runs south, away from Vitebsk; told them so.
- **1812:** the French advance even (zones1812.py re-times the first weeks' gains against a smoothed count, no jumps);
  Kursk 2.3 s and Piena to the histalkus 5.9 s (owner: "way too much"); the invasion's first days slower.
- **Prince caption:** "Prince Lubomirski, a Polish nobleman, invites the Alter Rebbe to settle in one of his towns, and the
  Alter Rebbe chooses Liadi" (owner rejected a version with a negative in it: "you're adding a negative that doesn't need to
  be there"); 6.5 s.
- Moskva the middle size ('mid'); Vitebsk's name lower left.
- journey.html: each trip's line goes once he arrives (rfInit tolerance 0.5 px; the 1801 Peterburg-Liadi line stayed up
  till 1812). The clip's last trip stays drawn, unless 'fade_last' (tzemach_tzedek: its 1843 line stood till 1866).
- **Joins** (Dec 15, found by comparing each clip's last frame with the next one's first): alter_rebbe → mitteler_rebbe had
  Haditch's dot turn grey at the cut (carry took the grey leg's colour; alter_rebbe draws it red once he is there) and
  Kremenchug's name go and come back in the middle size. Now carry takes the dot's spot and colour from the clip before's
  last frame; the place he starts from is faded in only if it was not named on that picture; Kremenchug regular size in
  mitteler_rebbe. tzemach_tzedek → maharash is the same picture to the pixel. Check a join: shoot the clip before at its
  last frame (e.g. `CLIP=tzemach_tzedek node shootj.js 89.566`) and the next at 0, 0.9 and 2.0, and compare.
- journey.py mode 'stay' (a leg of no length, the dot at one place all clip: maharash); carry draws no line after a clip
  with 'fade_last'; where his dot starts where the last one stood, in the same colour, it is one dot.
- maharash → rashab is the same picture to the pixel (Lubavitch must have the same coordinates in both clips: 30.956,
  54.833; 30.9564 moved the name half a pixel). A name on the carried picture that stands under the date or caption
  anywhere later in its unbroken stretch on the picture is taken off at the join (it fades with the carry): Dvinsk did, for
  a wide view of the way to Orel 60 s on. `carrycheck.js` and drawcheck show it; the fix is the camera, not the name.
- journey.py, new keys (Dec 15, for rashab; clips without them build as before): 'fills_add' {'canvas', 'names', 'lines'}:
  areas and lines of another map of the same projection and scale, shifted onto this one (canvas_offset). zones
  'canvas': the zone grid is on that map. zones 'show' [(date, s), (date, s)]: the war (zones, added areas, front, hatching)
  comes in and goes. 'pale_end': 'YYYY-MM-DD', the T'chum's outline goes then. labels_add's 6th item ends a name.
- journey.py, new clip keys (Dec 15, for tzemach_tzedek; clips without them build exactly as before, checked):
  'hubs' [(lon, lat)]: roads also join at towns he only passes (Vitebsk, where the stand-in road from Liozna meets the
  atlas roads; without it the way to Peterburg went round by Orsha). 'named' [place]: a stop of the clip before's last
  picture, named here from the start at its own spot until it slides off (Haditch; its name and dot went at the join).
  'safe_at' [(from, to, box)]: the box his dot must stay in, for a time (a loose one at the join, so the camera does not
  lurch toward Lubavitch). `capmoves.py` lists the camera moves under each caption.
- **No names under captions:** the big camera moves (out to Mezritch, out wide for 1772, home after the vaad, out to Mohilev
  in 1777, out for the partitions, in on Peterburg in 1798 and 1800) now run between captions, in longer gaps; capnames.js
  finds nothing (it found ~40 slides of 0.2-0.9 s). The clip is 15 s longer (6:02).

### Done Dec 15 (second session), rendered and sent: alter_rebbe.mp4
- **Dates** (owner: "Why does the day before it suddenly just appear for a second?", "flashing to chof aleph kislev ...
  then just to kislev"): journey.html `settleDates` works out both lines for every frame once: the evening (Hebrew day
  turned at sunset, English not yet) shows the next day whole, so a day changes once; a full-date stretch starts and ends
  on a day that stays up (no 8-9 Nisan before Yud Nisan, no 20-21 Kislev before "Kislev"); month-only stretches show
  outside full-date windows too (mitteler_rebbe's never did). Check: `CLIP=X node datecheck.js` (every date and how long it shows).
- **Prison:** the vision caption is up while the days run evenly (~0.4 s each) from 28 Cheshvan to 18 Kislev; no hold on
  18 Kislev. The camera pulls in on Peterburg between captions (1798 and 1800), so the names round Liozna don't slide
  through the text.
- **Minsk** off the map from Tammuz 5558 (while off the picture); the 1797-98 camera move finishes before the informing
  caption. No dot or name under any caption there now.
- **Kremenchug** an ordinary town in mitteler_rebbe (Lubavitch the only 'hq', from Ches-Yud Elul 5573); named at the end of
  alter_rebbe (its 'end' view half a degree south in both clips, above the last caption), so the join is clean.

### Settled (the owner approved or chose; don't undo)
- **Partitions of Poland as a push**, no occupation look ("It's fine"): the new holder's colour sweeps in from its old
  border over 1.5 s with the border line on its edge (journey.py `push_data`; journey.html `pushPiece`, `pushBorders`;
  alter_rebbe.py 'push': 1772 and 1793 from the day, Courland and Oct 1795 in the 1.5 s before). A name ending that
  day (POLAND–LITHUANIA, COURLAND) fades during the push.
- **T'chum HaMoshav** (never "Pale"): its line from the 1791 decree, growing with the decrees of 1794 and the 1795 and
  1807 land (pale_dated.py; no partition land before its decree); its name at one fixed spot in its middle (30.1, 51.2)
  in both clips.
- **Name sizes:** the Chabad headquarters of the time biggest (×1.3, 'hq': Liozna 1772, Liadi 1801, Lubavitch 1813),
  bold (places important to Chabad at the time), a middle size ×0.82 ('tiers' … 'mid': e.g. Lubavitch, Peterburg,
  Vitebsk, Horodok), regular ('small'). The owner: "Big needs to be for towns that were actually important to chabad at
  the time." Piena regular, never bold ("it just happens to be where he died"). CANADA unnamed.
- Names never pop or fade on the picture and never sit cut off (sliding with the camera is fine); country names in the
  middle of the country; names clear of the route.
- One steady continuous camera, his dot well inside the picture. Clips join seamlessly.
- Captions: present tense; no dates in captions except yomei d'pagra; no "the chassidim" as an entity; nothing on
  efforts to save Russian Jews; no Brandeis; not up too long; about the region, not partition politics.

### Building (the working folder is not kept between sessions)
```
bash work/video/design/journey/setup_workdir.sh WORK
tar xf work/video/design/journey/built/maps_1745_1813.tar -C WORK/design/out   # the built 1745 and 1813 maps
tar xf work/video/design/journey/built/workdir_regen.tar -C WORK   # (Dec 20) the 1813 map with the 1831-1885 and 1922 changes,
#   every front-line file (zones*.bin/json), film.json (set C1929) and land.json (Natural Earth 10m land); over the tar above
#   pip install shapely pyproj numpy scipy pillow opencv-python-headless pyshp   (a new machine has none of them)
# (setup_workdir.sh also unpacks the 1820s roads to WORK/roads and copies roads_extra/)
cp work/video/design/journey/{journey.html,journey.py,lastnames.js,pale_dated.py,carrycheck.js,probexy.js,dotcap.js,seqj.js,datecheck.js,capnames.js,capcheck.js,datenames.js,drawcheck.js,shootj.js,capmoves.py} WORK/design/
cp work/video/design/journey/journeys/*.py WORK/design/journeys/
cd WORK/design && export NODE_PATH=$(npm root -g)
timeout 2500 python3 -I journey.py alter_rebbe     # ~4 min
python3 -I zones1812.py                            # the French zone of 1812, before the first alter_rebbe build
CLIP=alter_rebbe node lastnames.js                  # the join for mitteler_rebbe; after every alter_rebbe build
timeout 2500 python3 -I journey.py mitteler_rebbe
CLIP=mitteler_rebbe node lastnames.js               # the join for tzemach_tzedek; after every mitteler_rebbe build
timeout 2500 python3 -I journey.py tzemach_tzedek
CLIP=tzemach_tzedek node lastnames.js               # the join for maharash
timeout 2500 python3 -I journey.py maharash
CLIP=maharash node lastnames.js                     # the join for rashab
timeout 2500 python3 -I journey.py rashab           # needs out/zones1915.bin (python3 -I zones1915.py) and out/w1915.json
```
- Edit in the repo (`work/video/design/journey/`), copy to WORK/design, build there.
- Checks: `rm -f out/drawcheck_X.txt; CLIP=X node drawcheck.js` (pops, fades, cut names, route through names);
  `CLIP=mitteler_rebbe node carrycheck.js | grep -v "f0 1.00 at .*after 1.00"` (the join); `CLIP=X node capcheck.js`; `CLIP=X node datecheck.js`; `CLIP=X node capnames.js`;
  stills `CLIP=X node shootj.js 55.8 139.6` → out/j_X_T.jpg; preview frames `CLIP=X OUT=dir node seqj.js t0 t1`.
- Render (one at a time: renders share /tmp/journey_stage and a second one started alongside fails, FileExistsError; from the repo root): `JW=WORK/design CLIP=X modal run work/video/modal/render_modal.py
  --pieces 32` → WORK/design/out/X.mp4 (a 404 for w1813_wateralpha.png is harmless); compress with
  `ffmpeg -c:v libx264 -preset slow -crf 22 -pix_fmt yuv420p -movflags +faststart`, copy into
  work/video/design/journey/, commit, send.
- The maps, if they ever need remaking: `dated_clio.py REPO w1745|w1813`, then for w1813 `fix_south.py w1813`, then
  `journey/pale_dated.py w1745|w1813 data/history-pale-provinces-1897.geojson`, then `dated_1920s.py w1813` (the borders of
  1929 on 30 Dec 1922, for the Frierdiker Rebbe's pieces), run in WORK/design. `journey/extend_south.py w1813 400` made the
  map taller (Dec 16; frames.json has the new size and centre). The tar in built/ has the maps as they now are.

## 4. Other parts of the project (not active now)
- **The live map site** (`web/`, built by `scripts/`): see `docs/PLAN.md` and the archive for its rules (head shliach
  names never shortened, HY"D for shluchim murdered al kiddush Hashem, which shetach each country is in, etc.).
- **Founding years (the US & Canada dots), Dec 15:** 1,900 listings, 1,719 dots. 1,019 high (54%), 498 medium,
  335 low, so high + medium is 80%; only 25 dots have no year at all. The owner's plan if research stops: the
  less-sure ones still go in the video, folded into the counts for their country or shetach rather than shown as
  dated dots. Status table: `python3 work/founding-years/status.py` → work/founding-years/STATUS.md.
- **Founding years** of centers (`work/founding-years/`) and **the history captions** (`work/history/captions.py`,
  built with build_records.py → build_lives.py → scripts/build-research.py): details in the archive.

## 5. Security
- Never commit tokens; the Apify token stays out of the repo. Keep the owner's own videos, frames of them, copyrighted
  book PDFs and OCR text out of the repo. Never send the owner's email anywhere.
