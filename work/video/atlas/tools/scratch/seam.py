import sys,cv2,numpy as np
M=sys.argv[1]
def fr(c,k,i): v=cv2.VideoCapture(f'{M}/{c}.{k:05d}.mp4'); v.set(1,i); return v.read()[1].astype(np.float32)
for q in sys.argv[2:]:
    c,k=q.split(':'); k=int(k); a,b,d,e=fr(c,k-500,498),fr(c,k-500,499),fr(c,k,0),fr(c,k,1); f=lambda x,y: np.abs(x-y).mean(); print(q, 'step before %.2f  across %.2f  after %.2f   most %.0f %.0f %.0f'%(f(a,b),f(b,d),f(d,e),*[cv2.blur(np.abs(x-y).max(2),(24,24)).max() for x,y in ((a,b),(b,d),(d,e))]))
