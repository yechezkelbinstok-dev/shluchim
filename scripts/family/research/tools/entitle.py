# English of the article titles against the tree's names
import json,re,sys
D=json.load(open('w/cur.json'));P=D['p'] if isinstance(D,dict) else D
en={}
for l in open('/home/user/chabadpedia/en/hebrew.tsv',encoding='utf8'):
    a=l.rstrip('\n').split('\t')
    if len(a)>1: en.setdefault(a[1],a[0])
def sur(s):
    s=re.sub(r'\(.*?\)','',s).strip()
    return s.split()[-1].lower().replace("'",'') if s else ''
n=0;out=[]
for i,x in enumerate(P):
    if x.get('to') is not None: continue
    a=x.get('a')
    if not a: continue
    e=en.get(a)
    if not e: continue
    t=(x.get('n') or ['',''])[0] or ''
    if x.get('x'): continue
    if sur(e)!=sur(t):
        out.append((i,t,e,a,bool(x.get('c'))))
print(len(out))
for o in out: print('#%d | %s | %s | %s%s'%(o[0],o[1],o[2],o[3],' | listed' if o[4] else ''))
