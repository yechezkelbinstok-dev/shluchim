# names of towns that go by under the date or under a caption: python3 under.py CLIP FROM TO   (prints name, what it is under, frames)
import sys,os,numpy as np; sys.path.insert(0,os.getcwd()); import film
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]; s=film.Film(sys.argv[1]); A,B=map(int,sys.argv[2:4]); H={}
K=s.C['captions']
for f in range(A,B,2):
    v=s.view(f); D=[('date',(60,58,64+film.width(s.DS[f][0],'h',64),124)),('year',(60,126,66+film.width(s.DS[f][1],'r',30),166))]
    for q in K:
        if q['f0']+8<=f<q['f1']-8:
            L=s.caps(q)[1]; w=max(film.width(x,'m',42) for x in L); D.append(('caption',(960-w/2,1024-56*len(L),960+w/2,1030)))
    for i,R in s.P.items():
        r=next((r for r in R if r[0]<=f<r[1]),None)
        if r is None: continue
        q,kd=r[2],r[3]; X,Y=v(np.atleast_2d(np.array(s.T[i][1:3],float)))[0]
        if not(-200<X<2120 and -60<Y<1140): continue
        b=s.boxes(s.T[i][0],s.sized(i,f)[0][0]+'+'*(kd[-1]=='+'),X,Y)[q]; b=(min(b[0],X-5),min(b[1],Y-5),max(b[2],X+5),max(b[3],Y+5))
        for n,d in D:
            if b[0]<d[2] and b[2]>d[0] and b[1]<d[3] and b[3]>d[1]: H.setdefault((s.T[i][0],n),[]).append(f)
for (t,n),F in sorted(H.items(),key=lambda x:x[1][0]): print(t,'under the',n,F[0],F[-1],len(F)*2,'frames')
