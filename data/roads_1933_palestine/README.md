# Motor roads of Eretz Yisroel, 1933

`motor_roads_1933.geojson`: the first and second class motor roads of the **Survey of Palestine Motor Map, second edition, 1933**
(1:500,000, compiled under F. J. Salmon, Director of Surveys), traced from the Stanford Libraries scan (PURL jk167pn1365,
https://purl.stanford.edu/jk167pn1365). It is the nearest official road map to the Frierdiker Rebbe's visit of 1929, and replaces
Natural Earth's present-day world-scale roads for the 1929 car rides (journeys/rr1930.py, journeys/il1929*.py).

How it was made (tools/, run with the scan downloaded to a scratch folder; the scan itself is not kept in the repo):
- `grid3.py` finds the printed Palestine Grid (lines every 20 km, numbered 80-240 E and 60-300 N), line by line, so the creases of
  the folded sheet are followed; `grid_lines.json` is its result. Lines lost in a crease are taken from their neighbours.
- `geo.py` turns a point on the scan into grid km between those lines, then into lon/lat (Palestine Grid = EPSG:28191, Cassini).
  Check: the map's own note puts the top of Mount Tabor at 187 E 232 N; the traced grid gives 187.0 E 232.7 N, and the point
  falls about 200 m from the summit's modern position.
- `roads.py` keeps the map's red (first class: solid red; second class: red dashes between dark edges), drops thin red hatching
  (built-up areas) and the red distance figures, joins the dashes, and follows the centre line. The Haifa, Jerusalem and Jaffa
  insets and the margins are left out. Seasonal tracks (uncoloured double dashes) are not included.
- `togeo.py` writes the GeoJSON.

Towns of the 1929 visit lie 0.1-1.7 km from the traced roads (Tel Aviv and Tzfas: the roads stop at the edge of the built-up area).
