# rivers and the borders of a day, with a grid of degrees: rv.py AREA DAY LON,LAT SCALE OUT [hand]
import sys,json,pickle,numpy as np,cv2; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import snap,prep_common as pc
A,day,c,sc,out=sys.argv[1:6]; sc=float(sc); R=snap.Rivers(A); cx,cy=pc.ll2(*map(float,c.split(',')),A); im=np.full((1080,1700,3),248,np.uint8); tr=lambda q:np.int32(((np.asarray(q)-[cx,cy])*sc+[850,540])*16)
for a in pickle.load(open(f'atlas/{A}/rivernet.pkl','rb')):
    if abs(a[0][0]-cx)<900/sc and abs(a[0][1]-cy)<580/sc: cv2.polylines(im,[tr(a)],False,(225,180,130),1,cv2.LINE_AA,4)
lo0,la0=map(float,c.split(','))
for lo in np.arange(round(lo0)-8,round(lo0)+8.1,.5):
    for la in np.arange(round(la0)-5,round(la0)+5.1,.5):
        p=tr(pc.ll2(lo,la,A))//16; cv2.circle(im,tuple(map(int,p)),1,(0,130,0),-1)
        if lo%1==0 and la%1==0: cv2.putText(im,f'{lo:.0f},{la:.0f}',(int(p[0])+3,int(p[1])-3),0,.4,(0,130,0),1,cv2.LINE_AA)
S=json.load(open(f'atlas/{A}/states/states.json')); k=next(k for a,b,k in S if a<=day<b)
for l in pickle.load(open(f'atlas/{A}/states/{k}.pkl','rb'))['lines'][5.5 if A=='east' else 3.2]: cv2.polylines(im,[tr(l)],False,(50,50,50),2,cv2.LINE_AA,4)
if len(sys.argv)>6:
    for h in snap.HAND:
        if h[0]<=day<h[1]: cv2.polylines(im,[tr(snap.route(R,h[4],A))],False,(40,40,220),2,cv2.LINE_AA,4)
cv2.imwrite(out,im)
