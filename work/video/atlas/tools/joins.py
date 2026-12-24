import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np, prep_common as pc
film.at.Atlas=lambda a:None; film.Film.plan=lambda s:None; film.FRONTS={}; film.co.PUSH=[]
O='alter_rebbe mitteler_rebbe tzemach_tzedek maharash rashab frierdiker_rebbe rr1930 poland france chicago paris'.split(); p=None
def ll(F,xy): lo,la=pc.tr(F.area)[1].transform(xy[0]*1000,-xy[1]*1000); return round(lo,2),round(la,2)
for c in O:
    F=film.Film(c); n=len(F.date)
    for f in (0,n-1):
        L=F.lines(f); h=F.at_d(F.dist[f])[0] if len(F.pd)>1 else F.path[0]
        cap=[q['text'][:50] for q in F.C['captions'] if q['f0']<=f<q['f1']]
        print(c,f,F.area,F.DS[f][1],str(np.datetime64(int(F.date[f]),'ms'))[:10],'cam',ll(F,F.ck[f]),'sc',round(F.sc[f],3),'rot',round(F.cam[f,3],3),'dot',ll(F,h),'lines',[(g[1],round(g[3],2)) for g in L],'others',len(F.rest(f)),cap)
    print('   carry',{k:(v if not isinstance(v,(list,dict)) or len(str(v))<200 else str(v)[:200]) for k,v in F.C.items() if k in('carry','fade_last','hold')}, 'fast at end', [round(float(x),1) for x in (np.hypot(*(F.ck[1]-F.ck[0]))*F.sc[0]*60, np.hypot(*(F.ck[-1]-F.ck[-2]))*F.sc[-1]*60)])
