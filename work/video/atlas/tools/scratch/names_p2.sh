# part 2's names whole again (plan, room, plan), after its countries' places have changed; run after names_all.sh
cd /home/user/shetachim/work/video/atlas; S=/tmp/claude-0/s/744041121381/scratchpad; export OUT=$S/dots
while pgrep -f names_all.sh > /dev/null; do sleep 3; done
NOROOM=1 python3 names_plan.py 2 200 > $S/cam/np2.log 2>&1; rm -f $S/cam/room4.json $S/cam/room5.json; date +%T
NOROOM=1 python3 tools/room.py . $S/cam/room4.json rr1930 > $S/cam/room4.log 2>&1 & NOROOM=1 python3 tools/room.py . $S/cam/room5.json poland,france,chicago,paris > $S/cam/room5.log 2>&1 & wait
python3 - <<'P'
import json; S='/tmp/claude-0/s/744041121381/scratchpad/cam/'; o={}
for i in (1,2,3,4,5,6): o.update(json.load(open(f'{S}room{i}.json')))
assert len(o)==11,sorted(o); json.dump(o,open('room.json','w'))
P
date +%T; python3 names_plan.py 2 600 > $S/cam/np2.log 2>&1; date +%T; echo PART2 DONE
