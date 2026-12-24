import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np
film.Film.plan=lambda s:None; film.at.Atlas=lambda a:None
F=film.Film(sys.argv[1])
for i,g in enumerate(F.C['legs']):
    a=int(np.searchsorted(F.dist,g['d0']+1e-6)); b=int(np.searchsorted(F.dist,g['d1']-1e-3)); print(i,g['mode'],a,b,round((b-a)/60,1),'s',str(np.datetime64(int(F.date[min(a,len(F.date)-1)]),'ms'))[:10],end=' | ')
print()
for o in F.C.get('others') or []:
    for g in o['segs']: print('other',round(g['fa']),round(g['fb']),len(g['pts']))
for q in F.C['captions']: print(round(q['f0']),round(q['f1']),q['text'][:90])
