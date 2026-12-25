# captowns.py CODEDIR: every town a caption names: is its name on the picture while the caption is up?
import sys,re,json; sys.path.insert(0,sys.argv[1]); import film,numpy as np,names
film.at.Atlas=lambda a:None; film.co.PUSH=[]; film.FRONTS={}
_p=film.Film.plan
P=[json.load(open(f'{sys.argv[1]}/names_plan/part{k}.json')) for k in (1,2)]
ALIAS={'Eretz Yisroel':None}
for c in film.PARTS:
    film.Film.plan=lambda s:None
    F=film.Film(c); k=0 if c in film.PARTS[:6] else 1; p=P[k]; o=p['clips'][c]['from']; T={t[0]:t for t in F.T}
    for q in F.C['captions'] if hasattr(F,'C') else F.caps:
        t=q['text']; f0,f1=int(q['f0']),int(min(q['f1'],len(F.sc)-1))
        for n in sorted(set(T)|set(p['towns']),key=len,reverse=True):
            if len(n)<3 or not re.search(r'\b'+re.escape(n)+r'\b',t): continue
            on=p['towns'].get(n,{}).get('on',[]); up=sum(max(0,min(b-o,f1)-max(a-o,f0)) for a,b,*_ in on)/max(1,f1-f0)
            if up>.6: continue
            xy=''
            if n in T:
                f=(f0+f1)//2; r=F.cam[f,3]; x,y=T[n][1],T[n][2]
                try: d=(np.array([x,y],float)-F.ck[f])*F.sc[f]; xy=(round(960+d[0]),round(540+d[1]))
                except Exception as e: xy=(x,y)
            print(c,f0,f1,n,'up',round(up,2),'at',xy,'px/km',round(float(F.sc[(f0+f1)//2]),2),'|',t[:80])
