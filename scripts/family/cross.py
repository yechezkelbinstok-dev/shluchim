# every line of Chabadpedia's Hebrew family lists beside the same line of the English one: does the tree have the same person,
# the same relation, the same husband or wife? Writes work/family/cross.json: {tree number: [[English name, English spouse, relation, article, line], ...]}
import json,re,os,sys,pickle,collections,difflib
FAM=os.environ.get('FAM','/home/user/shluchim/work/family')+'/'
nq=lambda s:s.replace('״','"').replace('׳',"'").replace('’',"'").replace('‘',"'")
B=json.load(open(FAM+'box.json')); F=json.load(open(FAM+'facts.json'))['facts']; FN={int(k):v for k,v in json.load(open(FAM+'fn.json')).items()}; O=json.load(open(FAM+'graph2.json'))
EL=re.compile(r'\[\[([^\]|]+)(?:\|([^\]]*))?\]\]')
def es(w):
    w=w.lower(); w=re.sub('tsch|tch|tz|ts|sch|sh|zh','s',w); w=re.sub('ck|kh|ch|q|c|x|k','k',w); w=w.replace('ph','p').replace('f','p').replace('v','b').replace('w','b').replace('j','g').replace('z','s').replace('d','t')
    return re.sub(r'(.)\1+',r'\1',re.sub(r"[^bgtkslmnprx]",'',w))
HC=str.maketrans({'ב':'b','ו':'','ג':'g','ד':'t','ט':'t','ת':'t','ק':'k','כ':'k','ך':'k','ח':'k','ס':'s','ש':'s','ז':'s','צ':'s','ץ':'s','פ':'p','ף':'p','ל':'l','מ':'m','ם':'m','נ':'n','ן':'n','ר':'r','א':'','ה':'','ע':'','י':'',"'":'','"':'','-':'',' ':''})
hs=lambda w:re.sub(r'(.)\1+',r'\1',nq(w).replace('וו','ב').replace('דזש','ג').replace("ג'",'ג').replace('טש','ס').replace("צ'",'ס').translate(HC))
REL=[('sil','sons?-in-law'),('dil','daughters?-in-law'),('gch','(?:great-? ?)*(?:grand|step)?(?:grandson|granddaughter|grandchild|grandchildren)s?(?:-in-law)?'),('bil','brothers?-in-law'),('gis','sisters?-in-law'),('fil','fathers?-in-law'),('mil','mother-in-law'),
 ('son','(?:step)?sons?'),('dau','(?:step)?daughters?'),('bro','(?:half-?)?brothers?'),('sis','(?:half-?)?sisters?'),('fat','(?:step)?father'),('mot','(?:step)?mother'),('wif','(?:first |second |third )?wife'),('hus','husband'),('oth','uncle|aunt|nephew|niece|cousin|grandfather|grandmother|mechutan')]
