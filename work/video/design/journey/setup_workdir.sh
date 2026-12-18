#!/bin/bash
# Make a working folder for the journey clips from the repo (the folder the clips were made in is not kept between sessions).
#   bash work/video/design/journey/setup_workdir.sh /path/to/work
# Everything runs from WORK/design:  cd WORK/design && python3 -I journey.py pl1939 && CLIP=pl1939 node render_journey.js out/pl1939.mp4 4
# Layout made:
#   WORK/design   journey.py, journey.html, render/probe scripts, journeys/ (itineraries), out/ (built maps and clip files), fonts/,
#                 the map-building scripts and their specs (frames.json, frames_<name>.json)
#   WORK/roads    the 1820s atlas roads (built/roads_gare_1820s.tar)
#   WORK/ne_roads railways and roads under the short names the itineraries use (rail_eu, roads_il, rail_box, rail_ru, rail_n, rail_sw)
#   WORK/film     the WW2 border pieces and the 1940 demarcation line (what zones1939.py / zones1940.py read)
#   WORK/video    the WW2 trace configs, the map fit and the traces done so far. The owner's videos are NOT in the repo: put
#                 ww2_4k.mp4 here (see HANDOFF_WW2.md) before tracing.
#   WORK/tools    tracer.py
set -e
W=${1:?usage: setup_workdir.sh WORKDIR}; R=$(cd "$(dirname "$0")/../../../.." && pwd); J=$R/work/video/design/journey; D=$R/work/video/design
mkdir -p "$W/design/out" "$W/ne_roads" "$W/film" "$W/video" "$W/tools"
cp -r "$D/fonts" "$W/design/"
cp "$J"/*.py "$J"/*.html "$J"/*.js "$J"/*.sh "$W/design/"
cp -r "$J/journeys" "$W/design/"
cp "$J"/out/*.json "$J"/out/*.png "$W/design/out/"
cp "$D"/frames.json "$D"/frames_*.json "$W/design/"
for f in design.py terrain.py fix_lakes.py fix_rivers.py merge_borders.py labels.py base.py match_detail.py front.py pale.py jewish_names.py roads.py dated_borders.py borders_from_fills.py dated_clio.py dnieper1686.json; do
  cp "$D/$f" "$W/design/"; done
cp "$D/flight1812/jumps.py" "$W/design/"
N=$R/data/naturalearth_roads
cp "$N/railroads_europe_egypt_palestine.geojson" "$W/ne_roads/rail_eu.geojson"
cp "$N/roads_eretz_yisroel.geojson" "$W/ne_roads/roads_il.geojson"
cp "$R/data/roads_1933_palestine/motor_roads_1933.geojson" "$W/ne_roads/roads_il1933.geojson"   # (the motor roads of 1933, for the 1929 rides)
cp "$N/railroads_northeast_us.geojson" "$W/ne_roads/rail_box.geojson"
cp "$N/railroads_russia_ukraine.geojson" "$W/ne_roads/rail_ru.geojson"
cp "$N/railroads_north_central_europe.geojson" "$W/ne_roads/rail_n.geojson"
cp "$N/railroads_france_iberia.geojson" "$W/ne_roads/rail_sw.geojson"
cp "$D/flight1812/roads1812.geojson" "$W/ne_roads/roads1812.geojson"   # (the roads of the 1812 flight, for alter_rebbe)
# (the 1820s atlas roads, GARE: main, provincial, district post roads and carriage roads, that alter_rebbe and mit route
#  his journeys on, as ../roads/gare_*.geojson; and the stand-in Vitebsk-Liozna road)
mkdir -p "$W/roads" && tar xf "$J/built/roads_gare_1820s.tar" -C "$W/roads"
cp -r "$J/roads_extra" "$W/design/"
cp "$R/data/history-ww2-zone-borders.json" "$W/film/ww2_zone_borders.json"
cp "$R/data/history-demarcation-1940.geojson" "$W/film/demarcation_1940.geojson"
cp "$R/data/history-front-1915.geojson" "$W/film/front_1915_days.geojson"
# (the Stanford month maps and today's countries, for dated_borders.py and zones_dated.py)
cp "$R/data/history-borders-ww2.topojson" "$W/film/ww2_borders.topojson"
cp "$R/data/history-borders.topojson" "$W/film/borders.topojson"      # (Cliopatria, for the country middles of the 1908 set)
cp "$R/data/world-all.json" "$W/film/world_all.json"
cp "$R"/work/history/video_trace/ww2/* "$W/video/"
cp "$R/work/history/video_trace/tracer.py" "$W/tools/"
echo "ready: $W/design"
