import json,sys
D=json.load(open('/home/user/shluchim/web/data/family.json')); P=D['p']
def nm(i): return (P[i]['n'][0] or '?')+f'#{i}' if 0<=i<len(P) else '-'
for a in sys.argv[1:]:
    i=int(a.lstrip('#')); p=P[i]; q=p.get('p') or [-1,-1]
    k=[j for j in range(len(P)) if i in (P[j].get('p') or [])] if a[0]=='#' else []
    print(f"{i} {p['n'][0]}/{p['n'][1]}"+(f" née {p['m'][0]}" if p.get('m') else '')+f" {p.get('b','')}-{p.get('d','')} < {nm(q[0])} & {nm(q[1])} = {', '.join(nm(s) for s in p.get('s',[]))}"+(' > '+', '.join(nm(j) for j in k[:16]) if k else ''))