RX=re.compile(r"^(?:(?:His|Her|Their|The|A)\s+)?(?:(?:eldest|oldest|youngest|only|elder|older|younger|firstborn|first|second|third|adopted|twin|late|middle|little|infant|baby)\s+)*(?:"+'|'.join(f'(?P<{k}>{v})' for k,v in REL)+r")\b(?:\s+(?:from|by|of) (?:his|her) (?:first|second|third) (?:marriage|wife|husband))?\s*[,:\-–—.]*\s*",re.I)
TT=r"(?:(?:the|HaRav|Chief|HaRabbanit|Chassid|Shliach|shliach|mashpia|Mashpia|tamim|Tamim|HaTamim|HaChassid|child|baby|infant|bachur|young|askan|late|Chazzan|chazzan|Admor)\s+)*(?:(?:Rabbi|R['’]|Rabbanit|Rebbetzin|Rebbetzen|Mrs\.?|Ms\.?|Miss|Mr\.?|Dr\.?|Prof\.?|Professor|Reb|Rav|Morah|Moreh|Adv\.|HaRav|Attorney|Hatamim|HaTamim|Harav|HaChassid|Chassid|Madam|Lady|Rebbe|Kvod)\s+)*"
MARR=re.compile(r"(?:^|[\s,(\-–—])(?:(?:the\s+)?(?:late\s+)?(?:first |second |third )?(?:wife|widow|husband|spouse|ex-wife)(?: \(of\)| of|,|:| is| was)?(?=\s)|(?:is |was |were )?married(?: to| the)?\b|who (?:was |is )?married(?: to)?|married to|wed(?: to)?\b|marries)(?:\s+(?:in|on|for|a second time|secondly|again|there|first|then|his relative|her relative|his cousin|her cousin|her uncle|his niece|to|with)\b[^A-Z,.;]*(?:[\[(]*\d[^A-Z,;]*)?)*[\s,:]*",re.I)
DAD=re.compile(r"^[^.;\n]{0,60}?\b(?:the\s+)?(?:daughter|son)\s+of\s+(?:the\s+)?",re.I)
NEE=re.compile(r"^[^.;\n]{0,25}?\b(?:(?:née|nee|born)\s+(?:the\s+)?|(?:of|from) the (?=[A-Z][\w'\-]+(?: [A-Z][\w'\-]+)? family))([A-Z][\w'\-]+(?: (?!family)[A-Z][\w'\-]+)?)")
END=re.compile(r"\)|\s(?:the )?(?:grand)?(?:daughter|son) of\b|\s-+$|\s-\s|\s–\s|\s—\s|,|\(|;|\.(?=\s|$)|:|\s(?:of|in|from|at|who|passed|was|is|z\"l|zt\"l|a\"h|may|and|a|serves|served|the|lives|died|née|nee|for|with|on|to|one|also|currently|today|murdered|killed|fell|author|shliach|shluchim|married|named|as|by|Hy\"d|HY\"D|zatzal|hy\"d|author|director|rabbi|mashpia|Shliach|Shluchim|Director|Rosh|Mashpia|Rav|Head|teacher|then|he|she|his|her)(?=[\s,.]|$)")
def nm(s):
    """a name out of the English: -> (name, article or None, what follows)"""
    s=re.sub(r"^[\s,:\-–—'\"]+",'',s); s=re.sub(r'^'+TT,'',s); s=re.sub(r"'''?|\{\{[^}]*\}\}",'',s)
    m=EL.match(s); a=None
    if m: a=m.group(1).strip(); return ((m.group(2) or re.sub(r'\s*\(.*\)$','',a)).strip(),a,s[m.end():])
    s2=EL.sub(lambda x:x.group(2) or re.sub(r'\s*\(.*\)$','',x.group(1)),s); k=END.search(s2)
    return ((s2[:k.start()] if k else s2).strip(" '\""),None,s2[k.start():] if k else '')
def mates(x):
    """who the line says he (she) married: [(name, article, née, (father's name, article)), ...]"""
    out=[]; x=re.sub(r"\[\[[^\]|]*\|(\w*married)\]\]|\[\[(\w*married)\]\]",lambda m:m[1] or m[2],x,flags=re.I)
    k=RX.match(x); k0=k.end() if k else 0; q=re.search(r"[.,;(:]?\s*(?:(?:His|Her|Their|his|her|their) (?:\w+ )?(?:sons?|daughters?|children|child|son-in-law|brother|sister)|(?:Sons?|Daughters?|Children))\b(?! of)",x[k0+8:])
    if q and not re.match(r"[^.]{0,3}(?:his|her) (?:daughter|son)\b",x[k0+8+q.start():]): x=x[:k0+8+q.start()]
    for m in MARR.finditer(x):
        y=x[m.end():]; y=re.sub(r"^(?:his|her|their) (?:daughter|son|sister|brother|granddaughter|niece),?\s+",'',y); q=re.match(r"(?:(?:his|the|her) )?(?:daughter|son|granddaughter|sister) of\s+",y)
        if q: d,da,_=nm(y[q.end():]); out.append(('',None,'',(d,da))); continue
        q=re.match(r"into the ([A-Z][\w'\-]+)",y)
        if q: out.append(('',None,q[1],None)); continue
        if re.search(r'\b(?:in|at|from)[\s\[(]*$',m[0]):
            q=re.match(r"[^.;]{2,70}?\b(?:to|married|with)\s+(?=(?:R'|Rabbi|Mrs|[A-Z]))",y)
            if not q: continue
            y=y[q.end():]
        n,a,r=nm(y)
        if not re.match(r'[A-Z]',n) or re.match(r'(?:Their|They|He|She|His|Her|In|The|On|A|At|After|Child|Children|Son|Daughter|World War|Reb$|Rebbetzin$|Shevat|Tammuz|Adar|Nissan \d|Iyar|Sivan|Elul|Av |Kislev|Teves|Cheshvan|Tishrei)\b',n) or len(n.split())>6: continue
        d=DAD.match(r); dad=nm(r[d.end():])[:2] if d else None; q=NEE.match(r) if not d or d.end()>6 else None
        out.append((n,a,q[1] if q else '',dad if dad and re.match('[A-Z]',dad[0]) else None))
    return out
