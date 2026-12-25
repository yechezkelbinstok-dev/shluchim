# p3stills.py CODEDIR OUT.jpg COLS WIDTH FRAME...: finished stills of Part 3 on one sheet, with the seconds each took
import sys,time; C,out=sys.argv[1:3]; n,w=map(int,sys.argv[3:5]); sys.path.insert(0,C); import cv2; cv2.setNumThreads(1); import part3,skia,numpy as np,multiprocessing as mp; J=list(map(int,sys.argv[5:])); P=part3.Part3()
def one(f): t=time.time(); g=cv2.resize(np.ascontiguousarray(P.draw(f).toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3]),(w,w*9//16),interpolation=3); cv2.putText(g,f'{f}',(8,w*9//16-8),0,.5,(0,0,200),1,16); return g,round(time.time()-t,2)
if __name__=='__main__':
    with mp.get_context('fork').Pool(3) as p: R=p.map(one,J,chunksize=1)
    G=[g for g,_ in R]; print([t for _,t in R]); G+=[G[0]*0]*(-len(G)%n); cv2.imwrite(out,np.vstack([np.hstack(G[j:j+n]) for j in range(0,len(G),n)]),[1,90])
