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

## Design 6 (Dec 11): more frames, the Tchum, the 1915 front
Frames `*_v6.jpg`: birth 1745, Lubavitch 1754 (close-up), Mezritch 1764 (mid-journey), arrest 1798, leaving Lubavitch 1915,
New York 1929, Washington and Chicago 1930.
- Russia now has a real tint (sage); Ottoman lilac; Germany blue-grey; Austria ochre.
- Pale of Settlement (`pale.py`): the 15 provinces in 1897 borders (`data/history-pale-provinces-1897.geojson`, Heidelberg 1897
  census GIS, CC BY 4.0) cut to Russia's territory that year, shown 1791-1917 only; before 1794 only Belarus and New Russia.
  Drawn as a thin warm line with a faint italic name: it is not a country.
- 1915: the area held by Germany and Austria-Hungary on the frame's day (from data/history-front-1915.geojson) greyed on land;
  the front is the part of its edge that runs through Russia.
- Journeys: the current leg starts at the last place he was in; a leg not yet finished ends in a small dot.
- Relief is calmer when zoomed in (exaggeration 4 x k^-0.35). Elevation tile level is picked per frame (z7-z10).
- `terrain.py` samples the Natural Earth II colour per frame; `labels.py` places country and region names by lon/lat.
Order: design.py -> terrain.py -> fix_lakes.py, fix_rivers.py, merge_borders.py, pale.py, labels.py -> base.py -> node shoot6.js NAMES.

## Design 7 (Dec 11): the 1915 front done properly, occupation zones, a clear Pale outline
- The front is no longer the rough video trace. `work/history/front_1915_autumn.json` holds the line of late Oct 1915 to June 1916,
  built from the rivers it ran along (Dvina from Riga to Jakobstadt, Styr) and waypoints through the known positions, with the
  sources and town checks written in the file. `front.py` builds the line and splits the pre-war borders by it.
- 1915 frame uses the pre-war borders (Cliopatria 1908; its 1915 slice still shows Galicia as Russian). Russian land behind the
  line is "Held by Germany" (Ober Ost and the Warsaw zone) or "Held by Austria-Hungary" (Lublin zone: Lublin, Radom, Kielce
  provinces; Volhynia simplified to Austrian), in the occupier's colour, lighter and finely hatched. Russia still held a strip of
  Austrian Galicia (Tarnopol), shown the same way in Russia's colour. The front is the strongest line on the map.
- Germany and Austria-Hungary are named in their own countries; the zones have no names (the colour and hatch say it).
- Where enemy-held land exists, the Pale outline is drawn only on land Russia still holds, so it stops at the front.
- Pale of Settlement: a clear warm outline (2 px) with a faint band inside, no fill; italic name.
- The Pale is drawn until August 1915 only: that month the war let Jews live in towns of the interior, so it ended in effect
  (formally abolished in 1917). The Oct 1915 frame has no Pale.
- Pre-war borders that now run inside held land (Germany / German-held Russia, Austria / Austrian-held land) are drawn faint.
- Slivers left where the 1897 province outlines and the border data disagree go to the zone they touch.
