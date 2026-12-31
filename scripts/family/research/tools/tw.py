# tw.py: teshuros.txt anew from w/t/NN*.txt, fixes.txt from w/t/fix*.txt (with #numbers); then apply all on the snapshot and show what's new; writes w/t/new.json for f.py
import sys,os,json,pickle,re,subprocess
S='/tmp/claude-0/s/483723518809/scratchpad/'; os.environ['FAM']=S+'w/work0'; os.environ['FAMJ']=S+'w/fam0.json'
sys.path.insert(0,'/home/user/shluchim/scripts/family'); import teshuros as T
P=json.load(open(S+'w/fam0.json'))['p']; IDS=json.load(open(S+'w/work0/ids.json')); 
import glob
LS={}; bad=0
for dst,g in((T.FILES[0],'w/t/[0-9]*.txt'),(T.FILES[1],'w/t/fix*.txt')):
    open(dst,'w').close()
    for a in sorted(glob.glob(S+g)):
        r,e=T.add(a,out=dst,LS=LS)
        if e: print(os.path.basename(a),len(r),'lines NOT WRITTEN'); bad=1
X,up,MP=pickle.load(open(S+'w/work0/tsh.pkl','rb')); n0=len(X)
t=T.apply(X,up,MP); num={v:k for k,v in enumerate(IDS)}
print(dict(t.c))
for b in t.bad: print('!!',*b,sep=' | ')
lab={}
for k,v in t.L.items():
    if v is not None: lab.setdefault(t.tp(v),k)
def nm(i):
    i=t.tp(i); x=X[i]; r=num.get(i); g=x.get('own') or (P[r]['n'] if r is not None else ((x.get('he') or (MP[x['mp'][0]]['k'] if x['mp'] else '?')),)*2); y=f" {x.get('b') or ''}–{x.get('d') or ''}" if x.get('b') or x.get('d') else ''
    return (f'#{r}' if r is not None else f"={lab.get(i,'?')}")+' '+(g[0] or '('+('w' if x['f'] else 'm')+')')+y
new=[]
for i in range(n0,len(X)):
    if t.tp(i)!=i: continue
    x=X[i]; f,m=t.par(i,'pf'),t.par(i,'pm'); o=x.get('own') or ('',''); q=dict(l=lab.get(i,'?'),n=list(o),m=list(x['née2']) if x.get('née2') else None,x=x['f'],b=x.get('b'),d=x.get('d'),f=nm(f) if f is not None else '-',o=nm(m) if m is not None else '-',s=[nm(y) for y in t.sps(i)],k=[nm(y) for y in t.kids(i)],t=x.get('tsh')); new.append(q)
json.dump(new,open(S+'w/t/new.json','w'),ensure_ascii=False)
# the tree as it stands now, in fam0's numbers (the new ones after them, "l": label), for f.py and pairs.py
cur=[]; ix={}
for r,i in enumerate(IDS):
    j=t.tp(i); ix.setdefault(j,num.get(j,r)) if num.get(j) is not None else ix.setdefault(j,r)
nw=[i for i in range(len(X)) if t.tp(i)==i and i not in ix and (i>=n0 or X[i].get('own')) and not X[i].get('gone')]
for k,i in enumerate(nw): ix[i]=len(IDS)+k
def rec(r,i):
    x=X[i]; o=dict(P[r]) if r<len(P) else {}; g=x.get('own')
    if g: o['n']=[g[0],g[1]]
    if 'n' not in o: h=x.get('he') or ''; o['n']=[h,h]
    if x.get('née2'): o['m']=list(x['née2'])
    o['x']=1 if x['f'] else 0
    if not o['x']: o.pop('x')
    for q in 'bd':
        o.pop(q,None)
        if x.get(q): o[q]=x[q]
    f,m=t.par(i,'pf'),t.par(i,'pm'); o['p']=[ix.get(f,-1) if f is not None else -1,ix.get(m,-1) if m is not None else -1]; o['s']=[ix[y] for y in t.sps(i) if y in ix]
    if x.get('sur'): o['k']=[len(x['sur'][0].split()),len(x['sur'][1].split())]
    elif g and x.get('whole'): o['k']=[0,0]
    if not x.get('art'): o.pop('a',None)
    else: o['a']=x['art']
    if r>=len(P): o['lb']=lab.get(i,'?')
    if x.get('nofill'): o['nf']=1
    return o
for r,i in enumerate(IDS):
    j=t.tp(i); q=ix[j]
    if q!=r: cur.append({'n':['',''],'to':q,'p':[-1,-1],'s':[]})
    elif X[j].get('gone'): cur.append({'n':['',''],'to':-1,'p':[-1,-1],'s':[]})
    else: cur.append(rec(r,j))
for k,i in enumerate(nw): cur.append(rec(len(IDS)+k,i))
# (as keep2.py: a man's one wife is the mother of his children, and the reverse)
for o in cur:
    if o.get('to') is not None or o.get('nf'): continue
    f,m=o['p']
    if f>=0 and m<0 and len(cur[f]['s'])==1: o['p'][1]=cur[f]['s'][0]
    elif m>=0 and f<0 and len(cur[m]['s'])==1: o['p'][0]=cur[m]['s'][0]
for o in cur: o.pop('nf',None)
json.dump({'p':cur,'h':json.load(open(S+'w/fam0.json'))['h']},open(S+'w/cur.json','w'),ensure_ascii=False)
ff=next((a[2:] for a in sys.argv if a.startswith('-f')),None)   # (-f04: the new people of w/t/04.txt)
if ff:
    ks=set()
    for a in glob.glob(S+f'w/t/{ff}*.txt'): ks|={l[2:].split('|')[0].strip() for l in open(a,encoding='utf8') if l.startswith('==')}
    new=[q for q in new if q['t'] in ks]
last=int(next((a[2:] for a in sys.argv if a.startswith('-l')),len(new)))
for q in new[len(new)-last:]: print(f"={q['l']} {q['n'][0]} / {q['n'][1]}{' née '+q['m'][0] if q['m'] else ''} {q['b'] or ''}–{q['d'] or ''} | f {q['f']} m {q['o']} | s {', '.join(q['s'])} | k {', '.join(q['k'])}")
print(len(new),'new in all')
if '-dbg' in sys.argv:
    for z in sys.argv[sys.argv.index('-dbg')+1:]:
        v=t.L.get(z); print(z,v,t.tp(v) if v is not None else None,len(X),n0,X[t.tp(v)] if v is not None else '')
