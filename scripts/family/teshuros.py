# What teshuros (and other family histories) tell of the families: teshuros.txt, read by hand, applied by keep2.py after everything else.
# A person who's on the tree is named by the way to him from somebody with an article or a listing on the map:
#   [a:שלמה רסקין>k:יהודה לייב רסקין>w:שרה]   his article; k: a child, w: husband or wife, f, m: father, mother; "?" where no name is told
# A line:  WHO VERB NAME ; b 13 Adar 5647, Klimovitch ; d 5704 ; u (buried) Samarkand ; l (lived) ... ; s One line/שורה =label
#   son, dau, bro, sis: the given name alone, the family name is the father's unless told ("Baruch Yaakov|Rizberg/ברוך יעקב|ריזברג");
#     "+ NAME" his wife or her husband;  "née X/י";  wife, husb, dad, mom;  ":" facts of one who's here;  name;  is (one person, stood twice);
#   isx (the same, with husband or wife and the children of one name);  couple;  of FATHER MOTHER;  unwed;  nee;  drop;
#   less a|b|d|m|f (his article, year, mother or father is another's);  man, woman (taken for the other);
#   "new man NAME =label", "new woman ...": somebody nobody on the tree is tied to yet, the first of a family of its own;
#   part CID,CID (two of one name whom the map's match took for one: his listings at these houses are another's)
# "== KEY | what | link": where the lines under it are from.
# python3 -s teshuros.py add FILE: a file with the tree's numbers (#3648) in place of the ways, turned into ways and put at the end of teshuros.txt.
import re,json,os,sys,collections
HERE=os.path.dirname(os.path.abspath(__file__)); FILE=os.path.join(HERE,'teshuros.txt'); FILES=[FILE,os.path.join(HERE,'fixes.txt'),os.path.join(HERE,'yichus.txt'),os.path.join(HERE,'famous.txt')]   # (fixes.txt: the same, for mistakes found by hand; yichus.txt: the ancestors from Geni, made by scripts/family/research/geni/mk.py)
n_=lambda s:re.sub(r'\s+',' ',re.sub(r"[\"'׳״’‎]",'',(s or '').replace('-',' '))).strip()
class Tree:
    def __init__(s,X,up,MP):
        s.X,s.up,s.MP=X,up,MP; s.art={}; s.at={}; s.kd=collections.defaultdict(set); s.log=[]; s.facts={}; s.new=[]; s.parted=[]; s.src=''; s.ed={}
        for i in range(len(X)):
            if s.tp(i)!=i or X[i].get('gone'): continue
            if X[i].get('art'): s.art[X[i]['art']]=i
            for m in X[i]['mp']:
                for c in MP[m]['ls']: s.at.setdefault(f"{c}|{MP[m]['k']}",i)
            for q in('pf','pm'):
                if X[i][q] is not None: s.kd[s.tp(X[i][q])].add(i)
    def tp(s,i):
        while s.up[i]!=i: i=s.up[i]
        return i
    def kids(s,i): return sorted({s.tp(k) for k in s.kd[i] if not s.X[s.tp(k)].get('gone')})
    def sps(s,i): return sorted({s.tp(y) for y in s.X[i]['sp']}-{i})
    def par(s,i,q): v=s.X[i][q]; return s.tp(v) if v is not None else None
    def he(s,i): return n_(s.X[i].get('he'))
    def tag(s,i):   # (the name a step is told by)
        h=s.he(i)
        if h: return h
        m=[s.MP[z]['k'] for z in s.X[i]['mp']]
        if m: return '@'+m[0]
        w=[s.he(y) for y in s.sps(i) if s.he(y)]; return '?'+(w[0] if w else '')
    def step(s,i,t):
        if t in('f','m'): v=s.par(i,'p'+t); return [v] if v is not None else []
        k,n=t.split(':',1); num=None; m=re.search(r'#(\d+)$',n)
        if m: num=int(m[1]); n=n[:m.start()]
        c=[y for y in (s.kids(i) if k=='k' else s.sps(i)) if s.tag(y)==n]
        if not c and k=='k' and n[:1]=='?' and len(n)>1: c=[y for y in s.kids(i) if any(s.he(w)==n[1:] for w in s.sps(y))]   # (a nameless child who has a name since)
        return c if num is None else c[num:num+1]
    def res(s,r):
        """[a:...>k:...] -> his number, or None"""
        p=r.strip('[]').split('>'); a=p[0]; i=s.art.get(a[2:]) if a[:2]=='a:' else s.at.get(a[2:]) if a[:2]=='m:' else s.ed.get(a[2:]) if a[:2]=='e:' else None
        if i is None: return None
        i=s.tp(i)
        for t in p[1:]:
            c=s.step(i,t)
            if len(c)!=1: return None
            i=c[0]
        return i
    def anchor(s,i):
        x=s.X[i]
        if x.get('art') and s.tp(s.art.get(x['art'],-1) if x['art'] in s.art else -1)==i: return 'a:'+x['art']
        for m in x['mp']:
            for c in s.MP[m]['ls']:
                k=f"{c}|{s.MP[m]['k']}"
                if s.at.get(k) is not None and s.tp(s.at[k])==i: return 'm:'+k
        return s.eds_().get(i)
    def eds_(s):   # (whoever the owner added on the page: by the ID of that change)
        if getattr(s,'_e',None) is None or s._e[0]!=len(s.ed): s._e=(len(s.ed),{s.tp(i):'e:'+k for k,i in s.ed.items()})
        return s._e[1]
    def ways(s):
        """everybody's way (web/data/tree-ways.json, for the page's own changes): {number: way} from the nearest one with an article, a listing, or an ID"""
        W={}; q=collections.deque()
        for i in range(len(s.X)):
            if s.tp(i)!=i or s.X[i].get('gone'): continue
            a=s.anchor(i)
            if a and s.res('['+a+']')==i: W[i]=a; q.append((i,0))
        while q:
            j,n=q.popleft()
            if n>14: continue
            nx=[('k:'+s.tag(k),k) for k in s.kids(j)]+[('w:'+s.tag(y),y) for y in s.sps(j)]+[(t,s.par(j,'p'+t)) for t in 'fm']
            for t,y in nx:
                if y is None or y in W or s.X[y].get('gone') or re.search(r'[>\[\]]',t): continue
                c=s.step(j,t)
                if len(c)!=1:
                    if y not in c: continue
                    t+=f'#{c.index(y)}'
                W[y]=W[j]+'>'+t; q.append((y,n+1))
        return W
    def ref(s,i):
        i=s.tp(i); q=[(i,())]; seen={i}
        while q:
            j,p=q.pop(0); a=s.anchor(j)
            if a:
                r='['+'>'.join((a,)+p)+']'
                if s.res(r)==i: return r
            if len(p)>7: continue
            nx=[]
            for y in s.sps(j): nx.append((y,'w:'+s.tag(j)))
            for z in('pf','pm'):
                v=s.par(j,z)
                if v is not None: nx.append((v,'k:'+s.tag(j)))
            for k in s.kids(j): nx.append((k,'f' if s.par(k,'pf')==j else 'm'))
            for y,t in nx:
                if y in seen: continue
                c=s.step(y,t)
                if len(c)!=1:
                    if j not in c: continue
                    t+=f'#{c.index(j)}'
                seen.add(y); q.append((y,(t,)+p))
        return None
    # ---- changes
    def one(s,i,j):
        i,j=s.tp(i),s.tp(j)
        if i==j: return i
        a,b=s.X[i],s.X[j]
        if (b.get('art') and not a.get('art')) or (b['mp'] and not a['mp'] and not a.get('art')): i,j,a,b=j,i,b,a
        hs=[z for z in (a.get('full'),a.get('he'),b.get('full'),b.get('he')) if z]   # (his whole name, when he goes by less of it: "Tzemach Menachem Mendel", of Mendel Cohen's card)
        if hs and len(max(hs,key=lambda z:len(z.split())).split())>len((a.get('he') or '').split()): a['full']=max(hs,key=lambda z:len(z.split()))
        s.up[j]=i; a['mp']=a['mp']+[z for z in b['mp'] if z not in a['mp']]; a['sp']=a['sp']|b['sp']
        for q in set(b)-{'mp','sp','gx','gone'}:
            if a.get(q) in(None,'',[]) or q in('b','d') and a.get(q)==1 and b.get(q): a[q]=b[q] if b.get(q) is not None else a.get(q)
        s.kd[i]|=s.kd.pop(j,set()); a['sp']={s.tp(y) for y in a['sp']}-{i}
        if j in s.facts:
            f=s.facts.pop(j); s.facts.setdefault(i,{}); [s.facts[i].setdefault(k,v) for k,v in f.items()]
        return i
    def both(s,i,j,deep=0):
        """one person, stood twice: with the husband or wife, and the children by one name"""
        i=s.one(i,j); w=s.sps(i)
        for a in range(len(w)):
            for b in range(a+1,len(w)):
                x,y=s.tp(w[a]),s.tp(w[b])
                if x!=y and (not s.he(x) or not s.he(y) or s.like(x,y)): s.one(x,y) if s.he(x) else s.one(y,x)
        k=s.kids(i)
        for a in range(len(k)):
            for b in range(a+1,len(k)):
                x,y=s.tp(k[a]),s.tp(k[b])
                if x!=y and bool(s.X[x]['f'])==bool(s.X[y]['f']) and s.he(x) and s.he(y) and s.like(x,y) and deep<3: s.both(x,y,deep+1)
        return s.tp(i)
    def like(s,x,y):
        a,b=s.he(x).split(),s.he(y).split()
        if not a or not b: return False
        bon=lambda w:re.sub('[אהיועב]','',w) or w
        g=min(len(a),len(b)); g=g-1 if g>1 else 1
        return [bon(w) for w in a[:g]]==[bon(w) for w in b[:g]] or bon(''.join(a))==bon(''.join(b))
    def couple(s,i,j): i,j=s.tp(i),s.tp(j); s.X[i]['sp']=set(s.X[i]['sp'])|{j}; s.X[j]['sp']=set(s.X[j]['sp'])|{i}
    def setpar(s,k,f,m):
        for q,v in(('pf',f),('pm',m)):
            if v is None: continue
            o=s.par(k,q)
            if o is not None and o!=v: s.kd[o].discard(k)
            s.X[k][q]=v; s.kd[v].add(k)
    def sur(s,i):   # (the family name, English and Hebrew, as given in the line that made him)
        return s.X[i].get('sur')
