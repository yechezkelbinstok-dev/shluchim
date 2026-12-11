# Film v1 (Dec 11): from the Alter Rebbe's birth to Yud Shevat 5710, about 16 minutes

`film_v1.mp4` is a smaller copy (CRF 28) of the render; the full-quality one (153 MB) is over GitHub's file limit.
- `build_film.py` makes film.json: Natural Earth 10m land/lakes/big rivers, a border set per scene year (Cliopatria at its
  own detail; Stanford's month maps from Feb 1938), the 1915 front by day, and 101 scenes from data/history-lives.json
  (each caption step is a scene; its places, journey stops and dates come from data/history-records.json). `post.py` patches
  the Hebrew quote marks and adds Mezhibuzh to the birth.
- `film.html` draws any moment t: azimuthal-equidistant map re-centred on the camera, years-only date roll between years,
  journey lines with a moving head, the 1915 front shaded when the date is inside it.
- Render: `node render3.js START END 25` (PNG frames; a full run is about 60 GB, which filled the disk) or `render4.js`
  (JPEG, far smaller). Encode in 1,000-frame pieces and delete the frames as you go (finish.sh), then concat and add music.
- Next: render scene by scene and reuse unchanged scenes; quick half-size previews; stills per scene.
