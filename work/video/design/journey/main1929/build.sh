#!/bin/bash
# The maps of the Riga-to-Riga clip (journeys/rr1930.py), all in one Mercator (lon_0=-25), as they were built (Dec 2026).
# Run in the work folder's design/ (setup_workdir.sh), with a python that has pyshp, shapely, pyproj, numpy and OpenCV 4.
#   NE: a folder with the Natural Earth 10m shapefiles (land, lakes, rivers_lake_centerlines) and ne/ SR_HR.tif and
#   NE2_HR_LC_SR_W_DR.tif as the other canvases use. The specs (frames_m1929*.json, frames_m1930us.json) are in frames.json.
set -e; NE=$1; REPO=$2; H=$(dirname "$0")
# 1. the main map, m1929: America to the Black Sea, under the sharper maps (its own inputs and the 1929 border set)
python3 -I $H/prep_inputs.py $NE $REPO .
# (Dec 14: the 1929 set from CShapes, with hand fixes, in place of prep_inputs' Cliopatria one; the canvases built before
#  that were given it with reborder.py, merge_borders.py and step 4: see work/history/CSHAPES.md)
python3 -I $REPO/work/history/cshapes_sets.py $REPO land.json ../film/film.json C1929=1929-09-01
bash build_canvas.sh m1929
# 2. the sharper maps of il1929 and us1930, redrawn in the same projection (their own canvases must be built first, as for
#    those clips), each then coloured to match the map it lies on
python3 -I $H/warp_canvas.py w1929eu m1929eu;  python3 -I match_detail.py m1929 m1929eu
python3 -I $H/warp_canvas.py w1930us m1930us;  python3 -I match_detail.py m1929 m1930us
python3 -I $H/warp_canvas.py w1929me m1929me;  python3 -I match_detail.py m1929eu m1929me
python3 -I $H/warp_canvas.py w1929il2 m1929il; python3 -I match_detail.py m1929me m1929il
python3 -I $H/warp_canvas.py w1929dan m1929dan; python3 -I match_detail.py m1929il m1929dan
# 3. the three places on the way home named on the Europe map (ordinary map names: in Europe he goes straight through)
python3 -I $H/add_towns.py m1929eu "12.70,49.96,Marienbad,2" "8.58,53.54,Bremerhaven,2" "9.73,52.37,Hannover,2"
# 4. borders that reach the sea drawn all the way to the coast (merge_borders.py leaves them 0.06 deg short), and the T at
#    Rafah, where the 1929 set's coast is off the real one, cleared
python3 -I $H/fix_border_ends.py m1929 m1929eu m1929me m1929il m1929dan m1930us
