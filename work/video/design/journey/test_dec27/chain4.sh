# single pieces again, map and names, then the join: bash chain4.sh OUT.mp4 08500 ...
S=/tmp/claude-0/s/744041121381/scratchpad; cd ${CODE:-$S/ex}; OUT=$1; shift; for f in "$@"; do rm -f $S/mapz/alter_rebbe.$f.mp4 $S/ex_out2/pieces/alter_rebbe.$f.mp4; done
python3 modal_map.py map $PWD $S/mapz ${RANGE:-alter_rebbe:5400-10170} > $S/w/mm4.log 2>&1; grep "MODALDONE\|FAILED" $S/w/mm4.log
python3 modal_map.py top $PWD $S/mapz $S/ex_out2 ${RANGE:-alter_rebbe:5400-10170} > $S/w/mt4.log 2>&1; grep "MODALDONE\|FAILED" $S/w/mt4.log
cd $S/ex_out2; ffmpeg -nostdin -v error -y -f concat -safe 0 -i s2.txt -vf "trim=start_frame=400:end_frame=5160,setpts=PTS-STARTPTS,fps=60" -frames:v 4760 -c:v libx264 -preset faster -crf 15 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart $OUT && echo JOINED
