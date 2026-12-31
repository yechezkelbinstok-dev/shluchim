# two children of the same father (or mother) with one name, or one name inside the other
import json,re,collections
exec(open('sib.py').read().split("fa=[i for i")[0].split('\n',2)[2].replace('from towns import *','')) if False else None
P=json.load(open('/home/user/shluchim/web/data/family.json'))['p']
src=open('sib.py').read(); nz=lambda s:re.sub(r'[^a-z]','',s.lower()); re_=re
CAL={}
for g in re.search(r'for g in "(.*?)"\.split',src)[1].split(';'):
    w=g.split()
    for q in w: CAL[nz(q)]=w[0]
G=[l.split() for l in "mendy menachem|chana chani chanie channah hannah|mushka mushky mussie mussi moussia musya musia|sarah sara surie sorah|rivka rivky rivkah|chaya chaye|devorah dvora dvorah devora|esther esti esty ester|rochel racheli rachel ruchie|nechama dina|shterna sterna shterni shternie|leah leiah lea|bracha brocha|miriam miri mirel|batsheva basya batya|zelda zeldie|feiga faigy faige feige|perel perla|shaina sheina shayna".replace('|','\n').split('\n')]
for w in G:
    for q in w: CAL.setdefault(nz(q),w[0])
def giv(i):
    n=P[i]['n'][0]; w=re.split(r'[\s\-]+',re.sub(r'\([^)]*\)','',n)); return [CAL.get(nz(x),nz(x)) for x in w[:-1] if nz(x)]
hv=lambda i:[x for x in re.sub(r'[^א-ת\s]','',P[i]['n'][1] or '').split()[:-1]]
C=collections.defaultdict(list)
for i,p in enumerate(P):
    f=[q for q in p.get('p') or [] if q>=0]
    for q in f: C[q].append(i)
seen=set(); d=lambda i:f"#{i} {P[i]['n'][0]}"+(f" née {P[i]['m'][0]}" if P[i].get('m') else '')+f" {P[i].get('b') or ''}-{P[i].get('d') or ''}"+(' ART' if P[i].get('a') else '')+(' MAP' if P[i].get('c') else '')+' ='+','.join((P[s]['n'][0] or '?') for s in P[i].get('s') or [])
for q,k in C.items():
    for a in range(len(k)):
        for b in range(a+1,len(k)):
            i,j=k[a],k[b]
            if (i,j) in seen or bool(P[i].get('x'))!=bool(P[j].get('x')): continue
            x,y=giv(i),giv(j); u,v=hv(i),hv(j)
            if not x or not y: continue
            s=set(x)<=set(y) or set(y)<=set(x) or (u and v and (set(u)<=set(v) or set(v)<=set(u)))
            if not s: continue
            seen.add((i,j))
            S1,S2=P[i].get('s') or [],P[j].get('s') or []
            both='both-married' if [s for s in S1 if P[s]['n'][0]] and [s for s in S2 if P[s]['n'][0]] else 'ONE'
            print(both,'|',P[q]['n'][0],f'#{q}','|',d(i),'||',d(j))
