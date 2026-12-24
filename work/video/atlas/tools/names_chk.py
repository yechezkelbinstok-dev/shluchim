# every coming and going of a name in the middle of the picture, side or size changes, stops left without a name:  names_chk.py CLIP [FROM TO]
import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np,time
film.at.Atlas=lambda a:None
for c in sys.argv[1].split(','):
    t0=time.time(); F=film.Film(c); N=len(F.date); a,b=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>2 else (0,N); n=0; out=[]
    for kind,D in (('town',F.P),('land',F.PC)):
        for i,R in D.items():
            nm=(F.T[i] if kind=='town' else (F.N[i][2].replace('\n',' '),F.N[i][3],F.N[i][4])); R=sorted(R)
            for k,(x,y,q,look,sx,sy) in enumerate(R):
                n+=1
                for f,w,slow in ((x,'comes',sx),(y,'goes',sy)):
                    if not max(a,1)<=f<min(b,N-1): continue
                    P=F.view(f)(np.array([nm[1],nm[2]]))
                    if kind=='town': B=F.boxes(nm[0],look,*P)[q]
                    else: sz,ls=F.N[i][5:7]; w_=max(F.w(v,'m',sz,ls) for v in F.N[i][2].split('\n')); B=(P[0]-w_/2,P[1]-sz*.7,P[0]+w_/2,P[1]+sz*.7)
                    if B[0]<1915 and B[2]>5 and B[1]<1075 and B[3]>5: out.append((f,nm[0],kind,w,'in a zoom' if slow else 'SUDDEN'))
                if k and (R[k-1][2]!=q or R[k-1][3]!=look): out.append((x,nm[0],kind,'other side' if R[k-1][2]!=q else 'other size','since it was last here'))
    out.sort(); mid=[o for o in out if 'since' not in o[4]]; print(f'{c}: {N} frames, {n} stretches of names, on the picture: {sum(o[4]=="SUDDEN" for o in mid)} sudden, {sum(o[4]!="SUDDEN" for o in mid)} in a zoom, stops with no name {[q for q in F.lost if a<=q[2] and q[1]<b]}  ({time.time()-t0:.0f} s)')
    if len(sys.argv)>2:
        for o in out:
            if a<=o[0]<b and 'since' not in o[4]: print('  ',*o)
        print('   other side after being away:',sum('since' in o[4] for o in out))
