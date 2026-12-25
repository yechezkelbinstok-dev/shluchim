# crosst.py CODEDIR PART [PLANFILE]: names a drawn journey runs through while they are up: seconds, how much
import sys,json; sys.path.insert(0,sys.argv[1]); import names_plan as N,numpy as np
P=N.Part(int(sys.argv[2])); J=json.load(open(sys.argv[3] if len(sys.argv)>3 else sys.argv[1]+f'/names_plan/part{P.part}.json')); R=[]
for q in P.items:
    if q['land']: continue
    t=J['towns'].get(q['name']); 
    if not t: continue
    up=np.zeros(P.M,bool)
    for a,b,*_ in t['on']: up|=(P.fr>=a)&(P.fr<b)
    vis=(q['X']>0)&(q['X']<1920)&(q['Y']>0)&(q['Y']<1080)&up&q['on']; l=q['ln']
    s=[float((l[e]*vis).sum()/10) for e in range(len(l))]; 
    if s[min(t['side'],len(s)-1)]>1.5: R.append((round(s[t['side']],1),q['name'],t['side'],[round(x,1) for x in s],'stop' if q['stop'] else ''))
print('sum',round(sum(r[0] for r in R),1)); print(*sorted(R,reverse=True),sep='\n')
