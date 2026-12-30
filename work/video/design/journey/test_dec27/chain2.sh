S=/tmp/claude-0/s/744041121381/scratchpad; cd $S/ex; M="05000 05500 06000 06500 07000 07500 08000 08500 09000 09500 10000"
rm -f $S/mapz/alter_rebbe.0{5000,9000,9500}.mp4 $S/mapz/alter_rebbe.10000.mp4 $S/ex_out2/pieces/alter_rebbe.05000.mp4
python3 modal_map.py map $S/ex $S/mapz alter_rebbe:5400-10170 > $S/w/mm2.log 2>&1; grep "MODALDONE\|FAILED" $S/w/mm2.log
for f in $M; do [ -f $S/mapz/alter_rebbe.$f.mp4 ] || { echo "MISSING $f"; exit 1; }; done; echo MAPS
python3 modal_map.py top $S/ex $S/mapz $S/ex_out2 alter_rebbe:5400-10170 > $S/w/mt2.log 2>&1; grep "MODALDONE\|FAILED" $S/w/mt2.log
cd $S/ex_out2; for f in $M; do echo "file '$S/ex_out2/pieces/alter_rebbe.$f.mp4'"; done > s2.txt
ffmpeg -nostdin -v error -y -f concat -safe 0 -i s2.txt -vf "trim=start_frame=400:end_frame=5160,setpts=PTS-STARTPTS,fps=60" -frames:v 4760 -c:v libx264 -preset faster -crf 15 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart ${OUT:-Part1_clip2_v1.mp4} && echo JOINED
