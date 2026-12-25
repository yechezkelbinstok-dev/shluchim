# p3sheet.py CODEDIR PREFIX FROM TO STEP [COLS ROWS]: finished stills of Part 3, 640 px each, on sheets
import sys; C,out=sys.argv[1:3]; sys.path.insert(0,C); import cv2; cv2.setNumThreads(1); import part3,skia,numpy as np,multiprocessing as mp; a,b,st,*q=map(int,sys.argv[3:]); c,r=q or (4,5); P=part3.Part3(); J=list(range(a,min(b,P.n),st)); w=2560//c; h=w*9//16
def one(f): g=cv2.resize(np.ascontiguousarray(P.draw(f).toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3]),(w,h),interpolation=3); cv2.putText(g,str(f),(8,h-8),0,.42,(0,0,200),1,16); return g
if __name__=='__main__':
    with mp.get_context('fork').Pool(3) as p: I=p.map(one,J,chunksize=3)
    n=c*r
    for i in range(0,len(I),n): G=I[i:i+n]; G+=[G[0]*0]*(n-len(G)); cv2.imwrite(f'{out}{i//n:02d}.jpg',np.vstack([np.hstack(G[j:j+c]) for j in range(0,n,c)]),[1,88])
    print('SHEETS',len(I))
