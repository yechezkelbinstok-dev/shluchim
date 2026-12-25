# qsheet.py CODEDIR MAPDIR CLIP STEP OUTPREFIX: finished pictures every STEP frames over the drawn map, 30 on a sheet, without drawing the whole piece (fast look)
import sys; C,MAP,c,st,out=sys.argv[1:6]; st=int(st); sys.path.insert(0,C); import film,numpy as np,cv2; cv2.setNumThreads(1)
F=film.Film(c); N=len(F.date); I=[]; k=0; cur=-1
def put():
    global I,k
    if I: I+=[np.zeros_like(I[0])]*(30-len(I)); cv2.imwrite(f'{out}{k:02d}.jpg',np.vstack([np.hstack(I[i:i+5]) for i in range(0,30,5)]),[1,88]); I=[]; k+=1
for f in range(N):
    if f//500!=cur: cur=f//500; v=cv2.VideoCapture(f'{MAP}/{c}.{cur*500:05d}.mp4')
    if f%st: v.grab(); continue
    u=v.read()[1]; g=np.ascontiguousarray(F.draw(f,under=u))[...,:3]; g=cv2.resize(g,(640,360),interpolation=cv2.INTER_AREA); cv2.putText(g,str(f),(560,350),0,.55,(0,0,180),1,16); I.append(g)
    if len(I)==30: put()
put(); print(c,N,k,flush=True)
