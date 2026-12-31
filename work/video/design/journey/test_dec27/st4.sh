# clip 4: the countries' names, from clip 3's plan (part1_c3.json) on; X Y on the picture at the frame named
S=/tmp/claude-0/s/744041121381/scratchpad; cd $S/ex; cp $S/w/part1_c3.json names_plan/part1.json; cp $S/w/ways1_c3.npz names_plan/ways1.npz
python3 - <<'P'
import json; p='names_plan/part1.json'; J=json.load(open(p)); a,b=14530,18010
for k,v in J['lands'].items():
    v['on']=[y for x in v['on'] for y in ([x] if x[1]<=a or x[0]>=b else ([[x[0],a,*x[2:]]] if x[0]<a else [])+([[b,*x[1:]]] if x[1]>b else []))]
    if any(b<=x[0]<22000 for x in v['on']): print(k,v.get('name',''),[x for x in v['on'] if x[1]>14000][:4])
json.dump(J,open(p,'w'))
P
L() { timeout 60 python3 $S/w/setland.py 1 alter_rebbe 0 "$@" 2>&1 | grep -v "Font\|^push\|names pl"; }
L 14530 18010 'RUSSIAN EMPIRE|1745-01-01' 14900 ${RU:-1468 428}; L 14530 18010 'PRUSSIA|1745-01-01' 14900 ${PR:-240 850}
