# roads of the 1820s with the old way of some legs over them: wag.py CLIP LEGS LON,LAT SCALE OUT
import sys,json,numpy as np,cv2; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,prep_common as pc,countries
film.at.Atlas=lambda a:None; film.Film.plan=lambda s:None; film.FRONTS={}
c,legs,ctr,sc,out=sys.argv[1:6]; F=film.Film(c); sc=float(sc); cx,cy=pc.ll2(*map(float,ctr.split(',')),'east'); im=np.full((1080,1900,3),250,np.uint8); tr=lambda q:np.int32(((np.asarray(q)-[cx,cy])*sc+[950,540])*16)
for x in json.load(open('gare/roads.json')):
    g=np.array(x[5]); q=np.stack(pc.ll2(g[:,0],g[:,1],'east'),1); main=x[4]=='main'; cv2.polylines(im,[tr(q)],False,(120,120,200) if main else (190,190,190),2 if main else 1,cv2.LINE_AA,4)
for k in legs.split(','):
    g=F.C['legs'][int(k)]; P=F.path[(F.pd>=g['d0']-1e-6)&(F.pd<=g['d1']+1e-6)]; cv2.polylines(im,[tr(P)],False,(30,140,30),2,cv2.LINE_AA,4)
for t in F.T:
    p=tr(t[1:3])//16; 
    if 0<p[0]<1900 and 0<p[1]<1080: cv2.circle(im,tuple(map(int,p)),3,(0,0,0),-1); cv2.putText(im,t[0],(int(p[0])+5,int(p[1])-4),0,.42,(0,0,0),1,cv2.LINE_AA)
cv2.imwrite(out,im)
