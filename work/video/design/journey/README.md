# Journey clips (work in progress): the Frierdiker Rebbe's tours, 1929-30
A general engine for a journey on the map, made from the 1812 clip (../flight1812). Same daylight design.
- `journey.py NAME`: reads `journeys/NAME.py` (places, dated legs with mode rail/road/sea and waypoints, holds, captions) and
  works out every frame: the route along the rails (roads.py routing on Natural Earth railroads, data/naturalearth_roads),
  when he is where, one smooth clock (monotone cubic), the camera (the leg under way fills the screen; during a stay it glides
  to the next leg), captions. Writes `out/NAME_clip.json`.
- `journey.html?clip=NAME`: draws a frame (pure in t). Tints and state lines are cut out of the water with
  `out/<canvas>_wateralpha.png`. Rails solid, sea lanes dashed, air dotted; his stops are on the map from the start.
- `CLIP=us1930 node shootj.js 1 10 20` stills; `CLIP=us1930 node render_journey.js out/us1930.mp4 4` the video (60 fps);
  `CLIP=us1930 node pairj.js 588` what changes between two frames (in the page itself).
- Run from a work folder made by `setup_workdir.sh WORKDIR` (fonts, scripts, built maps, railways in the places the
  itineraries expect).

## America, Elul 5689 - Tammuz 5690 (journeys/us1930.py): us1930.mp4, 61 s, 1080p60
Redone after the first render (another session's) was rejected: muddy khaki land, the camera re-zooming on every train,
twenty seconds of shuttling New York - Philadelphia - Baltimore, tangled Midwest lines.
- Shows where he stayed and how he got there; the one-day trips back to New York (14 and 24 Kislev, 13 Teves) are left out.
- A few calm set views (harbor, East Coast, the run to Chicago, the Midwest, all, New England), glided between ('camera' and
  'views' in the itinerary), instead of a zoom per leg.
- No tint on the United States (it is the whole stage), Canada light; borders and outlines from Natural Earth
  (fix_border_ne.py; the border has not moved since 1929, and the 1929 set drew it as a staircase round the lakes).
  Relief calmer (exaggerate 2.0 in the canvas spec). Route with a light casing; sea lanes dashed.
- Captions: see "America: changes since the render" below.
- Detroit - St. Louis drawn by way of Chicago, the St. Louis express by Pittsburgh and Philadelphia: the lines are not
  recorded (said so in the itinerary).
- Checked: a frame a second through the whole clip; pairj.js shows the only single-frame changes are the date text.

## Eretz Yisroel, 22 Tammuz - 6 Elul 5689 (journeys/il1929.py): eretz_yisroel1929.mp4, 106.3 s, 1080p60
Dec 13, rendered on Modal again:
- The kevarim caption is split in two (owner: he went to many more places than the kevarim; "hear him"):
  - from the Galil until he leaves Yerushalayim: "He prays at the kevarim of tzaddikim from Tzfas and Meron to Chevron,
    and meets the rabbonim and yeshivos of Yerushalayim";
  - from Motza to Lod: "In Tel Aviv and the moshavos, thousands come to hear him".
- Names: in Eretz Yisroel only his stops are drawn smaller (name_zone), and Yerushalayim not even those ('name_full'); the
  stations and towns (Battir, Be'er Yaakov, Aza, Yericho, Akko ...) keep their normal size (owner: they were too tiny).
- (Migdal Eder was briefly passed with no name; the owner wants it kept, so it is a stop again. The video here, rendered
  in between, does not have it: see "For the next render" below.)
- probeout.js: every stop one 'in' and one 'out'.
Earlier (Dec 12):
Dec 12, rendered on Modal (126 s) under the new name rules, with the owner's choice for crowded stops (his option 2): the
stops round Yerushalayim and Tel Aviv come in once, as the camera closes in on arrival (13-27 s), and go once at the last
pull-back (79-95 s); Yaffo and Bnei Brak only come in at the zoom on Tel Aviv (73 s). The camera never pulls back during
the tour: Yerushalayim -> Samaria -> the Galil and straight back to Chevron, all at zoom 11.4 or closer. The views jlm,
chevron, coast and telaviv are set so no name sits under the date or caption while the camera holds; Mikveh Yisroel ranks
above Yaffo (it was flickering as Yaffo came and went). The Tzfas caption starts when he reaches the Galil (11 Aug 12:00),
so the drive north has none. Names cross under the caption only while the map moves, 1 s at most. probeout.js: every stop
one 'in' and one 'out'. jumps.py: only blips where the date changes on a still map. speed.py: 438 px/s at most.
Share copy at crf 21.
One continuous shot, no cuts or fades (the first version, three parts joined by dissolves, was rejected).
- Riga - Berlin - Prague - Vienna - Udine - Trieste by train, by ship by Brindisi to Alexandria, by train by Benha to Kantara and
  across Sinai to Eretz Yisroel; there, the car trips (Tzfas, Meron, Teveria; Kever Rochel, Migdal Eder, Chevron; Tel Aviv, Yaffo,
  Petach Tikva, Bnei Brak, Rechovos, Mikveh Yisroel); back by Lod, Sinai, Cairo, Alexandria, by ship to Trieste, by train by
  Munich to Baden-Baden, Paris, Le Havre. Out of Trieste the line is not recorded: drawn over the rails he came by as far as
  Villach, then by Salzburg to Munich, so the two do not cross in a knot. Stops, dates and how he travelled from veyadata route eretz (journeys/il1929common.py
  has the sources).
- One map: the Europe canvas w1929eu, and over it, in the same projection, sharper maps that come in as the camera closes in
  ('layers'): w1929me (Mediterranean, from zoom 1.0-1.4), w1929il2 (Eretz Yisroel, 3.2-4.4) and w1929dan (the coast round
  Tel Aviv and the hills to Yerushalayim, 10-12.5), each colour-matched to the one under it with match_detail.py. The camera
  never zooms past what the map under it holds sharply ('sharp': 1.25). North stays up.
- In Eretz Yisroel, real stops are full places; stations only passed through (Be'er Yaakov, Battir, Shechem, Afula) are small
  marks. Every name has one look throughout (no growing dots, no highlighting) and is sized for a phone.
- Names (journey.html): each name's side is chosen once, clear of the route and of more important names (round Tel Aviv:
  Tel Aviv to the sea side, Bnei Brak above its dot). A name is on the map for the whole time it is in or near the picture,
  or not at all: it shows through a stretch of frames (from when it comes within 300 px of the picture until it leaves) only
  if, in every frame of it in which it is on screen, it is within its zooms (a town down to 1/1.25 of its own) and clear of
  the names already placed; stops first, then countries, marks, towns and regions. So no name comes or goes on screen when
  the camera stops, turns or zooms: it is already there when the camera reaches it and slides in and out with the map. His
  stops and the stations he passes are on the map from the start (not revealed as he reaches them). Each country's name has
  one version for the whole clip (the one from the map the camera spends most of the clip on), so it never cross-fades. No
  name fades on screen for any reason (the owner: names vanished before they left the frame). At the edge of the picture
  names slide out with the map; the date and the caption count like the edge: a name may pass under them while the map
  slides along (a stop for up to 2.5 s, any other name 1.25 s), and one that would stay under them longer is not on the map
  for that stretch. A stop that is no major town ('small' in the clip, Orel in 1915) is drawn just like a town.
- Towns are named only from the time they became places worth naming, on every map of the film (journey.py TOWN_FROM, with
  sources): Nevel only from the Tomchei Temimim branch of 5684 (so not in 1915), Netanya not in 1929 (founded February 1929
  by about forty settlers). One that comes to matter during a clip comes in at that moment, slowly.
  probel.js lists when each name shows; probeout.js lists names that fade while fully inside the picture (for 1915: none)
  and names passing under the date or caption, with how long.
- One steady pace ON SCREEN ('speed': 300 px/s), easing only where he stops: the clock is worked out from how long each trip is
  on screen at the zoom of the moment, so a trip never races off after a stay and crawls at the end (the first renders did:
  up to 1,200 px/s leaving Yerushalayim). The camera's moves between set views each take as long as they need to stay under
  450 px/s ('cam_speed'); where two moves overlap, the trips under way get more time. A few passes settle timing and camera.
  speed.py prints the fastest moments of a clip (head and map, px/s). The short hops round Tel Aviv are smooth arcs.
- Europe and Egypt: he goes straight through ('through'), no stops shown, no slowing; their names are the map's own.
- Captions: only the four approved steps of veyadata route eretz (work/history/captions.py VOICE). No dates in them (the date
  is on screen). The kriah caption waits until he reaches Yerushalayim.
- The Sinai railway of 1929 (Kantara - Romani - Bir el-Abd - Mazar - El Arish) is not in today's rail data: drawn through its
  stations. Car trips on Natural Earth's main roads.
- The 1929 Dead Sea is one sea (southern basin full) and the Hula lake is there: fix_lakes_il.py (approximate shores).
- Town names as Yidden say them; the Mandate is labelled Eretz Yisroel.
- Checked: two frames a second through the whole clip (contact sheets), and speed.py: the head stays at or under 300 px/s.
- il1929a/b/c.py and the w1929il canvas are the old three-part version, kept for reference.

## Riga to Riga, 22 Tammuz 5689 - Elul 5690 (journeys/rr1930.py): rr1930.mp4, 239.6 s, 1080p60
Dec 13: rendered on Modal again with the Eretz Yisroel changes above and the caption fixes: the New York, Chicago and Hoover
captions come up as he gets there (New York's stop 3.6 s, so it can be read); "by Elul" is now "in Elul" (he came home to
Riga in the middle of Elul). The share copy (crf 21) is over GitHub's 100 MB limit, so the videos in this folder are kept
with Git LFS (.gitattributes); GitHub's page for the file has the download button.
The two tours as one continuous shot: Riga - Eretz Yisroel (il1929's legs, views and captions) - across the Atlantic on the
France - America (us1930's legs and captions) - home on the Bremen and by Berlin to Riga.
- One main map for all of it, m1929 (Mercator, lon_0=-25: America to the Black Sea), built like the others from its own
  inputs (main1929/prep_inputs.py: Natural Earth land, lakes, rivers; the 1929 border set). The sharper maps of the two clips
  are redrawn in the same projection (main1929/warp_canvas.py) and colour-matched to the map under them; each brings its own
  outline (out/NAME_feather.png), which journey.html fades along and journey.py caps the zoom by. How: main1929/build.sh.
- The way home (veyadata usa1929 stops 33-40): the Bremen from New York, 21 Tammuz (17 Jul 1930), landing 27 Tammuz;
  Bremerhaven (the Bremen's port) and the train by Hannover are inferred; Berlin that evening; about three weeks in
  Marienbad, days not in the sources, so from August 1930 the date shows only the month ('month_only'); in Berlin by 11 Elul,
  left Sunday 14 Elul for Riga. In Europe he goes straight through, as on the way out.
- The ships' lanes are not recorded: drawn along the usual lanes, the way home a little north of the way out. Both crossings
  get more time ('stretch' on the leg) so the camera can pull back over the ocean and close in on the harbour as he lands.
- Names: a stop that has to make room for a moment is not taken off and put straight back (journey.html keeps the longer of
  two stretches less than 4 s apart); Worcester in the smaller type. probeout.js: every stop one 'in' and one 'out', but
  Worcester twice (New England twice, at the edge of the picture). speed.py: map at most 450 px/s; the head's peaks (to
  ~495 px/s) are where the camera turns while he moves, as in il1929.
- Captions: il1929's five and us1930's five.

## For the next render (owner, Dec 13: no new render for small changes; fold them into the next one)
In the itineraries but not yet in the videos here:
- us1930 and rr1930: two more approved captions, "He goes on to Detroit and St. Louis" (from his arrival in Detroit until he
  leaves St. Louis) and "In Boston the Governor receives him" (only once he is in Boston; Governor Frank G. Allen received
  him on 28 Sivan, Sefer HaSichos 5688-91, introduction), with a 2.4 s stop on arriving in Boston so it can be read.
  us1930 becomes 63.2 s, rr1930 243.9 s.
- il1929 and rr1930: Migdal Eder named again (il1929 108.2 s).
- Borders of 1915 and 1929 from CShapes 2.0 with hand fixes (Dec 14, owner's go-ahead; work/history/CSHAPES.md): finer
  lines; a line between Eretz Yisroel and Transjordan (and between Syria and Lebanon, and colonies in Africa), each coloured
  as its empire; Istria, Zara, Lussino, Fiume and the Dodecanese Italian; Narva Estonian, Teschen split, Lemberg Austrian in
  1915. ERETZ YISROEL and TRANSJORDAN (MOROCCO and ALGERIA) keep their map spots, as when the old set had them as one piece.
  Maps rebuilt in the work folder (main1929/reborder.py, merge_borders.py, pale.py w1915, zones1915.py, fix_border_ends.py).

## America: changes since the render
journeys/us1930.py now has only the five approved caption steps (arrival; travels; Chicago; Hoover; sailing home). The others
(Philadelphia and Baltimore, Brandeis, Detroit, the Governor in Boston) are out; the January trip to Washington stays.
Dec 13: rendered again on Modal with these five; Chicago and Hoover now come up as he arrives, and "in Elul" for "by Elul".

## The Rebbe Rashab leaves Lubavitch for Rostov, 16-26 Cheshvan 5676 (journeys/ru1915.py): ru1915.mp4, 28.4 s, 1080p60
Rendered on Modal (work/video/modal/render_modal.py, 59 s for 24 pieces) from the final clip data; checked with probeout.js
(no name fades on screen; Lubavitch passes under the date for 1.2 s as the camera heads south), jumps.py and speed.py (395
px/s for a moment at 12.2 s as the train sets off and the camera turns north). The share copy is the render at crf 21.
One continuous shot, same engine and rules as the Eretz Yisroel clip.
- It opens on 10 July 1915 and shows the German and Austrian advance of that summer at a steady pace (8 s, 10 Jul to 8 Oct),
  the front moving and the occupied land taking the occupier's colour and hatching, until the front stops in October; then
  the trip. The first caption is up from the start (the army approaching is what the advance shows). Only the year is shown
  (Hebrew and English; the Hebrew one turns at Rosh Hashana) until he sets out from Lubavitch, then the full date.
- The days: out/zones1915.bin from zones1915.py (rebuilt in the work folder in 25 s, not kept in the repo): our day-by-day
  trace of the owner's "World War I Every Day" video (data/history-front-1915.geojson), kept to the Russian Empire's land,
  only growing, ending exactly on the October front. The trace moves in uneven steps and is days off at some towns, so:
  each point's time is taken between weekly positions of the front (two schedules half a week apart, averaged); then bent,
  smoothly over about 50 km round each town, to the days the towns fell: Lublin 31 Jul, Chelm 1 Aug, Warsaw 5 Aug,
  Bialystok 13 Aug, Kovno 17 Aug (the trace had 25 Jul), Brisk 26 Aug, Lutzk 31 Aug, Grodno 3 Sep, Vilna 18 Sep (sources in
  zones1915.py; Pinsk, 16 Sep in the trace, has no source there and is left as traced); then a speed limit, no part of the
  front moving faster than 15 km a day (about 300 px/s on screen), fast stretches spread evenly before and after their
  date. Every town above falls within a tenth of a day of its date; out/zones1915_check.jpg shows the result on 12 days.
  Riga, Dvinsk and Minsk held.
- Lubavitch by wagon to Rudnia (passed through, not marked), by train by Smolensk, Roslavl and Bryansk to Orel; eight days in
  Orel, where Rostov's community invites him; by train by Kursk and Kharkov to Rostov. Source: the Frierdiker Rebbe's own
  account (veyadata route move1915). He has the arrival on Wednesday 26 Cheshvan; Chabadpedia and the stamp in the Rebbe
  Rashab's passport say 28 Cheshvan. The clip follows his son's account. Hours not given are worked out (marked in the
  itinerary).
- Map w1915 (borders of 1908), the front of late October 1915 (work/history/front_1915_autumn.json, through front.py and
  pale.py): German- and Austrian-occupied land hatched (not named: the hatching shows it). During the advance the camera
  holds a wide view (the war view), low enough that Warsaw, Brisk and Pinsk stay above the caption; small towns (rank 3)
  are not named at that zoom, and since no name comes in on screen, the ones round Lubavitch stay unnamed when it closes in.
- Captions: the three approved steps (leaving with the German army approaching, up from the start; Rostov's invitation,
  once he is in Orel; arriving and settling in Rostov), no dates. Orel is not named in them (the owner: it is on the map),
  and it is drawn like any other town (the owner: it is no major town).
- No idle waits (the owner): 1 s as he sets out from Lubavitch, 2.5 s in the middle of the Orel stay (about 4 s in Orel).
  The camera stays on Orel while the invitation caption is up and heads south only as he leaves, so no names cross it; the
  Orel view sits far enough north that Lubavitch is clear of the date.
- Railways: Natural Earth (today's lines; these ones date from the 1860s).

## WW2 (in progress): the rescue from Warsaw 1939-40 (pl1939) and the Rebbe and Rebbetzin out of France 1940-41 (fr1940)
Itineraries, captions, maps, railways and the zones of who held the ground are done (Dec 13: traced again from the owner's
video and drawn like the 1915 occupation). Everything a next session needs, step by step, with the owner's rules:
HANDOFF_WW2.md. To set up a work folder from the repo: setup_workdir.sh.

## Names as chassidim spell them (owner, Dec 13: "Otvotsk in the proper chassidishe spelling")
Otwock is Otvotsk everywhere (stop, caption, map). jewish_names.py also has Niezhin and Yekaterinoslav now (for the 1915
map). Maps built before a spelling was added get it at clip time: journey.py passes 'rename' (from jewish_names.py, not on
the American maps) and journey.html applies it to map town names (it also fixes double spaces such as "Washington,  D.C.").
Göteborg is spelled one way on the map and as a stop.
