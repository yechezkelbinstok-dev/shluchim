# Journey clips (work in progress): the Frierdiker Rebbe's tours, 1929-30
A general engine for a journey on the map, made from the 1812 clip (../flight1812). Same daylight design.
- `journey.py NAME`: reads `journeys/NAME.py` (places, dated legs with mode rail/road/sea and waypoints, holds, captions) and
  works out every frame: the route along the rails (roads.py routing on Natural Earth railroads, data/naturalearth_roads),
  when he is where, one smooth clock (monotone cubic), the camera (the leg under way fills the screen; during a stay it glides
  to the next leg), captions. Writes `out/NAME_clip.json`.
- `journey.html?clip=NAME`: draws a frame (pure in t). Tints and state lines are cut out of the water with
  `out/<canvas>_wateralpha.png`. Rails solid, sea lanes dashed; each town lights up when reached and grows while he is there.
- `CLIP=us1930 node shootj.cjs 1 10 20` stills; `CLIP=us1930 node render_journey.cjs out/us1930.mp4 4` the video (60 fps).
- Run from a folder that has `fonts/plex` and `out/` (the design scratch folder; the built America canvas is in `out/` here).

## America, Elul 5689 - Tammuz 5690 (journeys/us1930.py) - state at hand-off
Built: canvas `w1930us` (spec in ../frames.json; base, map json, water mask in out/), clip data out/us1930_clip.json (73 s).
Rendered: us1930.mp4 (73 s, 60 fps; render_journey.cjs writes out/us1930.mp4 at crf 16, about 200 MB, and the copy here is
that re-encoded with ffmpeg -preset slow -crf 21 to fit GitHub). Dates, times and what is inferred are commented in
journeys/us1930.py (veyadata route usa1929). Fixed before the render:
1. Detroit - St. Louis is drawn by Toledo and Indianapolis (the Big Four line); by Fort Wayne and Lafayette it looped
   through Chicago, as the Natural Earth rails lack the Wabash west of Lafayette.
2. The 1929 border set (Cliopatria) drew the Canada - US line round the lakes and rivers as a staircase. fix_border.py puts
   Natural Earth's line and the two countries' outlines for the tints into out/w1930us.json (the border there is the same
   as in 1929). Re-run it if the canvas is rebuilt.
Left as is: faint rectangular steps in the relief south of Lakes Erie and Ontario are in the base image (the elevation
data), not the overlay; fixing them means rebuilding the terrain.
Run from this folder (journey.py and the .cjs scripts find their files from here; node needs NODE_PATH=$(npm root -g)):
python3 journey.py journeys/us1930.py; CLIP=us1930 node shootj.cjs 30 46.5; CLIP=us1930 node render_journey.cjs out/us1930.mp4 4

## Eretz Yisroel, Tammuz - Elul 5689 (not started)
veyadata route `eretz` (62 stops with dates and how he travelled): Riga - Berlin - Prague - Vienna - Udine - Trieste by train;
ship to Brindisi and Alexandria; train by Benha and Kantara (Suez canal) to Lod and Jerusalem; by car to Tzfas, Meron,
Teveria, Chevron, Kever Rochel, Tel Aviv, Petach Tikva, Bnei Brak; back by train to Alexandria, ship to Trieste, train to
Munich, Baden-Baden, Paris, Le Havre. Needs two canvases in one projection (Europe and the Mediterranean, and Eretz Yisroel
close up) with the camera passing from one to the other, and rails for Europe, Egypt and Palestine (check Natural Earth's
railroads cover them; ne_roads download in the design notes). Captions exist: captions.py, vey-route-eretz.
