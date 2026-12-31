# pairs.py [m|w] [-all]: two people of one name who may be one, on the tree as it stands now (cur.json): where nothing speaks against it.
# printed with all that's known of both; the likeliest first.  w/pairs.no: pairs read and left as two (number number)
import json,sys,re,collections,os
sys.path.insert(0,'/tmp/claude-0/s/483723518809/scratchpad/tools')
from f import P,ch,hs,nf,sk,s as nm,yr,H,W
NICK={'מנדי':'מנחם מענדל','מענדי':'מנחם מענדל','מענדל':'מנחם מענדל','מנדל':'מנחם מענדל','יוסי':'יוסף','זלמן':'שניאור זלמן','לייבל':'יהודה לייב','בערל':'דובער','ברל':'דובער','בער':'דובער','שלומי':'שלמה','אבי':'אברהם','חני':'חנה','מושקי':'חיה מושקא','מושקא':'חיה מושקא','הירש':'צבי הירש','הערש':'צבי הירש','מיכל':'יחיאל מיכל','איצע':'יצחק','יאנקל':'יעקב','מוטל':'מרדכי','לייזר':'אליעזר','זושא':'משולם זושא','ולוול':'זאב','וועלוול':'זאב','וולף':'זאב וולף'}
SKIPW={'הלוי','הכהן','הרב','ר','רבי'}
def nz(w):
    w=re.sub(r"[\"'׳״\-]",'',w).translate(str.maketrans('ךםןףץ','כמנפצ')); w=re.sub('וו','ו',w); w=re.sub('יי','י',w); w=re.sub('(?<=.)א(?=.)','',w); return w.replace('כ','ק').replace('ת','ט').replace('ע','').rstrip('הא') or w
def parts(i):
    x=P[i]; w=[z for z in x['n'][1].split() if hs(z)]; k=x.get('k',[1,1]); n=k[1] if len(k)>1 else 1
    if not w: return '',frozenset()
    if n==0 or len(w)<=n: return '',frozenset(nz(z) for z in w)
    gi=[]
    r=[z for z in w[:-n] if z not in SKIPW]; r=' '.join(r).replace('דוב בער','דובער').split()
    for z in r: gi+=[nz(y) for y in NICK.get(z,z).split()]
    return hs(w[-1]),frozenset(gi)
G=[parts(i) if P[i]['n'][1] and 'to' not in P[i] else ('',frozenset()) for i in range(len(P))]
def ok(a,b): return bool(a) and bool(b) and (a<=b or b<=a)
SEX=lambda i:bool(P[i].get('x'))
by=collections.defaultdict(list)
for i in range(len(P)):
    if G[i][0] and G[i][1]: by[G[i][0],SEX(i)].append(i)
# ---- when born, about
A={}
for i,x in enumerate(P):
    if x.get('b',0)>1: A[i]=x['b']
