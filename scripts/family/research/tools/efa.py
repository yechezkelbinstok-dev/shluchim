# the posts that name the fathers against the parents on the tree
import json,re,collections,difflib
F=json.load(open('/home/user/shluchim/web/data/family.json')); P=F['p'];H=F['h']
src=open('sib.py').read(); nz=lambda s:re.sub(r'[^a-z]','',(s or '').lower()); CAL={}
G=[g for g in re.search(r'for g in "(.*?)"\.split',src)[1].split(';')]+[l for l in "mendy menachem|chana chani chanie channah hannah chanale|mushka mushky mushkie mussie mussi moussia musya musia muka mussy|sarah sara surie sorah sarale|rivka rivky rivkah rivkie|chaya chaye|devorah dvora dvorah devora dvorie|esther esti esty ester estee|rochel racheli rachel ruchie rochie rochi rochele|nechama dina nechomie|shterna sterna shterni shternie sterny|leah leiah lea|bracha brocha brochie|miriam miri mirel mimi|batsheva basya batya bassie|zelda zeldie zeldi|feiga faigy faige feige faigie|perel perla|shaina sheina shayna shaindy shaindel|menucha nucha|tzivia tzivi|gittel gitty gittie".split('|')]
for g in G:
    w=g.split()
    for q in w: CAL.setdefault(nz(q),w[0])
exec("def co(s):"+open('nee.py').read().split("def co(s):")[1].split("hc=lambda")[0])
def giv(n,drop=True):
    w=[x for x in re.split(r'[\s\-]+',re.sub(r'\([^)]*\)','',n)) if nz(x)]
    if drop: w=w[:-1]
    return {CAL.get(nz(x),nz(x)) for x in w}
last=lambda n:n.split()[-1] if n.split() else ''
sm=lambda a,b:(lambda x,y:bool(x and y and (x[:4]==y[:4] or difflib.SequenceMatcher(None,x,y).ratio()>=.75)))(co(a),co(b))
idx=collections.defaultdict(list)
for i,p in enumerate(P):
    if p.get('x') or not p.get('s'): continue
    idx[co(last(p['n'][0]))[:3]].append(i)
E_=json.load(open('/home/user/shluchim/data/mazal.json'))['e']
f=lambda i:f"#{i} {P[i]['n'][0]}"+(f" née {P[i]['m'][0]}" if P[i].get('m') else '')+(' MAP' if P[i].get('c') else '')
clean=lambda s:re.sub(r"\b(R'|Rabbi|Reb|ben|bas|obm|a\"h|z\"l)\b",' ',s or '')
n=bad=0; seen=set()
for e in E_:
    if not(e.get('gf') or e.get('kf')): continue
    g,k=e['g'],e['k']; A,B=giv(g[0],0),giv(k[0],0)
    for i in idx[co(last(g[1]))[:3]]:
        if not sm(last(P[i]['n'][0]),last(g[1])) or not A&giv(P[i]['n'][0]): continue
        for w in P[i]['s']:
            if not B&giv(P[w]['n'][0]): continue
            m=(P[w].get('m') or [''])[0]
            pw=(P[w].get('p') or [-1])[0]; pi=(P[i].get('p') or [-1])[0]
            fl=last(P[pw]['n'][0]) if pw>=0 else ''
            if m and not sm(m,last(k[1])) and not(fl and sm(fl,last(k[1]))): continue
            if not m and not fl: continue
            n+=1; r=[]
            for q,who,x in ((pi,e.get('gf'),'his'),(pw,e.get('kf'),'her')):
                if q<0 or not who or not P[q]['n'][0] or P[q].get('x'): continue
                W=giv(clean(who),0); T=giv(P[q]['n'][0]); 
                if W and T and not W&T and not any(nz(a)[:3]==nz(b)[:3] for a in W for b in T): r.append(f"{x} father: post {who} / tree {f(q)}")
            if r and (i,w) not in seen: seen.add((i,w)); bad+=1; print(e['d'],g[0],g[1],g[2],'+',k[0],k[1],k[2],'|',f(i),'+',f(w),'|',' ; '.join(r))
print(n,bad)