LAB=re.compile(r'\s=([a-z][\w,]*)(?=\s+;|\s*$)')
YEAR=re.compile(r'\b(5[2-7]\d\d|4\d\d\d)\b')
def names(t):
    """'Baruch Yaakov|Rizberg/ברוך יעקב|ריזברג née X/י' -> [en given, en family, he given, he family], née"""
    n=None; m=re.search(r'\s+née\s+(.+)$',t)
    if m: n=[z.strip() for z in m[1].split('/')]; t=t[:m.start()]
    e,_,h=t.partition('/'); eg,_,es=e.strip().partition('|'); hg,_,hs=h.strip().partition('|'); return [eg.strip(),es.strip(),hg.strip(),hs.strip()],n
def apply(X,up,MP,text=None,quiet=0):
    T=Tree(X,up,MP); L={}; bad=[]; c=collections.Counter()
    t_=text if text is not None else '\n'.join(open(f,encoding='utf8').read() for f in FILES if os.path.exists(f))
    PRE={r:T.res(r) for r in set(re.findall(r'\[[ame]:[^\]]+\]',t_))}   # (each way as the tree stood before any of this)
    def who(r):
        if r in L: return T.tp(L[r]) if L[r] is not None else None
        if r[0]!='[': return None
        i=PRE.get(r); return T.tp(i) if i is not None else T.res(r)
    def made(f,nm,née=None):
        eg,es,hg,hs=nm if nm[0]!='?' else ('','','','')
        x={'pf':None,'pm':None,'sp':set(),'f':f,'mp':[],'he':' '.join(z for z in(hg,hs) if z),'art':None,'b':None,'d':None,'desc':'','keep':1,'tsh':T.src}
        if eg or es: x['own']=(' '.join(z for z in(eg,es) if z),x['he'])
        if es and not f: x['sur']=(es,hs)
        if not es: x['whole']=1
        if f and née: x['née']=née[1] or née[0]; x['née2']=(née[0],née[1])
        X.append(x); up.append(len(up)); i=len(up)-1; T.new.append(i); c['new']+=1; return i
    def facts(i,fs):
        o=T.facts.setdefault(i,{}); x=X[i]
        for f in fs:
            f=f.strip()
            if not f: continue
            k,_,v=f.partition(' '); force=k.endswith('!'); k=k.rstrip('!'); v=v.strip()
            if k in('b','d'):
                dt,_,pl=v.partition(','); dt=dt.strip(); pl=pl.strip(); y=YEAR.search(dt); y=int(y[1]) if y else None
                if v=='+': y=1
                if y and x.get(k) and x[k]!=1 and x[k]!=y:
                    if not force: bad.append(('year',T.src,T.tag(i),k,x[k],y)); continue
                if y and (not x.get(k) or x[k]==1 or force): x[k]=y; c[k]+=1
                e={}
                if re.search('[A-Za-z]',dt): e['d']=dt.replace('~','')
                if pl: e['p']=pl
                if force and T.src[:5]=='edit ': o[k]={'d':'',**e}; o[k.upper()]=1   # (the owner's own: before the article's; a year alone takes its day off)
                elif e: o[k]=e
            elif k in('u','l','s','w'):
                o[k]=v
                if force: o[k.upper()]=1
            else: bad.append(('fact?',T.src,f))
    ED=edits() if text is None else []; EL=[z for e,ls in ED for z in [f'== edit {e["id"]}']+ls]; T.edits={}
    for ln in t_.split('\n')+(['==EDITS']+EL if EL else []):
        l=ln.strip()
        if not l or l[:2]=='//': continue
        if l=='==EDITS': PRE.update({r:T.res(r) for z in EL for r in re.findall(r'\[[ame]:[^\]]+\]',z)}); continue   # (their ways are those of the tree as it stood when they were made: with all the above)
        if l[:2]=='==': T.src=l[2:].split('|')[0].strip(); continue
        lab=LAB.search(l); labs=lab[1].split(',') if lab else []
        if lab: l=l[:lab.start()].rstrip()+l[lab.end():]
        m=re.match(r'(\[[^\]]+\]|\w+)\s+(\S+)\s*(.*)$',l)
        if not m: bad.append(('line?',T.src,ln)); continue
        r,v,rest=m.groups()
        if r=='new':   # ("new man NAME ; facts =label": a family nobody here is tied to yet)
            p=[z.strip() for z in re.split(r'\s;\s?|^;\s?',rest)]; N,ne=names(p[0]); i=made(int(v=='woman'),N,ne); X[i]['free']=1; facts(i,p[1:])
            for z in labs: L[z]=i
            continue
        i=who(r)
        if i is None: bad.append(('nobody',T.src,ln)); [L.setdefault(z,None) for z in labs]; continue
        p=[z.strip() for z in re.split(r'\s;\s?|^;\s?',rest)]; nm=p[0]; fs=p[1:]
        if v==':': facts(i,p)
        elif v in('son','dau','bro','sis'):
            f=1 if v in('dau','sis') else 0; a,_,b=nm.partition(' + '); N,ne=names(a); pf=pm=None
            if v in('son','dau'):
                pf,pm=(None,i) if X[i]['f'] else (i,None); w=T.sps(i); mm=re.search(r'\s*~(\w+|\[[^\]]+\])$',N[2] or '')
                if len(w)==1:
                    if pf is None: pf=w[0]
                    else: pm=w[0]
                nof=0
                for z in [z for z in fs if z.startswith('by ')]:   # (whose mother, or father, is told; "by -": not of the one husband or wife here)
                    fs.remove(z); q=who(z[3:].strip()) if z[3:].strip()!='-' else None
                    if z[3:].strip()=='-':
                        nof=1
                        if X[i]['f']: pf=None
                        else: pm=None
                    elif q is None: bad.append(('by',T.src,ln))
                    elif X[i]['f']: pf=q
                    else: pm=q
            else: pf,pm,nof=T.par(i,'pf'),T.par(i,'pm'),0
            k=made(f,N,ne); T.setpar(k,pf,pm); facts(k,fs[:]) if not b else None
            if nof: X[k]['nofill']=1
            if labs: L[labs[0]]=k
            if b:
                j=who(b.strip()) if b.strip() in L or b.strip()[0]=='[' else None
                if j is None: B,bn=names(b); j=made(1-f,B,bn)
                T.couple(k,j); facts(k,fs)
                if len(labs)>1: L[labs[1]]=j
        elif v in('wife','husb'):
            N,ne=names(nm); j=made(1 if v=='wife' else 0,N,ne); T.couple(i,j); facts(j,fs)
            if labs: L[labs[0]]=j
        elif v in('dad','mom'):
            N,ne=names(nm); q='pf' if v=='dad' else 'pm'; o=T.par(i,q)
            if o is not None and T.he(o): bad.append(('has one',T.src,ln,T.he(o)))
            if o is None:
                o=made(0 if v=='dad' else 1,N,ne); z=T.par(i,'pm' if v=='dad' else 'pf'); T.setpar(i,o if v=='dad' else None,o if v=='mom' else None)
                if z is not None: T.couple(o,z)
            elif not T.he(o): nam(X,o,N,ne)
            facts(o,fs)
            if labs: L[labs[0]]=o
        elif v=='name':
            N,ne=names(nm); nam(X,i,N,ne); facts(i,fs); c['name']+=1
        elif v=='nee': e,_,h=nm.partition('/'); X[i]['née']=h.strip(); X[i]['née2']=(e.strip(),h.strip())
        elif v in('is','isx','couple','unwed'):
            j=who(nm.strip())
            if j is None: bad.append(('nobody',T.src,ln)); continue
            if v=='couple': T.couple(i,j)
            elif v=='unwed': X[i]['sp']={T.tp(y) for y in X[i]['sp']}-{j}; X[j]['sp']={T.tp(y) for y in X[j]['sp']}-{i}
            elif v=='is': T.one(i,j); c['joined']+=1
            else: T.both(i,j); c['joined']+=1
        elif v=='of':
            w=re.findall(r'\[[^\]]+\]|\S+',nm); q=[None if z=='-' else who(z) for z in w]
            if any(z!='-' and y is None for z,y in zip(w,q)): bad.append(('nobody',T.src,ln)); continue
            T.setpar(i,q[0],q[1] if len(q)>1 else None)
            if len(q)>1 and None not in q: T.couple(*q)
        elif v=='alone':   # (his parents aren't these)
            for q in('pf','pm'):
                o=T.par(i,q)
                if o is not None: T.kd[o].discard(i); X[i][q]=None
        elif v=='part':   # (his listings at these houses are another's of the same name: "@118355|Sara_Rodal part 118355 =label")
            ci=set(re.split(r'[,\s]+',nm.strip())); j=made(X[i]['f'],['?','','','']); hit=0; T.parted.append(j)
            for m_ in list(X[i]['mp']):
                q=MP[m_]; a=[z for z in q['ls'] if z in ci]; r_=[z for z in q['ls'] if z not in ci]
                if not a: continue
                hit=1
                if r_: q['ls']=r_; MP.append({**q,'ls':a}); m2=len(MP)-1
                else: X[i]['mp'].remove(m_); m2=m_
                X[j]['mp']=X[j]['mp']+[m2]
            if not hit:   # (the map's cards were put right since, and the match doesn't take them for one any more: the label is his who's listed there)
                X[j]['gone']=1; T.parted.remove(j); T.new.remove(j); g_=lambda z:X[z]['f']; o_=lambda k:k.split()[-1]; fam_={o_(MP[m_]['k']) for m_ in X[i]['mp']}
                h_={T.tp(z) for k,z in T.at.items() if k.split('|')[0] in ci and g_(z)==X[i]['f'] and o_(k.split('|')[1]) in fam_ and T.tp(z)!=i}
                if len(h_)==1: j=h_.pop(); hit=1; c['parted already']+=1
                else: bad.append(('no such listing',T.src,ln))
            c['parted']+=1
            if labs: L[labs[0]]=j; labs=labs[1:]
        elif v=='drop': X[i]['gone']=1; c['dropped']+=1
        elif v=='less':   # (what he has isn't his: "less a": the article; b, d; m, f: the mother, the father)
            for q in nm.split():
                if q in 'mf': o=T.par(i,'p'+q); X[i]['p'+q]=None; X[i]['nofill']=1; T.kd[o].discard(i) if o is not None and i in T.kd[o] else None
                elif q=='a': X[i].update(art=None,desc='')
                elif q in 'bd': X[i][q]=None
                else: bad.append(('less?',T.src,ln))
        elif v in('man','woman'):   # (taken for the other: his children's mother -> their father)
            X[i]['f']=f=int(v=='woman'); a,b=('pf','pm') if f else ('pm','pf')
            for k in T.kids(i):
                if T.par(k,a)==i and T.par(k,b) is None: X[k][a]=None; X[k][b]=i
        else: bad.append(('verb?',T.src,ln))
        for z in labs: L.setdefault(z,i)
        if T.src[:5]=='edit ': T.ed.update({z[1:]:L[z] for z in labs if z[:1]=='e' and L[z] is not None})
    no={b[1][5:] for b in bad if str(b[1])[:5]=='edit '}
    for e,ls in ED:
        if e['id'] not in no: T.edits[e['id']]=T.ed.get(e['id'])   # (built in: the page doesn't lay these over it again)
    for i in range(len(X)):
        if up[i]==i: X[i]['sp']={T.tp(y) for y in X[i]['sp'] if not X[T.tp(y)].get('gone')}-{i}
        if up[i]==i:
            for q in('pf','pm'):
                if X[i][q] is not None and X[T.tp(X[i][q])].get('gone'): X[i][q]=None
    # A fact that does not take used to fail without a word, so a typo in a reference simply did
    # nothing and nobody knew. Say them all.
    if not quiet and bad:
        import collections as _c
        print('facts that did not take:',len(bad),dict(_c.Counter(b[0] for b in bad)))
        print('   by source:',_c.Counter(str(b[1]) for b in bad).most_common(10))
        for b in bad: print('   %-9s %-14s %s'%(b[0],str(b[1])[:14],str(b[2])[:120]))
    T.bad=bad; T.c=c; T.L=L; T.PRE=PRE; return T
