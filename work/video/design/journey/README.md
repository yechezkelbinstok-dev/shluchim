# Journey clips (work in progress): the Frierdiker Rebbe's tours, 1929-30
A general engine for a journey on the map, made from the 1812 clip (../flight1812). Same daylight design.
- `journey.py NAME`: reads `journeys/NAME.py` (places, dated legs with mode rail/road/sea and waypoints, holds, captions) and
  works out every frame: the route along the rails (roads.py routing on Natural Earth railroads, data/naturalearth_roads),
  when he is where, one smooth clock (monotone cubic), the camera (the leg under way fills the screen; during a stay it glides
  to the next leg), captions. Writes `out/NAME_clip.json`.
- `journey.html?clip=NAME`: draws a frame (pure in t). Tints and state lines are cut out of the water with
  `out/<canvas>_wateralpha.png`. Rails solid, sea lanes dashed, air dotted; a stop's dot and name come in when he reaches it.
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

## Eretz Yisroel, 22 Tammuz - 6 Elul 5689 (journeys/il1929.py): eretz_yisroel1929.mp4, 101.5 s, 1080p60
Rendered with the fixes listed in HANDOFF_WW2.md (names decided frame by frame, 5 s pause in Yerushalayim); checked at
2 frames a second and with jumps.py. speed.py shows the head above 300 px/s twice, briefly (about 450 px/s at 8.5 s, Berlin
to Prague, and at 92.6 s, the way home through Europe). Share copy at crf 21.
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
  Tel Aviv to the sea side, Bnei Brak above its dot). Who shows is decided frame by frame: only names already on the map
  compete (a stop's name from the moment he reaches it); stops win over countries, marks, towns and regions; a name that is
  showing keeps its room before a newcomer of its kind gets it, and a hidden name needs a little more room than a showing one
  keeps, so small zoom wobbles change nothing. A name fades in after it gets room and is gone before it would lose it; a
  showing under 1.5 s is dropped. Names also fade before the date, the caption and the edge of the picture.
  probeq.js / probeb.js / probet.js / probej.js say when a name shows and why.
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

## America: changes since the render
journeys/us1930.py now has only the five approved caption steps (arrival; travels; Chicago; Hoover; sailing home). The others
(Philadelphia and Baltimore, Brandeis, Detroit, the Governor in Boston) are out; the January trip to Washington stays.
us1930.mp4 here is the earlier render and still has them, until it is rendered again.

## The Rebbe Rashab leaves Lubavitch for Rostov, 16-26 Cheshvan 5676 (journeys/ru1915.py): ru1915.mp4, 31.8 s, 1080p60
Rendered on Modal (work/video/modal/render_modal.py) from the final clip data; checked at 2 frames a second, jumps.py and
speed.py (the head passes 300 px/s once, 395 px/s for a moment at 13.7 s as the train sets off and the camera turns north).
The share copy is the render re-encoded at crf 21.
One continuous shot, same engine and rules as the Eretz Yisroel clip.
- It opens on 10 July 1915 and shows the German and Austrian advance of that summer day by day at a steady pace (8 s, 10 Jul
  to 8 Oct), the front moving and the occupied land taking the occupier's colour and hatching, until the front stops in
  October; then the trip. The days: out/zones1915.bin from zones1915.py (rebuilt in the work folder in 15 s, not kept in
  the repo): our day-by-day trace of the owner's "World War I Every Day" video (data/history-front-1915.geojson), kept to
  the Russian Empire's land, only growing, ending exactly on the October front. Checked against the dates the towns fell
  (Varsha 5 Aug, Kovno 18 Aug, Brisk 26 Aug, Grodno 2 Sep, Vilna 19 Sep; Riga, Dvinsk and Minsk held).
- Lubavitch by wagon to Rudnia (passed through, not marked), by train by Smolensk, Roslavl and Bryansk to Orel; eight days in
  Orel, where Rostov's community invites him; by train by Kursk and Kharkov to Rostov. Source: the Frierdiker Rebbe's own
  account (veyadata route move1915). He has the arrival on Wednesday 26 Cheshvan; Chabadpedia and the stamp in the Rebbe
  Rashab's passport say 28 Cheshvan. The clip follows his son's account. Hours not given are worked out (marked in the
  itinerary).
- Map w1915 (borders of 1908), the front of late October 1915 (work/history/front_1915_autumn.json, through front.py and
  pale.py): German- and Austrian-occupied land hatched (not named: the hatching shows it).
- Captions: the three approved steps (leaving with the German army approaching; Rostov's invitation in Orel; arriving and
  settling in Rostov), no dates.
- Railways: Natural Earth (today's lines; these ones date from the 1860s).

## WW2 (in progress): the rescue from Varsha 1939-40 (pl1939) and the Rebbe and Rebbetzin out of France 1940-41 (fr1940)
Itineraries, captions, maps and railways are done; the zones of who held the ground need two more traces from the owner's
video. Everything a next session needs, step by step, with the owner's rules: HANDOFF_WW2.md. To set up a work folder from
the repo: setup_workdir.sh.
