# windows.py PART WORDS...: when a country's name is up, clip by clip (names_plan)
import json,sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas')
p=sys.argv[1]; J=json.load(open(f'/home/user/shetachim/work/video/atlas/names_plan/part{p}.json')); C=J['clips']
T={'1':[('alter_rebbe',0),('mitteler_rebbe',22377),('tzemach_tzedek',27172),('maharash',32348),('rashab',34149),('frierdiker_rebbe',44469)],'2':[('rr1930',0),('poland',15881),('france',22971),('chicago',29372),('paris',32231)]}[p]
at=lambda f: next((f'{n}:{f-o}' for n,o in T[::-1] if f>=o),str(f))
for v in J['lands'].values():
    k=v['name']
    if any(w in k for w in sys.argv[2:]): print(k.replace('\n',' '),v['d'][0][:4],[(at(x[0]),at(x[1])) for x in v['on']])
