# where he is on the picture, and how fast the camera and he go: python3 path2.py CLIP FROM TO STEP
import sys,os; sys.path.insert(0,os.getcwd()); import film,numpy as np
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]
s=film.Film(sys.argv[1]); a,b,k=map(int,sys.argv[2:5])
P=lambda f: s.view(f)(np.atleast_2d(s.at_d(s.dist[f])[0]))[0]
G=np.vstack([P(f) for f in range(a,b)]); v=np.hypot(*np.diff(G,axis=0).T)*60; X=np.array([np.atleast_2d(s.at_d(s.dist[f])[0])[0] for f in range(a,b)]); on=np.hypot(*np.diff(X,axis=0).T)*s.sc[a+1:b]*60
c=np.hypot(*np.diff(s.ck[a:b],axis=0).T)*s.sc[a+1:b]*60; z=np.diff(np.log(s.sc[a:b]))*60
for i in range(0,b-a-1,k): print(a+i,'he',G[i].round().astype(int),'on the land %d px/s'%on[i],'camera %d px/s'%c[i],'zoom %.2f/s'%z[i],'scale %.2f'%s.sc[a+i])
out=[a+i for i in range(len(G)) if not(40<G[i][0]<1880 and 40<G[i][1]<900)]; print('he is out of the picture or low:',(out[0],out[-1],len(out)) if out else 'never'); print('largest: he',int(on.max()),'camera',int(c.max()),'zoom',round(float(np.abs(z).max()),2))