def clean(x): return re.sub(r"\[\[[^\]|]*\|(\w*married)\]\]|\[\[(\w*married)\]\]",lambda m:m[1] or m[2],re.sub(r"'''|''",'',nq(x)),flags=re.I)
def eline(x):
    """-> relation, name, article, spouse, spouse's article"""
    x=clean(x); k=None; m=RX.match(x)
    if m: k=next(g for g,v in m.groupdict().items() if v); x=x[m.end():]
    w=MARR.search(x); n,a,r=nm(x[:w.start()] if w and w.start()>1 else x) if not w or w.start()>1 else ('',None,'')
    ms=[z for z in mates(x) if z[0]]
    return k,n,a,(ms[0][0] if ms else ''),(ms[0][1] if ms else None)
HL_=re.compile(r'\[\[([^\]|]+)')
csvrd=__import__('csv')
CB='/home/user/chabadpedia/en/'
rd=lambda f:csvrd.DictReader(open(CB+f,encoding='utf8'),delimiter='\t',quoting=csvrd.QUOTE_NONE)
EP={r['title'] for r in rd('index.tsv')}; H2E={nq(r['hebrew']).replace('_',' ').strip():r['english'] for r in rd('hebrew.tsv')}; ER={}
RP=CB+'redirects.tsv'
if os.path.exists(RP):
    for l in open(RP,encoding='utf8'):
        p=l.rstrip('\n').split('\t')
        if len(p)>1: ER[p[0]]=p[1].split('#')[0]
def eres(t):
    t=t.replace('_',' ').strip(); t=t[:1].upper()+t[1:]
    for _ in range(4):
        if t in EP or t not in ER: return t
        t=ER[t]
    return t
E2H={v:k for k,v in H2E.items()}
def align(hl,el):
    """the English line of each Hebrew one"""
    if not el: return {}
    hw=[{z for z in (hs(w) for w in re.sub(r'\[\[[^\]|]*\|','',h[1])[:70].split()) if len(z)>1} for h in hl]; ew=[{z for z in (es(w) for w in re.sub(r'\[\[[^\]|]*\|','',e[1])[:110].split()) if len(z)>1} for e in el]
    S=[]
    for i in range(len(hl)):
        for j in range(len(el)):
            if (hl[i][0]==0)!=(el[j][0]==0): continue
            n=len(hw[i]&ew[j]); s=n-abs(i-j)*.05-(.2*abs(len(hw[i])-n))
            if len(hl)==len(el) and i==j: s+=1.2
            if n or len(hl)==len(el) and i==j: S.append((s,i,j))
    S.sort(key=lambda z:(-z[0],z[1],z[2])); H,E={},set()
    for s,i,j in S:
        if i in H or j in E or s<.3: continue
        H[i]=j; E.add(j)
    return H
AL={a:align(v['hl'],v['el']) for a,v in B.items()}
def words(n): return [z for z in (es(w) for w in re.split(r'[\s\-]+',n)) if z]
SKE={'halevi','hakohen','hacohen','ha','mrs','rabbi','r','levi-','reb','dr','rebbetzin','hy','hashem','of','the','from','in','and','jr'}
def own_(p):
    # each word of a name as the tree has it, with a test: may this English word be it?
    from keys import alike,ee
    return [(z,(lambda q,z=z:ee(q,z))) for z in re.split(r'[\s\-]+',p['n'][0]) if len(z)>1]
def pool(p):
    from keys import alike,ee
    e,h=p['n']; m=p.get('m') or ['','']
    return [(lambda q,z=z:ee(q,z)) for z in re.split(r'[\s\-]+',e+' '+m[0]) if len(z)>1]+[(lambda q,z=z:alike(q,z)) for z in re.split(r'[\s\-]+',h+' '+m[1]) if len(z)>1]
