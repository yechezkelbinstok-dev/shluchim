# t5.sh TAG PART TRY: as t4.sh, one part
S=/tmp/claude-0/s/744041121381/scratchpad; cd /home/user/shetachim/work/video/atlas; T=$1; p=$2; rm -f $S/cmp/${T}_$p.done
REGRET=/dev/shm/reg_${T}_$p.pkl LOOKS=$S/cam/looks$p.pkl TRY="$3" WAYS_TO=$S/cmp/${T}_$p.npz python3 landways.py $p > $S/cmp/${T}_$p.log 2>&1; python3 tools/scratch/calmness.py $p $S/cmp/${T}_$p.npz all > $S/cmp/${T}_$p.txt 2>&1; python3 tools/scratch/fades.py $p $S/cmp/${T}_$p.npz all > $S/cmp/${T}f_$p.txt 2>&1; touch $S/cmp/${T}_$p.done
