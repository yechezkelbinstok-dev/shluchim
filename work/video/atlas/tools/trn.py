# the train lines of clips, with all towns: trn.py OUT LON,LAT SCALE CLIP:LEGS ...
import sys,json,numpy as np,cv2; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,prep_common as pc,pickle
film.at.Atlas=lambda a:None; film.Film.plan=lambda s:None; film.FRONTS={}
out,ctr,sc=sys.argv[1:4]; sc=float(sc); cx,cy=pc.ll2(*map(float,ctr.split(',')),'west'); im=np.full((1080,1900,3),250,np.uint8); tr=lambda q:np.int32(((np.asarray(q)-[cx,cy])*sc+[950,540])*16)
S=json.load(open('atlas/west/states_prev/states.json')); 
for a in sys.argv[4:]:
    c,legs=a.split(':'); F=film.Film(c); d=str(np.datetime64(int(F.date[len(F.date)//2]),'ms'))[:10]; k=next(k for x,y,k in S if x<=d<y)
    for l in pickle.load(open(f'atlas/west/states_prev/{k}.pkl','rb'))['lines'][3.2]: cv2.polylines(im,[tr(l)],False,(190,190,190),1,cv2.LINE_AA,4)
    for n,k in enumerate(legs.split(',')):
        g=F.C['legs'][int(k)]; P=F.path[(F.pd>=g['d0']-1e-6)&(F.pd<=g['d1']+1e-6)]; cv2.polylines(im,[tr(P)],False,[(30,140,30),(200,60,30),(30,60,200),(160,30,160)][n%4],2,cv2.LINE_AA,4)
    for t in F.T:
        p=tr(t[1:3])//16
        if 0<p[0]<1900 and 0<p[1]<1080: cv2.circle(im,tuple(map(int,p)),3,(0,0,0),-1); cv2.putText(im,t[0],(int(p[0])+5,int(p[1])-4),0,.42,(0,0,0),1,cv2.LINE_AA)
cv2.imwrite(out,im)
