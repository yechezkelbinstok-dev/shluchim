# pairs4.py RANKS from n [w]: like pairs3.py, each person with the lines of the articles they're told in
import sys; av=sys.argv[1:]; sys.argv=['x']
sys.path.insert(0,'/tmp/claude-0/s/483723518809/scratchpad/tools')
from pairs import *
import src
TX=src.TX; os.makedirs(W+'read',exist_ok=True)
rank={'wife':0,'husband':0,'in-law':1,'child':2,'parent':3,"child's":4,'grandchild':5,'her brother':6,'brother':7}
want={int(c) for c in av[0]}; fr,n=int(av[1]),int(av[2]); w='w' in av[3:]
def T(i,k=2,z=90): return ' // '.join(f"{f[1]}·{(f[5] or '')[:z]}" for f in TX.get(i,[])[:k] if f[5])
def fa(i):
    f=par(i,0); m=par(i,1); return (('#'+str(f)+' '+(P[f]['n'][0] or '?')+('*' if P[f].get('a') else '')) if f is not None else '-')+(' & '+(P[m]['n'][0] or '?').split(' ')[0] if m is not None else '')
def sl(i):
    x=P[i]; c=x.get('c') or []
    o=f"{'='+x['lb'] if x.get('lb') else '#'+str(i)} {x['n'][0]} [{x['n'][1]}]{' née '+x['m'][0] if x.get('m') else ''}{yr(x)}{'*' if x.get('a') else ''}{'@'+H.get(str(c[0][0]),['?'])[0] if c else ''}~{A.get(i,'?')} f:{fa(i)}"
    for q in x.get('s',[]): o+=f" | s:{(P[q]['n'][0] or '?')}{' née '+P[q]['m'][0] if P[q].get('m') else ''} <{fa(q)} {T(q,1,70)}"
    if ch[i]: o+=' | k:'+', '.join((P[k]['n'][0] or '?')+('*' if P[k].get('a') else '')+('@'+H.get(str(P[k]['c'][0][0]),['?'])[0] if P[k].get('c') else '')+yr(P[k]) for k in ch[i][:7])
    t=T(i)
    return o+(' ‖ '+t if t else '')
if __name__=='__main__':
    L=[]
    for sc,k,i,j in pairs(w):
        ev=says(i,j)+says(j,i)
        if bool(ev)==(9 in want): continue
        ev.sort(key=lambda e:rank[e[0]])
        if 9 in want or rank[ev[0][0]] in want: L.append((sc,k,i,j,ev))
    print(len(L))
    for sc,k,i,j,ev in L[fr:fr+n]:
        print(f'-{sc}/{k}',sl(i)[:420]); print('  ',sl(j)[:420])
        for e in ev[:1]: print('    «',e[1],'in',e[2],'»',e[3][:120])
