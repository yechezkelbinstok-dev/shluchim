# names that go and are back within G frames though their place stayed in the picture:  blink.py CLIPS [G]
import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np
film.at.Atlas=lambda a:None; film.FRONTS={}; G=int(sys.argv[2]) if len(sys.argv)>2 else 240
for c in sys.argv[1].split(','):
    F=film.Film(c); out=[]
    for kind,D in (('town',F.P),('land',F.PC)):
        for i,R in D.items():
            nm=(F.T[i] if kind=='town' else (F.N[i][2].replace('\n',' '),F.N[i][3],F.N[i][4])); R=sorted(R)
            for a,b in zip(R,R[1:]):
                if 0<b[0]-a[1]<G:
                    P=[F.view(f)(np.array(nm[1:3])) for f in np.linspace(a[1],b[0],7).astype(int)]
                    if all(60<p[0]<1860 and 40<p[1]<1040 for p in P): out.append((a[1],b[0]-a[1],nm[0],a[2:4],b[2:4],str(np.datetime64(int(F.date[a[1]]),'ms'))[:10],round(float(F.sc[b[0]]/F.sc[a[1]]),2)))
    print(c,len(out)); [print('  ',*o) for o in sorted(out)]
