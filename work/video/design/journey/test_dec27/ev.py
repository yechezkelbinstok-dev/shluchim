# captions, rides and standing views of a clip in one list: python3 ev.py CLIP FROM TO
import sys,os,re,numpy as np; sys.path.insert(0,os.getcwd()); import film
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]; c,A,B=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); s=film.Film(c); B=min(B,len(s.dist)-1); E=[]; T=[(t[0],np.array(t[1:3],float)) for t in s.T]
near=lambda p:min((np.hypot(*(q-p)),n) for n,q in T)[1]
mv=np.r_[0,np.abs(np.diff(s.dist))]>.004; f=A
while f<B:
    g=f
    while g<B and mv[g]==mv[f]: g+=1
    if mv[f] and g-f>4:
        l=next((l for l in s.C['legs'] if l['d0']-.6<=s.dist[f] and s.dist[g-1]<=l['d1']+.6),{}); E.append((f,f'RIDE to {g} {near(s.at_d(s.dist[f-1])[0])} -> {near(s.at_d(s.dist[g-1])[0])} {abs(s.dist[g-1]-s.dist[f]):.0f}km d0={s.dist[f-1]:.1f}'))
    f=g
sc=s.sc; m=np.r_[0,np.abs(np.diff(np.log(sc)))*3000+np.hypot(*np.diff(s.ck,axis=0).T)*sc[1:]]>.05; f=A
while f<B:
    g=f
    while g<B and m[g]==m[f]: g+=1
    if not m[f] and g-f>12: v=s.view(f); n,q=min(T,key=lambda t:np.hypot(*(v(np.atleast_2d(t[1]))[0]-(960,500)))); X=v(np.atleast_2d(q))[0]; E.append((f,f'  VIEW to {g} sc {sc[f]:.2f} {n} at {X[0]:.0f},{X[1]:.0f}'))
    f=g
for q in s.C['captions']:
    if A<=q['f0']<B: E.append((int(q['f0']),f'"{q["text"][:125]}" to {int(q["f1"])} {str(np.datetime64(int(s.date[int(q["f0"])]),"ms"))[:10]}'))
for f,t in sorted(E): print(f,t)
