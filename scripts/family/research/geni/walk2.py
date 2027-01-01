# walks Geni along the people of our tree: whoever is matched is opened, his family matched to ours, and so on. Public profiles only.
# One request every 10.5 seconds (Geni's limit), up to 50 people in each. Everything stays in this folder (not in the project).
import sys,os,re,json,time,subprocess,collections
S='/tmp/claude-0/s/933244837806/scratchpad/'; D=S+'geni/'; sys.path.insert(0,'/home/user/shluchim/scripts/family')
from same import gk,sk,ok as gok
P=json.load(open(S+'live/web/data/family.json'))['p']; KIDS=[[] for _ in P]
for i,p in enumerate(P):
    for q in set(p.get('p') or []):
        if q>=0: KIDS[q].append(i)
ST=D+'state.json'; st=json.load(open(ST)) if os.path.exists(ST) else {'who':{},'fam':{},'m':{},'q':[],'n':0,'bad':{}}
who,fam,M=st['who'],st['fam'],st['m']   # who: geni id -> person; fam: geni id -> his family; m: geni id -> ours
BACK={v:k for k,v in M.items()}
T=[0,'']; last=[0]
def curl(a):
    w=10.6-(time.time()-last[0]); time.sleep(max(0,w)); last[0]=time.time()
    return subprocess.run(['curl','-s','-g','-m','50','-L','--max-redirs','4','-c',D+'jar.txt','-b',D+'jar.txt']+a,capture_output=True,text=True).stdout
def token():
    if time.time()-T[0]<3000: return
    r=curl(['--post302','-X','POST','-d','@'+D+'body.txt','https://www.geni.com/platform/oauth/request_token'])
    t=json.loads(r)['access_token']; T[:]=[time.time(),t]; open(D+'t.cfg','w').write('get\ndata-urlencode = "access_token=%s"\n'%t)
F='fields=id,guid,name,first_name,middle_name,last_name,maiden_name,names,gender,birth,death,public,is_alive'
def ask(ids):
    for k in range(4):
        token(); r=curl(['-K',D+'t.cfg','https://www.geni.com/api/profile/immediate-family?ids=%s&%s'%(','.join(ids),F)]); st['n']+=1
        try: d=json.loads(r)
        except Exception: d={'error':r[:200]}
        if 'error' not in d: return d.get('results') or [d]
        print('geni says',str(d['error'])[:160],flush=True)
        if 'token' in str(d['error']): T[0]=0
        elif 'imit' in str(d['error']): time.sleep(12)
        elif k>1: return None
    return None
num=lambda s:s.split('-',1)[1]
def yr(e): return ((e or {}).get('date') or {}).get('year')
def person(v):
    n=v.get('names') or {}; h=n.get('he') or {}; e=n.get('en-US') or {}
    j=lambda *a:re.sub(r'\s+',' ',' '.join(x for x in a if x)).strip()
    g=j(e.get('first_name') or v.get('first_name'),e.get('middle_name') or v.get('middle_name')); hg=j(h.get('first_name'),h.get('middle_name'))
    if re.search('[א-ת]',g): hg=hg or g; g='' if hg==g else g
    return {'g':g,'f':e.get('last_name') or v.get('last_name') or '','m':e.get('maiden_name') or v.get('maiden_name') or '','hg':hg,'hf':h.get('last_name') or '','hm':h.get('maiden_name') or '','x':1 if v.get('gender')=='female' else 0,'b':yr(v.get('birth')),'d':yr(v.get('death')),'u':v.get('guid')}
def keep(r):
    f=r.get('focus') or {}; fid=num(f['id']) if f.get('id') else None; nodes=r.get('nodes') or {}
    if not fid: return
    for k,v in nodes.items():
        if k.startswith('profile') and v.get('public') and k.split('-',1)[1] not in who: who[num(k)]=person(v)
    par=[];sib=[];mate=[]
    for k,u in nodes.items():
        if not k.startswith('union'): continue
        e=u.get('edges') or {}; me=e.get('profile-'+fid,{}).get('rel'); a=[num(x) for x,z in e.items() if z['rel']=='partner']; c=[num(x) for x,z in e.items() if z['rel']=='child']
        if me=='child': par.append([x for x in a if x in who]); sib.append([x for x in c if x in who and x!=fid])
        elif me=='partner': mate.append([[x for x in a if x!=fid and x in who],[x for x in c if x in who]])
    fam[fid]={'p':par,'b':sib,'s':mate}
HB=lambda s:[w for w in re.split(r'[\s\-־()\[\],."״׳\']+',re.sub('[\u0591-\u05c7]','',s or '')) if w and w not in('הרב','רבי','ר','ר׳','אדמור','הרבנית','מרת','הרהח','האדמור','ז','ל','הגאון','הלוי','הכהן')]
def hk(w):
    w=w.translate(str.maketrans('ךםןףץ','כמנפצ')); k=re.sub('[אוהיע]','',w); return k if len(k)>1 else w
def ours(i):
    p=P[i]; k=p.get('k',[1,1]); e=p['n'][0].split(); h=p['n'][1].split(); ke=k[0]; kh=k[1]
    return ' '.join(e[:max(1,len(e)-ke)] if len(e)>1 else e),' '.join(h[:max(1,len(h)-kh)] if len(h)>1 else h)
