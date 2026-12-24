import sys,json,pickle,time,numpy as np,cv2; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import snap,prep_common as pc
t=time.time(); R=snap.Rivers('east'); print(len(R.P),round(time.time()-t))
cx,cy=pc.ll2(30.4,50.4,'east'); sc=6; im=np.full((1080,1500,3),248,np.uint8); tr=lambda q:np.int32(((np.asarray(q)-[cx,cy])*sc+[750,540])*16)
for a in pickle.load(open('atlas/east/rivernet.pkl','rb')):
    if abs(a[0][0]-cx)<140 and abs(a[0][1]-cy)<100: cv2.polylines(im,[tr(a)],False,(225,180,130),1,cv2.LINE_AA,4)
for n,lo,la in (('Kiev',30.52,50.45),('Vasylkiv',30.317,50.177),('Irpin',30.25,50.52),('Bilohorodka',30.22,50.39),('Trypillia',30.77,50.11),('Obukhiv',30.62,50.13),('Fastiv',29.92,50.08),('Motovylivka',29.98,50.22),('Yasnohorodka',30.05,50.35),('Vyshhorod',30.49,50.58),('Rzhyshchiv',31.04,49.96),('Stayky',30.89,50.08)):
    p=tr(pc.ll2(lo,la,'east'))//16; cv2.circle(im,tuple(map(int,p)),4,(0,0,0),-1); cv2.putText(im,n,(int(p[0])+6,int(p[1])-4),0,.5,(0,0,0),1,cv2.LINE_AA)
X=snap.route(R,snap.HAND[0][4],'east'); cv2.polylines(im,[tr(X)],False,(40,40,220),2,cv2.LINE_AA,4); cv2.imwrite('names/kv.png',im)
