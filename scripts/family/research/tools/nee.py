# a wife whose maiden name isn't her father's family name; and a man whose family name isn't his father's
import json,re,difflib
F=json.load(open('/home/user/shluchim/web/data/family.json')); P=F['p'];H=F['h']
nz=lambda s:re.sub(r'[^a-z]','',(s or '').lower())
def co(s):
    s=nz(s)
    for a,b in (('sch','sh'),('tch','ch'),('tz','z'),('ts','z'),('cz','ch'),('ck','k'),('kh','ch'),('ph','f'),('w','v'),('y','i'),('ie','i'),('ei','i'),('ai','i'),('ea','i'),('ee','i'),('ou','u'),('oo','u'),('q','k'),('c','k'),('th','t'),('dt','t')): s=s.replace(a,b)
    return re.sub(r'(.)\1','\\1',s)
hc=lambda s:re.sub(r'[אויהע\'"׳״ʼ\s\-]','',(s or '').translate(str.maketrans('ךםןףץ','כמנפצ')))
last=lambda n:n.split()[-1] if n.split() else ''
def same(a,b,c,d):
    x,y=co(a),co(b)
    if not x or not y: return True
    if x[:4]==y[:4] or difflib.SequenceMatcher(None,x,y).ratio()>=.62: return True
    u,v=hc(c),hc(d)
    return bool(u and v and (u==v or difflib.SequenceMatcher(None,u,v).ratio()>=.7))
f=lambda i:f"#{i} {P[i]['n'][0]}/{P[i]['n'][1]}"+(f" née {P[i]['m'][0]}/{P[i]['m'][1]}" if P[i].get('m') else '')+(' ART' if P[i].get('a') else '')+(' MAP' if P[i].get('c') else '')
n=0
for i,p in enumerate(P):
    q=(p.get('p') or [-1])[0]
    if q<0 or not P[q]['n'][0] or P[q].get('x'): continue
    fe,fh=last(P[q]['n'][0]),last(P[q]['n'][1] or '')
    if p.get('x'):
        if not p.get('m'): continue
        a,b=p['m'][0],p['m'][1] if len(p['m'])>1 else ''
        if any(same(x,fe,b,fh) for x in re.split(r'[\s\-]+',a)): continue
        n+=1; print('NEE',f(i),'<',f(q),'=',[P[s]['n'][0] for s in p.get('s') or []])
    elif p.get('c') or not p.get('a'):
        a,b=last(p['n'][0]),last(p['n'][1] or '')
        if len(p['n'][0].split())<2 or same(a,fe,b,fh): continue
        n+=1; print('SON',f(i),'<',f(q),'=',[P[s]['n'][0] for s in p.get('s') or []])
print(n)
