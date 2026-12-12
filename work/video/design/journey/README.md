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

## Eretz Yisroel, Tammuz - Elul 5689 (not started)
veyadata route `eretz` (62 stops with dates and how he travelled): Riga - Berlin - Prague - Vienna - Udine - Trieste by train;
ship to Brindisi and Alexandria; train by Benha and Kantara (Suez canal) to Lod and Jerusalem; by car to Tzfas, Meron,
Teveria, Chevron, Kever Rochel, Tel Aviv, Petach Tikva, Bnei Brak; back by train to Alexandria, ship to Trieste, train to
Munich, Baden-Baden, Paris, Le Havre. Needs two canvases in one projection (Europe and the Mediterranean, and Eretz Yisroel
close up) with the camera passing from one to the other, and rails for Europe, Egypt and Palestine (check Natural Earth's
railroads cover them; ne_roads download in the design notes). Captions exist: captions.py, vey-route-eretz.
