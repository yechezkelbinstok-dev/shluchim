cd /home/user/shetachim/work/video/atlas; S=/tmp/claude-0/s/744041121381/scratchpad; grep -c STILL $S/dots/names_tell1.txt $S/dots/names_tell2.txt
(timeout 115 python3 $S/cam/captowns.py . 2>/dev/null | grep -v planned) & (timeout 115 python3 $S/cam/bigmiss.py . 2>/dev/null | grep -v planned) & (timeout 100 python3 $S/cam/short.py 4 2>/dev/null; timeout 100 python3 $S/cam/hop.py 2>/dev/null) & wait
python3 - <<'P'
import json
for p in (1,2):
    a=json.load(open(f'names_plan/part{p}.json')); b=json.load(open(f'/tmp/claude-0/s/744041121381/scratchpad/frozen13/names_plan/part{p}.json'))
    print(p,'gone',sorted(set(b['towns'])-set(a['towns'])),'new',sorted(set(a['towns'])-set(b['towns'])),'lands gone',[q['name'] for i,q in b['lands'].items() if q['name'] not in {v['name'] for v in a['lands'].values()}])
    s=lambda q: sum(y-x for x,y,*_ in q['on'])/60
    print(sorted([(round(s(a['towns'][n])-s(b['towns'][n])),n) for n in a['towns'] if n in b['towns']])[:14])
P
