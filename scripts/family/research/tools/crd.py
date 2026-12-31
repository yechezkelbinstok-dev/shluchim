import json,sys,re
F='/home/user/shluchim/work/family/'; D='/home/user/shluchim/web/data/'
P=json.load(open(D+'family.json')); H=P['h']; P=P['p']; C=json.load(open(F+'cards.json')); lo,hi=map(float,sys.argv[1:3])
Q={}
def pf(i):
    k=i%128
    if k not in Q: Q[k]=json.load(open(D+f'people/{k}.json'))
    return Q[k].get(str(i),{})
seen={}
for p,i,j in C: seen.setdefault(j,[]).append(i)
for p,i,j in C:
    if not lo<=p<hi: continue
    x=P[i]; t='/'.join(dict.fromkeys(H[str(c[0])][0] for c in x['c'] if str(c[0]) in H)); q=pf(j); w=x.get('s') or []
    s=q.get('s'); s=s[0] if isinstance(s,list) else s; l=q.get('l'); 
    w2=[P[v]['n'][0] or '?' for v in P[j].get('s') or []]
    if hi<2 and not (l or s or len(seen[j])>1 or w2) and len(sys.argv)<4: continue
    print(f"{p:.2f} #{i} {x['n'][0]} [{t}] + {P[w[0]]['n'][0] if w else ''} -> #{j} {P[j]['n'][0]} < {'/'.join(P[v]['n'][0] for v in P[j]['p'] if v>=0)} | {json.dumps(l,ensure_ascii=False) if l else ''} | {str(s)[:110] if s else ''}{' | WIFE '+','.join(w2) if w2 else ''}{' | ALSO '+str([v for v in seen[j] if v!=i]) if len(seen[j])>1 else ''}")
