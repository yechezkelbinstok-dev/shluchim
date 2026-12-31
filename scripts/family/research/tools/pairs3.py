# pairs3.py RANKS from n [w]: pairs with something an article says, the strongest first, short, for reading
import sys; av=sys.argv[1:]; sys.argv=['x']
sys.path.insert(0,'/tmp/claude-0/s/483723518809/scratchpad/tools')
from pairs import *
rank={'wife':0,'husband':0,'in-law':1,'child':2,'parent':3,"child's":4,'grandchild':5,'her brother':6,'brother':7}
want={int(c) for c in av[0]}; fr,n=int(av[1]),int(av[2]); w='w' in av[3:]
fn=lambda q:(P[q]['n'][0] or '?') if q is not None and q>=0 else '-'
def sl(i):
    x=P[i]; m=f" née {x['m'][0]}" if x.get('m') else ''
    return f"{'='+x['lb'] if x.get('lb') else '#'+str(i)} {x['n'][0]} [{x['n'][1]}]{m}{yr(x)}{'*' if x.get('a') else ''}{'@'+H.get(str(x['c'][0][0]),['?'])[0] if x.get('c') else ''}~{A.get(i,'?')} f:{fn(par(i,0))} m:{fn(par(i,1))} s:{', '.join(fn(q)+'<'+fn(par(q,0)) for q in x.get('s',[]))} k:{', '.join((P[k]['n'][0] or '?')+('*' if P[k].get('a') else '') for k in ch[i][:6])}"
L=[]
for sc,k,i,j in pairs(w):
    ev=says(i,j)+says(j,i)
    if not ev and 9 not in want: continue
    if ev and 9 in want: continue
    ev.sort(key=lambda e:rank[e[0]])
    if 9 in want or rank[ev[0][0]] in want: L.append((sc,k,i,j,ev))
print(len(L))
for sc,k,i,j,ev in L[fr:fr+n]:
    print(f'-{sc}/{k}',sl(i)[:215]); print('    ',sl(j)[:215])
    for e in ev[:1]: print('      «',e[0],e[1],'in',e[2],'»',e[3][:140])
