# trk.py PART NAME CLIP FROM TO [STEP]: a country's name on the picture, look by look: frame x y up speed-of-the-camera
import sys,os; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); os.environ['NOWAYS']='1'
import numpy as np, names_plan as NP
p,n,c,a,b=sys.argv[1:6]; st=int((sys.argv[6:] or [6])[0]); S=NP.Part(int(p)); z=np.load(f'{NP.A}/names_plan/ways{p}.npz'); vel=np.hypot(S.pan,np.abs(S.zoom)*500); o=int(S.n0[S.clips.index(c)])
for k in [k for k in z.files if k.startswith('w'+n)]:
    w=z[k]; u=z['u'+k[1:]]; print(k)
    for f in range(int(a),int(b),st):
        m=int(np.searchsorted(S.fr,o+f)); ff=S.fr[m]; C,N=np.cos(S.rot[ff])*S.sc[ff],np.sin(S.rot[ff])*S.sc[ff]; dx,dy=w[m]-S.ck[ff]; print(f,round(960+C*dx-N*dy),round(540+N*dx+C*dy),int(u[m]),round(float(vel[m]),1),end=' | ')
    print()
