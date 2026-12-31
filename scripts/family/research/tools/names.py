import json,re,sys,difflib,collections
sys.path.insert(0,'tools')
from f import P,H,nf,sk,ch
B=json.load(open('/home/user/shluchim/work/family/box.json'))
out=[]
for i,x in enumerate(P):
    a=x.get('a'); 
    if not a or a not in B or not B[a].get('en'): continue
    t=re.sub(r'\s*\(.*?\)','',B[a]['en']); t=re.sub(r'^(Rabbi|Rebbetzin|Reb|Mrs\.?|Dr\.?) ','',t); n=x['n'][0]
    A=t.split(); C=n.split()
    if not A or not C: out.append((0,i,n,t)); continue
    k=x.get('k',[1,1])[0] or 1
    s1=sk(A[-1]); s2=sk(C[-1]); r=difflib.SequenceMatcher(None,s1,s2).ratio(); r2=difflib.SequenceMatcher(None,A[-1].lower(),C[-1].lower()).ratio()
    g=len({nf(z) for z in A[:-1]}&{nf(z) for z in C[:-1]}) or any(sk(a)==sk(b) for a in A[:-1] for b in C[:-1])
    if max(r,r2)<.72 or not g: out.append((round(max(r,r2),2),i,n,t,x['n'][1]))
out.sort()
print(len(out))
for o in out: print(*o,sep=' | ')
