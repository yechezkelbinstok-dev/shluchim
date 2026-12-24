# which lakes came back: area, lon, lat
import pickle,sys,numpy as np; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import prep_common as pc
A=sys.argv[1]; pc.AREA=A; D='/tmp/claude-0/s/744041121381/scratchpad/atlas/'+A; T=pc.tr(); print(T)
a=pickle.load(open(D+'/lakes_before.pkl','rb')); b=pickle.load(open(D+'/lakes.pkl','rb')); k=sorted(a)[-2 if A=='west' else -1]
k=max(q for q in a if len(a[q])>1000); f=lambda L:{tuple(np.round(p[0].mean(0),1)):p[0] for p in L}; x,y=f(a[k]),f(b[k]); new=[y[q] for q in y if q not in x]; print('gone',len([q for q in x if q not in y]),'new',len(new))
ar=lambda P:abs(np.dot(P[:,0],np.roll(P[:,1],1))-np.dot(P[:,1],np.roll(P[:,0],1)))/2
out=[]
for P in new: c=P.mean(0); lo,la=T[1].transform(c[0]*1000,-c[1]*1000); out.append((round(ar(P)),round(lo,2),round(la,2),P.min(0).tolist(),P.max(0).tolist()))
out.sort(reverse=True); print(*[o[:3] for o in out[:60]]); pickle.dump(out,open(f'{D}/lakes_new.pkl','wb'))
