# where a region's name stands over the film: python3 wr.py FROM TO STEP NAME : frames, scale, letters, box; what cuts it (edge, date, caption)
import sys,os,numpy as np; sys.path.insert(0,os.getcwd()); import film, prep_common as pc
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]; s=film.Film('alter_rebbe'); a,b,k=map(int,sys.argv[1:4]); N=sys.argv[4]; last=None; R=[]
for f in range(a,b,k):
    q=[v for v in s.regions(f) if v[0]==N]
    if not q: st='none'; box=(0,0,0,0); sz=0
    else:
        t,p,sz,L,W=q[0]; x,y=s.view(f)(np.atleast_2d(p))[0]; box=tuple(int(v) for v in (x+W[0][0],y-sz*.36,x+W[-1][1],y+sz*.36))
        c=[v for v in s.C['captions'] if v['f0']<=f<v['f1']]; n=len(s.caps(c[0])[1]) if c else 0
        out=box[2]<0 or box[0]>1920 or box[3]<0 or box[1]>1080; cut=not out and (box[0]<12 or box[2]>1908 or box[1]<8 or box[3]>1072); st='out' if out else 'CUT' if cut else 'in'
        if not out and n and box[3]>1080-64-(n-1)*56-46 and box[2]>300 and box[0]<1620: st+=' CAPTION%d'%n
        if not out and box[0]<540 and box[1]<175: st+=' DATE'
    R.append((f,st,round(float(s.sc[f]),2),round(sz,1),box))
o=0
for i in range(1,len(R)+1):
    if i==len(R) or R[i][1]!=R[o][1]: print(R[o][0],'-',R[i-1][0],R[o][1],'| first',R[o][2:],'| last',R[i-1][2:]); o=i
