# bash draw.sh TAG CLIP:a-b : map, then names, from a frozen copy of the code (so that work can go on in $S/ex)
S=/tmp/claude-0/s/744041121381/scratchpad; C=$S/run_$1; rm -rf $C; cp -r $S/ex $C; cd $C
python3 modal_map.py map $C $S/mapz $2 > $S/w/mm_$1.log 2>&1; grep "MODALDONE\|FAILED\|Error" $S/w/mm_$1.log | tail -3
python3 modal_map.py top $C $S/mapz $S/ex_out4 $2 > $S/w/mt_$1.log 2>&1; grep "MODALDONE\|FAILED\|Error" $S/w/mt_$1.log | tail -3; rm -rf $C; echo DRAWN $1
