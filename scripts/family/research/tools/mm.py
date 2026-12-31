# father and mother of one child who aren't married to each other on the tree
import sys; sys.path.insert(0,'tools')
from f import P,ch,yr,s
n=0
for i,x in enumerate(P):
    f,m=x.get('p',[-1,-1])
    if f>=0 and m>=0 and m not in P[f].get('s',[]): print(f"#{i} {x['n'][0]}{yr(x)} | f {s(f)} (= {', '.join(s(q) for q in P[f].get('s',[]))}) | m {s(m)} (= {', '.join(s(q) for q in P[m].get('s',[]))})"); n+=1
print(n)
