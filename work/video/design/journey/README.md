# Journey clips (work in progress): the Frierdiker Rebbe's tours, 1929-30
A general engine for a journey on the map, made from the 1812 clip (../flight1812). Same daylight design.
- `journey.py NAME`: reads `journeys/NAME.py` (places, dated legs with mode rail/road/sea and waypoints, holds, captions) and
  works out every frame: the route along the rails (roads.py routing on Natural Earth railroads, data/naturalearth_roads),
  when he is where, one smooth clock (monotone cubic), the camera (the leg under way fills the screen; during a stay it glides
  to the next leg), captions. Writes `out/NAME_clip.json`.
- `journey.html?clip=NAME`: draws a frame (pure in t). Tints and state lines are cut out of the water with
  `out/<canvas>_wateralpha.png`. Rails solid, sea lanes dashed; each town lights up when reached and grows while he is there.
- `CLIP=us1930 node shootj.js 1 10 20` stills; `CLIP=us1930 node render_journey.js out/us1930.mp4 4` the video (60 fps).
- Run from a folder that has `fonts/plex` and `out/` (the design scratch folder; the built America canvas is in `out/` here).

## America, Elul 5689 - Tammuz 5690 (journeys/us1930.py) - state at hand-off
Built: canvas `w1930us` (spec in ../frames.json; base, map json, water mask in out/), clip data out/us1930_clip.json (73 s).
Stills checked; no full render yet. Dates, times and what is inferred are commented in journeys/us1930.py (veyadata route
usa1929). Known to fix before rendering:
1. Detroit - St. Louis: the waypoints (Fort Wayne, Lafayette) make an odd loop south of Chicago; the Natural Earth rails lack
   the Wabash line west of Lafayette. Try fewer waypoints or a plain shortest path, and look at it.
2. The 1929 border data (Cliopatria) draws the Canada - US line through the Great Lakes as a staircase; mask the borders out
   of the water too (layer() in journey.html), or draw the lake boundary smoother.
3. Watch the whole clip (contact sheet every half second, and ../flight1812/jumps.py on the render) before sending.

## Eretz Yisroel, Tammuz - Elul 5689 (not started)
veyadata route `eretz` (62 stops with dates and how he travelled): Riga - Berlin - Prague - Vienna - Udine - Trieste by train;
ship to Brindisi and Alexandria; train by Benha and Kantara (Suez canal) to Lod and Jerusalem; by car to Tzfas, Meron,
Teveria, Chevron, Kever Rochel, Tel Aviv, Petach Tikva, Bnei Brak; back by train to Alexandria, ship to Trieste, train to
Munich, Baden-Baden, Paris, Le Havre. Needs two canvases in one projection (Europe and the Mediterranean, and Eretz Yisroel
close up) with the camera passing from one to the other, and rails for Europe, Egypt and Palestine (check Natural Earth's
railroads cover them; ne_roads download in the design notes). Captions exist: captions.py, vey-route-eretz.
