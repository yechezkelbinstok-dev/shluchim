# what is left of the difference between two frames once the camera's movement is taken out: a jump shows as a peak
import subprocess,sys,numpy as np,cv2
a,b=int(sys.argv[1]),int(sys.argv[2]); F='/tmp/claude-0/s/744041121381/scratchpad/send_new/Part_2a_1929-1930.mp4'
Z=np.load('rr.npz'); sc,ck,rot=(Z[k] for k in ('sc','ck','rot')); co,si=np.cos(rot)*sc,np.sin(rot)*sc
p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{a/60-0.002:.4f}','-i',F,'-frames:v',str(b-a),'-pix_fmt','gray','-f','rawvideo','-'],stdout=subprocess.PIPE); prev=None; o=[]
def M(f): return np.array([[co[f],-si[f],960-co[f]*ck[f,0]+si[f]*ck[f,1]],[si[f],co[f],540-si[f]*ck[f,0]-co[f]*ck[f,1]],[0,0,1]])
for f in range(a,b):
    g=np.frombuffer(p.stdout.read(1920*1080),np.uint8)
    if g.size<1920*1080: break
    g=g.reshape(1080,1920)
    if prev is not None:
        w=cv2.warpPerspective(prev,(M(f)@np.linalg.inv(M(f-1))),(1920,1080),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); r=np.abs(w[200:900,60:1860].astype(np.int16)-g[200:900,60:1860]); o.append((f,r.mean(),(r>14).sum()))
    prev=g
o=np.array(o); m=o[:,1]; md=np.array([np.median(m[max(0,i-8):i+9]) for i in range(len(m))]); k=np.argsort(-(m/(md+.05)))[:7]; print(a,b,'left over, middle %.2f'%np.median(m),'peaks:',sorted([(int(o[i,0]),round(float(m[i]),2),'around %.2f'%md[i],int(o[i,2])) for i in k]))
