S=/tmp/claude-0/s/744041121381/scratchpad; cd $S/ex
while pgrep -f "modal_map.py map" >/dev/null; do sleep 2; done
[ $(ls $S/mapz/alter_rebbe.0[0-5]*.mp4 | wc -l) = 11 ] || { echo "MAPS MISSING"; exit 1; }
echo MAPS; python3 modal_map.py top $S/ex $S/mapz $S/ex_out2 alter_rebbe:0-5500 > $S/w/mt.log 2>&1
grep "MODALDONE 11 of 11" $S/w/mt.log || { echo "TOP FAILED"; exit 1; }
cd $S/ex_out2; ffmpeg -v error -y -f concat -safe 0 -i s1.txt -frames:v 5400 -vf fps=60 -c:v libx264 -preset faster -crf 15 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart Part1_piece1_v11.mp4 && echo JOINED
