import sys,json,collections
sys.path.insert(0,'/home/user/shluchim/scripts/family')
# the finished tree, to read its own mistakes
import json as J
P=J.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/s/934799549803/scratchpad/mz/final.json'))['p']
from told import nick as k1
import re
D='/tmp/claude-0/s/934799549803/scratchpad/mz/'
def gk(s): return frozenset(z for z in(k1(w) for w in re.split(r'[\s\-]+',s) if len(re.sub('[^A-Za-z]','',w))>1) if z)
from mzl import sur,sk,ok
E=J.load(open(D+'anash.json'))['e']+J.load(open(D+'collive.json'))['e']
def fam(i):
    x=P[i]; k=x.get('k',[1,1])[0]; w=x['n'][0].split(); o=[]
    if k and len(w)>k: o.append(' '.join(w[-k:]))
    if x.get('m'): o.append(x['m'][0])
    return o
def giv(i):
    x=P[i]; k=x.get('k',[1,1])[0]; w=x['n'][0].split(); a=w[:-k] if k and len(w)>k else w; r=[gk(' '.join(a))]
    for c in x.get('c',[]): r.append(gk(' '.join(c[1].split()[:-1])))
    return [z for z in r if z]
BY=collections.defaultdict(list)
for i,x in enumerate(P):
    if x['n'][0] and not x.get('x'):
        for f in fam(i)[:1]: BY[sk(f.split('-')[-1])].append(i)
st=collections.Counter(); bad=[]
for e in E:
    if not e['gf'] and not e['kf']: continue
    y=int(e['d'][:4])+3760
    hits=[]
    for i in BY.get(sk(e['g'].split()[-1].split('-')[-1]),[]):
        if not any(sur(e['g'].split()[-1],f) for f in fam(i)[:1]) or not any(ok(gk(' '.join(e['g'].split()[:-1])),t) for t in giv(i)): continue
        for w in P[i].get('s',[]):
            if giv(w) and any(ok(gk(' '.join(e['k'].split()[:-1])),t) for t in giv(w)):
                q=P[w].get('p',[-1,-1])[0]; fs=fam(w)[1:] if P[w].get('m') else []
                if q>=0: fs+=fam(q)[:1]
                if any(sur(e['k'].split()[-1],f) for f in fs): hits.append((i,w))
    if len(set(hits))!=1: st['couple not there' if not hits else 'two couples']+=1; continue
    i,w=hits[0]
    for z,p,f in(('groom',i,e['gf']),('kallah',w,e['kf'])):
        if not f: continue
        q=P[p].get('p',[-1,-1])[0]
        if q<0 or not giv(q): st[z+': no father on the tree']+=1; bad.append(('NONE',z,P[p]['n'][0],f,e['u'],e['d'])); continue
        g=gk(f.split(' of ')[0]); 
        if any(ok(g,t) or g&t for t in giv(q)): st[z+' agrees']+=1
        else: st[z+' OTHER']+=1; bad.append(('OTHER',z,'#%d'%p,P[p]['n'][0],'tree: #%d'%q,P[q]['n'][0],'post:',f,e['g']+' + '+e['k'],e['gt'] if z=='groom' else e['kt'],e['d']))
print(st)
for b in sorted(bad,key=lambda b:b[0],reverse=True):
    if b[0]=='OTHER': print(*b,sep=' | ')
