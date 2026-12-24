# sheets of a clip, a frame every STEP: sweep.py CLIP F0 F1 STEP OUTPREFIX  (24 to a sheet, 4 wide)
import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,cv2,numpy as np
cv2.setNumThreads(1); c,a,b,st,out=sys.argv[1],*map(int,sys.argv[2:5]),sys.argv[5]; w=800
F=film.Film(c); b=min(b,len(F.DS)); fs=list(range(a,b,st))
for k in range(0,len(fs),24):
    I=[]
    for f in fs[k:k+24]:
        q=cv2.resize(np.ascontiguousarray(F.draw(f)[...,:3]),(w,w*9//16),interpolation=cv2.INTER_AREA); cv2.putText(q,str(f),(w-80,20),0,.55,(0,0,200),1); I.append(q)
    while len(I)%4: I.append(np.zeros_like(I[0]))
    cv2.imwrite(f'{out}_{k//24:02d}.jpg',np.vstack([np.hstack(I[i:i+4]) for i in range(0,len(I),4)]),[1,85]); print(k,flush=True)
print('done')
