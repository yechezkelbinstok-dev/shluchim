# nsheet.py CODEDIR MAPDIR PREFIX STEP CLIP[:FROM-TO]... : finished stills every STEP frames, 4 x 5 on a sheet, 640 px each; the names are whatever CODEDIR has
import sys; C,MAP,out,ST=sys.argv[1:5]; sys.path.insert(0,C); import cv2; cv2.setNumThreads(1); import film,numpy as np,multiprocessing as mp; J=[]
for q in sys.argv[5:]:
    c,_,r=q.partition(':'); F=film.Film(c); n=len(F.date); a,b=(map(int,r.split('-')) if r else (60,n)); J+=[(F,c,f) for f in range(a,min(b,n),int(ST))]
def one(k):
    F,c,f=J[k]; v=cv2.VideoCapture(f'{MAP}/{c}.{f//500*500:05d}.mp4'); v.set(1,f%500); u=v.read()[1]; g=cv2.resize(np.ascontiguousarray(F.draw(f,under=u))[...,:3],(640,360),interpolation=3); cv2.putText(g,f'{c[:8]} {f}',(8,352),0,.42,(0,0,200),1,16); return g
if __name__=='__main__':
    with mp.get_context('fork').Pool(3) as p: I=p.map(one,range(len(J)),chunksize=4)
    for i in range(0,len(I),20): G=I[i:i+20]; G+=[G[0]*0]*(20-len(G)); cv2.imwrite(f'{out}{i//20}.jpg',np.vstack([np.hstack(G[j:j+4]) for j in range(0,20,4)]),[1,88])
    print(len(I))
