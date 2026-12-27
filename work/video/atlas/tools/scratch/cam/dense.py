import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import numpy as np, part3 as p3
P=p3.Part3(); sc=.048
R={'Israel':(29.4,33.4,34.2,35.7),'New York metro (city, LI, N. Jersey, Rockland)':(40.4,41.4,-74.6,-72.8),'Northeast without NY (Boston-Washington)':(38.6,42.8,-77.8,-70.5),'South Florida (Miami-Palm Beach)':(25.4,27.0,-80.6,-79.9),'Los Angeles area to San Diego':(32.5,34.5,-119.2,-116.8),'Bay Area':(37.0,38.4,-122.8,-121.6),'Chicago':(41.5,42.5,-88.5,-87.4),'London':(51.2,51.8,-.6,.3),'Paris':(48.5,49.2,1.9,2.8),'Ukraine':(45.2,52.0,22.5,39.5),'Moscow':(55.3,56.2,36.8,38.3),'Melbourne':(-38.3,-37.4,144.5,145.5),'Sydney':(-34.1,-33.5,150.8,151.4),'South Africa':(-35,-22,17,32),'Buenos Aires':(-35.0,-34.2,-58.9,-58.0),'Toronto-Montreal':(43.3,45.8,-80,-73.2)}
def dots(f): n=np.searchsorted(P.F,f); D=P.P[:n]; return D[P.G[:n]>f]
for f in (19000,22900,24780):
    D=dots(f); r=P.radius(f,sc); print('frame',f,'dots',len(D),'radius px',round(float(r),2)); out=[]
    for k,(a,b,c,d) in R.items():
        q=np.array([p3.xy(c,a),p3.xy(d,b)])
        lo,hi=q.min(0),q.max(0); m=((D>=lo)&(D<=hi)).all(1)
        if k.startswith('Northeast'):
            q2=np.array([p3.xy(-74.6,40.4),p3.xy(-72.8,41.4)]); m&=~((D>=q2.min(0))&(D<=q2.max(0))).all(1)
        E=D[m]*sc; n=len(E)
        if n: g=np.zeros((400,400),bool); yy,xx=np.mgrid[0:400,0:400]; o=E.min(0)-5; w=[ (xx/4+o[0]-x)**2+(yy/4+o[1]-y)**2<r*r for x,y in E]; ar=np.any(w,0).sum()/16; out.append((n*np.pi*r*r/ar,k,n,tuple(np.round((hi-lo)*sc,0))))
    for v,k,n,b in sorted(out,reverse=True): print(f'  {k}: {n} dots, box {b} px, {v:.1f} dots deep')
