# a card from the map with no parents, and a child by that name in a family with nobody he (she) is married to: one person?
# (since everybody on the map has a card of his own, the l'chaims go to that card and the family's child stays unmarried beside it)
# Reads the tree as built. For each: how sure, by the family's size, the names, the towns (his, the l'chaim's, his parents', brothers'), the
# father the l'chaim names, the years. Prints them; the sure ones go to fixes.txt by hand (teshuros.py add), after they're read.
import sys; A_=sys.argv[1:]
from lchaim import *
TC1=collections.Counter(t for i in range(len(P)) for t in T1[i]); 
import os
W_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../web/data/'); PG={}
def said(i):   # (what his profile says he does and where he lived)
    k=i%128
    if k not in PG: PG[k]=json.load(open(W_+f'people/{k}.json'))
    q=PG[k].get(str(i),{}); s=q.get('s') or ''; s=s if isinstance(s,str) else ' ; '.join(str(v[0] if isinstance(v,list) else v) for v in s[:1])
    return s+' ; '+' ; '.join(v[0] for v in q.get('l') or [])
ST=dict(AL='Alabama',AK='Alaska',AZ='Arizona',AR='Arkansas',CA='California',CO='Colorado',CT='Connecticut',DE='Delaware',FL='Florida',GA='Georgia',HI='Hawaii',ID='Idaho',IL='Illinois',IN='Indiana',IA='Iowa',KS='Kansas',KY='Kentucky',LA='Louisiana',ME='Maine',MD='Maryland',MA='Massachusetts',MI='Michigan',MN='Minnesota',MS='Mississippi',MO='Missouri',MT='Montana',NE='Nebraska',NV='Nevada',NH='New Hampshire',NJ='New Jersey',NM='New Mexico',NY='New York',NC='North Carolina',ND='North Dakota',OH='Ohio',OK='Oklahoma',OR='Oregon',PA='Pennsylvania',RI='Rhode Island',SC='South Carolina',SD='South Dakota',TN='Tennessee',TX='Texas',UT='Utah',VT='Vermont',VA='Virginia',WA='Washington',WV='West Virginia',WI='Wisconsin',WY='Wyoming')
HS={}
for ft in json.load(open(W_+'centers.geojson'))['features']:
    r=ft['properties'].get('region') or ''
    for c in ft['properties']['centers']: HS[str(c['id'])]=(c.get('city') or '',ST.get(r[3:],'') if r[:3]=='US-' else '',c.get('name') or '')
wd=lambda s:' '+re.sub('[^a-z]+',' ',s.lower().replace('é','e').replace('ê','e')).strip()+' '
def told(i,j):
    """(how much what's said of him fits the card's houses, by what)"""
    t=wd(said(j)); b=(1,'')
    for c in P[i].get('c') or []:
        town,st,nm_=HS.get(str(c[0]),('','','')); h=H.get(str(c[0]),['','','',''])
        for v in {town,h[0]}|set(town.split('/')):
            if len(v)>2 and wd(v) in t and v!='Brooklyn': b=max(b,(200,'SAID '+v))
        for v in re.findall(r"[A-Z][\w'.-]+(?: [A-Z][\w'.-]+)*",re.sub(r'Chabad|Lubavitch|House|Center|Jewish|Beth|Beit|Community|Hebrew|School|Student|Torah|The|University|of|at|College|Synagogue|Learning|Yeshiva\w*|Institute|Congregation|North|South|East|West|Bais|Ohr|Machon',' ',nm_)):
            if len(v)>3 and wd(v) in t: b=max(b,(120,'SAID '+v))
        if st and wd(st) in t: b=max(b,(8,'said '+st) if st=='New York' else (25,'said '+st))
        if len(h)>2 and h[2] and h[2] not in('United States','Israel') and wd(h[2]) in t: b=max(b,(12,'said '+h[2]))
    return b
def share(v): return max(TC1[v],1)/sum(1 for t in T1 if t)
def posts(i):
    """his (her) own l'chaim: the names on both sides"""
    x=P[i]; f=1 if x.get('x') else 0; z,o='kg' if f else 'gk'; r=[]
    s=x['m'][0] if f and x.get('m') else None if f else FA[i][0] if FA[i] else None
    W=[w for w in x.get('s') or [] if GV[w]]
    for e in EB[f].get(sk((s or '').split('-')[-1]),[]) if s else []:
        if e.get('b') or not sur(s,e[z][1]) or not any(ok(gk(e[z][0]),v) for v in GV[i]): continue
        for w in W:
            if not any(ok(gk(e[o][0]),v) for v in GV[w]): continue
            if f: fs=FA[w][:1]
            else: q=par(w,0); fs=([P[w]['m'][0]] if P[w].get('m') else [])+(FA[q][:1] if q>=0 else [])
            if fs and not any(sur(e[o][1],v) for v in fs): continue
            r.append((e,bool(fs)))
    if any(b for e,b in r): r=[q for q in r if q[1]]
    return [e for e,b in r] if len({key2(e) for e,b in r})<2 else []
EB=[collections.defaultdict(list),collections.defaultdict(list)]
for e in E:
    for f,z in((0,'g'),(1,'k')): EB[f][sk(e[z][1].split('-')[-1])].append(e)
def kin_t(j):
    o=collections.Counter()
    for q in P[j].get('p') or []:
        if q>=0:
            for t in T1[q]: o[t]+=2
            for k in KID[q]:
                if k!=j:
                    for t in T1[k]: o[t]+=1
    return o
