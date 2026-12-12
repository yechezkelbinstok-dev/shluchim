# Journey clips (work in progress): the Frierdiker Rebbe's tours, 1929-30
A general engine for a journey on the map, made from the 1812 clip (../flight1812). Same daylight design.
- `journey.py NAME`: reads `journeys/NAME.py` (places, dated legs with mode rail/road/sea and waypoints, holds, captions) and
  works out every frame: the route along the rails (roads.py routing on Natural Earth railroads, data/naturalearth_roads),
  when he is where, one smooth clock (monotone cubic), the camera (the leg under way fills the screen; during a stay it glides
  to the next leg), captions. Writes `out/NAME_clip.json`.
- `journey.html?clip=NAME`: draws a frame (pure in t). Tints and state lines are cut out of the water with
  `out/<canvas>_wateralpha.png`. Rails solid, sea lanes dashed; each town lights up when reached and grows while he is there.
- `CLIP=us1930 node shootj.js 1 10 20` stills; `CLIP=us1930 node render_journey.js out/us1930.mp4 4` the video (60 fps);
  `CLIP=us1930 node pairj.js 588` what changes between two frames (in the page itself).
- Run from a folder that has `fonts/plex` and `out/` (the design scratch folder; the built America canvas is in `out/` here).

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

## Eretz Yisroel, 22 Tammuz - 6 Elul 5689 (journeys/il1929.py): eretz1929.mp4, 102 s, 1080p60
One continuous shot, no cuts or fades (the first version, three parts joined by dissolves, was rejected).
- Riga - Berlin - Prague - Vienna - Udine - Trieste by train, by ship by Brindisi to Alexandria, by train by Benha to Kantara and
  across Sinai to Eretz Yisroel; there, the car trips (Tzfas, Meron, Teveria; Kever Rochel, Migdal Eder, Chevron; Tel Aviv, Yaffo,
  Petach Tikva, Bnei Brak, Rechovos, Mikveh Yisroel); back by Lod, Sinai, Cairo, Alexandria, by ship to Trieste, by train by
  Munich to Baden-Baden, Paris, Le Havre. Out of Trieste the line is not recorded: drawn over the rails he came by as far as
  Villach, then by Salzburg to Munich, so the two do not cross in a knot. Stops, dates and how he travelled from veyadata route eretz (journeys/il1929common.py
  has the sources).
- One map: the Europe canvas w1929eu, and over it, in the same projection, a sharper Eretz Yisroel map (w1929il2, colour-matched
  to it with match_detail.py) that comes in as the camera closes in (detail_zoom). North stays up.
- In Eretz Yisroel, real stops are full places; stations only passed through (Be'er Yaakov, Battir, Shechem, Afula) are small marks. Far out only the main places keep their names; the others come in as
  the camera closes in (major, minor_zoom).
- One steady pace ON SCREEN ('speed': 300 px/s), easing only where he stops: the clock is worked out from how long each trip is
  on screen at the zoom of the moment, so a trip never races off after a stay and crawls at the end (the first renders did:
  up to 1,200 px/s leaving Yerushalayim). The camera's moves between set views each take as long as they need to stay under
  450 px/s ('cam_speed'); where two moves overlap, the trips under way get more time. A few passes settle timing and camera.
  speed.py prints the fastest moments of a clip (head and map, px/s). The short hops round Tel Aviv are smooth arcs.
- Europe and Egypt: he goes straight through ('through'), no stops shown, no slowing; their names are the map's own.
- Captions: only the four approved steps of veyadata route eretz (work/history/captions.py VOICE).
- The Sinai railway of 1929 (Kantara - Romani - Bir el-Abd - Mazar - El Arish) is not in today's rail data: drawn through its
  stations. Car trips on Natural Earth's main roads.
- The 1929 Dead Sea is one sea (southern basin full) and the Hula lake is there: fix_lakes_il.py (approximate shores).
- Town names as Yidden say them; the Mandate is labelled Eretz Yisroel.
- Checked: a frame a second through the whole clip.
- il1929a/b/c.py and the w1929il canvas are the old three-part version, kept for reference.

## America: changes since the render
journeys/us1930.py now has only the five approved caption steps (arrival; travels; Chicago; Hoover; sailing home). The others
(Philadelphia and Baltimore, Brandeis, Detroit, the Governor in Boston) are out; the January trip to Washington stays.
us1930.mp4 here is the earlier render and still has them, until it is rendered again.
