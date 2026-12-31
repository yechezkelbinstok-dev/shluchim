import sys,json
S='/tmp/claude-0/s/934799549803/scratchpad/'; lo,hi=float(sys.argv[1]),float(sys.argv[2])
sys.argv=['x',S+'fam39743.json']; from st2 import *
done=set(l.strip() for l in open(S+'seen.txt')) if __import__('os').path.exists(S+'seen.txt') else set()
D=json.load(open(F))
def one(i):
    return f"{i} {n(i)} {'~%d'%G[i][0] if G[i][0] else ''} <{'&'.join(n(q) for q in par(i))} ={','.join(n(q)+('('+P[q]['m'][0]+')' if P[q].get('m') else '') for q in P[i].get('s') or [])} >{', '.join(n(k)+('='+n(P[k]['s'][0]) if P[k].get('s') else '') for k in K[i][:4])}"[:165]
from ev import wiki,posts
for w,i,j,b,m,e in json.load(open(S+'st2.json')):
    if not lo<=w<hi or f'{i},{j}' in done: continue
    if G[i][0] and G[j][0] and abs(G[i][0]-G[j][0])>15: continue
    u=set(); a=wiki(P,i,u,2); b2=wiki(P,j,u,2); p=list(dict.fromkeys(posts(P,i,2)+posts(P,j,2)))
    print(f"## {w} {one(i)}\n   {one(j)}"); [print('    ',x[:150]) for x in a+b2]; [print('     P',x[:120]) for x in p]
