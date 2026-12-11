# Still-frame designs (Dec 11)

Second direction after the owner's review of the first designs ("too AI"): flat clean base (land one neutral, sea one blue),
solid fills only for the states that matter, solid borders, terrain only on steep ground, a handful of chosen names per frame,
one accent colour for the story (a dot and a solid line; earlier legs lighter), dates under visited cities, and a solid bottom
band with the date on the left and the caption on the right. No grain, vignette, glows, dashes, kicker or rules.
Build: `python3 design.py frames.json` (projects a frame into pixels and samples Natural Earth's SR_HR shaded relief, which
is not in the repo), then `node shoot2.js o1_birth a3_chicago` renders `design2.html`.

## Design 5 (Dec 11): daylight, for the Rebbeim era
Frames: `o1_birth_v5.jpg`, `a3_chicago_v5.jpg`. Plan: daylight map for the Rebbeim; the map turns to night at the
shluchim era and the shluchim light up the world (that switch is the transition).
- Relief: our own hillshade from open elevation tiles (AWS Terrain Tiles, terrarium z8, about 400 m a pixel; data from
  SRTM, GMTED, ETOPO and others, credit "Terrain Tiles: Mapzen / AWS Open Data"), computed at twice screen size and brought down.
  `base.py` downloads the tiles to `../dem/tiles` and writes `out/NAME_base.png` (land colour field from Natural Earth II, blurred
  and pulled toward a warm neutral, times the hillshade; water lighter at the shore; one fine shore line).
- `fix_lakes.py`: lakes without reservoirs that are later than the frame's year (Natural Earth dam year; Kaniv added by hand).
  Water the vector lakes miss (Saginaw Bay) is taken from the Natural Earth II image, only where it joins real water.
- `merge_borders.py`: borders with vassals folded into their overlord (Zaporozhian Host, Sloboda Ukraine, Moldavia...).
- `fix_rivers.py`: rivers keep their size, drawn heavier for big rivers.
- `design5.html` + `shoot5.js`: faint country tints multiplied over the relief; IBM Plex Sans / Plex Sans Hebrew (OFL, in fonts/plex);
  map names dark with a soft paper glow; journey legs as gentle arcs (the exact road or rail is not known); no notes under places.
Order: design.py (frames.json) -> fix_lakes.py, fix_rivers.py, merge_borders.py -> base.py -> node shoot5.js NAMES.
