# contact sheet: sh.py PREFIX OUT COLS W N0 N1
import sys,glob,re,cv2,numpy as np
p,o,k,w,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); F=sorted(glob.glob(p+'*.png'),key=lambda f:int(re.findall(r'(\d+)\.png',f)[0]))[a:b]; I=[]
for f in F: i=cv2.resize(cv2.imread(f),(w,w*9//16),interpolation=cv2.INTER_AREA); cv2.putText(i,re.findall(r'(\d+)\.png',f)[0],(w-90,24),0,.6,(0,0,200),2); I.append(i)
I+=[np.full_like(I[0],255)]*(-len(I)%k); cv2.imwrite(o,np.vstack([np.hstack(I[i:i+k]) for i in range(0,len(I),k)]),[1,88]); print(len(F))