for rnd in range(6):
    new={}
    for i,x in enumerate(P):
        if i in A or 'to' in x: continue
        v=[]
        for w in x.get('s',[]):
            if w in A: v.append(A[w]+(3 if x.get('x') else -3))
        for k in ch[i]:
            if k in A: v.append(A[k]-28)
        for q in x.get('p',[]):
            if q>=0 and q in A: v.append(A[q]+30)
        for q in x.get('p',[]):
            if q>=0:
                for b in ch[q]:
                    if b!=i and b in A: v.append(A[b])
        if v: v.sort(); new[i]=v[len(v)//2]
    A.update(new)
def par(i,k): p=P[i].get('p',[-1,-1]); return p[k] if p[k]>=0 else None
def named(i): return i is not None and bool(P[i]['n'][1])
def giv(i): return G[i][1]
def alike(a,b):
    """may be one person, by the name"""
    if a==b: return True
    if not named(a) or not named(b): return True
    if not ok(giv(a),giv(b)): return False
    if SEX(a): return True
    return not G[a][0] or not G[b][0] or G[a][0]==G[b][0] or sk((P[a]['n'][0] or '?').split()[-1])==sk((P[b]['n'][0] or '?').split()[-1])
def against(i,j):
    a,b=P[i],P[j]
    if a.get('a') and b.get('a'): return 'articles'
    if a.get('c') and b.get('c'): return 'map'
    if a.get('b',0)>1 and b.get('b',0)>1 and abs(a['b']-b['b'])>1: return 'b'
    if a.get('d',0)>1 and b.get('d',0)>1 and abs(a['d']-b['d'])>1: return 'd'
    for u,v in((a,b),(b,a)):
        if u.get('b',0)>1 and v.get('d',0)>1 and v['d']<u['b']+10: return 'b/d'
        if u.get('c') and v.get('d',0)>=1: return 'c/d'
    if i in A and j in A and abs(A[i]-A[j])>22: return 'age'
    for k in(0,1):
        p,q=par(i,k),par(j,k)
        if p is not None and q is not None and p!=q and not alike(p,q): return 'parents'
        if p==j or q==i: return 'father and son'
    f,g=par(i,0),par(j,0)
    if f is not None and f==g: return ''   # (two children of one father by one name: worth a look)
    s,t=a.get('s',[]),b.get('s',[])
    if s and t and not any(u==v or alike(u,v) for u in s for v in t): return 'spouses'
    for u in(i,j):   # (one the other's grandfather, grandson)
        o=j if u==i else i
        for k in ch[u]:
            if o in ch[k] or o==k: return 'grandson'
    return ''
def score(i,j,n):
    r=0; a,b=P[i],P[j]
    r+=6-min(n,8)                                    # (how many of the name there are)
    if ch[i] and not a.get('s') and b.get('s') and not ch[j] or ch[j] and not b.get('s') and a.get('s') and not ch[i]: r+=4
    if i in A and j in A: r+=2 if abs(A[i]-A[j])<=8 else 0
    fi,fj=par(i,0),par(j,0)
    if fi is not None and fj is not None: r+=4
    s,t=a.get('s',[]),b.get('s',[])
    if s and t and any(named(u) and named(v) for u in s for v in t): r+=4
    r+=len(giv(i)&giv(j))-1
    if giv(i)==giv(j): r+=1
    ki={next(iter(giv(k)),'') for k in ch[i]}; kj={next(iter(giv(k)),'') for k in ch[j]}
    if ki&kj-{''}: r+=2
    return r
def line(i):
    x=P[i]; m=f" née {x['m'][0]}" if x.get('m') else ''; lab='='+x['lb'] if x.get('lb') else f'#{i}'
    return f"{lab} {x['n'][0]} / {x['n'][1]}{m}{yr(x)}{'*' if x.get('a') else ''}{'@'+H.get(str(x['c'][0][0]),['?'])[0] if x.get('c') else ''}~{A.get(i,'?')} | f {nm(par(i,0))} m {nm(par(i,1))} | s {', '.join(nm(q)+(' née '+P[q]['m'][0] if P[q].get('m') else '')+' (f '+nm(par(q,0))+')' for q in x.get('s',[]))} | k "+', '.join((P[k]['n'][0] or '?')+yr(P[k]) for k in ch[i][:9])
NO=set()
if os.path.exists(W+'pairs.no'):
    for l in open(W+'pairs.no'):
        z=re.findall(r'\d+',l.split('//')[0])
        if len(z)>1: NO.add(tuple(sorted(map(int,z[:2]))))
def pairs(sex):
    out=[]
    for (f,x),L in by.items():
        if x!=sex: continue
        for a in range(len(L)):
            for b in range(a+1,len(L)):
                i,j=L[a],L[b]
                if not ok(giv(i),giv(j)) or tuple(sorted((i,j))) in NO: continue
                if against(i,j): continue
                n=sum(1 for z in L if ok(giv(z),giv(i)) and ok(giv(z),giv(j)))
                out.append((score(i,j,n),n,i,j))
    return sorted(out,key=lambda z:(-z[0],z[2]))
# ---- what the articles of the one's family say of the other's
from art import get
TX={}
def tx(i):
    a=P[i].get('a')
    if not a: return ''
    if a not in TX: TX[a]=re.sub(r'\s+',' ',re.sub(r'<ref.*?</ref>','',get(a) or '',flags=re.S))
    return TX[a]
def rel(i):
    x=P[i]; o={}
    for w in x.get('s',[]):
        o[w]='wife' if not x.get('x') else 'husband'
        for k in(0,1):
            if par(w,k) is not None: o[par(w,k)]='in-law'
        for q in(0,1):
            if par(w,q) is not None:
                for b in ch[par(w,q)]:
                    if b!=w: o.setdefault(b,'her brother')
    for k in ch[i]:
        o[k]='child'
        for w in P[k].get('s',[]): o.setdefault(w,'child\'s')
        for g in ch[k]: o.setdefault(g,'grandchild')
    for k in(0,1):
        if par(i,k) is not None:
            o[par(i,k)]='parent'
            for b in ch[par(i,k)]:
                if b!=i: o.setdefault(b,'brother')
    return o
def says(i,j):
    """the articles on i's side where someone of j's side is named"""
    A,B=rel(i),rel(j); out=[]
    src=[i]+[k for k in A if P[k].get('a')]
    for b,r in B.items():
        if b in A or b==i: continue
        w=P[b]['n'][1].split()
        if not w: continue
        k=P[b].get('k',[1,1]); g=w[0]; fam=w[-1] if (k[1] if len(k)>1 else 1) and len(w)>1 else None
        for a in src:
            t=tx(a)
            if not t: continue
            if fam: m=re.search(re.escape(g)+r"[^.\n]{0,40}?"+re.escape(fam.rstrip("'׳")),t)
            else: m=None
            if not m and r in('wife','child','husband') and (a==i or A.get(a) in('child','wife','husband')) and len(' '.join(w[:-1]) if fam else ' '.join(w))>3:
                m=re.search((r'(?:מרת|לאמו|ולאמו|בת|אשת|רעייתו|אביה|לרב|לר\'|בן) *(?:מרת *)?')+re.escape(' '.join(w[:-1]) if fam else ' '.join(w)),t)
            if m: out.append((r,nm(b),P[a]['n'][1],t[max(0,m.start()-50):m.end()+40])); break
        if len(out)>3: break
    return out
if __name__=='__main__':
    sex='w' in sys.argv[1:]; o=pairs(sex); lo=next((int(z[2:]) for z in sys.argv if z.startswith('-s')),0); hi=next((int(z[2:]) for z in sys.argv if z.startswith('-t')),99); a=[z for z in sys.argv[1:] if z.isdigit()]; fr=int(a[0]) if a else 0; n=int(a[1]) if len(a)>1 else 60
    print(len(o),'pairs;',collections.Counter(z[0] for z in o))
    o=[z for z in o if lo<=z[0]<=hi]
    if '-c' in sys.argv:   # (short: numbers, names, what tells)
        rank={'wife':0,'husband':0,'in-law':1,'child':2,'parent':3,"child's":4,'grandchild':5,'her brother':6,'brother':7}
        L=[]
        for sc,k,i,j in o:
            ev=says(i,j)+says(j,i)
            if ('-e' in sys.argv)==bool(ev): L.append((sc,k,i,j,sorted(ev,key=lambda e:rank[e[0]])))
        print(len(L))
        def sl(i):
            x=P[i]; c=lambda t:' '.join((t or '?').split()); fn=lambda q:(P[q]['n'][0] or '?') if q is not None and q>=0 else '-'
            return f"{'='+x['lb'] if x.get('lb') else '#'+str(i)} {x['n'][0]} [{x['n'][1]}]{yr(x)}{'*' if x.get('a') else ''}{'@'+H.get(str(x['c'][0][0]),['?'])[0] if x.get('c') else ''}~{A.get(i,'?')} f:{fn(par(i,0))} s:{', '.join(fn(q)+'<'+fn(par(q,0)) for q in x.get('s',[]))} k:{', '.join((P[k]['n'][0] or '?')+('*' if P[k].get('a') else '') for k in ch[i][:6])}"
        for sc,k,i,j,ev in L[fr:fr+n]:
            print(f'-{sc}/{k}',sl(i)[:230]); print('    ',sl(j)[:230])
            if ev: e=ev[0]; print('      «',e[0],e[1],'in',e[2],'»',e[3][:150])
        sys.exit()
    for sc,k,i,j in o[fr:fr+n]:
        ev=says(i,j)+says(j,i)
        if '-e' in sys.argv and not ev or '-ne' in sys.argv and ev: continue
        print(f'-- {sc} ({k} of the name)'); print(line(i)[:300]); print(line(j)[:300])
        for e in ev[:3]: print('      «',e[0],e[1],'in',e[2],'»',e[3])
