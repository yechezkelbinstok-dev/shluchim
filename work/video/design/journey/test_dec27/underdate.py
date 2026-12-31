# names of towns that the date in the corner covers while the camera stands: python3 underdate.py CLIP FROM TO [NAME]
import sys; sys.path.insert(0,'.'); import film,numpy as np,json
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]; c,A,B=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); s=film.Film(c); G={v[0]:v[1:3] for v in s.T}
J=json.load(open('names_plan/part1.json' if s.area=='east' and c not in('poland',) else 'names_plan/part2.json')); c0=J['clips'][c]['from']; T=J['towns']; one=sys.argv[4] if len(sys.argv)>4 else None
if one: print(one,json.dumps(T[one])[:600])
bad={}
for f in range(A,B,20):
    V=s.view(f); w0,w1=film.width(s.DS[f][0],'h',64),film.width(s.DS[f][1],'r',30); D=[(62,58,72+w0,118),(62,125,72+w1,165)]; st=abs(s.sc[f]-s.sc[max(0,f-5)])<1e-4*s.sc[f] and np.hypot(*(s.ck[f]-s.ck[max(0,f-5)]))*s.sc[f]<.5
    for n,q in T.items():
        if one and n!=one or n not in G or not any(a<=f+c0<b for a,b,*_ in q.get('on',[])): continue
        if not one and not any(a<=f+c0<b for a,b,*_ in q.get('on',q.get('spans',[]))): continue
        P=V(np.atleast_2d(np.array(G[n],float)))[0]
        if not(-200<P[0]<900 and -60<P[1]<300): continue
        X=np.array(s.boxes(n,'chabad',float(P[0]),float(P[1])))[:, :4]
        hit=[any(x[0]<d[2] and x[2]>d[0] and x[1]<d[3] and x[3]>d[1] for d in D) for x in X]
        if st: bad.setdefault((n,tuple(int(v) for v in P)),[]).append((f,tuple(k for k in range(8) if hit[k])))
k_=lambda n,f: next(v[4] for v in T[n]['on'] if v[0]<=f+c0<v[1])
for (n,p),v in bad.items():
    h=[f for f,z in v if k_(n,f) in z]
    if h: print(c,n,p,'side',k_(n,h[0]),'under the date at rest',h[0],h[-1],'free sides',[z for z in range(8) if not any(z in y for _,y in v)])
