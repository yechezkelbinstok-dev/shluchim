# all3.sh: every part's names, their measuring, their hops; then Part 3
S=/tmp/claude-0/s/744041121381/scratchpad
for p in ${*:-2 1}; do bash $S/cam/ways.sh $p 1; python3 $S/cam/wayjump.py $p > $S/cam/jump$p.txt 2>&1; done
cd /home/user/shetachim/work/video/atlas; python3 part3_names.py > $S/cam/p3n.log 2>&1; python3 part3_names.py check > $S/cam/p3c.txt 2>&1; echo CHECKED >> $S/cam/p3c.txt
