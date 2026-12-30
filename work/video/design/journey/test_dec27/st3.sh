# clip 3: the countries' names, from clip 2's plan (part1_c2b.json) on; X Y on the picture at the frame named
S=/tmp/claude-0/s/744041121381/scratchpad; cd $S/ex; cp $S/w/part1_c2b.json names_plan/part1.json; cp $S/w/ways1_c2b.npz names_plan/ways1.npz
python3 - <<'P'
import json; p='names_plan/part1.json'; J=json.load(open(p)); a,b=10160,14530
for v in J['lands'].values(): v['on']=[y for x in v['on'] for y in ([x] if x[1]<=a or x[0]>=b else ([[x[0],a,*x[2:]]] if x[0]<a else [])+([[b,*x[1:]]] if x[1]>b else []))]
json.dump(J,open(p,'w'))
P
L() { timeout 60 python3 $S/w/setland.py 1 alter_rebbe 0 "$@" 2>&1 | grep -v "Font\|^push\|names pl"; }
L 10160 10600 'POLAND–LITHUANIA|1745-01-01' 10400 ${PL:-532 500}
L 10160 11400 'RUSSIAN EMPIRE|1745-01-01' 10760 ${RU:-1490 233}; L 11400 14530 'RUSSIAN EMPIRE|1745-01-01' 12001 ${RU2:-1620 570}
L 10160 14530 'T’CHUM HAMOSHAV|1791-12-23' 10760 ${TC:-950 610}; L 10160 11400 'PRUSSIA|1745-01-01' 10760 ${PR:-240 290}; L 10160 11400 'AUSTRIA|1745-01-01' 10760 ${AU:-285 735}
python3 - <<'P'
import json; p='names_plan/part1.json'; J=json.load(open(p)); o=J['lands']['0']['on']; o[:]=[[x[0],10452,False,30] if x[0]==10160 else x for x in o]; print('POLAND-LITHUANIA',[x for x in o if x[1]>9000]); json.dump(J,open(p,'w'))
P
