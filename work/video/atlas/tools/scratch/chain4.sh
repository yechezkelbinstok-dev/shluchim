cd /home/user/shetachim/work/video/atlas; S=/tmp/claude-0/s/744041121381/scratchpad; export OUT=$S/dots

for p in 1 2; do SEED=$S/cam/seed$p.json python3 names_plan.py $p 1200 > $S/cam/np$p.log 2>&1 & done; wait; date +%T; echo PLANNED
