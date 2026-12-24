# the best spot for a country's name over a whole part, his towns' names being where they are: python3 tools/landspot.py PART "NAME" FROM lon0 lon1 lat0 lat1 [step]
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import names_plan as np_,numpy as np,json,prep_common as pc
part,nm,d0=int(sys.argv[1]),sys.argv[2].replace('\\n','\n'),sys.argv[3]; a,b,c,d=map(float,sys.argv[4:8]); st=float(sys.argv[8]) if len(sys.argv)>8 else .5
S=np_.Part(part); order=sorted(range(len(S.items)),key=lambda i:S.items[i]['pr']); I=S.pack(order); P=json.load(open(f'{np_.A}/names_plan/part{part}.json')); side=np.array([0 if q['land'] else P['towns'].get(q['name'],{'side':0})['side'] for q in I]); up,sc=S.go(side)
j=next(j for j,q in enumerate(I) if q['land'] and q['name']==nm and S.F[0].N[q['i']][0]==d0); w=I[j]['B'][0,0,2]-I[j]['B'][0,0,0]; h=I[j]['B'][0,0,3]; R=[]
print('now',round(sc[j],1))
for lo in np.arange(a,b+.01,st):
    for la in np.arange(c,d+.01,st/2):
        x,y=pc.ll2(lo,la,S.F[0].area); X,Y=S.scr(x,y)
        for an,x0 in (('l',0),('c',-w/2),('r',-w)):
            S.X[j],S.Y[j]=X,Y; S.B[j,0,0]=(x0,-h,x0+w,h); S.on[j]=(X+x0+w>-300)&(X+x0<2220)&(Y>-300)&(Y<1400); u,s2=S.go(side,up=up.copy(),i0=j,i1=j+1); e=int((np.diff(u[j].astype(int))!=0)[S.on[j][1:]].sum()); R.append((round(s2[j],1),round(lo,2),round(la,2),an,'on %.0f s of %.0f'%((u[j]&S.on[j]).sum()/10,((S.X[j]>60)&(S.X[j]<1860)&(Y>40)&(Y<1040)&S.ok[j]).sum()/10),'changes',e))
R.sort(key=lambda r:-r[0]); [print(*r) for r in R[:14]]
