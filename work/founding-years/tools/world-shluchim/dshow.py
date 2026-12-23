# the review list: python3 -I dshow.py SCRATCH FRA,US,CA [use|skip]
import json,sys
D=sys.argv[1]
sel=sys.argv[2].split(','); mode=sys.argv[3] if len(sys.argv)>3 else 'all'
for r in json.load(open(D+'/decide.json')):
    if r['country'] not in sel and 'ALL' not in sel: continue
    if mode!='all' and r['decision']!=mode: continue
    p=r['pick']
    s=f"{p['kind'][:3]} {p['year']} '{p['title'][:42]}' @{(p.get('loc') or '')[:18]} {p['km']}km" if p else ''
    print(f"{r['decision'][:3]} {r['id'][:22]:22} {r['name'][:34]:34} {(r['city'] or '')[:14]:14} {r['conf'][:8]:8} lim={r['lim']} | {s} | {'; '.join(r['flags'])[:150]}")
