# Tracing fronts from the owner's map videos

The owner's three videos ("Napoleonic Wars / World War I / World War II Every Day with Army Sizes") share one fixed map.
It is a **Miller** projection: plain Web Mercator only fits if squashed about 12% vertically; Miller fits unstretched (about
90% of land/sea pixels agree; the rest is the video's rivers, lakes, numbers and borders).

1. `fitmill.py frame.rgb land.json fit.json` fits scale and offset of Miller to Natural Earth land (sea colour 215,224,238).
   `overlay.py` draws real coastlines on a frame to check by eye. The fit is tightest over Russia and central Europe; Britain,
   near the corner, is off by 10-15 km.
2. Dates: the WWI video runs at about 2.5 days a second; each frame's date stamp is read with tesseract (crop 330x110 at 20,10,
   negated, doubled) and wins over the estimate when within 3 days.
3. `cp_mask.py` cuts out the Central Powers' olive (HSV hue 20-72, sat >= 25, val <= 200, so fading-in gains count once closer
   to olive than to Russian blue), fills white labels from the neighbourhood, and turns the area into lon/lat polygons.

Output: `data/history-front-1915.geojson` (one area per day, 26 Apr - 31 Oct 1915). Check image: `front1915_check.png`.
The videos themselves are not in the repo (Google Drive folder from the owner, Dec 11).
