# t4.sh TAG TRY: ways of both parts with kept looks, then slides and fades of each (about a minute and a half)
S=/tmp/claude-0/s/744041121381/scratchpad; cd /home/user/shetachim/work/video/atlas; T=$1
go() { p=$1; REGRET=/dev/shm/reg_${T}_$p.pkl LOOKS=$S/cam/looks$p.pkl TRY="$2" WAYS_TO=$S/cmp/${T}_$p.npz python3 landways.py $p > $S/cmp/${T}_$p.log 2>&1; python3 tools/scratch/calmness.py $p $S/cmp/${T}_$p.npz all > $S/cmp/${T}_$p.txt 2>&1; python3 tools/scratch/fades.py $p $S/cmp/${T}_$p.npz all > $S/cmp/${T}f_$p.txt 2>&1; }
go 1 "$2" & go 2 "$2" & wait; tail -qn1 $S/cmp/${T}_[12].txt $S/cmp/${T}f_[12].txt; touch $S/cmp/$T.done
