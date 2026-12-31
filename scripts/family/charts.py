# Chabadpedia's family charts (its templates "עץ משפחת ..."): drawn there with characters in a grid, read here as
# who is whose child and who is married to whom. A box takes three columns, a line sign one; a line leaving a box
# from below, or from the marriage sign between two boxes, goes to the boxes it enters from above.
#   charts() -> [(chart, [parents], [children], a married pair?, a dashed line in it?)], each person as (box, (text, [links]))
import re,glob,os,collections
D='/home/user/chabadpedia/templates/'
UD={'!':'UD','-':'H','~':'H','ז':'HD','ד':'HD',',':'HD','.':'HD','^':'HU',')':'HUD','(':'HUD','+':'HUD',"'":'HU','`':'HU',':':'UD'}
def cells(s):
    out=[];d=0;c='';i=0
    while i<len(s):
        t=s[i:i+2]
        if t in('[[','{{'): d+=1;c+=t;i+=2;continue
        if t in(']]','}}'): d-=1;c+=t;i+=2;continue
        if s[i]=='|' and d==0: out.append(c);c=''
        else: c+=s[i]
        i+=1
    return out+[c]
def person(t):
    t=re.sub(r"\{\{[^{}]*\}\}|<[^>]*>|'''?",' ',t); links=[]
    def lk(m):
        a=m.group(1).split('|'); links.append((a[0].strip().lstrip(':'),a[-1].strip())); return a[-1]
    t=re.split(r"(?<=\S)\s+\(?(?:בת|בן|חתן|אחי|נכד|נכדת) (?:ר'|הרב|רבי|של|\[\[)",t)[0]
    t=re.sub(r'\[\[(.*?)\]\]',lk,t); return re.sub(r'\s+',' ',t).strip(' .,'),links
def read(f):
    t=re.sub(r'<!--.*?-->','',open(f).read(),flags=re.S); grid={}; boxes=[]; r=0
    rows=[cells(m.group(1))[1:] for m in re.finditer(r'\{\{עץ משפחה\s*(\|(?:[^{}]|\{\{(?:[^{}])*\}\})*)\}\}',t)]
    # (a name may be told in another row than its box's: looked for there last)
    allv={}
    for row in rows:
        for c in row:
            if '=' in c: k,v=c.split('=',1); allv.setdefault(k.strip(),v)
    for row in rows:
        val={}; col=0
        for c in row:
            if '=' in c: k,v=c.split('=',1); val[k.strip()]=v
        for c in row:
            if '=' in c: continue
            k=c.strip()
            if k in UD: grid[r,col]=k; col+=1
            elif k in val or k in allv: boxes.append((r,col+1,person(val.get(k,allv.get(k,''))))); col+=3
            elif len(k)<=1: col+=1
            else: boxes.append((r,col+1,(k,[]))); col+=3
        r+=1
    return grid,boxes
def charts():
    out=[]
    for f in sorted(glob.glob(D+'עץ משפחת *.wiki')):
        if 'תיעוד' in f: continue
        grid,boxes=read(f); at={(r,c+k):n for n,(r,c,_) in enumerate(boxes) for k in(-1,0,1)}
        seen=set()
        for s in list(grid):
            if s in seen: continue
            q=[s]; seen.add(s); comp=[]; up=set(); dn=set(); side=set()
            while q:
                r,c=q.pop(); g=grid[r,c]; k=UD[g]; comp.append((r,c))
                for dr,dc,a,b in((-1,0,'U','D'),(1,0,'D','U'),(0,-1,'H','H'),(0,1,'H','H')):
                    if a not in k: continue
                    p=(r+dr,c+dc)
                    # (an end that turns only one way: "," goes back, "." goes on)
                    if a=='H' and (g in ",`" and dc==1 or g in ".'" and dc==-1): continue
                    if p in grid:
                        h=grid[p]
                        if b not in UD[h] or b=='H' and (h in ",`" and dc==-1 or h in ".'" and dc==1): continue
                        if p not in seen: seen.add(p); q.append(p)
                    elif p in at:
                        n=at[p]
                        if a=='U': up.add(n)
                        elif a=='D': dn.add(n)
                        else: side.add(n)
            G={grid[p] for p in comp}
            out.append((os.path.basename(f)[:-5],[(n,boxes[n][2]) for n in sorted(up|side)],[(n,boxes[n][2]) for n in sorted(dn)],len(side)==2 and not up,':' in G))
    return out