def same(i,g,lone=False):
    p,q=P[i],who[g]
    if bool(p.get('x'))!=bool(q['x']): return False
    b,d=p.get('b'),p.get('d')
    if b and q['b'] and abs(b-q['b']-3760.5)>(4 if b>5600 else 12): return False
    if d and q['d'] and abs(d-q['d']-3760.5)>(3 if d>5600 else 8): return False
    e,h=ours(i)
    if not e and not h: return lone
    A,B={hk(w) for w in HB(h)},{hk(w) for w in HB(q['hg'])}
    if A and B and(A<=B or B<=A): return True
    if gok(gk(e),gk(q['g'])): return True
    if A and B and A&B and (b and q['b'] or d and q['d']): return True
    return None if not(q['hg'] or q['g']) else False
new=[]
def put(g,i,why):
    if g in M or i in BACK: return
    M[g]=i; BACK[i]=g; new.append(g)
def pair(a,b,lone=False):   # ours a, theirs b: put together whoever fits only one
    a=[i for i in a if i not in BACK]; b=[g for g in b if g not in M]
    L={i:[g for g in b if same(i,g,lone and len(a)==1 and len(b)==1)] for i in a}; R=collections.Counter(g for l in L.values() for g in l)
    for i,l in L.items():
        if len(l)==1 and R[l[0]]==1: put(l[0],i,'')
def link(g):
    i=M[g]; f=fam[g]; p=P[i]
    for k in range(2):
        for a in f['p']:
            pair([q for q in(p.get('p') or []) if q>=0],a,True)
    for a in f['b']: pair([k for q in(p.get('p') or [])[:1] if q>=0 for k in KIDS[q] if k!=i],a)
    for a,c in f['s']:
        pair(p.get('s') or [],a,len(f['s'])==1)
        pair(KIDS[i],c)
def save():
    st['q']=Q; json.dump(st,open(ST+'.t','w'),ensure_ascii=False); os.replace(ST+'.t',ST)
Q=st['q']
if not M:
    r=next(i for i,p in enumerate(P) if 'זי״ע' in p['n'][1]); Q.append('9343952'); who['9343952']={'x':0}; M['9343952']=r; BACK[r]='9343952'
# ---- going up: from each one whose line stops on our tree, his parents on Geni, theirs, and so on till it stops or comes to one of ours
inq=set(Q); gen=st.setdefault('gen',{})
def climb(g):
    if g not in fam: return
    i=M.get(g)
    if i is not None and any(q>=0 for q in P[i].get('p') or []): return
    for a in fam[g]['p']:
        for x in a:
            if x in M or x in fam or x in inq: continue
            gen[x]=gen.get(g,0)+1; inq.add(x); Q.append(x)
# ---- someone met on the way who is one of ours, in a family not joined to these: the same names, and a year that agrees
def keys(h,e,hf,ef):
    o=set()
    for f in HB(hf)[-1:]: o.add(hk(f))
    for f in re.split(r'[\s\-]+',ef or '')[-1:]:
        if f: o.add(sk(f))
    return {x for x in o if x}
OF=collections.defaultdict(list)
for i,p in enumerate(P):
    if not(p.get('b') or p.get('d')): continue
    e,h=p['n'][0].split(),p['n'][1].split()
    for m in [(h[-1] if h else '',e[-1] if e else '')]+([(p['m'][1],p['m'][0])] if p.get('m') else []):
        for k in keys('','',m[0],m[1]): OF[k].append(i)
def near(a,b): return bool(a and b and a>1 and abs(a-b-3760.5)<=1.6)
def wide(g):
    if g in M: return
    q=who[g]
    if not(q.get('b') or q.get('d')): return
    c={i for hf,ef in((q['hf'],q['f']),(q['hm'],q['m'])) for k in keys('','',hf,ef) for i in OF.get(k,[])}
    c=[i for i in c if i not in BACK and same(i,g) and (near(P[i].get('b'),q['b']) or near(P[i].get('d'),q['d'])) and not any(a and b and a>1 and abs(a-b-3760.5)>2.6 for a,b in((P[i].get('b'),q['b']),(P[i].get('d'),q['d'])))]
    if len(c)==1: put(g,c[0],'wide'); st.setdefault('wide',[]).append(g)
SEEN=set()
if not Q:
    for g in list(who): SEEN.add(g); wide(g)
    print('ours found by name and year',len(new),flush=True); Q.extend(g for g in new if g not in fam); inq.update(new); new.clear()
    for g in list(fam): climb(g)
    print('to climb from',len(Q),flush=True)
LIM=int(sys.argv[1]) if len(sys.argv)>1 else 10**9; SZ=int(sys.argv[2]) if len(sys.argv)>2 else 50; n=0
while Q and n<LIM:
    b,Q[:]=Q[:SZ],Q[SZ:]; rs=ask(b); n+=1
    if rs is None:
        if len(b)>1: Q[:0]=b[len(b)//2:]; rs=ask(b[:len(b)//2]) or []
        else: st['bad'][b[0]]=1; rs=[]
    got=set()
    for r in rs:
        try: keep(r); got.add(num(r['focus']['id']))
        except Exception as e: print('!',repr(e)[:100],flush=True)
    new.clear()
    for g in list(who):
        if g not in SEEN: SEEN.add(g); wide(g)
    for g in b:
        if g in fam and g in M: link(g)
    Q.extend(g for g in new if g not in fam and g not in inq)
    inq.update(new)
    for g in b: climb(g)
    print(time.strftime('%H:%M:%S'),'asked',st['n'],'opened',len(fam),'known',len(who),'matched',len(M),'waiting',len(Q),'up',max([gen.get(x,0) for x in b]+[0]),flush=True); save()
print('done',flush=True)
