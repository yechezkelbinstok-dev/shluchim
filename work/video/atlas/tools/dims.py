# names that fade out and come back as they pass a caption or the date: python3 dims.py CODE_DIR CLIP
import sys; sys.path.insert(0,sys.argv[1]); import os; os.chdir(sys.argv[1]); import film,names,numpy as np,math
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]
F=film.Film(sys.argv[2]); N=len(F.date); e=film.ease; fr=range(0,N,3); caps=F.C['captions']; W,H=1920,1080
tx=[]
for f in fr:
    c=next((q for q in caps if q['f0']<=f<q['f1']),None); t=[((40,40,F.TW[f],180),1)]
    if c: w,L=F.caps(c)[:2]; t.append(((960-w/2-22,1016-(len(L)-1)*56-44,960+w/2+22,1090),e((f-c['f0'])/30)*e((c['f1']-f)/30)))
    tx.append(t)
r=F.cam[:,3]; A,B=np.cos(r)*F.sc,np.sin(r)*F.sc; n=0
for i,R in F.P.items():
    nm,x,y=F.T[i][:3]; X,Y=960+A*(x-F.ck[:,0])-B*(y-F.ck[:,1]),540+B*(x-F.ck[:,0])+A*(y-F.ck[:,1])
    for q in R:
        a,b,s,kd=int(q[0]),int(q[1]),q[2],q[3]; v=[]
        for j,f in enumerate(fr):
            if not a<=f<b: continue
            bx=F.boxes(nm,kd,X[f],Y[f])[s]
            if bx[2]<0 or bx[0]>W or bx[3]<0 or bx[1]>H: v.append((f,-1)); continue
            k=1
            for t,g in tx[j]: d=math.hypot(max(t[0]-bx[2],bx[0]-t[2],0),max(t[1]-bx[3],bx[1]-t[3],0)); k*=1-g*(1-min(1,d/12))
            v.append((f,k))
        lo=None; seen=False
        for f,k in v:
            if k<0: lo=None; seen=False
            elif k<.5 and seen and lo is None: lo=[f,k]
            elif lo and k<lo[1]: lo[1]=k
            if k>.9:
                if lo: n+=1; print(nm,lo[0],f,'gone %.1f s'%((f-lo[0])/60),'down to %d%%'%(100*lo[1])); lo=None
                seen=True
print(sys.argv[2],'total',n)