MIDDLE={'אהרן נחמן פרידמן':'יעקב פרידמן','מרדכי חפץ':'שניאור זלמן חפץ','ברוך אליהו שניאורסון':'מנחם מענדל שניאורסון','מרדכי אהרון פייגלין':None}
if __name__=='__main__':
    # into the tree (after wives.py): whoever and whatever link it doesn't have yet. What the articles say stays; where a
    # chart says otherwise it's only listed.
    import pickle,sys
    from names import skel
    S=os.environ.get('FAM','/home/user/shluchim/work/family')+'/'
    X,up,fam,mi,SPEC=pickle.load(open(S+'tree2.pkl','rb'))
    red={}
    for l in open('/home/user/chabadpedia/redirects.tsv').read().split('\n')[1:]:
        c=l.split('\t')
        if len(c)>1: red[c[0]]=c[1]
    def tp(i):
        while up[i]!=i: i=up[i]
        return i
    A={}
    for i,x in enumerate(X):
        if x.get('art'): A.setdefault(x['art'],tp(i))
    live=[i for i in range(len(X)) if up[i]==i]; KID=collections.defaultdict(set); SX=collections.defaultdict(collections.Counter)
    for i in live:
        for q in(X[i]['pf'],X[i]['pm']):
            if q is not None: KID[q].add(i)
        w=(X[i].get('he') or '').split()
        if len(w)>1 and i not in SPEC: SX[w[0]][int(bool(X[i]['f']))]+=1
    LASTS2={w for w,n in collections.Counter((X[i].get('he') or '').split()[-1] for i in live if X[i].get('he')).items() if n>5}
    LASTS={(X[i].get('he') or '').split()[-1] for i in live if not X[i]['f'] and len((X[i].get('he') or '').split())>1}
    clean=lambda t: re.sub(r'\s+',' ',re.sub(r"\([^)]*\)|^(?:הרבנית|הרב|רבי|ר'|מרת|הרה\"ח|הרה\"ק)\s|הי\"ד|ע\"ה|\?",' ',t)).strip(' ,.-')
    def sex(t):
        c=SX[t.split()[0]] if t else {}
        n=sum(c.values()) if c else 0
        return None if n<3 else 1 if c[1]>=.9*n else 0 if c[0]>=.9*n else None
    f1=lambda i:(X[i].get('first') or X[i].get('he') or '').split()[:1]
    same=lambda a,b:bool(a) and bool(b) and bool(skel(a[0])&skel(b[0]))
    st=collections.Counter(); log=[]
    def new(he,f,first=None):
        X.append({'pf':None,'pm':None,'sp':set(),'f':f,'mp':[],'he':he,'art':None,'b':None,'d':None,'desc':''}); up.append(len(up)); i=len(up)-1
        if first: X[i]['first']=first
        st['new women' if f else 'new men']+=1; return i
    def surname(i):
        w=(X[i].get('he') or '').split()
        while len(w)>2 and place(w[-1]): w.pop()
        return w[-1] if len(w)>1 else ''
    place=lambda w: len(w)>3 and w[0]=='מ' and w not in GIV and w not in('מנדלסון','מנדלזון','מנדלסזון')  # משקלוב, מקוברין
    GIV={w for w,n in collections.Counter(w for i in live for w in (X[i].get('he') or '').split()[:-1]).items() if n>3}|LASTS2
    # links in the charts that go to a grandson of the same name
    WRONG={('עץ משפחת חייקין','יואל חייקין')}
    def tree(i,k):  # is k over i?
        q=[i]; seen=set()
        while q:
            z=q.pop()
            if z==k: return True
            if z in seen: continue
            seen.add(z); q+=[X[z][x] for x in('pf','pm') if X[z][x] is not None]
        return False
    giv=lambda i:set().union(*[skel(w) for w in (X[i].get('he') or '').split()[:-1]] or [set()])
    def join(p,q):
        """the same man twice (once by his own article, once by his son's): the father of one child, by one name"""
        a,b=X[p],X[q]
        if p==q or a['f']!=b['f'] or a.get('art') and b.get('art') or a['mp'] and b['mp'] and not set(a['mp'])&set(b['mp']) or a.get('b') and b.get('b') and abs(a['b']-b['b'])>2: return False
        if not giv(p)&giv(q) or not a['f'] and not skel(surname(p) or 'א')&skel(surname(q) or 'ב'): return False
        if a['pf'] is not None and b['pf'] is not None and a['pf']!=b['pf'] and not giv(a['pf'])&giv(b['pf']): return False
        if b.get('art') or b['mp'] and not a.get('art') and not a['mp']: p,q,a,b=q,p,b,a
        up[q]=p; a['mp']=a['mp']+[m for m in b['mp'] if m not in a['mp']]
        for k in('he','en','b','d','art','desc','pf','pm'):
            if a.get(k) in(None,'') and b.get(k) not in(None,''): a[k]=b[k]
        a['sp']|=b['sp']
        for x in X:
            for k in('pf','pm'):
                if x[k]==q: x[k]=p
            if q in x['sp']: x['sp'].discard(q); x['sp'].add(p)
        a['sp'].discard(p); KID[p]|=KID.pop(q,set())
        for k,v in B.items():
            if v==q: B[k]=p
        # (his wife twice, too: named the same, or one without a name)
        w=sorted(a['sp'],key=lambda z:(not X[z].get('he'),not X[z]['mp'],not X[z].get('art')))
        for z in w[1:]:
            if up[z]==z and not X[z]['mp'] and not X[z].get('art') and (not X[z].get('he') and len(w)==2 or same(f1(z),f1(w[0]))):
                y=w[0]
                if X[y]['pf'] is not None and X[z]['pf'] is not None and X[y]['pf']!=X[z]['pf']: continue
                up[z]=y; a['sp'].discard(z)
                for k in('pf','pm','b','d'):
                    if X[y][k] is None: X[y][k]=X[z][k]
                for x in X:
                    if x['pm']==z: x['pm']=y
                KID[y]|=KID.pop(z,set())
                for k,v in B.items():
                    if v==z: B[k]=y
        st['one man, twice']+=1; return True
    # (drawn as a son; its own footnote: a son-in-law)
    NOT={('עץ משפחת חייקין','רבי משה מקוברין')}
    J=[c for c in charts() if not c[4]]
    # who each box is a parent of
    OF=collections.defaultdict(list)
    for f,ps,ks,_,_ in J:
        for n,_ in ps: OF[f,n]+=[(f,m) for m,_ in ks]
    B={}; WIFE={}
    for f,ps,ks,_,_ in J:
        for n,(t,ls) in ps+ks:
            m=re.match(r'^(.*?),? *אשת ',t)
            her=next((A[red.get(a,a)] for a,_ in ls if red.get(a,a) in A and X[A[red.get(a,a)]]['f']),None)
            if m and her is not None: B[f,n]=her
            elif m: WIFE[f,n]=(clean(m.group(1)),next((A[red.get(a,a)] for a,_ in ls if red.get(a,a) in A),None),re.sub(r'\s*\(.*','',t.split('אשת ',1)[1]).strip())
            else:
                q=next((A[red.get(a,a)] for a,_ in ls if red.get(a,a) in A),None)
                if q is not None and (f,clean(t)) not in WRONG: B[f,n]=q
    # one married, in the chart, to someone the tree has
    for f,ps,ks,mar,_ in J:
        if not mar: continue
        for (n,(t,_)),(m,_) in((ps[0],ps[1]),(ps[1],ps[0])):
            if (f,n) in B or (f,m) not in B or (f,n) in WIFE: continue
            h=B[f,m]; nm=clean(t)
            q=[s for s in X[h]['sp'] if same(f1(tp(s)),nm.split()[:1])]
            if q: B[f,n]=tp(q[0])
            elif not X[h]['f'] and nm and not nm.startswith('עץ ') and sex(nm)!=0: WIFE[f,n]=(nm,h,'')
    def wife(nm,h,hn,father):
        """her, the wife of h: the tree's own, named or not; or a new one"""
        if h is None:
            return new(f'{nm} {hn.split()[-1]}' if hn else nm,1,nm) if nm else None
        W=[tp(s) for s in X[h]['sp']]
        q=[w for w in W if same(f1(w),nm.split()[:1])] if nm else []
        if q: w=q[0]
        else:
            bare=[w for w in W if not X[w].get('he') and not X[w]['mp'] and X[w]['pf'] in(None,father)]
            if bare and nm: w=bare[0]; X[w]['he']=f'{nm} {surname(h)}'.strip(); X[w]['first']=nm; st['named']+=1
            elif W: log.append(('another wife',nm,X[h].get('he'),[X[w].get('he') for w in W])); return None
            elif nm: w=new(f'{nm} {surname(h)}'.strip(),1,nm); X[w]['sp'].add(h); X[h]['sp'].add(w)
            else: return None
        return w
    for _ in range(9):
        n0=len(B)
        for f,ps,ks,mar,_ in J:
            P=[B[f,n] for n,_ in ps if (f,n) in B]
            if any(t.startswith('עץ ') for _,(t,_) in ps): continue
            for n,(t,ls) in ks:
                if (f,n) in B or not P or t.startswith('עץ '): continue
                if (f,n) in WIFE:
                    nm,h,hn=WIFE[f,n]; w=wife(nm,h,hn,P[0])
                    if w is not None: B[f,n]=w
                    continue
                nm=clean(t)
                if not nm or nm in('בת','בן','בן שלישי','בן נוסף'): continue
                q=[k for p in P for k in KID[p] if same(f1(k),nm.split()[:1])]
                if q: B[f,n]=q[0]; continue
                s=sex(nm)
                # (known to the tree as the father of his own child there)
                q=next((X[B[m]][key] for m in OF[f,n] if m in B for key in('pf','pm') if X[B[m]][key] is not None and (same(f1(X[B[m]][key]),nm.split()[:1]) or key=='pf' and s==0 and X[B[m]]['pf'] not in P and X[X[B[m]]['pf']]['pf'] in [None]+P and skel(surname(X[B[m]]['pf']) or 'א')&(skel(nm.split()[-1])|set().union(*[skel(surname(p)) for p in P if surname(p)] or [set()])))),None)
                if q is not None: B[f,n]=q; continue
                if s is None: st['sex not known']+=1; continue
                dad=next((p for p in P if not X[p]['f']),None)
                if len(nm.split())>1 and place(nm.split()[-1]): nm2=nm
                elif len(nm.split())<2 or (s==0 and dad is not None and nm.split()[-1] not in LASTS): nm2=f'{nm} {surname(dad) if dad is not None else ""}'.strip()
                else: nm2=nm
                B[f,n]=new(nm2,s)
            K=[B[f,n] for n,_ in ks if (f,n) in B and X[B[f,n]]['f']==0 or (f,n) in B]
            for n,(t,ls) in ps:
                if (f,n) in B or not K or t.startswith('עץ '): continue
                nm=clean(t); s=sex(nm)
                if (f,n) in WIFE or not nm or s is None: continue
                key='pm' if s else 'pf'; q=next((tp(X[k][key]) for k in K if X[k][key] is not None),None)
                if q is not None:
                    if same(f1(q),nm.split()[:1]): B[f,n]=q
                    else: log.append(('otherwise in the tree',f,t,X[q].get('he'),X[K[0]].get('he')))
                    continue
                if s==0 and all(X[k].get('he','').split()[-1:]==nm.split()[-1:] for k in K if not X[k]['f']): B[f,n]=new(nm,0)
        # the links
        for f,ps,ks,mar,_ in J:
            P=[B[f,n] for n,_ in ps if (f,n) in B]
            if len(P)==2 and X[P[0]]['f']!=X[P[1]]['f'] and not ({tp(s) for s in X[P[0]]['sp']}&{P[1]}) and not any(X[p]['sp'] for p in P):
                X[P[0]]['sp'].add(P[1]); X[P[1]]['sp'].add(P[0]); st['married']+=1
            for n,(t,_) in ks:
                k=B.get((f,n))
                if k is None: continue
                for p in P:
                    p=tp(p); k=tp(k)
                    key='pm' if X[p]['f'] else 'pf'; q=X[k][key]
                    if q is not None or p==k: 
                        if q is not None and q!=p and not tree(p,q) and not tree(q,p) and join(p,q): continue
                        # (the tree skipped a generation: it has the grandfather as the father)
                        if q is not None and q!=p and key=='pf' and X[p]['pf']==q and not tree(p,k): X[k]['pf']=p; KID[q].discard(k); KID[p].add(k); st['a generation between']+=1; log.append(('a generation between',X[q].get('he'),X[p].get('he'),X[k].get('he'))); continue
                        if q is not None and tp(q)!=p: log.append(('otherwise in the tree',f,X[p].get('he'),X[q].get('he') if q is not None else '',X[k].get('he')))
                        continue
                    # (a man of another family name under him is a son-in-law; and nobody whose other parent is someone else)
                    if not X[k]['f'] and not X[p]['f'] and X[k].get('he') and not place(X[k]['he'].split()[-1]) and not place(X[p]['he'].split()[-1]) and surname(k)!=surname(p) and not skel(surname(k) or 'א')&skel(surname(p) or 'ב'): log.append(('son-in-law?',f,X[p].get('he'),X[k].get('he'))); continue
                    if not X[p]['f'] and X[k]['pm'] is not None and X[p]['sp'] and tp(X[k]['pm']) not in {tp(s) for s in X[p]['sp']}: log.append(('another mother',f,X[p].get('he'),X[k].get('he'))); continue
                    if tree(p,k) or (f,t) in NOT: continue
                    X[k][key]=p; KID[p].add(k); st['mother' if X[p]['f'] else 'father']+=1
        if len(B)==n0: break
    for k,p in(('דן תומרקין','אליהו תומרקין'),):
        if k in A and p in A: X[tp(A[k])]['pf']=tp(A[p])
    # (each from his own article: the father, whom it names, between him and the grandfather the tree had for a father)
    for k,m in MIDDLE.items():
        if k in A and X[tp(A[k])]['pf'] is not None:
            k=tp(A[k]); g=tp(X[k]['pf']); X[k]['pf']=None
            if m: n=new(m,0); X[n]['pf']=g; X[k]['pf']=n
    pickle.dump((X,up,fam,mi,SPEC),open(S+'tree2.pkl','wb'))
    print(dict(st))
    for l in sorted({str(l) for l in log}): print(l)
