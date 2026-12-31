# a l'chaim's hometown against the town where that person's father is on the map (or lived): another man of the name?
import json,re,collections
R='/home/user/shluchim/'; F=json.load(open(R+'web/data/family.json')); P=F['p'];H=F['h'];PL=F['pl']
HT=json.load(open(R+'data/hometowns.json'))['people']; nz=lambda s:re.sub(r'[^a-z]','',(s or '').lower())
at=collections.defaultdict(dict)
for i,p in enumerate(P):
    for c in p.get('c') or []: at[str(c[0])][nz(p['n'][0])]=i
f=lambda i:f"#{i} {P[i]['n'][0]}"+(f" née {P[i]['m'][0]}" if P[i].get('m') else '')
def places(i):
    s=set()
    for c in P[i].get('c') or []:
        h=H.get(str(c[0]))
        if h: s|={h[0],h[2]} if len(h)>2 else {h[0]}
    return s
n=0
for h in HT:
    src=h.get('source','')
    i=None
    for c in h.get('centers') or []:
        i=at[str(c)].get(nz(h['person'])) 
        if i is not None: break
    if i is None: continue
    for q in P[i].get('p') or []:
        if q<0: continue
        s=places(q)
        if P[q].get('l'): s|={'L:'+str(PL[P[q]['l']][0] if isinstance(P[q]['l'],int) else P[q]['l'])}
        if not s: continue
        if any(nz(h['from'])[:5] in nz(x) or nz(x)[:5] in nz(h['from']) for x in s if x): continue
        n+=1; print(f(i),'+',[f(z) for z in P[i].get('s') or []],'@',[H[str(c[0])][0] for c in P[i].get('c') or []][:2],'| from',h['from'],'| parent',f(q),sorted(x for x in s if x)[:5],'|',src[:70])
        break
print(n)
