# the towns.json of a stretch made from the years and sizes (town_years.py) and the kehillos of clips 1 to 3: python3 autotowns.py CLIP FROM TO out.json [PREV_OUT.json] [k=v ...]   (drop=A,B must=A,B add=NAME:look:lon:lat gap=x,y min=w)
import sys,os,json,re,numpy as np; sys.path.insert(0,os.getcwd()); import film, town_years as TY
W0='/tmp/claude-0/s/744041121381/scratchpad/w/'; film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]
c,A,B,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; prev=next((a for a in sys.argv[5:] if a.endswith('.json')),None); K=dict(a.split('=',1) for a in sys.argv[5:] if '=' in a); s=film.Film(c); B=min(B,len(s.dist)); G={v[0]:np.array(v[1:3],float) for v in s.T}
at=json.load(open(W0+'w3.json'))['at'] if s.area=='east' else {}; KNOWN={'Brody','Lemberg','Brisk','Mohilev ','Slonim','Warsaw','Posen','Krakow','Prague','Berlin','Kovno','Bialystok','Odessa','Lodz','Vilna'}; WT={'hq':9,'mid':7,'chabad':4.5,'known':3,'town':1.4}
drop=set(K.get('drop','').split(','))|{'Novgorod','Reykjavik','St. John\'s','Helsinki','Reval','Lissa','Orsha','Mohilev'}; must=set(filter(None,K.get('must','').split(','))); T={}
for x in filter(None,K.get('add','').split(',')): n,l,lo,la=x.split(':'); at[n]=[float(lo),float(la)]; T[n]={'w':WT[l],'look':[['0',l]]}
stops=set(); mv=np.r_[1,np.abs(np.diff(s.dist))]>.004
for n,p in G.items():
    P=np.array([s.at_d(s.dist[f])[0] for f in range(A,B,20)]); d=np.hypot(*(P-p).T)<6; st=np.array([not mv[f] for f in range(A,B,20)])
    if (d&st).sum()>=2: stops.add(n)
cap=' '.join(q['text'] for q in s.C['captions'] if A-30<=q['f0']<B)
base=json.load(open(W0+'w3.json'))['towns'] if s.area=='east' else {}
for n in dict.fromkeys([*TY.YEARS,*TY.SIZE,*base,*KNOWN,*stops]):
    if n in drop or n in T or not n.strip(): continue
    if n not in G and n not in at: continue
    y=TY.YEARS.get(n); yr=list(y[:len(y)//2*2]) if y else ['0','9']
    if n in stops and not y: yr=['0','9']
    if n in stops and y and s.date[A]<np.datetime64(yr[0] if len(yr[0])>4 else yr[0].zfill(4)+'-01-01','ms').astype('int64')<=s.date[B-1]: yr=['0',*yr[1:]]      # (a place he comes to in this stretch is there from its start)
    if n in must: yr=['0','9']
    lk=TY.SIZE.get(n) or [('0','known' if n in KNOWN else base[n]['look'][0][1] if n in base else 'chabad' if y and 'CP' in str(y) else 'town')]; q={'w':0,'look':[list(v) for v in lk],'years':yr}; d0=str(np.datetime64(int(s.date[A]),'ms'))[:10]; now=[v for g,v in lk if g<=d0][-1]; q['w']=WT[now]
    q['w']+=1.5*(n in base)
    if n in stops: q.update(stop=1,must=1,w=9)
    if n in must or re.search(r'\b'+re.escape(n)+r'\b',cap): q.update(must=1,w=9)
    if q['w']<float(K.get('min',0)) and not q.get('must'): continue
    T[n]=q
for x in filter(None,K.get('force','').split(',')):
    n,v=x.rsplit(':',1)
    if n in T: T[n]['sides']=[int(z) for z in v.split('/')]
W={'at':at,'towns':T,'free':[],'show':[v for v in K.get('show','').split(',') if v],'near':[['Liozna','Lubavitch'],['Liadi','Lubavitch']],'cap':int(K.get('cap',0)),'gap':[int(v) for v in K.get('gap','14,5').split(',')]}
W['free']=[v for v in K.get('free','').split(',') if v]
if prev and A>0 or prev and K.get('join'):
    O=json.load(open(prev)); L=max(x[1] for v in O.values() for x in v); W['fix']={k:x[2] for k,v in O.items() for x in v if x[1]>=L-6}
[W.setdefault('fix',{}).update({x.rsplit(':',1)[0]:int(x.rsplit(':',1)[1])}) for x in K.get('side','').split(',') if x]
for x in filter(None,K.get('unfix','').split(',')): W.get('fix',{}).pop(x,None)
json.dump(W,open(out,'w'),ensure_ascii=False); print(c,A,B,len(T),'stops',sorted(stops),'fix',W.get('fix'))
