# Looks over the finished tree (web/data/family.json) for the mistakes found by hand on Dec 31, and prints what to read. It changes nothing.
#   python3 -s scripts/family/audit.py            all of it
#   python3 -s scripts/family/audit.py kids       one part
# kids:   two children of one father with one name (a nickname and the name, "Leibel" and "Chaim Leib")
# pairs:  brothers whose wives, or sisters whose husbands, look like one person ("Yossele and Miryam Brayna", "Yosef Yitzchok and Miriam Bryna")
# nee:    a wife whose maiden name isn't her father's (she was given another couple's parents)
# posts:  the l'chaims that name both fathers, against the parents on the tree: the share that's wrong is the nearest thing to a measure
# marriages: a man and his mother's or father's sister, a sister, a descendant, his brother's or son's wife, or two sisters: one of them is joined to
#         the wrong people (two sisters can be, one after the other had passed away: read it)
# Most of what "kids" and "pairs" print is two people (Aharon and Aryeh, two brothers who each married a Chaya): read the father's article before joining.
import json,re,sys,os,collections,difflib
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../'); P=json.load(open(R+'web/data/family.json'))['p']
nz=lambda s:re.sub(r'[^a-z]','',(s or '').lower())
SAME="""mendy mendi mendel menachem|avremel avremi avrumi avrohom avraham abraham|berel berl ber dovber dov sholomber|yossi yossel yosel yossele yosef yaisef joseph yoseph yossef yoisef|shimon shimi
itche itchke yitzi itzik yitzchok yitzchak yitzhak|zalmen zalmy zalmi zalman shneur schneur shnuer shneor|shmulik shmuly shmuel shmuli shmuley shumi|moishe moishy moshe moise|leibel leibl leib yehuda yudi
hershel hershl hirsh tzvi zvi hirshel heshy|srulik sruli yisroel yisrael israel|yanky yankel yaakov yakov yaacov|motti motty mordy mottel mordechai mordchai|shloime shloimy shlomo shloimie|laizer lazer leizer eliezer elazar
dovi dovid david duvid dudi|velvel wolf zev zeev zevi|shua yehoshua shea|shaya yeshaya|pinny pinchas pinchos|benny binyomin benjamin binyamin|bentzi bentzion|zushe zusha zushi zussy|nosson noson nussi|eli eliyahu|aron aharon aaron ari arye aryeh
levi levik|meir mayer|refoel rafi raphael|nochum nachum|michoel michael micki michel|efraim ephraim|gabi gavriel gavi|chezky yechezkel
chana chani chanie channah hannah chanale|mushka mushky mushkie mussie mussi moussia musya musia muka mussy mouchka|sarah sara surie sorah sarale|rivka rivky rivkah rivkie|chaya chaye haya|devorah dvora dvorah devora dvorie|esther esti esty ester estee
rochel racheli rachel ruchie rochie rochi rochele|nechama nechomie dina|shterna sterna shterni shternie sterny|leah leiah lea|bracha brocha brochie|miriam miri mirel mimi miryam|bryna breina brayna|batsheva basya batya bassie|zelda zeldie zeldi
feiga faigy faige feige faigie|perel perla|shaina sheina shayna shaindy shaindel|tzivia tzivi|gittel gitty gittie|yocheved chevi chevy""".replace('\n','|').split('|')
CAL={}
for g in SAME:
    w=g.split()
    for q in w: CAL.setdefault(q,w[0])
def giv(n,whole=0):
    w=[x for x in re.split(r'[\s\-]+',re.sub(r'\([^)]*\)','',n or '')) if nz(x)]
    return {CAL.get(nz(x),nz(x)) for x in (w if whole else w[:-1])}
def co(s):
    """a family name less its spelling"""
    s=nz(s)
    for a,b in (('sch','sh'),('tch','ch'),('tz','z'),('ts','z'),('cz','ch'),('ck','k'),('kh','ch'),('ph','f'),('w','v'),('y','i'),('ie','i'),('ei','i'),('ai','i'),('ea','i'),('ee','i'),('ou','u'),('oo','u'),('q','k'),('c','k'),('th','t'),('dt','t')): s=s.replace(a,b)
    return re.sub(r'(.)\1',r'\1',s)
hc=lambda s:re.sub(r'[אויהע\'"׳״ʼ\s\-]','',(s or '').translate(str.maketrans('ךםןףץ','כמנפצ')))
last=lambda n:(n or '').split()[-1] if (n or '').split() else ''
def sm(a,b,k=.75):
    x,y=co(a),co(b); return bool(x and y and (x[:4]==y[:4] or difflib.SequenceMatcher(None,x,y).ratio()>=k))
par=lambda i,q=0:(P[i].get('p') or [-1,-1])[q]
sps=lambda i:P[i].get('s') or []
nee=lambda i:(P[i].get('m') or [''])[0]
f=lambda i:f"#{i} {P[i]['n'][0] or '?'}"+(f" née {nee(i)}" if nee(i) else '')+(' [article]' if P[i].get('a') else '')+(' [map]' if P[i].get('c') else '')
KID=collections.defaultdict(set)
for i in range(len(P)):
    for q in P[i].get('p') or []:
        if q>=0: KID[q].add(i)
def two():
    seen=set()
    for q,k in KID.items():
        k=sorted(k)
        for a in range(len(k)):
            for b in range(a+1,len(k)):
                i,j=k[a],k[b]
                if (i,j) in seen or bool(P[i].get('x'))!=bool(P[j].get('x')): continue
                seen.add((i,j)); yield q,i,j
