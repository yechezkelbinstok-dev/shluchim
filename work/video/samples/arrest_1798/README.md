# Sample scene: the Alter Rebbe taken from Liozna to Petersburg (12 s)

First look at the video's style, made for the owner on Dec 11 (no front lines). Output: `../sample_arrest.mp4`.
- Map: Lambert conformal conic (lat 45/60, lon 28); land, lakes and the larger rivers (scalerank <= 4) from Natural Earth 10m (public domain), clipped and simplified with mapshaper; state colours stretched to that coast; 1798 borders from
  data/history-borders.topojson (Cliopatria), only the lines shared by two states, dashed.
- Look: paper tones, water lines along the coast, grain and vignette; EB Garamond and Frank Ruhl Libre (Google Fonts, OFL, in fonts/).
- Caption: the step's words from work/history/captions.py. Music: the placeholder track, faded in and out.
- Build: put data.json into scene.html in place of JSON_DATA (save as scene_built.html), `node render.js 12` (Playwright,
  30 fps frames to frames/), then ffmpeg with the music.
