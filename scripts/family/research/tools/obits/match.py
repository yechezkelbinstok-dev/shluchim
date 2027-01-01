# Each obituary against the tree: who on the tree it is, scored by how much of the family agrees.
#   python3 -I match.py PATH/anash-facts.json  ->  PATH/anash-match.json, and a count of how sure each one is.
import json,re,sys,os,collections
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..'))
try: from told import nick
except Exception: nick=lambda s:re.sub(r'[^a-z]','',s.lower())
P=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../../../web/data/family.json'),encoding='utf8'))['p']
R=json.load(open(os.path.join(os.environ.get('S','.'),'anash-facts.json'),encoding='utf8'))
def split(n):
    w=(n or '').split()
    if len(w)<2: return (n or ''),''
    k=2 if len(w)>2 and w[-2].lower() in('ben','bar','bas','hakohen','halevi','ha','de','van','von') else 1
    return ' '.join(w[:-k]),' '.join(w[-k:])
def key(s): return re.sub(r'[^a-z]','',(s or '').lower())
def nk(s):
    try: return nick(s) or key(s)
    except Exception: return key(s)
KIDS=collections.defaultdict(list)
BY=collections.defaultdict(list)
for i,p in enumerate(P):
    en=(p.get('n') or ['',''])[0]
    g,f=split(en)
    if g and f: BY[(nk(g.split()[0]),key(f))].append(i)
    for par in (p.get('p') or []):
        if isinstance(par,int): KIDS[par].append(i)
def fam(i):
    p=P[i]; out=set()
    for c in KIDS.get(i,[]):
        g,f=split((P[c].get('n') or [''])[0]); out.add((nk(g.split()[0]) if g else '',key(f)))
    return out
def sp(i):
    s=P[i].get('s'); 
    return [s] if isinstance(s,int) else (s or [])
OUT=[]
for r in R:
    g,f=split(r.get('who',''))
    cand=BY.get((nk(g.split()[0]) if g else '',key(f)),[])
    kids={(nk(c.split()[0]) if c else '',key(s)) for c,s in ((split(x[0])) for x in r.get('children',[]))}
    kids={(a,b) for a,b in kids if a}
    best=[]
    for i in cand:
        have=fam(i); hit=len(kids&have)
        sc=hit*3
        for j in sp(i):
            sg,sf=split((P[j].get('n') or [''])[0])
            for k in ('wife','husb','late_spouse'):
                if r.get(k) and nk(split(r[k][0])[0].split()[0] if split(r[k][0])[0] else '')==nk(sg.split()[0] if sg else ''): sc+=2
        best.append((sc,hit,i))
    best.sort(reverse=True)
    o={'u':r['u'],'who':r.get('who'),'kids':len(r.get('children',[])),'cand':len(cand)}
    if best:
        o['best']=best[0][2]; o['score']=best[0][0]; o['hit']=best[0][1]
        o['name']=(P[best[0][2]].get('n') or [''])[0]
        o['tie']=sum(1 for s,h,i in best if s==best[0][0])
    OUT.append(o)
json.dump(OUT,open(os.path.join(os.environ.get('S','.'),'anash-match.json'),'w'),ensure_ascii=False,indent=0)
c=collections.Counter()
for o in OUT:
    if not o.get('cand'): c['nobody of that name on the tree']+=1
    elif o.get('hit',0)>=2 and o.get('tie',1)==1: c['sure: two or more children agree']+=1
    elif o.get('hit',0)==1 and o.get('tie',1)==1: c['one child agrees']+=1
    elif o.get('score',0)>=2: c['only the husband or wife agrees']+=1
    else: c['name on the tree, nothing else agrees']+=1
for k,v in c.most_common(): print(f'{v:5d}  {k}')
