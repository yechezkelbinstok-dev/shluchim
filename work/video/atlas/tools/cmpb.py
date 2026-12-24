# old and new borders of a day: cmpb.py AREA KEY LON,LAT SCALE OUT
import sys,pickle,numpy as np,cv2; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import prep_common as pc
A,k,c,sc,out=sys.argv[1:6]; sc=float(sc); cx,cy=pc.ll2(*map(float,c.split(',')),A); im=np.full((1080,1700,3),248,np.uint8); tr=lambda q:np.int32(((np.asarray(q)-[cx,cy])*sc+[850,540])*16); L=5.5 if A=='east' else 3.2
for l in pickle.load(open(f'atlas/{A}/states/{k}.pkl','rb'))['lines'][L]: cv2.polylines(im,[tr(l)],False,(170,170,170),4,cv2.LINE_AA,4)
o=pickle.load(open(f'atlas/{A}/states_t/{k}.pkl','rb'))
for l in o['lines'][L]: cv2.polylines(im,[tr(l)],False,(40,40,210),2,cv2.LINE_AA,4)
cv2.imwrite(out,im)
