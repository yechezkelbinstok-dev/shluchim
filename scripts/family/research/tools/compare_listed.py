"""Everybody listed on the map: who lost parents (P) or fell out of the main family (M) since an older commit: python3 -s scripts/family/research/tools/compare_listed.py COMMIT... (against the files now; repo root)."""
import json,re,subprocess,sys
def load(h):
    if h=='now': return json.load(open('web/data/family.json'))['p']
    return json.loads(subprocess.run(['git','show',h+':web/data/family.json'],capture_output=True).stdout)['p']
import collections
def info(h):
    P=load(h); up=list(range(len(P)))
    def t(i):
        while up[i]!=i: up[i]=up[up[i]]; i=up[i]
        return i
    par=[[q for q in x.get('p') or [] if isinstance(q,int) and q>=0] for x in P]
    for i,x in enumerate(P):
        for q in par[i]+list(x.get('s') or []): up[t(i)]=t(q)
    b=collections.Counter(t(i) for i in range(len(P))).most_common(1)[0][0]
    return {tuple(c):(bool(par[i]),t(i)==b,[P[q]['n'][0] for q in par[i]],[P[q]['n'][0] for q in x.get('s') or []]) for i,x in enumerate(P) for c in x.get('c') or []}
N=info('now')
for h in sys.argv[1:]:
    O=info(h); lp=[k for k in O if k in N and O[k][0] and not N[k][0]]; lm=[k for k in O if k in N and O[k][1] and not N[k][1]]
    gp=[k for k in O if k in N and N[k][0] and not O[k][0]]; gm=[k for k in O if k in N and N[k][1] and not O[k][1]]
    print('==',h,'-> now: listings lost parents',len(lp),'| fell out of main family',len(lm),'| gained parents',len(gp),'| joined main',len(gm),'| in old not now',sum(k not in N for k in O))
    for k in lp: print('   P',k,O[k][2:],'->',N[k][2:])
    for k in lm: print('   M',k,O[k][2:])
