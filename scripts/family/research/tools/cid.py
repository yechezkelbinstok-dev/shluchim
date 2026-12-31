# cid.py 6659224 ...: who stands on these listings
import json,sys
P=json.load(open('/home/user/shluchim/web/data/family.json')); H=P['h']; P=P['p']
f=lambda i: f"#{i} {P[i]['n'][0]}"+(f" née {P[i]['m'][0]}" if P[i].get('m') else '')
for c in sys.argv[1:]:
    print('==',c,H.get(c,'?')[0])
    for i,x in enumerate(P):
        if any(str(k[0])==c for k in x.get('c') or []): print('  ',f(i),'< '+' & '.join(f(q) for q in x.get('p') or [] if q>=0),'= '+', '.join(f(q) for q in x.get('s') or []),'>',len([1 for y in P if i in (y.get('p') or [])]),'ART' if x.get('a') else '')
