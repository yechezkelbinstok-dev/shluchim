# maps of a clip again where the camera changed: bash rmap.sh TAG CLIP FROMPIECE TOPIECE (500 each); old pieces to mapz/old
S=/tmp/claude-0/s/744041121381/scratchpad; for p in $(seq $3 500 $4); do f=$(printf "%s.%05d.mp4" $2 $p); [ -f $S/mapz/$f ] && mv $S/mapz/$f $S/mapz/old/; done
C=$S/run_$1; rm -rf $C; cp -r $S/ex $C; cd $C; python3 modal_map.py map $C $S/mapz $2:$3-$(($4+499)) > $S/w/mm_$1.log 2>&1; tail -n 1 $S/w/mm_$1.log; rm -rf $C
