S=/tmp/claude-0/s/744041121381/scratchpad
for p in $*; do bash $S/cam/ways.sh $p 1; python3 $S/cam/wayjump.py $p > $S/cam/jump$p.txt 2>&1; done; echo ALLDONE > $S/cam/two.done
