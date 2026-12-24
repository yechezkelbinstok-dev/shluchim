import json,re,sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import countries as co
nm=lambda t: re.sub(r'\s+',' ',t)
N=co.NAMES
for i,a in enumerate(N):
    for j,b in enumerate(N):
        if i!=j and nm(a[2])==nm(b[2]) and a[1]==b[0] and a[3:5]!=b[3:5]: print(a[:7],'->',b[:7])
for p in (1,2):
    Q=json.load(open(f'names_plan/part{p}.json')); V=list(Q['lands'].values())
    for a in V:
        for b in V:
            if a is b or nm(a['name'])!=nm(b['name']): continue
            for x in a['on']:
                for y in b['on']:
                    if abs(x[1]-y[0])<300: c=[c for c,o in Q['clips'].items() if o['from']<=x[1]<o['from']+o['n']]; c=c[0] if c else '?'; print('part',p,nm(a['name']),c,x[1]-Q['clips'].get(c,{'from':0})['from'],'gone,',y[0]-Q['clips'].get(c,{'from':0})['from'],'comes',a['d'],b['d'])
