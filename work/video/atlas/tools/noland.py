import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np,prep_common as pc
film.at.Atlas=lambda a:None; film.FRONTS={}
for clip in sys.argv[1].split(','):
    F=film.Film(clip); inv=pc.tr(F.area)[1]; N=len(F.date); z=[]; near={}
    for f in range(0,N,30):
        v=F.view(f); n=0
        for i,r in F.PC.items():
            if any(a<=f<=b for a,b,*_ in r): p=v(np.array([F.N[i][3:5]],float))[0]; n+=0<p[0]<1920 and 0<p[1]<1080
        z.append(n==0)
    z=np.array(z); k=np.flatnonzero(np.diff(np.r_[0,z,0]))
    for a,b in zip(k[::2],k[1::2]):
        if (b-a)*.5<10: continue
        out=[]
        for g in (a,(a+b)//2,b-1):
            f=min(g*30,N-1); c=F.ck[f]; lo,la=inv.transform(c[0]*1000,-c[1]*1000); w=1920/F.sc[f]
            out.append(f'{f} {str(np.datetime64(int(F.date[f]),"ms"))[:10]} {lo:.1f},{la:.1f} {w:.0f}km')
        day=str(np.datetime64(int(F.date[min((a+b)//2*30,N-1)]),'ms'))[:10]; f=min((a+b)//2*30,N-1); v=F.view(f); on=[n[2].replace('\n',' ') for n in F.N if n[0]<=day<n[1] and 0<v(np.array([n[3:5]],float))[0][0]<1920 and 0<v(np.array([n[3:5]],float))[0][1]<1080]
        print(clip,f'{(b-a)*.5:.0f}s',' | '.join(out),'spots in the picture:',on,flush=True)
