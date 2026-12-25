# twoplaces.py CODEDIR PART TEXT lon,lat [size,spacing,align]: when the name's own place is in the picture, and when a second place would be
import sys,os; sys.path.insert(0,sys.argv[1]); import names_plan as np_,numpy as np,prep_common as pc,film
np_.Part.ways=lambda s:None; np_.Part.towns=lambda s:setattr(s,'items',[])
P=np_.Part(int(sys.argv[2])); F=P.F[0]
for a in sys.argv[3:]:
    T,at=a.split('@'); lo,la=map(float,at.split(',')[:2]); q0=[q for q in F.N if q[2].replace('\n',' ')==T]
    def inn(x,y,sz,ls,al,t):
        X,Y=P.scr(x,y); L=t.split('\n'); w=max(F.w(v,'m',sz,ls) for v in L); h=sz*1.35*len(L); x0={'l':0,'c':-w/2,'r':-w}.get(al,-w/2); full=(X+x0>10)&(X+x0+w<1910)&(Y>40)&(Y<1050); part=(X+x0+w>0)&(X+x0<1920)&(Y+h/2>0)&(Y-h/2<1080); return part,full
    m=np.zeros(P.M,bool)
    for q in q0: m|=inn(q[3],q[4],q[5],q[6],q[7] if len(q)>7 and len(q[7])==1 else 'c',q[2])[0]&(P.day>=q[0])&(P.day<q[1])
    q=q0[0]; pa,fu=inn(*pc.ll2(lo,la,F.area),26,9,'c',q[2]); ok=(P.day>=min(x[0] for x in q0))&(P.day<max(x[1] for x in q0))
    print('==',T,lo,la); st=(m*1+pa*2+fu*2)*ok; c=np.r_[0,np.nonzero(np.diff(st))[0]+1,P.M]
    nm={0:'-',1:'OWN',2:'half',3:'OWN+half',4:'NEW',5:'BOTH'}
    for a_,b_ in zip(c[:-1],c[1:]):
        if b_-a_<5 and 0<a_: continue
        f=P.fr[a_]; ci=P.ci[a_]; print(f'  {P.clips[ci][:8]} {f-P.n0[ci]} {(b_-a_)/10:.0f}s {P.day[a_]}',nm.get(int(st[a_]),st[a_]),end=';')
    print()
