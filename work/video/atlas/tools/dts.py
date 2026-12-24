import sys,numpy as np; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film
film.at.Atlas=lambda a:None; film.Film.plan=lambda s:None; film.FRONTS={}
for c in sys.argv[1:]:
    F=film.Film(c); R=[]
    for f,q in enumerate(F.DS):
        if R and R[-1][0]==q: R[-1][1]+=1
        else: R.append([q,1,f])
    print('==',c,len(R),'dates; under half a second:',sum(r[1]<30 and r[0][2]!='y' for r in R)); 
    print(' | '.join(f"{r[0][1]} {r[1]/60:.1f}s" for r in R)[:1800])
