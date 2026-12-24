# a name against the ground right by it and its own dot, all measured from the picture; no numbers of the camera used
import subprocess,numpy as np,cv2,sys
def load(f,a,b):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(a/60+.002),'-i',f,'-frames:v',str(b-a),'-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout; return np.frombuffer(r,np.uint8).reshape(-1,1080,1920)
def follow(V,box):
    x,y,w,h=box; T=V[0][y:y+h,x:x+w]; px,py=float(x),float(y); o=[]
    for v in V:
        x0,y0=int(round(px))-7,int(round(py))-7
        if x0<0 or y0<0 or x0+w+14>1920 or y0+h+14>1080: break
        R=cv2.matchTemplate(v[y0:y0+h+14,x0:x0+w+14],T,cv2.TM_CCOEFF_NORMED); _,m,_,(mx,my)=cv2.minMaxLoc(R); d=[0,0]
        if 0<mx<R.shape[1]-1 and 0<my<R.shape[0]-1:
            for j,(l,c,g) in enumerate(((R[my,mx-1],R[my,mx],R[my,mx+1]),(R[my-1,mx],R[my,mx],R[my+1,mx]))): d[j]=(l-g)/(2*(l-2*c+g)+1e-9)
        px,py=x0+mx+d[0],y0+my+d[1]; o.append((px,py,m))
    return np.array(o)
if __name__=='__main__':
    S='/tmp/claude-0/s/744041121381/scratchpad/send_new/'; V=load(S+'Part_1a_Alter_Rebbe.mp4',4100,4300)
    for n,b in (('Lubavitch name',(1478,243,130,34)),('Lubavitch dot',(1463,236,14,14)),('his red dot',(1444,204,26,26)),('Vilna name',(942,275,58,24)),('Vilna dot',(1004,278,14,14)),('the ground (Dnieper)',(1410,330,60,70)),('RUSSIAN EMPIRE',(1440,60,460,26)),('POLAND-LITHUANIA',(705,540,500,30))):
        o=follow(V,b); d=o[:,:2]-o[0,:2]; print('%-22s'%n,len(o),'match>%.2f'%o[:,2].min(),'x',d[::25,0].round(2).tolist(),'y',d[::25,1].round(2).tolist(),'| biggest step y',np.abs(np.diff(d[:,1])).max().round(2),' frames that hop',int((np.abs(np.diff(d[:,1]))>.6).sum()))
