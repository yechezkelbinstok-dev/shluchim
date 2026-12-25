# firstseen.py PART: every town, the first date it is really on the picture, how long in all, and whether it is a stop of a trip
import sys,os,json; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
import numpy as np, names_plan as NP, film
p=int(sys.argv[1]); S=NP.Part(p); J=json.load(open(f'{NP.A}/names_plan/part{p}.json')); fr=S.fr
film.at.Atlas=lambda a:None; film.co.PUSH=[]; film.FRONTS={}; film.Film.plan=lambda s:None; D={c:film.Film(c).date for c in S.clips}
at=lambda f:(lambda k:(S.clips[k],f-int(S.n0[k])))(int(np.searchsorted(S.n0,f,'right'))-1)
for q in S.items:
    if q['land'] or q['name'] not in J['towns']: continue
    r=J['towns'][q['name']]; up=np.zeros(S.M,bool)
    for a,b,*_ in r['on']: up|=(fr>=a)&(fr<b)
    X,Y=np.asarray(q['X'],float),np.asarray(q['Y'],float); up&=np.asarray(q['on'],bool)&(X>0)&(X<1920)&(Y>0)&(Y<1080)
    h=np.nonzero(up)[0]
    if len(h): c,f=at(int(fr[h[0]])); d=lambda m:(lambda c,f:str(np.datetime64(int(D[c][min(f,len(D[c])-1)]),'ms'))[:4])(*at(int(fr[m]))); g=np.nonzero(np.diff(h)>20)[0]; print(f"{q['name']:20s} {'STOP' if r.get('stop') else '':5s}{c}:{f:<6d} {len(h)*6/60:6.0f} s ",' '.join(d(a)+'-'+d(b) for a,b in zip(h[np.r_[0,g+1]],h[np.r_[g,len(h)-1]])))
