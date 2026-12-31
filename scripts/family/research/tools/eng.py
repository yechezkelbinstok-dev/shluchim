# the English an article itself gives in its opening line, against the tree's name
import json,re,sys
sys.path.insert(0,'/tmp/claude-0/s/483723518809/scratchpad/tools')
from T import A
D=json.load(open('w/cur.json'));P=D['p'] if isinstance(D,dict) else D
n=0;tot=0
for i,x in enumerate(P):
    if x.get('to') is not None or not x.get('a'): continue
    t=A.get(x['a'])
    if not t: continue
    h=re.sub(r"'''?",'',t[:6000])
    m=re.search(r"\((?:[^()]*?(?:אנגלית|לועזית|צרפתית|ספרדית|פורטוגזית|איטלקית|גרמנית)[^A-Za-z()]{0,14})([A-Z][^()|;,\n֐-׿]*)",h)
    if not m: continue
    e=m.group(1).strip(" .'"); tot+=1
    nm=(x.get('n') or ['',''])[0]
    if e.split()[-1].lower()!=nm.split()[-1].lower():
        n+=1; print('#%d | %s | %s | %s%s'%(i,nm,e,x['n'][1],' | listed' if x.get('c') else ''))
print(n,tot)
