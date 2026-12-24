import sys,json,pickle,numpy as np,cv2,shapely; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import prep_common as pc
S='/tmp/claude-0/s/744041121381/scratchpad'; v=pickle.load(open(S+'/atlas/west/land.pkl','rb')); L=v[3.2]
def pic(box,files,out,w=1000):
    a=np.array(pc.ll2(box[0],box[3],'west')); b=np.array(pc.ll2(box[2],box[1],'west')); s=w/(b-a)[0]; im=np.full((int((b-a)[1]*s),w,3),(200,170,140),np.uint8)
    for q in L:
        if (q[0].max(0)<a).any() or (q[0].min(0)>b).any(): continue
        cv2.fillPoly(im,[np.round((r-a)*s*16).astype(np.int32) for r in q],(190,220,200),shift=4,lineType=16)
        for r in q: cv2.polylines(im,[np.round((r-a)*s*16).astype(np.int32)],True,(120,90,60),1,16,4)
    for f in files:
        P=np.array(json.load(open(f))); x=np.stack(pc.ll2(P[:,0],P[:,1],'west'),1); cv2.polylines(im,[np.round((x-a)*s*16).astype(np.int32)],False,(40,40,200),2,16,4)
    return im
R=S+'/atlas/rides/rr1930.%d.json'
P=[pic((12,39.5,20,46),[R%3,R%4,R%28],0),pic((-74.4,40.2,-73.2,40.95),[R%32,R%50],0),pic((-6,48,3,51.5),[R%32,R%50],0),pic((2.5,51.2,9.5,54.8),[R%50],0)]
h=max(p.shape[0] for p in P); cv2.imwrite(sys.argv[1],np.hstack([np.vstack([p,np.zeros((h-p.shape[0],p.shape[1],3),np.uint8)]) for p in P]))
