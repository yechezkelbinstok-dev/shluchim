# Natural Earth roads and railroads (cut-outs)
From Natural Earth 1:10m cultural vectors (public domain, naturalearthdata.com), version as downloaded Dec 2026:
- `roads_eastern_europe.geojson`: ne_10m_roads inside lon 20-50, lat 45-60. Used for the 1812 flight wherever the
  1820s atlas roads (data/roads_1820s) have no road between two stops, or only a long detour (over 1.15 times today's
  main road): today's main roads mostly follow the old tracts. See work/video/design/flight1812/roads.py.
- `railroads_northeast_us.geojson`: ne_10m_railroads inside lon -95 to -70, lat 38-46, for routing train journeys
  (e.g. New York to Chicago) along the rails.
