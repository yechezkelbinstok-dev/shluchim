# Natural Earth roads and railroads (cut-outs)
From Natural Earth 1:10m cultural vectors (public domain, naturalearthdata.com), version as downloaded Dec 2026:
- `roads_eastern_europe.geojson`: ne_10m_roads inside lon 20-50, lat 45-60. Used for the 1812 flight wherever the
  1820s atlas roads (data/roads_1820s) have no road between two stops, or only a long detour (over 1.15 times today's
  main road): today's main roads mostly follow the old tracts. See work/video/design/flight1812/roads.py.
- `railroads_northeast_us.geojson`: ne_10m_railroads inside lon -95 to -70, lat 38-46, for routing train journeys
  (e.g. New York to Chicago) along the rails.
- `railroads_europe_egypt_palestine.geojson`, `roads_eretz_yisroel.geojson`: the 1929 journey to Eretz Yisroel (work dir names
  rail_eu.geojson, roads_il.geojson).
- `railroads_russia_ukraine.geojson` (lon 24-46, lat 44-58.5; the 1915 move to Rostov, work dir name rail_ru.geojson),
  `railroads_north_central_europe.geojson` (lon 3-32, lat 47-62; the 1939-40 rescue, rail_n.geojson),
  `railroads_france_iberia.geojson` (lon -10.5-11, lat 35.5-52; the Rebbe's 1940-41 escape, rail_sw.geojson).
  journey/setup_workdir.sh copies them under the names the itineraries use.
