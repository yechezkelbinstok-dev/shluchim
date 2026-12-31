import json,sys,glob
seen={}
for f in sys.argv[1:]:
    for r in json.load(open(f)).get('data',{}).get('web',[]): seen.setdefault(r['url'],(r.get('title') or '')[:80]+' | '+(r.get('description') or '')[:130].replace('\n',' '))
for u,t in seen.items(): print(u,'|',t)
