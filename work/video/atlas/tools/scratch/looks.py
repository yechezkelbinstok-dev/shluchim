# looks.py CODEDIR MAPDIR PREFIX CLIP:FRAME ... : finished pictures at 960x540, 4 in a row, 12 on a sheet
import sys; C,MAP,out=sys.argv[1:4]; sys.path.insert(0,C); import film,numpy as np,cv2; cv2.setNumThreads(1); FF={}; I=[]; k=0
def put():
    global I,k
    if I: I+=[np.zeros_like(I[0])]*(-len(I)%3); cv2.imwrite(f'{out}{k}.jpg',np.vstack([np.hstack(I[i:i+3]) for i in range(0,len(I),3)]),[1,90]); I=[]; k+=1
for q in sys.argv[4:]:
    c,f=q.split(':'); f=int(f); F=FF.get(c) or FF.setdefault(c,film.Film(c)); v=cv2.VideoCapture(f'{MAP}/{c}.{f//500*500:05d}.mp4'); v.set(1,f%500); u=v.read()[1]; g=cv2.resize(np.ascontiguousarray(F.draw(f,under=u))[...,:3],(960,540),interpolation=3); cv2.putText(g,q,(10,530),0,.5,(0,0,200),1,16); I.append(g)
    if len(I)==9: put()
put()
