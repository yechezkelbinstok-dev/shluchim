import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,names,numpy as np
film.at.Atlas=lambda a:None; film.Film.plan=lambda s:None; film.FRONTS={}; film.co.PUSH=[]
for c in sys.argv[1].split(','):
    F=film.Film(c); days=[str(np.datetime64(int(F.date[i]),'ms'))[:10] for i in (0,len(F.date)//2,-1)]; o={}
    for t in F.T:
        if t[3]=='place': o.setdefault('/'.join(dict.fromkeys(names.tier(F,t,d) for d in days)),[]).append(t[0]+('*' if t[4].get('small') else ''))
    print('==',c,days,{k:', '.join(v) for k,v in o.items()}); print('   chabad:',[t[0] for t in F.T if t[3]=='chabad'], 'zone',F.C.get('name_zone'),'full',F.C.get('name_full'),'from',F.C.get('town_from'))
