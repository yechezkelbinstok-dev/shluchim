import sys,json,pickle,time,numpy as np; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import snap,prep_common as pc
A,day=sys.argv[1:3]; t=time.time(); R=snap.Rivers(A); print('net',len(R.P),round(time.time()-t,1)); S=json.load(open(f'atlas/{A}/states/states.json')); k=next(k for a,b,k in S if a<=day<b)
L=pickle.load(open(f'atlas/{A}/states/{k}.pkl','rb'))['lines'][5.5 if A=='east' else 3.2]; import cv2
cx,cy=pc.ll2(*map(float,sys.argv[3].split(',')),A); sc=float(sys.argv[4]); im=np.full((1080,1920,3),248,np.uint8); tr=lambda q:np.int32(((np.asarray(q)-[cx,cy])*sc+[960,540])*16)
for a in pickle.load(open(f'atlas/{A}/rivernet.pkl','rb')): 
    if abs(a[0][0]-cx)<1100/sc and abs(a[0][1]-cy)<700/sc: cv2.polylines(im,[tr(a)],False,(235,205,170),1,cv2.LINE_AA,4)
n=0
for l in L:
    if np.abs(l-[cx,cy]).max(0)[0]>6000: pass
    o,ch=snap.snap(l,R); n+=sum(np.hypot(*(a-b)) for a,b,_ in ch); cv2.polylines(im,[tr(l)],False,(60,60,60),2,cv2.LINE_AA,4)
    if ch: cv2.polylines(im,[tr(o)],False,(40,40,220),2,cv2.LINE_AA,4)
print('put on rivers',round(n),'km',round(time.time()-t,1),'s'); cv2.imwrite(sys.argv[5],im)
