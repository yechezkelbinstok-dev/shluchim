S=/tmp/claude-0/s/744041121381/scratchpad; cd $S/ex; cp $S/w/part1_c1.json names_plan/part1.json; cp $S/w/ways1_c1.npz names_plan/ways1.npz
python3 - <<'P'
import json; p='names_plan/part1.json'; J=json.load(open(p)); a,b=6190,10165
for v in J['lands'].values(): v['on']=[y for x in v['on'] for y in ([x] if x[1]<=a or x[0]>=b else ([[x[0],a,*x[2:]]] if x[0]<a else [])+([[b,*x[1:]]] if x[1]>b else []))]
json.dump(J,open(p,'w'))
P
L() { timeout 60 python3 $S/w/setland.py 1 alter_rebbe 0 "$@"; }
L 6600 10165 'POLAND–LITHUANIA|1745-01-01' 7500 $PL; L 6600 10165 'RUSSIAN EMPIRE|1745-01-01' 7500 $RU; L 6600 8420 'AUSTRIA|1745-01-01' 7500 $AU; L 6600 8420 'OTTOMAN EMPIRE|1745-01-01' 7500 $OT
