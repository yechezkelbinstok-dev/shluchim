# the English of every Hebrew word on the tree against the English Chabadpedia's own
import json,re,sys,collections,difflib
sys.path.insert(0,'tools')
from f import P
B=json.load(open('/home/user/shluchim/work/family/box.json'))
def cl(h): return re.sub("[\"'׳״]",'',h)
E=collections.defaultdict(collections.Counter)
def pair(e,h):
    a=re.sub(r'\s*\(.*?\)','',e).replace('-',' ').split(); b=re.sub(r'\s*\(.*?\)','',h).replace('-',' ').replace('־',' ').split()
    if len(a)==len(b):
        for x,y in zip(a,b): E[cl(y)][x]+=1
for h,v in B.items():
    if v.get('en'): pair(v['en'],h)
    for L in (v.get('el') or []),: pass
def key(w):
    w=re.sub('[^a-z]','',w.lower())
    for a,b in(('sch','S'),('tch','C'),('tsh','C'),('sh','S'),('tz','Z'),('ts','Z'),('ch','H'),('kh','H'),('ph','F'),('ck','K'),('th','T'),('zh','J'),('w','V'),('v','V'),('p','P'),('f','F'),('b','B'),('c','K'),('k','K'),('q','K'),('h',''),('x','KS'),('z','Z'),('s','s'),('t','T'),('d','D'),('g','G'),('j','J')): w=w.replace(a,b)
    w=re.sub('[aeiouy]','',w); return re.sub(r'(.)\1',r'\1',w)
T=collections.defaultdict(collections.Counter); ex=collections.defaultdict(list)
for i,x in enumerate(P):
    for e,h in ([x['n']]+([x['m']] if x.get('m') else [])):
        if not e or not h: continue
        a=e.replace('-',' ').split(); b=h.replace('-',' ').replace('־',' ').split()
        if len(a)==len(b):
            for u,v in zip(a,b): T[cl(v)][u]+=1; ex[(cl(v),u)].append(i)
out=[]
for h,c in T.items():
    if h not in E: continue
    ks={key(z) for z in E[h]}
    for u,n in c.items():
        if key(u) not in ks: out.append((n,h,u,dict(E[h].most_common(3)),ex[(h,u)][:3],[z for z in ex[(h,u)] if P[z].get('c')][:2]))
out.sort(key=lambda z:-z[0])
print(len(out))
for o in out: print(o[0],o[1],o[2],'|',' '.join(f'{k}{v}' for k,v in o[3].items()),'|',*o[4],'| map' if o[5] else '')
