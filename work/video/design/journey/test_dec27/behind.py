# every town's name or dot that goes by under the date in the corner, a caption, or another town's name: python3 behind.py CLIP FROM TO
import sys,os,numpy as np; sys.path.insert(0,os.getcwd()); import film
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]
from film import width; W,H=1920,1080
c,A,B=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); s=film.Film(c); hit={}
def scr(f,p): t=s.cam[f,3]; d=(np.array(p)-s.ck[f])*s.sc[f]; return 960+np.cos(t)*d[0]-np.sin(t)*d[1],540+np.sin(t)*d[0]+np.cos(t)*d[1]
for f in range(A,B,3):
    cap=next((q for q in s.C["captions"] if q["f0"]<=f<q["f1"]),None)
    R=[('date',(66,56,66+width(s.DS[f][0],'h',64),112)),('date',(66,130,66+width(s.DS[f][1],'r',30),160))]
    if cap:
        L=s.caps(cap)[1]; R+=[('caption',(W/2-width(l,'m',42)/2,H-64-(len(L)-1-j)*56-32,W/2+width(l,'m',42)/2,H-64-(len(L)-1-j)*56+10)) for j,l in enumerate(L)]
    N=[]
    for i,P in s.P.items():
        for a,b,q,k,x,y in P:
            if a<=f<b:
                n,px,py=s.T[i][:3]; X,Y=scr(f,(px,py)); bx=s.boxes(n,k or 'town',X,Y)[q]
                if bx[2]>0 and bx[0]<W and bx[3]>0 and bx[1]<H: N.append((n,bx)); N.append((n+' dot',(X-4,Y-4,X+4,Y+4)))
    for i,(n,b) in enumerate(N):
        for m,r in R+[(m,r) for m,r in N[i+1:] if m.split(' dot')[0]!=n.split(' dot')[0]]:
            if b[0]<r[2] and b[2]>r[0] and b[1]<r[3] and b[3]>r[1]: hit.setdefault((n,m),[]).append(f)
print(c,A,B,"captions",sum(1 for q in s.C["captions"] if q["f0"]<B and q["f1"]>A))
for k,v in hit.items(): print('  ',k,v[0],'to',v[-1],len(v)*3,'frames')
