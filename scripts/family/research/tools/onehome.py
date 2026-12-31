# one article's sons and daughters must have one father (and one mother, unless told): prints the articles where they don't, in cur.json
import sys,json,pickle,collections
S='/tmp/claude-0/s/483723518809/scratchpad/'
TX=pickle.load(open(S+'w/tx.pkl','rb')); P=json.load(open(S+'w/cur.json'))['p']
def to(i):
    while P[i].get('to') is not None: i=P[i]['to']
    return i
G=collections.defaultdict(lambda:collections.defaultdict(list))
for n,L in TX.items():
    for f in L:
        if f[1] in('son','dau'): G[f[0]][to(n)].append(f)
art={p['a']:i for i,p in enumerate(P) if p.get('a') and p.get('to') is None}
def nm(i):
    if i is None or i<0: return '-'
    p=P[i]; return f"#{i} {p['n'][0] or '?'} [{p['n'][1]}]"
k=0
for a,C in sorted(G.items(),key=lambda t:str(t[0])):
    F=collections.Counter(); M=collections.Counter()
    for c in C:
        f,m=P[c]['p']; f=to(f) if f>=0 else -1; m=to(m) if m>=0 else -1
        F[f]+=1; M[m]+=1
    me=art.get(a); 
    if me is not None: me=to(me)
    w=1 if me is not None and P[me].get('x') else 0
    T=M if w else F
    if len(T)<2 and (me is None or me in T): continue
    k+=1
    print(f"[{a}] {'(a woman) ' if w else ''}{nm(me) if me is not None else ''}: "+' | '.join(f'{nm(t)}×{n}' for t,n in T.most_common()))
    top=T.most_common(1)[0][0] if me is None else me
    for c in C:
        f,m=P[c]['p']; q=m if w else f; q=to(q) if q>=0 else -1
        if q!=top: print('     ',nm(c),P[c].get('b') or '','| f',nm(to(f) if f>=0 else -1),'m',nm(to(m) if m>=0 else -1),'|',C[c][0][1],C[c][0][2],'·',C[c][0][4],'·',(C[c][0][5] or '')[:110])
print(k)
