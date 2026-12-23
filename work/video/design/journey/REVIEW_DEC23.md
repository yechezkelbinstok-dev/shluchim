# The owner's review of the Dec 23 films (film_part1/2/3.mp4): every item, in the order sent

Times are in the film named. Status: open until fixed and checked in a render.

1. **Part 1, 1:08** (19 Kislev 5533, 15 December 1772): border lines in Prussia are broken: a short line stands
   inside Prussia ending in the middle of the land, and the line by Danzig stops before it reaches the sea. (open)
2. **Part 1, ~1:24-1:30** (1774, the Baltic coast by Shavel and Kovno): the borders of Lithuania with Courland and with
   Prussia stop short of the coast, and the country colours leave a strip of land along the sea. The owner expects
   this all over. Likely one cause (the country shapes coarser than the coastline): fix at the source for every border
   set, then check every coast in all three films. (open)
3. **Part 1, ~1:24-1:31** (Liozna to Vilna, to make peace with the Vilna Gaon): the journey does not feel fluid,
   "somewhat glitchy"; it should feel beautiful and smooth. Measured: no dropped or doubled frames, the camera and the
   red line speed up and slow down smoothly, text moves by fractions of a pixel. So the roughness is the pacing (items
   4-5): short camera swoops (2-4 s, pans up to 380 px/s, quick zooms) between stops, lines at different speeds. (open)
4. **Part 1, ~1:33-1:37** (1776, Liozna to Horodok, nasi of the chassidim in Lithuania): an insanely fast jump. Measured:
   a 3.4 s zoom in (1.26 -> 2.39) straight into a 1.8 s line, then a zoom back out 3 s later. (open)
5. **All films: uniform pace.** Ordinary journeys (no caption or discussed reason to differ) should go at one
   consistent speed. Measured in Part 1: the red line runs anywhere from 52 to 680 px/s on the picture (mostly 300 or
   420; the flight of 1812 500-680; Kostroma 650; Rostov 76-186), camera moves last 2-10 s with pans of 75-380 px/s.
   Make one standard pace for lines and camera moves, keep only the deliberate exceptions, and list those. (open)
6. **Part 1, ~1:39-1:45** (the pan away from Liozna and Horodok before he sets out for Eretz Yisroel): looks glitchy
   (the owner will check another player too). Measured: 5.8 s, zoom 2.39 -> 0.64, pans to 230 px/s. Check this one for
   shimmer in the terrain and thin lines while zooming out (that looks glitchy even with smooth frames). (open)
7. **Pace overall: "a little too fast"**, not slow, just a bit slower than now (with item 5's uniform pace). (open)
8. **Part 1, 3:14-3:46** (the Alter Rebbe in Peterburg, 1798): RUSSIAN EMPIRE runs over Lake Ladoga; bad placement.
   Cause: nameplan2.py has no check for lakes (a lake inside a country counts as its land). The same view at 4:05-4:21
   has the name on open land south-east of Peterburg (screen 1250,683): use that. Add lakes to the planner as places a
   name may not stand, then check every country name in all three films for water under it. (open)

Asked, no answer yet:
- Part 1, 2:42: POLAND–LITHUANIA stays up about a second after Poland's last land is gone. Take it off with the land?

Taken back by the owner: PRUSSIA off centre at Part 1, 2:42 (the camera pans right after; leave it).
