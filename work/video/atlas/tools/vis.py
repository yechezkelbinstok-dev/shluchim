import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np
film.at.Atlas=lambda a:None; film.Film.plan=lambda s:None; film.FRONTS={}; film.co.PUSH=[]
for c in sys.argv[1].split(','):
    F=film.Film(c); V=sorted((d,p['name']) for p in F.C['places'] for d in p['visits']); print('==',c)
    for d,n in V: a=int(np.searchsorted(F.dist,d-.5)); b=int(np.searchsorted(F.dist,d+.5)); print(f"{n}: {a/60:.1f}-{b/60:.1f} ({str(np.datetime64(int(F.date[min(a,len(F.date)-1)]),'ms'))[:10]})",end='; ')
    print()
