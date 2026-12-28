import cv2,glob,sys,numpy as np
S='/tmp/claude-0/s/744041121381/scratchpad/w/'; L=sorted(glob.glob(S+'st/'+(sys.argv[2] if len(sys.argv)>2 else '*.jpg'))); n=int(sys.argv[1]) if len(sys.argv)>1 else 3; q=[cv2.resize(cv2.imread(p),(2400//n,1350//n),interpolation=3) for p in L]
while len(q)%n: q.append(q[-1]*0)
print([p[-9:-4] for p in L]); cv2.imwrite(S+'a.jpg',np.vstack([np.hstack(q[i:i+n]) for i in range(0,len(q),n)]),[1,90])
