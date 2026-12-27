# where.py PART WAYS.npz CLIP:F ...: every name up at that frame and where it stands on the picture
import sys,numpy as np,os; os.environ['NOWAYS']='1'; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import names_plan as NP
p=int(sys.argv[1]); z=np.load(sys.argv[2]); S=NP.Part(p); fr=z['fr']
for a in sys.argv[3:]:
    c,f=a.split(':'); g=int(S.n0[S.clips.index(c)])+int(f); m=int(np.searchsorted(fr,g)); m=min(m,len(fr)-1); qq=S.fr[m]; A,B=np.cos(S.rot[qq])*S.sc[qq],np.sin(S.rot[qq])*S.sc[qq]; o=[]
    for k in z.files:
        if k[0]!='u' or not z[k][m]: continue
        w=z['w'+k[1:]][m]; dx,dy=w-S.ck[qq]; X,Y=960+A*dx-B*dy,540+B*dx+A*dy
        if -100<X<2020 and -50<Y<1130: o.append(f"{k[1:].split('|')[0]} ({X:.0f},{Y:.0f})")
    print(a,'; '.join(o))
