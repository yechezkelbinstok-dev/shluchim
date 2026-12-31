import sys,json,collections,math
F=sys.argv[1]; sys.path.insert(0,'/tmp/claude-0/s/934799549803/scratchpad'); from stubs import *
H=json.load(open(F))['h']
key=lambda i:re.sub('[אהוי]','',' '.join(SG[i][0]))
sn=collections.Counter(key(i) for i in range(len(P)) if SG[i])
gv=[collections.Counter(),collections.Counter()]; ng=[0,0]
for i in range(len(P)):
    if SG[i] and SG[i][1]:
        f=1 if P[i].get('x') else 0; ng[f]+=1
        for t in set(SG[i][1]): gv[f][t]+=1
def pgiv(i,j):
    f=1 if P[i].get('x') else 0; a,b=SG[i][1],SG[j][1]; s=a if len(a)<=len(b) else b
    # (how many people carry a name that would pass for both)
    r=1.0
    for t in set(s):
        c=gv[f][t]
        for q in NICK:
            if t in q: c=max(c,sum(gv[f][u] for u in q)*.6)
        r*=max(c,1)/ng[f]
    if len(set(s))>1: r*=2 # (names that go together)
    return r
def close(i,j):
    # one the other's forebear or descendant, or in one family already
    for a,b in((i,j),(j,i)):
        q=[a]
        for _ in range(4):
            q=[z for y in q for z in par(y)]
            if b in q: return True
            if any(b in (P[z].get('s') or []) for z in q): return True
    return False
def town(i):
    x=P[i]; o=set(H[c[0]][0] for c in x.get('c') or [])
    h=x.get('h')
    for v in (h if isinstance(h,list) else [h] if h else []):
        if isinstance(v,str): o.add(v)
    return o
def near(i):
    o=set(town(i))
    for q in K[i]+(P[i].get('s') or [])+par(i): o|=town(q)
    return o
def d(i): 
    x=P[i]; return f"{n(i)}{'('+x['m'][0]+')' if x.get('m') else ''} {x.get('b') or ''}{'-'+str(x['d']) if x.get('d') else ''} [{','.join(sorted(town(i)))[:40]}]"
def show(i): return f"{d(i)}{' ART' if P[i].get('a') else ''} <{'; '.join(d(q) for q in par(i))} ={'; '.join(d(s)+'<'+'&'.join(n(q) for q in par(s)) for s in P[i].get('s') or [])} >{len(K[i])}: {', '.join(d(k)+'='+','.join(n(s) for s in P[k].get('s') or []) for k in K[i][:9])}"
if __name__=='__main__':
    stub=lambda i:SG[i] and not par(i) and not P[i].get('c') and not P[i].get('a') and K[i] and not(P[i].get('s') and any(par(s) for s in P[i]['s']))
    out=[];seen=set()
    for i in range(len(P)):
        if not stub(i): continue
        c=[]
        for j in BY[re.sub('[אהוי]','',' '.join(SG[i][0]))]:
            if j==i or bool(P[j].get('x'))!=bool(P[i].get('x')) or not ok(SG[i][1],SG[j][1]) or close(i,j): continue
            a,b=G[i],G[j]
            if a[0] and b[0] and abs(a[0]-b[0])>(12 if a[1]+b[1]<2 else 22): continue
            wi=[s for s in P[i].get('s') or [] if P[s]['n'][0]]; wj=[s for s in P[j].get('s') or [] if P[s]['n'][0]]
            if wi and wj and not any(SG[x] and SG[y] and ok(SG[x][1],SG[y][1]) for x in wi for y in wj): continue
            # (two children of one name, each married to another: two families)
            if any(P[k]['n'][1] and P[k]['n'][1].split()[0]==P[l]['n'][1].split()[0] and P[k].get('s') and P[l].get('s') for k in K[i] for l in K[j] if P[l]['n'][1]): bad=1
            else: bad=0
            if P[j].get('d') and P[j]['d']==1: pass
            c.append((j,bad))
        for j,bad in c:
            if (j,i) in seen: continue
            seen.add((i,j))
            e=sn[key(i)]*pgiv(i,j)*.35   # others of that name in that generation one would expect
            both=near(i)&near(j); 
            w=1/(1+e)/max(1,len(c))
            wi=[s for s in P[i].get('s') or [] if P[s]['n'][0]]; wj=[s for s in P[j].get('s') or [] if P[s]['n'][0]]
            if wi and wj: w=min(1,w*1.5+.3)
            if both-{'Brooklyn','Jerusalem',''}: w=min(1,w*1.5+.2)
            if bad: w*=.4
            if G[i][0] and G[j][0]: w*=1.05-abs(G[i][0]-G[j][0])/60
            else: w*=.8
            out.append((round(w,2),i,j,sorted(both)[:3],len(c),round(e,2)))
    out.sort(reverse=True); print(len(out))
    json.dump(out,open('/tmp/claude-0/s/934799549803/scratchpad/st2.json','w'))
    lo,hi=int(sys.argv[2]),int(sys.argv[3])
    for w,i,j,b,m,e in out[lo:hi]: print(w,b or '',f'of {m}',f'e{e}','\n  #%d'%i,show(i)[:330],'\n  #%d'%j,show(j)[:330])
