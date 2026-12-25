# online.py CODEDIR PART: every town whose name lies on a journey's line while it is shown, how long, and which sides would be free
import sys; sys.path.insert(0,sys.argv[1]); import names_plan as N,json,numpy as np
P=N.Part(int(sys.argv[2])); I=P.pack(sorted(range(len(P.items)),key=lambda i:P.items[i]['pr'])); J=json.load(open(sys.argv[1]+f'/names_plan/part{P.part}.json')); O=[]
for j,q in enumerate(I):
    if q['land']: continue
    r=J['towns'].get(q['name'])
    if not r: continue
    up=np.zeros(P.M,bool)
    for a,b,*_ in r['on']: up|=(P.fr>=a)&(P.fr<b)
    up&=q['here']; L=q['ln']
    if not up.any(): continue
    e=r['side']; bad=up&(L[e]>.3); 
    if bad.sum()*N.PER/60>.7:
        m=np.where(bad)[0]; O.append((round(bad.sum()*N.PER/60,1),q['name'],'side',e,'of',round(up.sum()*N.PER/60),'s | from',P.fr[m[0]],P.day[m[0]],'to',P.fr[m[-1]],P.day[m[-1]],'max %.2f'%L[e][up].max(),'| others:',' '.join('%d:%.1f'%(k,(up&(L[k]>.3)).sum()*N.PER/60) for k in range(8) if k!=e)))
for o in sorted(O,reverse=True): print(*o)
