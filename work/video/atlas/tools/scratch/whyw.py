import sys,json; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]; film.Film.plan=lambda s:None
F=film.Film('rashab'); Q=json.load(open(film.at.HERE+'/names_plan/part1.json' if hasattr(film.at,'HERE') else '/home/user/shetachim/work/video/atlas/names_plan/part1.json')); o=Q['clips']['rashab']; at_={t[0]:t[1:3] for t in F.T}
i=[i for i in F.mv if F.N[i][2][:5]=='WHITE' and i in F.mv][-1]; print(F.N[i][:7])
for f in range(7700,8300,30):
    x,y=(F.mv[i][f]-F.ck[f])*F.sc[f]+(960,540); w=max(F.w(v,'m',22,4) for v in ('WHITE','ARMY')); h=22*1.35*2-4.4; p=(x-w/2,y-h/2,x+w/2,y+h/2); r=[]
    for n,v in Q['towns'].items():
        if n not in at_ or not any(a<=f+o['from']<b for a,b,*_ in v['on']): continue
        X,Y=(np.array(at_[n],float)-F.ck[f])*F.sc[f]+(960,540); k=[z[1] for z in v['size'] if z[0]<=f+o['from']][-1]; b=F.boxes(n,k,X,Y)[v['side']]; b=(min(b[0],X-5),min(b[1],Y-5),max(b[2],X+5),max(b[3],Y+5)); dx=max(b[0]-p[2],p[0]-b[2]); dy=max(b[1]-p[3],p[1]-b[3])
        if max(dx,dy)<27: r.append((n,round(dx),round(dy)))
    print(f,[round(v) for v in p],r)
