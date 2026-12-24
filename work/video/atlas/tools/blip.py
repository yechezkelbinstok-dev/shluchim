import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np,cv2
film.Film.plan=lambda s:(setattr(s,'P',{}),setattr(s,'PC',{}))
F=film.Film('rr1930'); G=[F.draw(f)[...,:3].astype(np.int16) for f in (3115,3116,3117)]
for a,b in ((0,1),(1,2)):
    D=np.abs(G[b]-G[a]).max(2); y,x=np.where(D>100); print(len(x), (x.min(),x.max(),y.min(),y.max()) if len(x) else None); 
    lab,st=cv2.connectedComponentsWithStats((cv2.dilate((D>60).astype(np.uint8),np.ones((9,9)))))[1:3]; print(st[1:8].tolist())
y,x=np.where(np.abs(G[2]-G[1]).max(2)>100); y0,x0=int(y.min()),int(x.min()); c=lambda i:cv2.resize(G[i][max(0,y0-40):y0+60,max(0,x0-60):x0+100].astype(np.uint8),None,fx=5,fy=5,interpolation=0); cv2.imwrite('names/blip.png',np.hstack([c(1),c(2)]))
print([o for o in F.rest(3117)][:1] and [ (o[0],len(o[1])) for o in F.rest(3117)], [ (o[0],len(o[1])) for o in F.rest(3116)])