# ---- the owner's own changes, made on the page (web/data/tree-edits.json; what each says: web/tree-edit.js), as lines like the ones above
EDITS=os.path.join(HERE,'../../web/data/tree-edits.json'); REVIEWED=os.path.join(HERE,'edits-reviewed.json')
GMON='January February March April May June July August September October November December'.split()
def edits():
    if not os.path.exists(EDITS): return []
    E=json.load(open(EDITS,encoding='utf8')).get('edits') or []; un={e.get('what') for e in E if e.get('do')=='undo'}; out=[]
    c_=lambda t:re.sub(r'\s+',' ',re.sub(r'[|/;=+\[\]]|née','',str(t or ''))).strip()
    def nm(n,m=None):
        g,f,hg,hf=[c_(z) for z in (list(n or [])+['']*4)[:4]]
        return ('?' if not (g or hg or f or hf) else f'{g}|{f}/{hg}|{hf}' if f or hf else f'{g}/{hg}')+(f' née {c_(m[0])}/{c_(m[1])}' if m and m[0] else '')
    R=lambda r:f'[{r}]'
    def fs(e,k=''):
        o=[]
        def day(q):   # (the civil day, if it's told, then the Jewish one: info.py date())
            z=e.get(q+'d') or {}; h=c_(z.get('h')); g=re.fullmatch(r'(\d{4})-(\d\d)-(\d\d)',z.get('g') or '')
            if not h.endswith(f" {int(e[q])}"): return str(int(e[q]))
            return (f"{GMON[int(g[2])-1]} {int(g[3])} {g[1]} " if g else '')+h
        if e.get('b'): o.append(f"b{k} {day('b')}")
        if e.get('d'): o.append(f'd{k} +' if e['d']==1 else f"d{k} {day('d')}")
        if 'l' in e: o.append(f"l! {c_(e['l'][0])}|{c_(e['l'][1])}" if e['l'] else 'l! -')
        return o
    RV=json.load(open(REVIEWED,encoding='utf8')) if os.path.exists(REVIEWED) else {}
    for e in E:
        if e.get('do')=='undo' or e['id'] in un: continue
        fx=(RV.get(e['id']) or {}).get('fix') or {}   # (put right when they were gone over: edits.py)
        if fx: e={**e,'set':{**(e.get('set') or {}),**fx}} if e['do']=='set' else {**e,**fx}
        a=R(e['at']); d=e['do']; l=[]
        if d=='add':
            f=(['by '+(R(e['by']) if e['by']!='-' else '-')] if e.get('by') and e['rel'] in('son','dau') else [])+fs(e)
            l.append(' ; '.join([f"{a} {e['rel']} {nm(e.get('n'),e.get('m'))}"]+f)+f" =e{e['id']}")
        elif d=='set':
            s=e.get('set') or {}
            if 'x' in s: l.append(f"{a} {'woman' if s['x'] else 'man'}")
            if s.get('n'): l.append(f"{a} name {nm(s['n'],s.get('m'))}")
            elif s.get('m'): l.append(f"{a} nee {c_(s['m'][0])}/{c_(s['m'][1])}")
            z=[q for q in 'bd' if q in s and not s[q]]
            if z: l.append(f"{a} less {' '.join(z)}")
            if fs(s,'!'): l.append(f"{a} : "+' ; '.join(fs(s,'!')))
        elif d=='of': l.append(f"{a} of {R(e['f']) if e.get('f') else '-'} {R(e['m']) if e.get('m') else '-'}")
        elif d=='couple': l.append(f"{a} couple {R(e['to'])}")
        elif d=='uncouple': l.append(f"{a} unwed {R(e['to'])}")
        elif d=='less': l.append(f"{a} alone" if len(e['q'])>1 else f"{a} less {e['q']}")
        elif d=='join': l.append(f"{a} {'is' if e.get('one') else 'isx'} {R(e['to'])}")
        elif d=='drop': l.append(f"{a} drop")
        out.append((e,l))
    return out
