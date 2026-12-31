import json,sys,re
sys.path.insert(0,'/tmp/claude-0/s/483723518809/scratchpad/tools')
from T import A,EN
P=json.load(open('/home/user/shluchim/web/data/family.json'))['p']; I=json.load(open('/home/user/shluchim/work/family/info.json'))
I=I if isinstance(I,dict) else {str(i):v for i,v in enumerate(I) if v}
for n in sys.argv[1:]:
    i=int(n); a=P[i].get('a'); t=A.get(a) or ''
    print('#%d'%i,P[i]['n'],P[i].get('b'),P[i].get('d'),a); print('   e:',[e for e in I.get(str(i),{}).get('e',[]) if e[2]=='Married'])
    for m in list(re.finditer(r'התחתן|נישא|נשא |התחתנה|חתונת',t))[:3]: print('   he:',re.sub(r'\s+',' ',t[max(0,m.start()-60):m.end()+130]))
    e=EN.get(a) or ''
    for m in list(re.finditer(r'(?i)married|wedding',e))[:2]: print('   en:',re.sub(r'\s+',' ',e[max(0,m.start()-60):m.end()+130]))
