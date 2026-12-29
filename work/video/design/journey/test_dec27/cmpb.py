import sys,os,pickle,numpy as np,cv2; sys.path.insert(0,os.getcwd()); import prep_common as pc; pc.AREA='east'
S='/tmp/claude-0/s/744041121381/scratchpad/'; day=sys.argv[1]; x0,y0,x1,y1=map(float,sys.argv[2:6]); out=sys.argv[6]; new=sys.argv[7] if len(sys.argv)>7 else S+'w/st72'
F=pc.tr('east')[0]; a=np.array(F.transform(x0,y1))/1000*[1,-1]; b=np.array(F.transform(x1,y0))/1000*[1,-1]; sc=1500/max(b-a); W,H=((b-a)*sc).astype(int); im=np.full((H,W,3),245,np.uint8)
T=lambda l: np.int32((np.asarray(l,float)-a)*sc*8)
q=pickle.load(open(S+'atlas/east/rivers.pkl','rb'))
for k in q: cv2.polylines(im,[T(l) for l in q[k]],False,(230,190,140),1+int(k>2),cv2.LINE_AA,3)
for d,c,w in ((S+'atlas/east/states/',(60,60,230),2),(new+'/',(30,140,30),2)):
    q=pickle.load(open(d+day+'.pkl','rb'))['lines'][5.5]; cv2.polylines(im,[T(l) for l in q],False,c,w,cv2.LINE_AA,3)
for n,lo,la in (('Vitebsk',30.205,55.19),('Liozna',30.8,55.02),('Orsha',30.42,54.51),('Tolochin',29.694,54.41),('Beshenkovitch',29.458,55.046),('Rogachev',30.05,53.09),('Bobruisk',29.22,53.14),('Mohilev',30.33,53.9),('Zhlobin',30.03,52.89),('Uman',30.22,48.75),('Kiev',30.52,50.45),('Chigirin',32.66,49.08),('Balta',29.62,47.94),('Kremenchug',33.41,49.07)):
    p=T(np.array(F.transform(lo,la))/1000*[1,-1])//8; cv2.circle(im,tuple(map(int,p)),4,(0,0,0),-1); cv2.putText(im,n,(int(p[0])+6,int(p[1])),0,.5,(0,0,0),1,cv2.LINE_AA)
cv2.imwrite(out,im,[cv2.IMWRITE_JPEG_QUALITY,88]); print(W,H)
