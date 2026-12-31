# w.py 'word word' ... : people whose English or Hebrew name holds all the words; one short line each
import json,sys,re
KN=int(__import__('os').environ.get('K','4'))
P=json.load(open('/home/user/shluchim/web/data/family.json'))['p']
n=lambda i:P[i]['n'][0] or '?'
for q in sys.argv[1:]:
    if re.fullmatch(r'#\d+',q): H=[int(q[1:])]
    else:
        ws=q.split(); H=[i for i,p in enumerate(P) if all(any(re.search(r'(?<![\wא-ת])'+re.escape(w.rstrip('~'))+(r'' if w.endswith('~') else r'(?![\wא-ת])'),x) for x in p['n']) for w in ws)]
    print('?',q,len(H))
    for i in H[:int(__import__('os').environ.get('N','14'))]:
        p=P[i]; f=p.get('p') or []; k=[j for j,o in enumerate(P) if i in (o.get('p') or [])] if len(H)<=KN else []
        print(f"  #{i} {p['n'][0]}/{p['n'][1]}"+(f" née {p['m'][0]}" if p.get('m') else '')+f" {p.get('b') or ''}-{p.get('d') or ''}"+(' ART' if p.get('a') else '')+(' MAP' if p.get('c') else '')+' < '+' & '.join(n(x)+(f'#{x}') if x>=0 else '-' for x in f)+' = '+', '.join(f'{n(x)}#{x}' for x in p.get('s',[]) if x<len(P))+(' > '+', '.join(f'{n(x)}#{x}' for x in k) if k else ''))
