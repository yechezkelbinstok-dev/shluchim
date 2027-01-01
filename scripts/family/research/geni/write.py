import sys; sys.argv=['x']; sys.path.insert(0,'.')
from clean import *
import json
h=[a for a in up if isinstance(a,str) and 'issing' in (W[a[1:]]['g'] or '')+(W[a[1:]]['f'] or '')]
D=desc(up); big=max(h,key=lambda a:len(D.get(a,[])) and len(under2(D,a)))
kid=[k for k in up if big in up.get(k,[])][0]
up2[kid]=[q for q in up2.get(kid,[]) if q!=big]+['U1']; up2['U1']=['U2']; up2['U2']=list(up.get(big,[]))
print('unknown under',name(kid),'-> up to',[name(q) for q in up2['U2']])
D2=desc(up2)
def reach(s):
    s=set(s);q=list(s)
    while q:
        for y in up2.get(q.pop(),[]):
            if y not in s: s.add(y);q.append(y)
    return s
R=reach(range(len(P))); G=sorted(a for a in R if isinstance(a,str))
down=collections.Counter()
for a,l in up2.items():
    for q in l: down[q]+=1
print('new people',len(G),'| with no child on the tree',sum(1 for a in G if not down[a]))
U={'g':'','f':'','hg':'','hf':'','m':'','hm':'','x':0,'b':None,'d':None,'u':None}
out={'_about':"Ancestors from Geni (the app \u201cLubavitch Family Tree\u201d), climbing up only: every one is a parent of somebody the tree already had. Nobody sideways, and no children besides the line itself. Left out: entries with no real name, impossible years, holes Geni marks itself, and anything new from before about 1450. U1 and U2 are the two unknown generations on the Alter Rebbe's father's line, put in by hand.",
 'people':{a:(W[a[1:]] if a[0]=='g' else dict(U)) for a in G},
 'up':{str(a):[str(x) for x in l] for a,l in sorted(up2.items(),key=lambda z:str(z[0])) if l and (isinstance(a,str) or l!=OLD.get(a))},
 'same':{k:P[v]['n'][0] for k,v in one.items()}}
json.dump(out,open('ancestors.json','w'),ensure_ascii=False,indent=0)
print('written people',len(out['people']),'links',len(out['up']))