if __name__=='__main__':
    X,up,fam,mi,SPEC=pickle.load(open(FAM+'tree2.pkl','rb'))
    def tp(i):
        while up[i]!=i: i=up[i]
        return i
    GX={x['gx']:i for i,x in enumerate(X) if 'gx' in x}
    def node(g):
        while 'to' in O[g]: g=O[g]['to']
        return tp(GX[g])
    P=json.load(open('/home/user/shluchim/web/data/family.json'))['p']; import keep2
    K=sorted(keep2.K); N={i:n for n,i in enumerate(K)}; ART={X[i]['art']:i for i in K if X[i].get('art')}
    tot=collections.Counter(); bad=collections.defaultdict(list); cross=collections.defaultdict(list)
    for ix,f in enumerate(F):
        if len(f)<8 or f[7] is None or f[0][0]!='#' and f[0] not in B: continue
        t=f[0]
        while t[0]=='#': t=F[int(t[1:])][0]
        if t not in B or not B[t]['el']: continue
        j=AL[t].get(f[7])
        if j is None: tot['no line']+=1; continue
        e=B[t]['el'][j][1]; k,n,a,s,sa=eline(e); tot['lines']+=1
        if ix not in FN: continue
        i=node(FN[ix])
        if i not in N: tot['not on the tree']+=1; continue
        p=P[N[i]]; ln=(t,B[t]['hl'][f[7]][1][:110],e[:150])
        if k and k!={'gis':'bil'}.get(f[1],f[1]) and f[1] in('son','dau','sil','bro','sis','fat','mot') and not (f[1]=='sil' and k=='dau'): bad['relation'].append((f[1],k,*ln))
        # the name
        en,het=p['n']; en2,sp2=(s,n) if k=='dau' and f[1]=='sil' else (n,s); SM=[P[z] for z in p.get('s',[])]
        en2=re.sub(r'^(?:(?:The )?[Ss]hlucha[h]? Mrs|The Chassid|The)\b\.?\s*','',en2)
        if not en2 or re.match(r'(?:Daughter|Son|son-in|A |The |Unknown|Wife|Another|His |Her |Chassidic)',en2): tot['nameless in English']+=1
        else:
            cross[N[i]].append([en2,sp2,k,t,f[7]]); tot['named']+=1; own=pool(p); oth=[z for q in SM for z in pool(q)]+[z for q in p.get('p',[]) if q>=0 for z in pool(P[q])]
            if not own: bad['nameless on the tree'].append((p['n'],en2,*ln))
            else:
                w=[z for z in re.split(r'[\s\-]+',en2) if len(re.sub('[^A-Za-z]','',z))>1 and z.lower().strip(".'") not in SKE]; hit=[any(q(z) for q in own) for z in w]; tw=own_(p)
                miss=[z for z,h in zip(w,hit) if not h and not any(q(z) for q in oth)]; extra=[x for x,y in tw if not any(y(z) for z in w)]
                if not w: tot['nameless in English']+=1
                elif not any(hit): bad['nothing alike'].append((en,het,en2,*ln))
                elif miss and extra: bad['differs'].append((en,het,en2,' '.join(miss),' '.join(extra),*ln))
                elif miss: bad['short'].append((en,het,en2,' '.join(miss),*ln))
                else: tot['name agrees']+=1
        if sp2 and not re.match(r'(?:Daughter|Son|A |The |Unknown|Wife|Another)',sp2):
            tot['spouse told']+=1
            if not SM: bad['no spouse'].append((en,sp2,*ln))
            elif not any(q(z) for z in re.split(r'[\s\-]+',sp2) if len(z)>2 for m in SM for q in pool(m)): bad['spouse differs'].append((en,[z['n'][0] for z in SM],sp2,*ln))
            else: tot['spouse agrees']+=1
    json.dump({str(k):v for k,v in cross.items()},open(FAM+'cross.json','w'),ensure_ascii=False)
    print(dict(tot)); print({k:len(v) for k,v in bad.items()}); json.dump(bad,open(FAM+'bad.json','w'),ensure_ascii=False,indent=0)
