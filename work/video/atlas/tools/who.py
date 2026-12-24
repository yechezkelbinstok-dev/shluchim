import sys,json,pickle,numpy as np; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import atlas as at,prep_common as pc,cv2
ar,d=sys.argv[1:3]; S=json.load(open(f'{at.D}/{ar}/states/states.json')); n=next(k for a,b,k in S if a<=d<b); o=pickle.load(open(f'{at.D}/{ar}/states/{n}.pkl','rb')); L={'west':3.2,'east':5.5}[ar]
for q in sys.argv[3:]:
    lo,la=map(float,q.split(',')); x,y=pc.ll2(lo,la,ar); r=[k for k,g in o['fills'][L] for p in g if cv2.pointPolygonTest(np.float32(p[0][:,:2]).reshape(-1,1,2),(float(x),float(y)),False)>0 and not any(cv2.pointPolygonTest(np.float32(h[:,:2]).reshape(-1,1,2),(float(x),float(y)),False)>0 for h in p[1:])]; print(q,n,L,r)
