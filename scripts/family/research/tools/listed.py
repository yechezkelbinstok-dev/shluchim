# listed shluchim who aren't joined to a person of their name on the tree
import json,re,sys,pickle,collections
S='/tmp/claude-0/s/483723518809/scratchpad/w/work0/'
X,up,MP=pickle.load(open(S+'tsh.pkl','rb')); IDS=json.load(open(S+'ids.json'))
def tp(i):
    while up[i]!=i: i=up[i]
    return i
D=json.load(open('w/cur.json')); P=D['p'] if isinstance(D,dict) else D
fam=None
num={i:n for n,i in enumerate(IDS)}
tx=pickle.load(open('w/tx.pkl','rb'))
G=json.load(open('/home/user/shluchim/web/data/centers.geojson'))['features']; C={}
for f in G:
    for c in f['properties']['centers']: C[str(c['id'])]=(c.get('name'),c.get('city'),f['properties'].get('region') or c.get('state'),f['properties'].get('country'),c)
HE=json.load(open('/home/user/shluchim/web/data/he.json'))
def nz(s):
    s=s.lower().replace("'",'').replace('’','').replace('-',' ')
    for a,b in (('sch','s'),('sh','s'),('tch','c'),('tz','z'),('ts','z'),('cz','c'),('ch','h'),('ck','k'),('ph','f'),('th','t'),('kh','h'),('w','v'),('c','k'),('q','k'),('j','y'),('ff','f'),('p','f')): s=s.replace(a,b)
    s=re.sub('[aeiouy]','',s); s=re.sub(r'(.)\1+',r'\1',s); return s
NICK={'mendel':'menachem mendel','mendy':'menachem mendel','yossi':'yosef yitzchok','yosef':'yosef yitzchok','berel':'dovber','zalman':'schneur zalman','zalmy':'schneur zalman','ari':'aryeh','levi':'levi yitzchok','sholom ber':'sholom dovber','shalom ber':'sholom dovber','motti':'mordechai','yanky':'yaakov','yankel':'yaakov','avi':'avrohom','moishe':'moshe','itchy':'yitzchok','shmuly':'shmuel','shmuli':'shmuel','chaim':'chaim','dovi':'dovid','eli':'eliyahu','benny':'binyomin','srulik':'yisroel','yisrael':'yisroel','israel':'yisroel','isaac':'yitzchok','meir':'meir','shaya':'yeshaya','yaacov':'yaakov','jacob':'yaakov','joseph':'yosef','david':'dovid','sholom':'sholom','shalom':'sholom','leibel':'aryeh leib','leib':'aryeh leib','hirshy':'tzvi hirsh','hershel':'tzvi hirsh','tzvi':'tzvi hirsh','zevy':'zev','raphael':'refoel','rafi':'refoel','uri':'uri','danny':'daniel','gershon':'gershon'}
def giv(g):
    g=g.lower().replace('.','').strip(); g=NICK.get(g,g); g=NICK.get(g.split()[0],g.split()[0])+' '+' '.join(g.split()[1:]) if g else g
    return {nz(w) for w in g.split() if len(w)>1}
men=collections.defaultdict(list)
for i,x in enumerate(P):
    if x.get('to') is not None or x.get('x') or x.get('c'): continue
    e=(x.get('n') or ['',''])[0]
    if not e or len(e.split())<2: continue
    if x.get('d'): continue
    if x.get('b') and x['b']<5680: continue
    men[nz(e.split()[-1])].append(i)
def place(m):
    out=[]
    for l in m['ls']:
        c=C.get(str(l))
        if c: out.append((str(l),c[1],HE['cities'].get(c[1] or ''),c[2],HE['areas'].get(c[2] or '') if c[2] else None,c[3],HE['areas'].get(c[3] or '') if c[3] else None))
    return out
rows=[]
own={}
for r,x in enumerate(X):
    if tp(r)!=r or x.get('gone') or not x.get('mp') or x.get('f'): continue
    n=num.get(r)
    if n is not None and P[n].get('a'): continue
    for mi in x['mp']:
        m=MP[mi]; k=m['k']
        if len(k.split())<2: continue
        g=giv(' '.join(k.split()[:-1])); s=nz(k.split()[-1])
        for i in men.get(s,[]):
            if i==n: continue
            h=giv(' '.join(P[i]['n'][0].split()[:-1]))
            if not g or not h or not (g<=h or h<=g): continue
            sc=0; why=[]
            pls=place(m); L=[t[5] or '' for t in tx.get(i,[])]+[t[5] or '' for j in P[i].get('s',[]) for t in tx.get(j,[])]; 
            for q in pls:
                for z,w in ((q[2],6),(q[4],3),(q[6],2)):
                    if z and any(re.search(r'(?<![א-ת])[בשלמוה]{0,2}'+re.escape(z.replace('"','')),l.replace('"','')) for l in L): sc+=w; why.append(z)
            sp=m.get('sp'); w=MP[sp]['k'] if isinstance(sp,int) else None
            for j in P[i].get('s',[]):
                wn=(P[j].get('n') or ['',''])[0]
                if w and wn:
                    if giv(' '.join(w.split()[:-1]))&giv(' '.join(wn.split()[:-1])): sc+=4; why.append('wife')
                    else: sc-=3; why.append('otherwife')
            if P[i].get('a'): sc+=1
            if len(men[s])<4: sc+=1; why.append('rare')
            rows.append((sc,mi,k,w,pls,i,n,why,L))
rows.sort(key=lambda r:-r[0])
if __name__=='__main__':
    lo=int(sys.argv[1]) if len(sys.argv)>1 else 3; hi=int(sys.argv[2]) if len(sys.argv)>2 else 99
    k=0
    for r in rows:
        if not lo<=r[0]<=hi: continue
        k+=1
        i=r[5]; f=P[i].get('p') or [None,None]
        print(r[0],'MP%d'%r[1],r[2],'+',r[3],'|',' / '.join('%s %s %s'%(q[0],q[1],q[3] or q[5]) for q in r[4])[:120],'|tree','#%s'%r[6] if r[6] is not None else '-','|| #%d'%i,P[i]['n'][0],P[i]['n'][1],'f '+P[f[0]]['n'][0] if f[0] is not None and f[0]>=0 else '','w '+','.join(P[j]['n'][0] or '?' for j in P[i].get('s',[])),'|',' // '.join(l for l in r[8] if l)[:130],'|',','.join(r[7]))
    print(k,len(rows))