def kids():
    for q,i,j in two():
        x,y=giv(P[i]['n'][0]),giv(P[j]['n'][0])
        if x and y and (x<=y or y<=x): print('KIDS',f(q),'|',f(i),'+',[f(s) for s in sps(i)],'||',f(j),'+',[f(s) for s in sps(j)])
def pairs():
    for q,i,j in two():
        for s in sps(i):
            for t in sps(j):
                if s==t: continue
                a,b=giv(P[s]['n'][0]),giv(P[t]['n'][0]); g,h=giv(P[i]['n'][0]),giv(P[j]['n'][0])
                if P[i].get('x'): hit=sm(last(P[s]['n'][0]),last(P[t]['n'][0])) and (a&b or not g or not h) and not(g and h and not g&h and not a&b)
                else: hit=bool(a&b) and (not nee(s) or not nee(t) or sm(nee(s),nee(t))) and bool(g&h or not g or not h)
                if hit: print('PAIR',f(q),'|',f(i),'+',f(s),'||',f(j),'+',f(t))
def maiden():
    for i in range(len(P)):
        q=par(i)
        if q<0 or not P[i].get('x') or not nee(i) or P[q].get('x') or len(P[q]['n'][0].split())<2 or 'Rebbe' in P[q]['n'][0]: continue
        h=P[i]['m'][1] if len(P[i]['m'])>1 else ''; u,v=hc(h),hc(last(P[q]['n'][1]))
        if any(sm(x,last(P[q]['n'][0]),.62) for x in re.split(r'[\s\-]+',nee(i))) or u and v and difflib.SequenceMatcher(None,u,v).ratio()>=.7: continue
        print('NEE',f(i),'<',f(q),'=',[f(s) for s in sps(i)])
def posts():
    ix=collections.defaultdict(list)
    for i in range(len(P)):
        if not P[i].get('x') and sps(i): ix[co(last(P[i]['n'][0]))[:3]].append(i)
    cl=lambda s:re.sub(r"\b(R'|Rabbi|Reb|ben|bas|obm|a\"h|z\"l)\b",' ',s or ''); n=bad=0; seen=set()
    for e in json.load(open(R+'data/mazal.json'))['e']:
        if not(e.get('gf') or e.get('kf')): continue
        g,k=e['g'],e['k']; A,B=giv(g[0],1),giv(k[0],1)
        for i in ix[co(last(g[1]))[:3]]:
            if not sm(last(P[i]['n'][0]),last(g[1])) or not A&giv(P[i]['n'][0]): continue
            for w in sps(i):
                fw=last(P[par(w)]['n'][0]) if par(w)>=0 else ''
                if not B&giv(P[w]['n'][0]) or not nee(w) and not fw or nee(w) and not sm(nee(w),last(k[1])) and not(fw and sm(fw,last(k[1]))): continue
                n+=1; r=[]
                for q,who,x in ((par(i),e.get('gf'),'his'),(par(w),e.get('kf'),'her')):
                    if q<0 or not who or not P[q]['n'][0] or P[q].get('x'): continue
                    W,T=giv(cl(who),1),giv(P[q]['n'][0])
                    if W and T and not W&T and not any(a[:3]==b[:3] for a in W for b in T): r.append(f'{x} father: {who}, on the tree {f(q)}')
                if r and (i,w) not in seen: seen.add((i,w)); bad+=1; print('POST',e['d'],*g,'+',*k,'|',f(i),'+',f(w),'|','; '.join(r))
    print('POSTS',n,'couples compared,',bad,'to read')
def marriages():
    par=lambda i:[x for x in P[i].get('p') or [] if x>=0]; K=collections.defaultdict(set); W=collections.defaultdict(set)
    for i,p in enumerate(P):
        q=par(i); W[i]|=set(p.get('s') or [])
        for x in q: K[x].add(i)
        if len(q)==2: W[q[0]].add(q[1]); W[q[1]].add(q[0])
    sib=lambda i:{k for x in par(i) for k in K[x]}-{i}; n=0
    def far(i,go):
        o,c=set(),[i]
        for _ in range(4): c=[y for x in c for y in go(x)]; o|=set(c)
        return o
    for i,p in enumerate(P):
        if p.get('x'): continue
        ups,dn=far(i,par),far(i,lambda x:K[x]); au={s for x in par(i) for s in sib(x)}; of=lambda w,l:any(w in W[s] for s in l if not P[s].get('x')); r=[]
        for w in sorted(W[i]):
            t='his forebear' if w in ups else 'his descendant' if w in dn else 'his sister' if w in sib(i) else 'his aunt' if w in au else "his brother's wife" if of(w,sib(i)) else "his uncle's wife" if of(w,au) else "his son's wife" if of(w,dn) else "his father's wife" if of(w,ups) else ''
            if t: r.append(f'{f(w)}: {t}')
            r+=[f'{f(w)} and {f(o)}: two sisters' for o in W[i] if o>w and o in sib(w)]
        for t in r: n+=1; print('MARRIAGE',f(i),'|',t)
    print('MARRIAGES',n,'to read')
if __name__=='__main__':
    D=dict(kids=kids,pairs=pairs,nee=maiden,posts=posts,marriages=marriages)
    for a in sys.argv[1:] or D: D[a]()
