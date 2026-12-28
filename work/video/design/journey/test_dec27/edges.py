# python3 edges.py CLIP FROM TO : (1) a name or its dot that begins or ends inside the picture; (2) names, dots, countries, his line and dot that meet, at every 3rd frame; (3) cut by the edge while the camera stands
import sys,os,numpy as np; sys.path.insert(0,os.getcwd()); import film
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]; c,A,B=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); s=film.Film(c); bad=0; W,H=1920,1080
hit=lambda a,b,g=0: a[0]<b[2]+g and a[2]>b[0]-g and a[1]<b[3]+g and a[3]>b[1]-g; PIC=(0,0,W,H)
def town(i,f,R):
    r=next((r for r in R if r[0]<=f<r[1]),None)
    if not r: return None
    n,x,y=s.T[i][:3]; X,Y=s.view(f)(np.atleast_2d(np.array((x,y),float)))[0]
    if not(-300<X<W+300 and -100<Y<H+100): return None
    b=s.boxes(n,s.sized(i,f)[0][0]+'+'*(r[3][-1]=='+'),X,Y)[r[2]][:4]; return n,tuple(map(float,b)),(X,Y)
for i,R in s.P.items():
    for r in R:
        for f,w in ((r[0],'begins'),(r[1]-1,'ends')):
            if A<f<B-1:
                t=town(i,f,R)
                if t and (hit(t[1],PIC,-1) or hit((t[2][0]-1,t[2][1]-1,t[2][0]+1,t[2][1]+1),PIC)): print('  ',w,'IN THE PICTURE',t[0],f,[round(v) for v in t[1]]); bad+=1
seen={}
def say(k,f): seen.setdefault(k,[f,f,0]); seen[k][1]=f; seen[k][2]+=1
v=np.r_[0,np.abs(np.diff(np.log(s.sc)))*900+np.hypot(*np.diff(s.ck,axis=0).T)*s.sc[1:]]
for f in range(A,B,3):
    V=s.view(f); L=[t for i,R in s.P.items() if (t:=town(i,f,R)) and (hit(t[1],PIC) or hit((*t[2],*t[2]),PIC))]; C=[]
    for i,R in s.PC.items():
        r=next((r for r in R if r[0]<=f<r[1]),None)
        if r:
            t,x,y,sz,ls=s.N[i][2:7]; x,y=s.mv[i][f] if i in s.mv else (x,y); X,Y=V(np.atleast_2d(np.array((x,y),float)))[0]; q=film.co.lines(t); w=max(s.w(u,'m',sz,ls) for u in q); h=len(q)*sz*1.35; b=(X-w/2,Y-h/2+4,X+w/2,Y+h/2-4)
            if hit(b,PIC): C.append((t.replace('\n',' '),b))
    for a in range(len(L)):
        n,b,d=L[a]
        for m,e,g in L[:a]:
            if hit(b,e,-1): say((n,'name on name',m),f)
        for m,e,g in L:
            if m!=n and b[0]-1<g[0]<b[2]+1 and b[1]+2<g[1]<b[3]-1: say((n,'on the dot of',m),f)
        for m,e in C:
            if hit(b,e,2): say((n,'on',m),f)
    st=v[max(0,f-2):f+3].mean()<.05
    if st:
        for n,b in [(n,b) for n,b,_ in L]+C:
            if hit(b,PIC,-1) and not(b[0]>4 and b[1]>2 and b[2]<W-4 and b[3]<H-2): say((n,'cut by the edge at rest'),f)
    P=[p for p,*_ in s.lines(f)]+[p for q in s.rest(f) for p,_ in q[1]]; P=[V(s.dense(q[s.thin(q,.5/s.sc[f])],5/s.sc[f])) for q in P if len(q)>1]; P=np.vstack(P) if P else np.zeros((0,2))
    for n,b,d in [*L,*[(n,b,(-1e4,0)) for n,b in C]]:
        k=(P[:,0]>b[0]+2)&(P[:,0]<b[2]-1)&(P[:,1]>b[1]+4)&(P[:,1]<b[3]-3)&(np.hypot(P[:,0]-d[0],P[:,1]-d[1])>14)
        if k.any(): say((n,'on his line'),f)
for k,(a,b,n) in sorted(seen.items(),key=lambda q:q[1][0]): print('  ',*k,a,b,f'{n*3} frames')
print('done',c,A,B,'begin/end inside:',bad,'meetings:',len(seen))
