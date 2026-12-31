import sys,re,collections; sys.path.insert(0,'/tmp/claude-0/s/483723518809/scratchpad/tools')
from who import *
key=lambda i:re.sub(r"[^א-ת ]",'',p[i]['n'][1])
H=D['h']; tw=lambda i:'/'.join(H.get(str(c[0]),['?'])[0] for c in p[i].get('c',[]))
def d(i):
    x=p[i]; P=x.get('p',[-1,-1]); return f"#{i}{'*' if x.get('a') else ''} b{x.get('b','')} d{x.get('d','')} {tw(i)} F:{s(P[0])[:60] if P[0]>=0 else '-'} M:{p[P[1]]['n'][1] if P[1]>=0 else '-'} W:{[p[y]['n'][1]+('/'+p[y]['m'][1] if p[y].get('m') else '') for y in x.get('s',[])]} K:{[p[k]['n'][1] for k in ch[i]][:9]}"
fn=collections.defaultdict(list)
for i,x in enumerate(p):
    f=x.get('p',[-1,-1])[0]
    if f>=0 and key(i) and key(f): fn[(key(i),key(f))].append(i)
n=0
for k,v in fn.items():
    if len(v)>1: n+=1; print(n,k); [print('    ',d(i)) for i in v]
print('=== COUPLES'); cp=collections.defaultdict(set)
for i,x in enumerate(p):
    for y in x.get('s',[]):
        if not x.get('x') and key(i) and key(y): cp[(key(i),key(y))].add(i)
for k,v in cp.items():
    if len(v)>1: n+=1; print(n,k); [print('    ',d(i)) for i in v]
