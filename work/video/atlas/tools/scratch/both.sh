S=/tmp/claude-0/s/744041121381/scratchpad; rm -f $S/cam/both.done
one() { bash $S/cam/ways.sh $1 1; python3 $S/cam/wayjump.py $1 > $S/cam/jump$1.txt 2>&1; python3 /home/user/shetachim/work/video/atlas/tools/scratch/whoseland.py $1 > $S/cam/whose$1.txt 2>&1; }
one 1 & sleep 5; one 2; wait; echo BOTH > $S/cam/both.done
