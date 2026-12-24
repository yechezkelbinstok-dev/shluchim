# important towns on the picture without a name, how long; each country name's share of the time its spot is on the picture; other spots for one country
import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,names,numpy as np,prep_common as pc
film.at.Atlas=lambda a:None; F=film.Film(sys.argv[1]); fr,scr,z=names.looks(F); cov=np.zeros(len(fr),bool); days=np.array([str(np.datetime64(int(F.date[f]),'ms'))[:10] for f in fr])
def on(R): m=np.zeros(len(fr),bool); [m.__ior__((fr>=a)&(fr<b)) for a,b,*_ in R]; return m
o=[]
for i,t in enumerate(F.T):
    if t[3]=='town': continue
    X,Y=scr(t[1],t[2]); s=(X>60)&(X<1860)&(Y>60)&(Y<900); m=s&~on(F.P.get(i,[]))
    if m.sum()>20: o.append((round(m.sum()*.1),round(100*m.sum()/s.sum()),t[0],names.tier(F,t,days[len(days)//2])))
o.sort(reverse=True); print('unnamed (s, % of its time on the picture):',o[:26])
for i,n in enumerate(F.N):
    X,Y=scr(n[3],n[4]); s=(X>0)&(X<1920)&(Y>0)&(Y<1080)&(days>=n[0])&(days<n[1])
    if s.sum()>30: print('  ',n[2].replace('\n',' '),n[0],'on the picture',round(s.sum()*.1),'s, named',round((s&on(F.PC.get(i,[]))).sum()*.1))
if len(sys.argv)>3:
    k=sys.argv[2]; base=F.N
    for q in sys.argv[3:]:
        lo,la=map(float,q.split(',')); F.N=[(*n[:3],*pc.ll2(lo,la,F.area),*n[5:]) if n[2]==k else n for n in base]; names.plan(F); T=np.zeros(len(fr),bool)
        for i,n in enumerate(F.N):
            if n[2]==k: T|=on(F.PC.get(i,[]))
        print(k,q,'named',round(T.sum()*.1),'of',round(len(fr)*.1),'s')
