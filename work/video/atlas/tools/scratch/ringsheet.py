# ringsheet.py FLOW.pkl OUT.jpg FRAME...: who stands where on those frames, plainly drawn over the borders of the time, inside the picture (Civil War)
import sys,os,pickle,numpy as np,cv2; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
import film,civil; film.at.Atlas=lambda a:None; film.co.PUSH=[]; film.FRONTS={}; film.Film.plan=lambda s:None
q=pickle.load(open(sys.argv[1],'rb'))['rings']; F=film.Film('rashab'); C=dict(Red=(150,160,235),White=(225,240,245),Ukraine=(70,190,220),Germany=(195,185,160),Poland=(175,190,215),Romania=(205,175,200),Lithuania=(170,205,170),Latvia=(205,175,190),Estonia=(170,215,205),Old=(170,200,180))
G=civil.Grid(); B=[civil.mask(G,n,d) for n,d in (('Soviet','1917-12-06'),('Poland','1921-04-10'),('Germany','1921-04-10'),('Romania','1917-12-06'),('Lithuania','1921-04-10'))]; W=civil.War(); o=[]
for f in map(int,sys.argv[3:]):
    P=F.view(f); im=np.full((540,960,3),(150,160,235),np.uint8); T=lambda r:np.int32(np.round(P(np.asarray(r,float))/2))
    for w,R in q.get(f,[]):
        for r in R: cv2.fillPoly(im,[T(r)],C[w]); 
        for r in R: cv2.polylines(im,[T(r)],False,(40,40,40),2,cv2.LINE_AA)
    for m in B:
        for c in cv2.findContours(m.astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)[0]: cv2.polylines(im,[T(c[:,0]*civil.ST+[W.x0,W.y0])],True,(120,90,60),1,cv2.LINE_AA)
    cv2.putText(im,str(f)+' '+str(np.datetime64(int(F.date[f]),'ms'))[:10],(8,530),0,.7,(0,0,255),2); o.append(im)
while len(o)%4: o.append(o[-1]*0)
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(o[i:i+4]) for i in range(0,len(o),4)]),[1,85])