def nam(X,i,N,ne):
    eg,es,hg,hs=N if N[0]!='?' else ('','','',''); x=X[i]; x['he']=' '.join(z for z in(hg,hs) if z); x['own']=(' '.join(z for z in(eg,es) if z),x['he']); x['keep']=1
    if not x['he']: x.pop('own')
    if es and not x['f']: x['sur']=(es,hs)
    if not es: x['whole']=1
    else: x.pop('whole',None)
    if ne: x['née']=ne[1] or ne[0]; x['née2']=(ne[0],ne[1])
# ---- "add": a file with the tree's numbers -> teshuros.txt
def add(path,out=FILE,write=1,LS=None):
    import pickle
    S=(os.environ.get('FAM') or os.path.join(HERE,'../../work/family')).rstrip('/')+'/'
    X,up,MP=pickle.load(open(S+'tsh.pkl','rb')); IDS=json.load(open(S+'ids.json')); P=json.load(open(os.environ.get('FAMJ') or os.path.join(HERE,'../../web/data/family.json')))['p']; T=Tree(X,up,MP); LS=LS if LS is not None else {}; er=[]; res=[]
    def fam(n):
        p=P[n]; k=p.get('k',[1,1]); w=lambda t,c:' '.join(t.split()[-c:]) if c and len(t.split())>c else ''
        if p.get('x')==1 and not p.get('s') and p.get('m'): return tuple(p['m'])
        return w(p['n'][0],k[0]),w(p['n'][1],k[1])
    def ref(m):
        n=int(m[1])
        if n>=len(IDS): er.append(('no such number',m[0])); return m[0]
        if IDS[n]>=len(X): er.append(('made by this file itself: a label, or a way',m[0],P[n]['n'])); return m[0]
        r=T.ref(IDS[n])
        if not r: er.append(('no way to',m[0],P[n]['n'])); return m[0]
        return r
    def famof(w):
        if w in LS: return LS[w][1]   # (also "#N", when a line gave him another name)
        if w[0]=='@': n=w.split('|')[1].split('_'); return (n[-1],'')
        m=re.fullmatch(r'#(\d+)',w); return fam(int(m[1])) if m else None
    def sexof(w):
        if w in LS: return LS[w][0]
        if w[0]=='@': return int(bool((mp.get(w[1:].replace('_',' ')) or {}).get('fem')))
        m=re.fullmatch(r'#(\d+)',w); return P[int(m[1])].get('x',0) if m else 0
    mp={f"{c}|{e['k']}":e for e in MP for c in e['ls']}
    def lst(m):   # (@117595|Raphael_Tennenhaus: listed on the map, on the tree or not)
        k=m[1]+'|'+m[2].replace('_',' ')
        if k not in mp: er.append(('not listed',m[0])); return m[0]
        return f'[m:{k}]'
    ND={}
    def maid(w):   # (a woman's family name before she married)
        if w in ND: return ND[w]
        if w[0]=='#':
            p=P[int(w[1:])]
            if p.get('m'): return tuple(p['m'])
            f=(p.get('p') or [-1])[0]
            if f>=0: return fam(f)
        return ('','')
    J=lambda e,h:(f'{e[0]}|{e[1]}' if e[1] else e[0])+'/'+(f'{h[0]}|{h[1]}' if h[1] else h[0])
    for ln in open(path,encoding='utf8').read().split('\n'):
        l=ln.rstrip()
        if not l.strip(): continue
        if l.lstrip()[:2] in('//','=='): res.append(l.strip()); continue
        if l.lstrip()[0]=='~': res.append(re.sub(r'#(\d+)(?![^\[]*\])',ref,l.strip()[1:].strip())); continue   # ("~ LABEL ...": about one whom an earlier line of the file made, by his label there; the line as it stands, with every family name told)
        l=l.strip(); lab=LAB.search(l); labs=lab[1].split(',') if lab else []; tail=lab[0].rstrip() if lab else ''; l=l[:lab.start()].rstrip()+l[lab.end():] if lab else l
        m=re.match(r'(#\d+|@\d+\|\S+|\w+)\s+(\S+)\s*(.*)$',l)
        if not m: er.append(('line?',ln)); continue
        w,v,rest=m.groups(); parts=re.split(r'\s;\s?',rest,maxsplit=1); nm=parts[0]; fs=' ; '+parts[1] if len(parts)>1 else ''
        if w=='new':
            N,ne=names(nm)
            if v not in('man','woman') or not re.search('[א-ת]',N[2]+N[3]) or bool(N[1])!=bool(N[3]): er.append(('new man, new woman?',ln))
            for z in labs: LS[z]=(int(v=='woman'),(N[1],N[3])); ND.update({z:tuple(ne)} if ne else {})
            res.append(f"new {v} {J(N[:2],N[2:])}"+(f' née {ne[0]}/{ne[1]}' if ne and len(ne)>1 else '')+fs+tail); continue
        if w[0] not in '#@' and w not in LS: er.append(('who?',ln)); continue
        if v in('son','dau','bro','sis','wife','husb','dad','mom','name'):
            a,_,b=nm.partition(' + '); N,ne=names(a); f=1 if v in('dau','sis','wife','mom') or v=='name' and sexof(w) else 0; s0=famof(w) or ('','')
            if N[0]!='?' and not re.search('[א-ת]',N[2]+N[3]): er.append(('no Hebrew',ln))
            if N[0]!='?' and bool(N[1])!=bool(N[3]): er.append(('family name in one language',ln))
            if b:
                if b.strip() in LS or b.strip()[0] in '#@': bs=famof(b.strip()); bt=b.strip()
                else:
                    B,bn=names(b)
                    if B[0]!='?' and (not re.search('[א-ת]',B[2]+B[3]) or bool(B[1])!=bool(B[3])): er.append(('his, or hers?',ln))
                    if not B[1] and v in('son','bro'): B[1],B[3]=(N[1],N[3]) if N[1] else s0   # (his wife: his name)
                    if B[1]=='-': B[1]=B[3]=''
                    bs=(B[1],B[3]); bt=J(B[:2],B[2:])+(f' née {bn[0]}/{bn[1]}' if bn and len(bn)>1 else ''); 
                    if bn and len(bn)<2: er.append(('née?',ln))
                if v in('dau','sis') and not N[1]: N[1],N[3]=bs or ('','')
            if v in('bro','sis') and not N[1] and N[0]!='?' and sexof(w): s0=maid(w); er.append(('her family name?',ln)) if not s0[0] else None
            if v in('son','dau','bro','sis') and not N[1] and N[0]!='?' and not (b and v in('dau','sis')): N[1],N[3]=s0
            if N[1]=='-': N[1]=N[3]=''   # ("Yosef|-/יוסף|-": no family name)
            if v in('wife','mom') and not N[1] and v=='wife': N[1],N[3]=s0
            if v=='dad' and not N[1]: N[1],N[3]=s0 if not sexof(w) else tuple(P[int(w[1:])].get('m') or ('','')) if w[0]=='#' else ('','')
            if ne and len(ne)>1:
                for z in ([labs[0]] if labs else [])+([w] if v=='name' else []): ND[z]=tuple(ne)
            if b and len(labs)>1 and b.strip()[0] not in '#@' and b.strip() not in LS and bn and len(bn)>1: ND[labs[1]]=tuple(bn)
            if v in('dau','sis') and labs and not ne: ND[labs[0]]=(famof(w) or ('','')) if not sexof(w) else maid(w) if v=='sis' else ('','')
            t=J(N[:2],N[2:])+(f' née {ne[0]}/{ne[1]}' if ne and len(ne)>1 and ne[0] else '')+(' + '+bt if b else '')
            if labs: LS[labs[0]]=(f,(N[1],N[3])) if v!='name' else (f,(N[1],N[3]) if N[1] else s0)
            if len(labs)>1: LS[labs[1]]=(1-f,bs or ('',''))
            if v=='name' and N[1] and w[0] in '#@': LS[w]=(f,(N[1],N[3]))
            nm=t
        else:
            for z in labs: LS[z]=(sexof(w),famof(w) or ('',''))
        o=f'{w} {v} {nm}{fs}{tail}'; res.append(re.sub(r'@(\d+)\|(\S+)',lst,re.sub(r'#(\d+)(?![^\[]*\])',ref,o)))
    for e in er: print('!!',*e)
    if not er and write: open(out,'a',encoding='utf8').write('\n'.join(res)+'\n')
    return res,er
if __name__=='__main__' and sys.argv[1:2]==['add']:
    r,e=add(sys.argv[2],write='-n' not in sys.argv); print('\n'.join(r) if '-n' in sys.argv or '-v' in sys.argv else f'{len(r)} lines'+(' NOT WRITTEN' if e else ''))
