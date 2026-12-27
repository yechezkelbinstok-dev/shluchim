# gg.py CLIP F_AT "x,y;..." F,F,F..: where places on the picture at F_AT stand at other frames
import sys,numpy as np; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film
film.at.Atlas=lambda a:None; film.co.PUSH=[]; film.FRONTS={}; film.Film.plan=lambda s:None
F=film.Film(sys.argv[1]); fa=int(sys.argv[2])
def ab(f): return np.cos(F.cam[f,3])*F.sc[f],np.sin(F.cam[f,3])*F.sc[f]
for q in sys.argv[3].split(';'):
    x,y=map(float,q.split(',')); a,b=ab(fa); r=a*a+b*b; dx,dy=x-960,y-540; p=F.ck[fa]+np.array([(a*dx+b*dy)/r,(-b*dx+a*dy)/r]); o=[]
    for f in map(int,sys.argv[4].split(',')): a,b=ab(f); dx,dy=p-F.ck[f]; o.append(f'{f}:({960+a*dx-b*dy:.0f},{540+b*dx+a*dy:.0f})')
    print(q,' '.join(o))
print('scale',' '.join(f'{f}:{F.sc[int(f)]:.3f}' for f in sys.argv[4].split(',')))
