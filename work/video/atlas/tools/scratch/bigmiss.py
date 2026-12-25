# bigmiss.py CODEDIR [SECONDS]: where a big town, or a town he stops in, has its dot well inside the picture and no name
import sys,os,json; sys.path.insert(0,sys.argv[1]); os.environ['NUMBA_CACHE_DIR']='/tmp/nb_big'; import names_plan as NP,numpy as np
T=float(sys.argv[2]) if len(sys.argv)>2 else 1.
for part in (1,2):
    S=NP.Part(part); P=json.load(open(f'{sys.argv[1]}/names_plan/part{part}.json'))['towns']; L=[]
    for q in S.items:
        if q['land']: continue
        big=(q['kd']==NP.LOOKS.index('hq'))|q['here']; x,y=q['X'],q['Y']; c=S.cap; under=(x>c[:,0]-20)&(x<c[:,2]+20)&(y>c[:,1]-6); t=S.title; tt=(x<t[:,2])&(y<t[:,3])
        see=(x>70)&(x<1850)&(y>50)&(y<1030)&q['ok']&big&~under&~tt; up=np.zeros(S.M,bool)
        for a,b,*_ in P.get(q['name'],{}).get('on',[]): up|=(S.fr>=a-10)&(S.fr<=b+10)
        m=see&~up; d=np.diff(np.r_[0,m.astype(int),0])
        for a,b in zip(np.nonzero(d==1)[0],np.nonzero(d==-1)[0]):
            if (b-a)/10>=T: k=(a+b)//2; ci=S.ci[a]; L.append((int(S.fr[a]),S.clips[ci],int(S.fr[a]-S.n0[ci]),int(S.fr[b-1]-S.n0[S.ci[b-1]]),q['name'],'he is there' if q['here'][k] else 'big',S.day[k],int(x[k]),int(y[k]),'cap',int(c[k,1]),'sc',round(float(S.sc[S.fr[k]]),2)))
    for l in sorted(L): print(*l[1:])
