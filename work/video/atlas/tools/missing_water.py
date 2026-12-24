import sys,pickle,numpy as np,shapefile; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import prep_common as pc,atlas as at
from scipy.spatial import cKDTree
S='/tmp/claude-0/s/744041121381/scratchpad/ne/'; area='west'; W,So,E,N=pc.BOX[area]
L=pickle.load(open(f'{at.D}/{area}/lakes.pkl','rb')); print({k:len(v) for k,v in L.items()}); T2=cKDTree(np.concatenate([np.asarray(r[0] if isinstance(r,(list,tuple)) else r,float) for r in L[3.2]]))
r=shapefile.Reader(S+'ne_10m_lakes.shp',encoding='utf8'); o=[]
for s in r.iterShapeRecords():
    d={k.lower():v for k,v in s.record.as_dict().items()}; b=s.shape.bbox
    if d['scalerank']>7 or b[2]<W or b[0]>E or b[3]<So or b[1]>N: continue
    q=np.array(s.shape.points); x,y=pc.ll2(q[:,0],q[:,1],area); Z=np.stack([x,y],1); mm=float((T2.query(Z)[0]>8).mean())
    if mm>.5: o.append(f"{d['name'] or '?'} r{d['scalerank']} {d['featurecla']} {np.ptp(Z[:,0]):.0f}x{np.ptp(Z[:,1]):.0f} at {q[:,0].mean():.0f},{q[:,1].mean():.0f}")
print('lakes missing:','; '.join(o))
R=pickle.load(open(f'{at.D}/{area}/rivers.pkl','rb')); P=np.concatenate([np.asarray(l,float) for v in R.values() for l in v]); lo,la=pc.tr(area)[1].transform(P[:,0]*1000,-P[:,1]*1000)
H,_,_=np.histogram2d(la,lo,bins=[np.arange(24,68,4),np.arange(-100,58,6)]); print('river points by 6 deg of longitude from -100, rows from 24 N up:')
for i,row in enumerate(H): print(24+4*i,' '.join(f'{int(v):4d}' for v in row))
