# audit.py: what looks wrong in the built tree (web/data/family.json)
import json,re,collections,sys
sys.path.insert(0,'/tmp/claude-0/s/483723518809/scratchpad/tools')
import os
if os.environ.get('NEW'): P=json.load(open('/home/user/shluchim/web/data/family.json'))['p']
else: P=json.load(open('/tmp/claude-0/s/483723518809/scratchpad/w/cur.json')); P=P['p'] if isinstance(P,dict) else P
kids=collections.defaultdict(list)
for i,x in enumerate(P):
    for q in x.get('p') or []:
        if q>=0: kids[q].append(i)
nm=lambda i:(P[i]['n'][0] or '?')+(f'#{i}' if not P[i].get('lb') else '='+P[i]['lb'] if P[i]['lb']!='?' else f'=?{i}')
def giv(i,h=1):
    x=P[i]; n=x['n'][h]; k=x.get('k',[1,1])[h]; w=n.split(); return w[:len(w)-k] if k and len(w)>k else w
sk=lambda w:re.sub('[אהוייעב]','',w) or w
def alike(a,b):
    a,b=giv(a),giv(b)
    if not a or not b: return 0
    if a==b: return 2
    A,B=[sk(w) for w in a],[sk(w) for w in b]
    if A==B: return 2
    s,l=(A,B) if len(A)<=len(B) else (B,A)
    return 1 if all(w in l for w in s) else 0
out=collections.defaultdict(list)
for i,x in enumerate(P):
    s=x.get('s',[])
    f,m=(x.get('p') or [-1,-1])
    # married to a brother or sister, parent, child, grandchild
    for y in s:
        if y>i:
            g=P[y].get('p') or [-1,-1]
            if f>=0 and f==g[0] or m>=0 and m==g[1]: out['married to brother/sister'].append((nm(i),nm(y),nm(f) if f>=0 else ''))
        if y in (f,m): out['married to parent'].append((nm(i),nm(y)))
        if P[y].get('b') and x.get('b') and i<y and abs(P[y]['b']-x['b'])>30 and x['b']>4000: out['couple far apart'].append((nm(i),x['b'],nm(y),P[y]['b']))
    # two wives, two husbands of like names
    for a in range(len(s)):
        for b in range(a+1,len(s)):
            c=alike(s[a],s[b])
            if c: out[('husbands' if x.get('x') else 'wives')+' alike %d'%c].append((nm(i),nm(s[a]),nm(s[b])))
    if len(s)>1 and x.get('x'): out['two husbands'].append((nm(i),*[nm(y) for y in s]))
    if len(s)>2 and not x.get('x'): out['three wives'].append((nm(i),*[nm(y) for y in s]))
    # children alike
    if not x.get('x') or not s:
        k=kids[i]
        for a in range(len(k)):
            for b in range(a+1,len(k)):
                if bool(P[k[a]].get('x'))!=bool(P[k[b]].get('x')): continue
                c=alike(k[a],k[b])
                if c==2: out['children alike'].append((nm(i),nm(k[a]),P[k[a]].get('b'),P[k[a]].get('d'),[nm(z) for z in P[k[a]].get('s',[])],nm(k[b]),P[k[b]].get('b'),P[k[b]].get('d'),[nm(z) for z in P[k[b]].get('s',[])]))
        ys=sorted(P[z]['b'] for z in k if P[z].get('b'))
        if ys and ys[-1]-ys[0]>42 and ys[0]>4000: out['children far apart'].append((nm(i),ys[0],ys[-1]))
    if x.get('x') and x.get('b'):
        for k in kids[i]:
            if P[k].get('b') and not 15<=P[k]['b']-x['b']<=50 and x['b']>3000: out['age of mother'].append((nm(i),x['b'],nm(k),P[k]['b']))
    # a son named as his father (both told alive or long lives overlap)
    if f>=0 and not x.get('x') and alike(i,f)==2: out['named as his father'].append((nm(i),x.get('b'),x.get('d'),nm(f),P[f].get('b'),P[f].get('d')))
    if m>=0 and x.get('x') and alike(i,m)==2: out['named as her mother'].append((nm(i),x.get('b'),x.get('d'),nm(m),P[m].get('b'),P[m].get('d')))
    # grandparents and grandchildren by years
    for q in (f,m):
        if q>=0:
            for r in P[q].get('p') or []:
                if r>=0 and x.get('b') and P[r].get('b') and P[r]['b']>4000 and not 30<=x['b']-P[r]['b']<=125: out['age of grandparent'].append((nm(i),x['b'],nm(q),P[q].get('b'),nm(r),P[r]['b']))
    # brothers in law: husband of my sister of the same name as me? wife named as mother-in-law
    if not x.get('x'):
        for y in s:
            g=P[y].get('p') or [-1,-1]
            if f>=0 and g[0]>=0 and alike(i,g[0])==2: out['named as his father-in-law'].append((nm(i),x.get('b'),nm(g[0]),P[g[0]].get('b'),P[g[0]].get('d')))
if __name__=='__main__':
    lim=int(sys.argv[2]) if len(sys.argv)>2 else 60
    print({k:len(v) for k,v in out.items()})
    for k in (sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1] else []):
        for v in out[k][:lim]: print(k,'|',*v)
