# stills with no names planned: st.py OUT.jpg CLIP FRAME...
import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np,cv2,time
film.Film.plan=lambda s:(setattr(s,'P',{}),setattr(s,'PC',{}),setattr(s,'TS',{}))
F=film.Film(sys.argv[2]); V=[]
for f in map(int,sys.argv[3:]): t=time.time(); im=F.draw(min(f,len(F.date)-1)); V.append(im.copy()); print(f,round(time.time()-t,1),flush=True)
if len(V)==1: o=V[0]
else: V=[cv2.resize(v,(960,540),interpolation=cv2.INTER_AREA) for v in V]; V+=[np.zeros_like(V[0])]*(len(V)%2); o=np.vstack([np.hstack(V[i:i+2]) for i in range(0,len(V),2)])
cv2.imwrite(sys.argv[1],o,[cv2.IMWRITE_JPEG_QUALITY,92])
