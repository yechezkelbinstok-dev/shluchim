# ways.sh PART [ROUNDS]: countries' ways and towns, one after the other, then the measuring
S=/tmp/claude-0/s/744041121381/scratchpad; cd /home/user/shetachim/work/video/atlas; P=$1; cp names_plan/part$P.json $S/cam/seed$P.json
for r in $(seq ${2:-1}); do python3 landways.py $P > $S/cam/lw$P.log 2>&1 || exit; OUT=$S/dots SEED=$S/cam/seed$P.json python3 names_plan.py $P 0 > $S/cam/np$P.log 2>&1 || exit; done
python3 landways.py $P check > $S/cam/chk$P.txt 2>&1; echo CHECKED >> $S/cam/chk$P.txt
