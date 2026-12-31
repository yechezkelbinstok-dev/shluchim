# "Descends from" on the profiles: the Rebbeim and tzaddikim each one comes from by an unbroken line on the tree. What's only told (einikel.txt: told of one, true of all his
# children after him), with no line to show for it, is kept in the data and not shown (owner, Dec 31: "kinda dumb if there's no actual continuous link").
import os,collections
HERE=os.path.dirname(os.path.abspath(__file__))
def descends(P):
    """{person: [numbers on the tree]} by the tree's lines, the nearest only (whoever comes from the Tzemach Tzedek isn't told the Alter Rebbe too); {person: [number, or [English, Hebrew]]} only told"""
    A={p['a']:i for i,p in enumerate(P) if p.get('a')}; K=collections.defaultdict(list); bad=[]
    par=lambda i:[q for q in P[i].get('p',[]) if q>=0]
    for i in range(len(P)):
        for q in par(i): K[q].append(i)
    key={}; old=set(); mark=collections.defaultdict(list)   # (mark: who -> what's told of him)
    for ln in open(os.path.join(HERE,'einikel.txt'),encoding='utf8'):
        l=ln.strip()
        if not l or l[0]=='#': continue
        c=[z.strip() for z in l.split('|')]
        if l[0]=='=':
            k=c[0].strip('= '); old|={k} if l[1]=='=' else set(); node=A.get(c[1][1:]) if c[1][0]=='#' else None
            if c[1][0]=='#' and node is None: bad.append(ln.strip())
            key[k]=node if node is not None else c[-2:]; continue
        w=c[0].split('>'); i=A.get(w[0])
        for t in w[1:]:
            if i is None: break
            if t in 'fm': q=[z for z in par(i) if bool(P[z].get('x'))==(t=='m')]
            elif t=='w': q=P[i].get('s',[])
            else: q=[z for z in K[i] if P[z]['n'][1].startswith(t[2:])]
            i=q[0] if len(q)==1 else None
        if i is None: bad.append(ln.strip()); continue
        mark[i]+=c[1].split()
    down=lambda i:reach(K,i)
    def reach(G,i):
        s=set(); q=[i]
        while q:
            for z in G[q.pop()]:
                if z not in s: s.add(z); q.append(z)
        return s
    nodes=[i for i,p in enumerate(P) if p.get('r')]+[v for v in key.values() if isinstance(v,int) and not P[v].get('r')]; reb={i for i in nodes if P[i].get('r')}
    D={v:down(v) for v in nodes}; out={}; say={}; told=collections.defaultdict(set)
    for i,ks in mark.items():
        for j in down(i)|{i}: told[j].update(ks)
    near={v:set(K[v]) for v in nodes}
    order=list(key)
    oldn={key[k] for k in old if isinstance(key[k],int)}; own=lambda i,k:k in mark.get(i,())
    over=lambda v,w:w in D[v] or bool(K[w]) and set(K[w])<=D[v]   # (v is told by telling w: he comes from him, or all his children do)
    for i in range(len(P)):
        if i in reb: continue
        k_=[k for k in order if k in told.get(i,())]; k_=[k for k in k_ if own(i,k) or not any(i in D[v] and k in told.get(v,()) for v in nodes)]   # (the Alter Rebbe's own yichus isn't told of each one who comes from him)
        on={v for v in nodes if i in D[v]}; on={v for v in on if not any(w!=v and over(v,w) and not over(w,v) for w in on)}   # (the nearest)
        l=[v for v in on if i not in near[v]]; new=[v for v in l if v not in oldn]
        l=sorted(new or l,key=lambda v:(v not in reb,-v if v in reb else v))
        if l: out[i]=l[:5]
        l=[key[k] for k in k_ if not(isinstance(key[k],int) and (i in D[key[k]] or i==key[k]))]
        if l: say[i]=l
    return out,say,bad,D
if __name__=='__main__':
    import json; P=json.load(open(HERE+'/../../web/data/family.json'))['p']; o,t,b,D=descends(P)
    for x in(o,t): c=collections.Counter(P[z]['n'][0] if isinstance(z,int) else z[0] for l in x.values() for z in l); print(len(x),c.most_common())
    print('not found:',*b,sep='\n  ')
