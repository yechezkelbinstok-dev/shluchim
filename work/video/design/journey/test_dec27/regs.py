# the regions' names against towns (names and dots), countries and his line: python3 regs.py CLIP FROM TO
import sys,os,numpy as np; sys.path.insert(0,os.getcwd()); import film
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]; s=film.Film(sys.argv[1]); A,B=map(int,sys.argv[2:4]); H={}
def hit(a,b,m=3): return a[0]<b[2]+m and a[2]>b[0]-m and a[1]<b[3]+m and a[3]>b[1]-m
def add(k,f): H.setdefault(k,[]).append(f)
for f in range(A,B,4):
    v=s.view(f); G=[]
    for t,p,sz,L,W in s.regions(f):
        x,y=v(np.atleast_2d(p))[0]; b=(x+W[0][0],y-sz*.36,x+W[-1][1],y+sz*.36)
        if b[2]>0 and b[0]<1920 and b[3]>0 and b[1]<1080: G.append((t,b))
    if not G: continue
    for i in range(len(G)):
        for j in range(i): 
            if hit(G[i][1],G[j][1]): add((G[i][0],'region '+G[j][0]),f)
    for i,R in s.P.items():
        r=next((r for r in R if r[0]<=f<r[1]),None)
        if r is None: continue
        n,x,y=s.T[i][:3]; X,Y=v(np.atleast_2d((x,y)))[0]; k,_=s.sized(i,f)[0]; e=tuple(s.boxes(n,k,X,Y)[r[2]])[:4]
        for t,b in G:
            if hit(b,e): add((t,'town '+n),f)
            if hit(b,(X-4,Y-4,X+4,Y+4)): add((t,'dot '+n),f)
    for i,R in s.PC.items():
        if not any(r[0]<=f<r[1] for r in R): continue
        t0,x,y,sz,ls=s.N[i][2:7]; x,y=s.mv[i][f] if i in s.mv else (x,y); X,Y=v(np.atleast_2d((x,y)))[0]; q=film.co.lines(t0); w=max(s.w(u,'m',sz,ls) for u in q); h=len(q)*sz*1.35/2
        for t,b in G:
            if hit(b,(X-w/2,Y-h+4,X+w/2,Y+h-4)): add((t,'country '+t0.replace('\n',' ')),f)
    d=float(s.dist[f]); P=v(np.array([np.atleast_2d(s.at_d(u)[0] if isinstance(s.at_d(u),tuple) else s.at_d(u))[0] for u in np.linspace(max(0,d-900),d,220)]))
    if f%8==0:
        for t,b in G:
            if ((P[:,0]>b[0]-3)&(P[:,0]<b[2]+3)&(P[:,1]>b[1]-3)&(P[:,1]<b[3]+3)).any(): add((t,'way (the last 900 km)'),f)
for k,F in H.items(): print(k,len(F)*4,'frames',F[0],'to',F[-1])
print('done',A,B)
