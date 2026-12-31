import sys,json
sys.argv=['x','/tmp/claude-0/s/934799549803/scratchpad/fam39743.json']; from st2 import *
out=json.load(open('st2.json'))
g=lambda i:(f"~{G[i][0]:.0f}/{G[i][1]}" if G[i][0] else '~?')
lo,hi=float(__import__('os').environ.get('LO','.6')),float(__import__('os').environ.get('HI','2'))
k=0
for w,i,j,b,m,e in out:
    if not lo<=w<hi: continue
    L=lambda x:(H[P[x]['c'][0][0]][0] if P[x].get('c') else D['pl'][P[x]['l']][0] if P[x].get('l') is not None else '')
    if k==0: D=json.load(open(F))
    k+=1
    def s(x): return f"#{x} {n(x)} {g(x)} {L(x)} <{'&'.join(n(q) for q in par(x))} ={','.join(n(q)+('('+P[q]['m'][0]+')' if P[q].get('m') else '') for q in P[x].get('s') or [])} >{', '.join(n(c)+' '+str(P[c].get('b') or '')+' '+L(c)+('='+P[P[c]['s'][0]]['n'][0] if P[c].get('s') else '') for c in K[x][:6])}"
    print(f"{w} e{e} {'/'.join(b)}\n {s(i)[:250]}\n {s(j)[:250]}")
