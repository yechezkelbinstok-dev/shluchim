# a country's name in one place for a stretch: python3 setland.py PART CLIP CLIPSTART FROM TO NAME|BEGIN ATFRAME X Y   (X, Y: where it stands on the picture at ATFRAME)
import sys,os,json,numpy as np; sys.path.insert(0,os.getcwd()); import film
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]; part,c,c0,A,B,key,f,X,Y=sys.argv[1],sys.argv[2],*[int(v) for v in sys.argv[3:6]],sys.argv[6],*[int(v) for v in sys.argv[7:10]]
s=film.Film(c); t=s.cam[f,3]; d=np.array([X-960,Y-540])/s.sc[f]; q=s.ck[f]+np.array([np.cos(t)*d[0]+np.sin(t)*d[1],-np.sin(t)*d[0]+np.cos(t)*d[1]])
p=f'names_plan/ways{part}.npz'; z=np.load(p); D={n:z[n] for n in z.files}; fr=D['fr']; m=(fr>=A+c0-6)&(fr<=B+c0+6); wk=key if 'w'+key in D else key.replace(' ','~'); D['w'+wk][m]=q; D['u'+wk][m]=True; np.savez_compressed(p,**D)
i=next(i for i,n in enumerate(film.co.NAMES) if n[2].replace('\n',' ')==key.split('|')[0] and n[0]==key.split('|')[1])
P=f'names_plan/part{part}.json'; J=json.load(open(P)); r=J['lands'].setdefault(str(i),dict(name=film.co.NAMES[i][2],on=[])); a,b=A+c0 if A+c0 else -99,B+c0
r['on']=sorted([x for x in r['on'] if x[1]<=a or x[0]>=b]+[[x[0],a,*x[2:]] for x in r['on'] if x[0]<a<x[1]]+[[b,*x[1:]] for x in r['on'] if x[0]<b<x[1]]+[[a,b,False,False]],key=lambda x:x[0]); json.dump(J,open(P,'w'))
w=max(s.w(v,'m',*film.co.NAMES[i][5:7]) for v in film.co.lines(film.co.NAMES[i][2])); see=[g for g in range(A,B) if (lambda p:-w/2<p[0]<1920+w/2 and -30<p[1]<1110)(s.view(g)(np.atleast_2d(q))[0])]; print(key,q,'width',round(w),'seen',see[0],see[-1],'of',A,B)
