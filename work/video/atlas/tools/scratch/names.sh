#!/bin/bash
# the names of both parts planned again after a change of lines, camera or timing: plan, room at the picture's edge, plan again
cd /home/user/shetachim/work/video/atlas; S=/tmp/claude-0/s/744041121381/scratchpad; export OUT=$S/dots; date +%T
if [ "$1" != quick ]; then
[ "$1" = room ] || for p in 1 2; do NOROOM=1 python3 names_plan.py $p 200 > $S/cam/np$p.log 2>&1 & done; wait
i=0; for c in alter_rebbe mitteler_rebbe,tzemach_tzedek,maharash,rashab frierdiker_rebbe,rr1930 poland,france,chicago,paris; do i=$((i+1)); rm -f $S/cam/room$i.json; NOROOM=1 python3 tools/room.py . $S/cam/room$i.json $c > $S/cam/room$i.log 2>&1 & done; wait
python3 - <<'E'
import json; S='/tmp/claude-0/s/744041121381/scratchpad/cam/'; o={}
for i in (1,2,3,4): o.update(json.load(open(f'{S}room{i}.json')))
assert len(o)==11; json.dump(o,open('room.json','w'))
E
fi
for p in 1 2; do python3 names_plan.py $p 600 > $S/cam/np$p.log 2>&1 & done; wait; date +%T; tail -n 1 $S/cam/np1.log $S/cam/np2.log 2>/dev/null; echo NAMES DONE
