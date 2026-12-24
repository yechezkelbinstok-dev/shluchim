cd /tmp/claude-0/s/744041121381/scratchpad/jw/design
python3 -I cshapes_sets.py /home/user/shetachim land.json ../film/film.json G1947=1947-06-16 BOX=-180,-60,180,82 WORLD=1 && echo SET_OK
bash build_canvas.sh g1947 && echo CANVAS_OK
python3 -I journey/main1929/fix_border_ends.py g1947 2>&1 || python3 -I /home/user/shetachim/work/video/design/journey/main1929/fix_border_ends.py g1947 && echo ENDS_OK