def look(i):
    x=P[i]; f=1 if x.get('x') else 0; s=(x['m'][0] if x.get('m') else None) if f else (FA[i] or [None])[0]
    if not s: return []
    pp=posts(i); z='k' if f else 'g'; pt=set().union(*[twn(e[z][2]) for e in pp]) if pp else set(); pf=next((fg(e,z) for e in pp if fg(e,z)),None); y=min((ypost(e) for e in pp),default=None); a=age(i)
    c=[]
    for j in BYS[f].get(sk(s.split('-')[-1]),[]):
        q=P[j]
        if j==i or max(q.get('p') or [-1])<0 or q.get('d') or not any(sur(s,v) for v in ([q['m'][0]] if f and q.get('m') else FA[j][:1])) or not any(ok(u,v) for u in GV[i] for v in GV[j]): continue
        if any(GV[w] for w in q.get('s') or []) : continue
        # (his nameless wife is of another family than hers; or it's his wife's own brother)
        fw=[v for w in x.get('s') or [] for v in ([P[w]['m'][0]] if P[w].get('m') and not f else [])+(FA[par(w,0)][:1] if par(w,0)>=0 and not f else FA[w][:1] if f else [])]
        nw=[v for w in q.get('s') or [] for v in (FA[par(w,0)][:1] if par(w,0)>=0 and not f else FA[w][:1] if f else [])]
        if fw and nw and not any(sur(u,v) for u in fw for v in nw): continue
        if any(set(k for k in P[w].get('p') or [] if k>=0)&set(k for k in q['p'] if k>=0) for w in x.get('s') or []): continue
        if q.get('c') and not {str(k[0]) for k in q['c']}&{str(k[0]) for k in x['c']}:
            if not A_ or 'c' not in A_[0]: continue
        if (q.get('b') or 5750)<5695 or y and not when(j,y): continue
        b=age(j)
        if a and b and abs(a-b)>14: continue
        if any(P[v].get('d') and P[v]['d']>1 and P[v]['d']<5730 for v in q['p'] if v>=0): continue
        fk=fok(j,pf) if pf else None
        if fk is False: continue
        w=1; why=[]
        if fk: w*=150; why.append('FATHER')
        kt=kin_t(j); own=T1[j]-{'crown heights'}
        if own&T1[i]: v=min(own&T1[i],key=share); w*=min(80,1/share(v)); why.append('own '+v)
        m=pt&set(kt)
        if m: v=min(m,key=share); w*=min(60,.5/share(v))*(1 if kt[v]>1 else .3); why.append('post '+v)
        elif pt and any(n>1 for n in kt.values()): w*=.25; why.append('post other')
        m=(T1[i]&set(kt))-(pt&set(kt))
        if m: v=min(m,key=share); w*=max(1,min(60,.3/share(v))*(1 if kt[v]>1 else .3)); why.append('town '+v)
        n,v=told(i,j)
        if n>1 and not (own&T1[i] and n<=25): w*=n; why.append(v)
        elif n==1 and re.search(r'\b(in|of) [A-Z]',said(j)) and not own&T1[i]: w*=.3; why.append('said else')
        g=min((u if len(u)<=len(v) else v for u in GV[i] for v in GV[j] if ok(u,v)),key=lambda t:pg(t,f))
        c.append((w,j,why,g))
    if not c: return []
    g=min((q[3] for q in c),key=len); lam=.8*max(1,SN[sk(s.split('-')[-1])])*pg(g,f)
    if pf: lam*=.1
    t=sum(q[0] for q in c)+lam
    return sorted(((q[0]/t,q[1],q[2]) for q in c),reverse=True),lam,pp,pt
if __name__=='__main__':
    tw=lambda i:'/'.join(dict.fromkeys(H.get(str(c[0]),['?'])[0] for c in P[i].get('c') or []))
    def d(i): return f"#{i} {nm(i)}"+(f" née {P[i]['m'][0]}" if P[i].get('m') else '')+(f" [{tw(i)}]" if P[i].get('c') else '')
    def dd(i): return d(i)+(' < '+' & '.join(d(q) for q in P[i].get('p') or [] if q>=0) if max(P[i].get('p') or [-1])>=0 else '')+(' = '+', '.join(d(w) for w in P[i]['s']) if P[i].get('s') else '')
    out=[]
    for i,x in enumerate(P):
        if not x.get('c') or max(x.get('p') or [-1])>=0 or x.get('a') or not x['n'][0]: continue
        r=look(i)
        if r: out.append((r[0][0][0],i,r))
    # (two cards for one child: only the one that's plainly likelier)
    best=collections.defaultdict(list)
    for p,i,r in out: best[r[0][0][1]].append((p/max(1e-9,1-p),i))
    def alone(p,i,j): o=p/max(1e-9,1-p); t=sum(v for v,k in best[j] if k!=i); return p*o/(o+t) if t else p
    out=[(alone(p,i,r[0][0][1]),i,r) for p,i,r in out]
    out.sort(reverse=True); json.dump([(p,i,r[0][0][1]) for p,i,r in out],open(S+'cards.json','w'))
    for p,i,(c,lam,pp,pt) in out:
        if p<.6: break
        print(f"{p:.3f} {dd(i)} || {d(c[0][1])} < {' & '.join(d(q) for q in P[c[0][1]]['p'] if q>=0)} || {'; '.join(c[0][2])} | lam {lam:.2f} | {' '.join(pp[0]['g'][:3]+['+']+pp[0]['k'][:3]) if pp else ''}"+(f" | 2nd {c[1][0]:.2f} {d(c[1][1])}" if len(c)>1 else ''))
