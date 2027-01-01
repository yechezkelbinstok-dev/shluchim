import json,collections,sys
S=__import__('os').environ.get('FAM','/home/user/shluchim/work/family')+'/'; W='/home/user/shluchim/'
A=json.load(open(S+'apply.json')); M=json.load(open(S+'match.json')); MP=M['mp']
gp=W+'web/data/centers.geojson'; raw=open(gp).read(); G=json.loads(raw); at={c['id']:c for f in G['features'] for c in f['properties']['centers']}
fp=W+'data/fathers.json'; D=json.load(open(fp)); mp=W+'data/maiden-names.json'; N=json.load(open(mp)); hp=W+'data/hometowns.json'; T=json.load(open(hp))
key=lambda p:f"{(p.get('firstName') or '').strip()} {(p.get('lastName') or '').strip()}".strip()
def P(c,k): return next((p for p in at[c]['personnel'] if key(p)==k),None)
nf=nn=0
have={(c,x['person']) for x in D['people'] for c in x['centers']}
BLOCK={('Chaia Mushka Darchi','6166667'),('Chanah Deitsch','150725'),('Dovid Feldman','117885'),('Yisrael Kapeluschnik','118219'),('Yehoshua Greenberg','extra-us-williamsville-jdc'),('Yosef Yitzchok Mishulovin','6294855')}
for i,r,F in A['out']:
    if (r['person'],r['centers'][0]) in BLOCK: print('blocked',r['person']); continue
    r=dict(r); r['centers']=[c for c in r['centers'] if (c,r['person']) not in have and not P(c,r['person']).get('father')]
    if not r['centers']: continue
    # his own house isn't "his parents' house" (a father and son at one center: it is, all the same)
    D['people'].append(r); nf+=1
    for c in r['centers']:
        p=P(c,r['person']); p['father']=r['father']; p['fatherHe']=r['fatherHe']
        if r.get('fatherCenter'): p['parentsAt']=r['fatherCenter']
src={i:r['source'] for i,r,F in A['out']}
fsrc={(c,x['person']):x['source'] for x in D['people'] for c in x['centers']}
for i,F,b,name in A['nees']:
    m=MP[i]; h=MP[m['sp']]['k'] if m['sp'] is not None else None
    if not h: continue
    cs=[c for c in m['ls'] if (m['k'],c) not in BLOCK and not P(c,m['k']).get('nee') and P(c,h)]
    if not cs: continue
    s=src.get(i) or next((fsrc[(c,m['k'])] for c in m['ls'] if (c,m['k']) in fsrc),None)
    if not s: continue
    nee=name.split()[-1]
    if name.split()[-2:-1]==['Ben']: nee='Ben '+nee
    he=b.replace("'",'׳').replace('"','״')
    N['wives'].append({'city':at[cs[0]].get('city'),'husband':h,'wife':m['k'],'nee':nee,'neeHe':he,'centers':cs,'source':s}); nn+=1
    for c in cs: p=P(c,m['k']); p['nee']=nee; p['neeHe']=he
print('fathers added',nf,'née added',nn)
if '--write' in sys.argv:
    open(gp,'w').write(json.dumps(G,ensure_ascii=False,separators=(',',':')))
    for q,d in((fp,D),(mp,N),(hp,T)):
        old=open(q).read(); s=json.dumps(d,ensure_ascii=False,indent=1); open(q,'w').write(s+('\n' if old.endswith('\n') else ''))
