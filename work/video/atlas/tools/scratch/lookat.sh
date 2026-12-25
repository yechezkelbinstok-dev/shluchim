# lookat.sh PART CLIP:FRAME=NAME : the ten best places of a country's name at one look, and the cost where it stands now
cd /home/user/shetachim/work/video/atlas; LOOKAT="$2" python3 landways.py $1 2>&1 | tail -1
python3 - "$1" "$2" <<'P'
import sys,os; sys.path.insert(0,'.'); os.environ['NOWAYS']='1'
import numpy as np, names_plan as NP, countries as co
C=np.load('/dev/shm/lookat.npy').astype(float); S=NP.Part(int(sys.argv[1])); q,n=sys.argv[2].split('='); c,f=q.split(':'); g=int(S.n0[S.clips.index(c)])+int(f); m=int(np.searchsorted(S.fr,g)); ff=S.fr[m]
z=np.load(f'names_plan/ways{sys.argv[1]}.npz'); a,b=np.cos(S.rot[ff])*S.sc[ff],np.sin(S.rot[ff])*S.sc[ff]
for k in z.files:
    if k.startswith('w'+n) and z['u'+k[1:]][m]: d=z[k][m]-S.ck[ff]; X,Y=960+a*d[0]-b*d[1],540+b*d[0]+a*d[1]; print(k,'stands at',round(X),round(Y),'cost',round(C[int(np.clip(Y//16,0,67)),int(np.clip(X//16,0,119))],2))
o=np.argsort(C.ravel()); L=[]
for i in o:
    y,x=divmod(i,120)
    if all(abs(x-u)+abs(y-v)>4 for u,v,_ in L): L.append((x,y,C[y,x]))
    if len(L)==8: break
print([(x*16+8,y*16+8,round(float(c),2)) for x,y,c in L])
P
