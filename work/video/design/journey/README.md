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
- A caption for each stage from the records: arrival, Philadelphia and Baltimore, Justice Brandeis, Chicago, Detroit,
  the Governor in Boston, Hoover, sailing home.
- Detroit - St. Louis drawn by way of Chicago, the St. Louis express by Pittsburgh and Philadelphia: the lines are not
  recorded (said so in the itinerary).
- Checked: a frame a second through the whole clip; pairj.js shows the only single-frame changes are the date text.

## Eretz Yisroel, 22 Tammuz - 6 Elul 5689 (journeys/il1929a, b, c): eretz1929.mp4, 67 s, 1080p60
Three parts joined by one-second dissolves (ffmpeg xfade): (a) Riga - Berlin - Prague - Vienna - Udine - Trieste by train, by ship to
Brindisi and Alexandria, by train by Benha to Kantara and across Sinai, on the Europe canvas w1929eu; (b) in Eretz Yisroel on its
own canvas w1929il; (c) back by Kantara, Cairo and Alexandria, by ship to Trieste, by train by Munich to Baden-Baden, Paris,
Le Havre. Stops, dates and how he travelled from veyadata route eretz (journeys/il1929common.py has the sources).
- The Sinai railway of 1929 (Kantara - Romani - Bir el-Abd - Mazar - El Arish) is not in today's rail data: drawn through its
  stations. Car trips in Eretz Yisroel on Natural Earth's main roads.
- The 1929 Dead Sea is one sea (southern basin full, the Lisan, the Lynch Strait), and the Hula lake is there (drained in the
  1950s): fix_lakes_il.py, outlines drawn from the known shores (approximate).
- Town names as Yidden say them (Yerushalayim, Chevron, Tzfas, Teveria, Rechovos, Yaffo, Aza...); the Mandate is labelled
  Eretz Yisroel (the 1929 border set lumps it into "British Africa").
- Captions: setting out from Riga (the Rebbe with him from Berlin to Italy); by ship and across Sinai; Beis Av, kriah and the
  Kosel; Hei Av, the Arizal's yahrzeit, Tzfas and Meron; Kever Rochel and Chevron; Tisha B'Av on Har HaZeisim; Tel Aviv,
  Petach Tikva, Bnei Brak; Tes-Zayin Av, leaving. A pause in a stay is possible now ('holds' at any date).
- Not shown: the news of the riots that reached him on the ship (the owner does not want such things in the clips).
Assemble: render the three with render_journey.js, then
ffmpeg -i out/il1929a.mp4 -i out/il1929b.mp4 -i out/il1929c.mp4 -filter_complex "[0:v][1:v]xfade=transition=fade:duration=1:offset=A-1[ab];[ab][2:v]xfade=transition=fade:duration=1:offset=A+B-2" ...

## America: changes since the render
The Brandeis caption is out of journeys/us1930.py (the owner's wish; the January trip to Washington stays, without a caption).
us1930.mp4 here still has it until the next render.
