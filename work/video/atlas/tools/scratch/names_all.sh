cd /home/user/shetachim/work/video/atlas; S=/tmp/claude-0/s/744041121381/scratchpad; export OUT=$S/dots; date +%T
python3 warnames.py > $S/cam/wn.log 2>&1; date +%T
NOROOM=1 python3 names_plan.py 1 200 > $S/cam/np1.log 2>&1; date +%T
rm -f $S/cam/room1.json $S/cam/room2.json $S/cam/room3.json $S/cam/room6.json
i=0; for c in 1:alter_rebbe 2:mitteler_rebbe,tzemach_tzedek,maharash 3:rashab 6:frierdiker_rebbe; do NOROOM=1 python3 tools/room.py . $S/cam/room${c%%:*}.json ${c#*:} > $S/cam/room${c%%:*}.log 2>&1 & done; wait
python3 - <<'P'
import json; S='/tmp/claude-0/s/744041121381/scratchpad/cam/'; o={}
for i in (1,2,3,4,5,6): o.update(json.load(open(f'{S}room{i}.json')))
assert len(o)==11,sorted(o); json.dump(o,open('room.json','w'))
P
date +%T; for p in 1 2; do python3 names_plan.py $p 600 > $S/cam/np$p.log 2>&1 & done; wait; date +%T; echo NAMES DONE
