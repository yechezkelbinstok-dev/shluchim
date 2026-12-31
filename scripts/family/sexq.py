from keep2 import *
G=json.load(open('/home/user/shluchim/web/data/centers.geojson'))
c={0:collections.Counter(),1:collections.Counter()}
for f in G['features']:
    for x in f['properties'].get('centers') or []:
        for p in x.get('personnel') or []:
            t=(p.get('title') or '').lower(); s=1 if t.startswith(('mrs','rebbetzin','ms','miss')) else 0 if t.startswith('rabbi') else None
            h=HF.get(((p.get('firstName') or '').split() or [''])[0]) or ''
            if s is not None and h: c[s][cl(h)]+=1
for i in K:
    w=cl(split(X[i].get('he') or '',X[i]['f'])[0]).split()
    if X[i].get('art') and w: c[X[i]['f']][w[0]]+=1
bad=[]
for i in K:
    if X[i]['mp'] or not X[i].get('he') or i in SPEC: continue
    w=cl(split(X[i]['he'],X[i]['f'])[0]).split()
    if not w: continue
    a,b=c[0][w[0]],c[1][w[0]]; s=X[i]['f']
    if s and a>5*max(b,.3) or not s and b>5*max(a,.3): bad.append((i,'F' if s else 'M',X[i]['he'],X[i].get('art'),'sp',[X[z].get('he') or [MP[m]['k'] for m in X[z]['mp']] for z in SP[i]],'kids',len(kids[i]),'f',X[i]['pf'] and X[tp(X[i]['pf'])].get('he')))
print(len(bad)); print('\n'.join(map(str,bad)))
