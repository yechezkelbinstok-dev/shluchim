# desc.py #N depth : descendants, indented; anc.py-like with -a (ancestors)
import sys; sys.path.insert(0,'/tmp/claude-0/s/483723518809/scratchpad/tools')
from f import P,ch,yr
seen=set()
def nm(i):
    x=P[i]; m=f" née {x['m'][0]}" if x.get('m') else ''
    return f"#{i} {x['n'][0] or '('+('w' if x.get('x') else 'm')+')'}{m}{yr(x)}{'*' if x.get('a') else ''}{'@' if x.get('c') else ''}"
def go(i,d,l=0):
    s=P[i].get('s',[]); print('  '*l+nm(i)+(' = '+' ; '.join(nm(q) for q in s) if s else ''))
    if i in seen: 
        if ch[i]: print('  '*(l+1)+'…')
        return
    seen.add(i)
    if l<d:
        for k in ch[i]: go(k,d,l+1)
    elif ch[i]: print('  '*(l+1)+f'+{len(ch[i])}')
def up(i,d,l=0):
    print('  '*l+nm(i))
    if l<d:
        for q in P[i].get('p',[]):
            if q>=0: up(q,d,l+1)
a=sys.argv; i=int(a[1].lstrip('#')); d=int(a[2]) if len(a)>2 else 3
(up if '-a' in a else go)(i,d)
