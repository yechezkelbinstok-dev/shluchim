# after own.py: what the English Chabadpedia says beside the Hebrew (box.py, cross.py): the wives and husbands a line tells of in
# words parse.py doesn't read ("נשוי לפערל", "זוג' חיה"), wives left without a name, children named together in one line, and out of the
# boxes the parents and wives of those with an article. The Hebrew name is always the Hebrew article's own words: found in it by the English.
import sys; sys.argv=[sys.argv[0]]
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'wives.py')).read().split('c=collections.Counter(); show=[]')[0])
import cross as C
from keys import ek,hk,alike,ee
from cross import B,FN,AL,O,eline,mates,clean,es,hs,E2H,eres,nm
FACT=C.F; stat=collections.Counter(); log=collections.defaultdict(list)
GX={x['gx']:i for i,x in enumerate(X) if 'gx' in x}
def node(g):
    while 'to' in O[g]: g=O[g]['to']
    return tp(GX[g])
def new(he,f,**k): X.append({'pf':None,'pm':None,'sp':set(),'f':f,'mp':[],'he':he,'art':None,'b':None,'d':None,'desc':'',**k}); up.append(len(up)); return len(up)-1
TITH=set("- [ ] הרב ר' רבי מרת הרבנית גב' הגב' ז\"ל ע\"ה הי\"ד שליט\"א הלוי הכהן החסיד הרה\"ח מר ( )".split())
NOTN=set('יובאוויטש יהדות כך איצ\'ה אלול ללייב תור נת עודו קראון ישיבת הוראת כן שיעור תשרי כהן תואר אסרו ברית תורה מוליק כונה היותו שנייה רוק עצור שאר לא כתב עיתים יהודיות תו נות קהילת הגאון הלבנה כמשנה הייטס ראש חודש בשואה מאת גוראריה כפר בבית סוף סיון בעלי היהדות שנה צבאי והייתה ורעייתו נודעה מרת השיחה לו מושב כולל שיחה ספר בשם בשנת חסידי רב שליחו לאותו אותו שליחות שהיה היה אשר כאשר לאחר שנת שם בעיר לאביו אביו לאמו נכדת מחסידי ל"ג אשת אשתו רעיית רעייתו רעיתו זוגתו בת בן בנו בתו בתה בנה של עם את שב נישא נישאה נשוי נשואה נשא לבית משפחת בעלה בעל חתן חתנו נולד נולדה נפטר נפטרה אחיו אחותו גיסו שליח הרבי משלוחי ילידת יליד התחתן התחתנה בשנת לאשה לאישה ועם ילדיו ילדיהם בזיווג ראשון שני והיא הוא היא על'.split())
SKE={'halevi','hakohen','hacohen','ha','mrs','rabbi','r','levi-'}
WOMAN=[0]; KW=FEM|{cl(w) for i in range(len(X)) if X[i]['f'] and X[i].get('art') for w in cl(X[i].get('he') or '').split()[:-1]}
_m=collections.Counter(cl(X[i].get('he') or ' ').split()[0] for i in range(len(X)) if up[i]==i and not X[i]['f'] and cl(X[i].get('he') or '')); _w=collections.Counter(cl(X[i].get('he') or ' ').split()[0] for i in range(len(X)) if up[i]==i and X[i]['f'] and cl(X[i].get('he') or ''))
MEN_={k for k,v in _m.items() if v>=3 and v>4*_w[k]}
MAT=set("מרת ולאמו ואמו ולאימו לאמו אמו אימו הרבנית ולמרת והרבנית ולרבנית".split())
def heb(en,t,ma=0):
    """the Hebrew of an English name, as the text has it"""
    W=[w for w in re.split(r'[\s\-]+',en) if w.lower().strip(".'") not in SKE and re.sub('[^A-Za-z]','',w)]
    if not W: return ''
    t=LK.sub(lambda z:' '+(z.group(2) or z.group(1))+' ',nq(t)); H=re.findall(r"[א-ת][א-ת\"']*|[^א-ת\s\"']+",t); best=None
    for p in range(len(H)):
        for cut in(0,1,2):
            if cut and not(re.match('[ולבשה]{%d}'%cut,H[p]) and len(H[p])>cut+1): continue
            h0=H[p][cut:]
            if not re.match('[א-ת]',h0) or cl(h0) in NOTN or re.search('[א-ת]"[א-ת]$',h0) or not alike(W[0],h0): continue
            if cl(h0) in MEN_ and cl(h0) not in KW and not re.search('דניאל|שמחה|יונה|שחר|שרון',h0) and WOMAN[0]: continue
            if ma and not cut and not(p and H[p-1] in MAT) and cl(h0) not in FEM: continue
            if len(next(iter(ek(W[0]))))<2 and cl(h0) not in ALLF|FEM: continue
            got=[h0]; q=p+1; k=1; last=p
            while k<len(W) and q<len(H) and q-last<4:
                if H[q] in TITH: q+=1; continue
                if alike(W[k],H[q]): got.append(H[q]); k+=1; last=q; q+=1; continue
                # ("למשה ורחל מלכה": his wife between his name and the family's)
                if H[q][0]=='ו' and k==len(W)-1 and q+1<len(H) and (alike(W[k],H[q+1]) or q+2<len(H) and cl(H[q+1]) in FEM and alike(W[k],H[q+2])): got.append(H[q+1] if alike(W[k],H[q+1]) else H[q+2]); k+=1; break
                # (a word one of them leaves out, "Esther (Etty) Cohen")
                if k==len(W)-1 and len(W)>2 and q+1<len(H) and alike(W[k],H[q+1]): got+=[H[q],H[q+1]]; k+=1; break
                break
            s=(k,WOMAN[0] and cl(h0) in KW,-cut,-p)
            if best is None or s>best[0]: best=(s,got)
    if not best or best[0][0]<len(W) and (best[0][0]<2 or best[0][0]<len(W)-1): return ''
    g=best[1]
    if len(g)>1 and g[-1]=='ו'+g[0]: g=g[:-1]
    return ' '.join(g).strip(" -\"'")
given=lambda i:toks(X[i].get('he') or '')
SURN=lambda i:(cl(X[i].get('he') or '').split() or [''])[-1]
def mate(i,he,nee='',dad=None,why='',en=''):
    """i's wife (husband), if there's none by a name"""
    w=1-X[i]['f']; have=[tp(y) for y in X[i]['sp'] if not X[tp(y)].get('gone')]
    if any(compat(toks(he),given(y)) for y in have if X[y].get('he')) or any(X[y]['mp'] and any(ee(a,b) for a in en.split()[:3] for m in X[y]['mp'] for b in MP[m]['k'].split()[:-1]) for y in have): return None
    blank=[y for y in have if not X[y].get('he') and not X[y]['mp'] and not X[y].get('art')]
    if w: he=strip_(he)
    else:
        g=he.split()
        if g[0][0]=='ל' and cl(g[0][1:]) in MEN_: he=' '.join([g[0][1:]]+g[1:])
        if len(cl(he))<2 or cl(he.split()[0]) in KW-MEN_ or he.startswith('צמח צדק'): return None
    y=blank[0] if blank else None
    if w and cl(he.split()[0]) not in KW: log['new woman\'s name'].append((he,en,X[i].get('he')))
    if y is None: y=new('',w); X[y]['sp'].add(i); X[i]['sp'].add(y); stat[why+' new']+=1
    else: stat[why+' named']+=1
    if w:
        X[y]['he']=f"{he} {SURN(i)}".strip() if len(cl(X[i].get('he') or '').split())>1 and not (len(he.split())>1 and skel(cl(he).split()[-1])&skel(SURN(i))) else he; X[y]['first']=he if not(len(he.split())>1 and skel(cl(he).split()[-1])&skel(SURN(i))) else ' '.join(he.split()[:-1])
        if nee and not skel(cl(nee))&skel(SURN(i)): X[y]['née']=nee
    else: X[y]['he']=he
    if dad is not None and X[y]['pf'] is None and dad!=i: X[y]['pf']=dad
    return y
MP=json.load(open(S+'match.json'))['mp']
E2=lambda a:(lambda h:art.get(h) if h else None)(E2H.get(eres(a)) if a else None)
def lk(a):
    i=E2(a); return tp(i) if i is not None else None
# ---- names that aren't: "his aunt Mrs. Sonia", "with Esther Basha", "to Gita", "second to Leah"
def strip_(h):
    h0=h; h=re.sub('[\u200e\u200f\u00a0]','',h); h=re.sub(r'^(?:בשנית|שוב|בזיווג שני|אחותו|דודתו|אחיינית[וה]|נכדתו)\s+(?:מרת\s+)?','',h); w=h.split()
    if w and (cl(w[0]) not in KW or w[0].startswith('עם')):
        for p in('עם','ול','ל','ו'):
            r=w[0][len(p):]
            if w[0].startswith(p) and len(r)>1 and cl(r) in KW: w[0]=r; break
    h=' '.join(w); return h
for i in range(len(X)):
    x=X[i]
    if up[i]!=i or x.get('gone') or not x['f'] or x['mp'] or x.get('art') or i in SPEC or not x.get('he'): continue
    if re.match(r'(?:מזווג|נישאה|נישא|התחתנה|נולדה|מזוו"ר|נכדת|בת-דודו|בת גילו|משפחת|בתו של|הסמוכה|סוכות|הצעת|מרץ|לבית)(?:\s|$)|\S*[א-ת]"[א-ת]\s',x['he']) and not re.match(r'חי"[קר]',x['he']): log['no name'].append((x['he'],)); stat['no name']+=1; x['he']=''; x.pop('first',0); continue
    z=strip_(x['he'])
    if z!=x['he']: log['name cleaned'].append((x['he'],z)); stat['name cleaned']+=1; x['he']=z
    if x.get('first'): x['first']=strip_(x['first'])
def nee_(n): return '' if not n or cl(n) in NOTN or cl(n) in MEN_ and not re.search('כהן|לוי',n) or cl(n) in KW else n
# ---- by hand, from their articles
HAND={'באבא סאלי':'מסעוד אבוחצירא'}
for t,z in HAND.items():
    i=tp(art[t]); X[i]['pf']=new(z,0); X[i]['pm']=None
_k=collections.Counter(tp(X[i][q]) for i in range(len(X)) for q in('pf','pm') if up[i]==i and X[i][q] is not None)
kids_=lambda i:_k[i]
for x in X:
    if x.get('he'): x['he']=re.sub(r'\s(?:ש?תבלט"?א|תק"ה|א|ה)$','',x['he'])
    if x.get('he') and 'ממ"ש' in x['he']: x['he']=x['he'].replace('ממ"ש','מנחם מענדל')
# ---- the lines
for ix,f in enumerate(FACT):
    if len(f)<8 or f[7] is None or ix not in FN: continue
    t=f[0]
    while t[0]=='#': t=FACT[int(t[1:])][0]
    if t not in B or AL[t].get(f[7]) is None: continue
    i=node(FN[ix]); h=re.sub(r"'''?",'',B[t]['hl'][f[7]][1]); e=B[t]['el'][AL[t][f[7]]][1]
    if X[i].get('gone') or i in SPEC: continue
    k,n,a,s,sa=eline(e)
    # a name the Hebrew reader missed
    if not X[i].get('he') and not X[i]['mp'] and n and k in(None,'dau','son','sis','bro') and re.match('[A-Z]',n) and not re.match(r'(?:Another|Second|Eldest|Unknown|Daughter|Name)',n):
        z=heb(n,h)
        if z: X[i]['he']=z; stat['name']+=1; log['name'].append((z,n,h[:80]))
    # a name read wrongly: another word of the line, or the family name alone
    elif n and X[i].get('he') and not X[i]['mp'] and not X[i].get('art') and k in(None,'dau','son','sis','bro','sil') and re.match('[A-Z]',n) and {'dau':1,'sis':1}.get(k,X[i]['f'])==X[i]['f']:
        w1=[w for w in re.split(r'[\s\-]+',n) if len(w)>2 and w.lower() not in SKE]; hw=cl(X[i]['he']).split()
        if w1 and hw and not any(alike(w,z) for w in w1[:2] for z in hw[:max(1,len(hw)-1)]) and not(k=='sil' and f[1]!='sil') and not(f[1] in('dau','sis') and k not in('dau','sis')):
            WOMAN[0]=X[i]['f']; z=heb(n,h)
            if z and cl(z)!=cl(X[i]['he']) and (len(z.split())>1 or len(hw)<2 or cl(z.split()[0]) in KW|MEN_): log['name put right'].append((X[i]['he'],z,n,h[:80])); stat['name put right']+=1; X[i]['he']=z
    fw=(cl(X[i].get('he') or '').split() or [''])[0]
    if not X[i]['f'] and not X[i]['mp'] and not X[i].get('art') and not kids_(i) and fw and _w[fw]>=3 and _w[fw]>4*_m[fw] and k in('dau','sis',None) and not X[i]['sp']: X[i]['f']=1; stat['a woman']+=1; log['a woman'].append((X[i]['he'],h[:80]))
    WOMAN[0]=1-X[i]['f']
    # his wife, her husband
    for (n2,a2,nee,dad) in mates(clean(e)):
        if not n2 and not dad: continue
        if not n2:
            d=lk(dad[1])
            if d is not None and not X[i]['f'] and not X[i]['sp'] and not X[d]['f'] and d!=i: y=new('',1); X[y]['pf']=d; X[y]['sp'].add(i); X[i]['sp'].add(y); stat['a daughter of']+=1; log['a daughter of'].append((X[i].get('he'),X[d].get('he'),h[:90]))
            continue
        
        if re.match(r'(?:Lag Ba|Rosh Chodesh|Rabbinical|The|[A-Z][a-z]+ \d)',n2): continue
        f2=re.split(r'\s(?:ו?רעי+ת|ו?זוגתו|ו?אשתו|ו?בעלה|אשת|ני?שא|נשאה|נשוי|נשואה|התחתנ|ש?נשא|ובעלה|ב"ר)',f[2] or '')[0]; h2=h.replace(f2,' * ',1) if f2 else h
        if f2 and f2!=f[2] and X[i].get('he') and X[i]['he'].startswith(f2) and not X[i]['mp'] and not X[i].get('art'): X[i]['he']=f2
        z=heb(n2,h2); d=lk(dad[1]) if dad and dad[1] else None
        if not z:
            
            if not X[i]['sp']: stat['wife not found']+=1; log['wife not found'].append((X[i].get('he'),n2,h[:120]))
            continue
        ne=heb(nee,h) if nee else heb(dad[0].split()[-1],h) if dad and len(dad[0].split())>1 else ''
        ne=nee_(ne); j=lk(a2)
        if j is not None and X[j]['f']!=X[i]['f']:
            if j not in {tp(y) for y in X[i]['sp']} and not [y for y in X[i]['sp'] if X[tp(y)].get('he')]: X[i]['sp'].add(j); X[j]['sp'].add(i); stat['article']+=1; log['article'].append((X[i].get('he'),X[j]['he'],h[:90]))
            continue
        r=mate(i,z,ne,d,'line',n2)
        if r is not None: log['line'].append((X[i].get('he'),X[r]['he'],X[r].get('née'),n2,h[:110]))
# ---- the boxes: father, mother, wife of everyone with an article
def top_(t):
    # the opening of the life, the box, and the family section, where the parents are named
    r=C.B.get(t); raw=text(t); b=C.B[t]['h'] if r else {}
    s=flat(raw); m=re.search(r'נולד',s); a=s[m.start():m.start()+900] if m else ''
    return a,s,b
def onekid(p):
    return [k for k in KIDS[p] if up[k]==k]
KIDS=collections.defaultdict(list); DOC=set(); TWO=set()
for i in range(len(X)):
    if up[i]!=i or X[i].get('gone'): continue
    for k in('pf','pm'):
        if X[i][k] is not None: KIDS[tp(X[i][k])].append(i)
# (one woman by two names: each looked up)
VAR=[('עטיל','Lettie'),('קיילא','Klara'),('גולדה','Zehava'),('אסייא','Osna'),('סוניה','Sarah'),('סוניא','Sarah'),('מירל','Miriam'),('הניה','Hinda'),('פיה','Feiga'),('אסיה','Chasya'),('ליבא','Leah'),('עטא','Leah'),('מרים','Vera'),('מתיה','Basya'),('שצערע','Tzirel'),('עטיא','Etil'),('פייגא','Feigel'),('פייגל','Feiga'),('גיטל','Gita'),('גיטה','Gittel'),('גיטא','Gittel'),('יהודית','Itta Frumet'),('תמי','Tamar'),('צילה','Tzila'),('עליזה','Aliza'),('פסיה','Pesia'),('ליזה','Leah'),('רוזה','Reizel'),('שרה לאה','Esther Mindel'),('דבורה','Devorah'),('ריבה','Rivkah')]
G2=lambda i:[w for w in cl(X[i].get('he') or '').split()]
def fits(en,i):
    """may this English name be his (hers)?"""
    if X[i]['mp']:
        ks=[w for m in X[i]['mp'] for w in MP[m]['k'].split()]
        if any(ee(a,b) for a in en.split() for b in ks): return True
    if tuple(sorted((en.split()[0],))) and any(a in (X[i].get('he') or '') and b in en for a,b in VAR): return True
    sn=SURN(i) if len(G2(i))>1 else ''
    return any(alike(w,h) for w in re.split(r'[\s\-]+',en) if len(w)>2 for h in G2(i) if h!=sn or len(en.split())==1)
for t,i in sorted(art.items()):
    i=tp(i)
    if t not in C.B or X[i].get('gone') or i in SPEC or X[i].get('line') or X[i].get('own'): continue
    e=C.B[t]['e']; a,s,hb=top_(t); WOMAN[0]=1-X[i]['f']
    # the wife
    v=e.get('spouse')
    if v:
        PT=[q.strip(" ,.") for q in re.split(r'<br ?/?>|;|\(\d\)|\*|\n|(?:^|\s)(?:First|Second|1st|2nd)(?: marriage| wife)?:',nq(v))]; PT=[q for q in PT if len(q)>1]
        PN=[(nm(q)[0] and q.split(',')[0]) or '' for q in PT]
        for part in PT:
            n,wa,r=nm(part); dd=re.match(r'(?:The )?[Dd]aughter of\s+',part)
            if dd: dad=nm(part[dd.end():])[:2]; n=''
            else:
                d=C.DAD.match(r) if r else None; dad=nm(r[d.end():])[:2] if d else None
            have=[tp(y) for y in X[i]['sp']]; named=[y for y in have if X[y].get('he') or X[y]['mp']]
            if n and re.match('[A-Z]',n) and not re.match(r'(?:Of|A|The|Rabbi|His|Her|From|Married|Unknown)\b',n):
                if any(fits(n,y) for y in named): continue
                g=[y for y in named if not X[y]['mp'] and not X[y].get('art') and not any(q and fits(q,y) for q in PN)]
                # (not when she's told of only as "the daughter of", or this is the second marriage)
                if X[i]['f'] or len(named)>1 or '' in PN or re.search('[Ss]econd marr',part): g=[]
                if g:
                    z=heb(n,hb.get('אשה','')+' '+hb.get('בת זוג','')) or heb(n,s)
                    if z: log['wife put right'].append((t,X[g[0]]['he'],z,v)); stat['wife put right']+=1; X[g[0]]['he']=f'{z} {SURN(i)}'; X[g[0]]['first']=z; X[g[0]].pop('w',0); X[g[0]].pop('née',None); X[g[0]]['pf']=(lk(dad[1]) if dad and dad[1] else None); continue
                if X[i]['f'] and named or named and not re.search('[Ss]econd marr',part) and '' not in PN and (len(PT)<2 or not any(q and fits(q,y) for q in PN for y in named)): stat['wife differs']+=1; log['wife differs'].append((t,[X[y].get('he') or MP[X[y]['mp'][0]]['k'] for y in named],v)); continue
                z=(heb(n,hb.get('אשה','')+' '+hb.get('בת זוג','')) or heb(n,s)) if len(n.split())>1 or not re.search(r'[a-z]',n) else (heb(n,hb.get('אשה','')+' '+hb.get('בת זוג','')) or heb(n,' '.join(s[max(0,m.start()-10):m.end()+140] for m in re.finditer(r'נשא|נישא|התחתן|נישואי|רעיית|אשתו|זוגתו|התחתנה|בעלה|נישאה|חתונת|נשוי',s))))
                if not z: stat['wife not in the text']+=1; log['wife not in the text'].append((t,v)); continue
                q=re.search(r"\b(?:née|nee) ([A-Z][\w'-]+)",r or ''); ne=heb(q[1],s) if q else heb(dad[0].split()[-1],s) if dad and len(dad[0].split())>1 else ''
                ne=nee_(ne); j=lk(wa); y=None
                if len(z.split())>1 and not X[i]['f'] and cl(z.split()[-1]) not in FEM and not skel(cl(z.split()[-1]))&skel(SURN(i)): ne=ne or z.split()[-1]; z=' '.join(z.split()[:-1])
                if j is not None and X[j]['f']!=X[i]['f']: X[i]['sp'].add(j); X[j]['sp'].add(i); stat['wife, article']+=1; continue
                y=mate(i,z,ne,lk(dad[1]) if dad and dad[1] and lk(dad[1])!=i else None,'box wife',n)
                if y is not None: log['wife'].append((t,X[y]['he'],X[y].get('née'),v))
            elif dad and dad[1] and not have:
                j=lk(dad[1])
                if j is not None and j!=i and not X[j]['f'] and not X[i]['f']: y=new('',1); X[y]['pf']=j; X[y]['sp'].add(i); X[i]['sp'].add(y); stat['daughter of, box']+=1; log['daughter of, box'].append((t,X[j]['he'],v))
for t,i in sorted(art.items()):
    i=tp(i)
    if t not in C.B or X[i].get('gone') or i in SPEC or X[i].get('line') or X[i].get('own'): continue
    e=C.B[t]['e']; a,s,hb=top_(t)
    # the father
    WOMAN[0]=0; v=e.get('father')
    if v and not re.search(r'[Ss]tep|adopt',v):
        n,fa,r=nm(nq(v)); j=lk(fa); sn=SURN(i)
        if n and re.match('[A-Z]',n):
            cur=tp(X[i]['pf']) if X[i]['pf'] is not None else None
            if cur is not None and not X[cur].get('he') and not X[cur]['mp']:
                z=heb(n,hb.get('אב','')) or heb(n,a) or heb(n,s)
                if j is None and z: X[cur]['he']=z if len(z.split())>1 and len(n.split())>1 else z+' '+sn; stat['father named']+=1; log['father named'].append((t,X[cur]['he'],v))
            elif cur is None:
                if j is not None and j!=i and not X[j]['f']: X[i]['pf']=j; stat['father, article']+=1; log['father, article'].append((t,X[j]['he'],v))
                else:
                    z=heb(n,hb.get('אב','')) or heb(n,a) or heb(n,s)
                    if z:
                        last=n.split()[-1]; he=z if len(z.split())>1 and any(alike(last,w) for w in z.split()[-1:]) and (skel(cl(z.split()[-1]))&skel(sn) or not (len(n.split())>1 and cl(z.split()[-1]) in ALLF)) else z+' '+sn
                        X[i]['pf']=new(he,0); stat['father new']+=1; log['father new'].append((t,he,v,a[:90]))
                    else: stat['father not found']+=1; log['father not found'].append((t,v,a[:120]))
            elif j is not None and X[cur].get('art') and j!=cur or j is None and not fits(n,cur):
                z=heb(n,hb.get('אב','')) or heb(n,a) or heb(n,s)
                if j is not None and not X[j]['f'] and j!=i or z:
                    log['father put right'].append((t,X[cur].get('he'),z if j is None else X[j]['he'],v)); stat['father put right']+=1
                    X[i]['pf']=j if j is not None else new(z if len(z.split())>1 else z+' '+sn,0); X[i]['pm']=None
                else: log['father differs'].append((t,X[cur].get('he'),v,a[:140]))
    # the mother
    WOMAN[0]=1; v=e.get('mother')
    if v and not re.search(r'[Ss]tep|adopt',v):
        v0=nq(v); n,ma,r=nm(v0); ne=C.NEE.match(r) or re.search(r'\b(?:née|nee) ([A-Z][\w\'-]+)',r); d=C.DAD.match(' '+r) if r else None; dad=nm(r[d.end()-1:])[:2] if d else None
        if n and re.match('[A-Z]',n) and not re.match(r'(?:Daughter|His|The|Unknown)\b',n):
            F_=tp(X[i]['pf']) if X[i]['pf'] is not None else None; cur=tp(X[i]['pm']) if X[i]['pm'] is not None else None
            if cur is not None and (X[cur].get('he') or X[cur]['mp']):
                if not fits(n,cur):
                    # (another wife of his father's by that name?)
                    w=[tp(y) for y in X[F_]['sp'] if tp(y)!=cur and X[tp(y)].get('he') and fits(n,tp(y))] if F_ is not None else []
                    if w: X[i]['pm']=w[0]; stat['mother: the other wife']+=1; log['mother: the other wife'].append((t,X[cur].get('he'),X[w[0]].get('he'),v))
                    else:
                        z=heb(n,hb.get('אם','')) or heb(n,a,1)
                        if z and not X[cur].get('art'): stat['mother put right']+=1; log['mother put right'].append((t,X[cur].get('he') or [MP[m]['k'] for m in X[cur]['mp']],z,v)); X[i]['pm']=None; TWO.add(F_)
                        else: stat['mother differs']+=1; log['mother differs'].append((t,X[cur].get('he') or [MP[m]['k'] for m in X[cur]['mp']],v,a[:140])); continue
                    if X[i]['pm'] is None: cur=None
                    else: DOC.add(i); continue
                else: DOC.add(i); continue
            z=heb(n,hb.get('אם','')) or heb(n,a,1)
            if not z: stat['mother not found']+=1; log['mother not found'].append((t,v,a[:140])); continue
            z=strip_(z); z=' '.join(w for w in z.split() if not(skel(cl(w))&skel(SURN(i)) and w==z.split()[-1] and len(z.split())>1)) or z
            if cl(z.split()[0]) not in KW: log['mother\'s new name'].append((z,n,X[i].get('he')))
            WOMAN[0]=0; nee=heb(ne[1],r and a or a) if ne else ''; nee=nee or (heb(dad[0].split()[-1],a) if dad and len(dad[0].split())>1 else ''); nee=nee_(nee); j=lk(dad[1]) if dad else None
            y=cur
            if y is None and F_ is not None:
                w=[tp(q) for q in X[F_]['sp']]; q=[g for g in w if X[g].get('he') and compat(toks(z),given(g))]+[g for g in w if not X[g].get('he') and not X[g]['mp'] and X[g]['pf'] is None]
                y=q[0] if q else None
            if y is None:
                y=new('',1); stat['mother new']+=1
                if F_ is not None: X[y]['sp'].add(F_); X[F_]['sp'].add(y)
            else: stat['mother named']+=1
            if not X[y].get('he') and not X[y]['mp']: X[y]['he']=f'{z} {SURN(F_ if F_ is not None and X[F_].get("he") and len(G2(F_))>1 else i)}'.strip(); X[y]['first']=z
            X[i]['pm']=y; DOC.add(i)
            if nee and not skel(cl(nee))&skel(SURN(i)): X[y].setdefault('née',nee)
            if j is not None and X[y]['pf'] is None and j!=y and not X[j]['f']: X[y]['pf']=j
            log['mother'].append((t,X[y]['he'],X[y].get('née'),v,a[:120]))
# ---- several children (brothers, sisters) named in one line: "ילדיו: אברהם, גרשון (אשתו: חנה), פייגא"
GRP=re.compile(r"(?<![א-ת])ו?(ילדיו|ילדיה|ילדיהם|ילדים|בניו|בניה|בניהם|בנים|בנותיו|בנותיה|בנותיהם|בנות|אחיו|אחיה|אחיותיו|אחיותיה|אחותיו)(?:\s+(?:הם|הן))?\s*([:,]|(?=\s[א-ת]))")
def gyear(t):
    y=[year(m.translate(str.maketrans('ןםךףץ','נמכפצ'))) for m in re.findall(r"(?<![א-ת])(?:[בל])?(ת[קרש][א-ת]?\"?[א-ת]?)(?![א-ת\"])",t)]
    return [z for z in y if z and 5300<z<5790]
def cut_(s):
    """the list from here: its items at the outer level, up to the end of the sentence or the next group"""
    out=[]; cur=''; d=0
    for n,c in enumerate(s):
        if c in '([': d+=1
        elif c in ')]': d-=1
        if d<0: break
        if d==0 and (c=='.' or s[n:n+3] in(' - ',' – ') or c==':'): break
        if d==0 and c in ',;': out.append(cur); cur=''; continue
        # ("... Leib (his wife Nechama) and Dovber", "Mendel (died at 6) Dovid Tzvi")
        if d==0 and c==' ' and cur.strip():
            m=re.match(r"\s+(ו?)([א-ת]{2,})",s[n:])
            if m and (m[1] and known(m[2]) and _m[cl('ו'+m[2])]+_w[cl('ו'+m[2])]<3 or cur.rstrip()[-1]==')' and known(m[2]) and not m[1]): out.append(cur); cur=''; continue
        cur+=c
    return [z.strip() for z in out+[cur] if z.strip()]
# names met only in such lists, read by hand
LISTN={cl(z) for z in "שערא ראיסה דורה ג'קלין גודיא גריגורי מירקא מאניא דעסיא סנדרה גארי נורמה שלוה ינטה יוליה מטילה זוסיה ריקה אולה מוריץ גענא ראסיה אווה יילקה ויטיא ליטמאן בראניא פליק מוניה שרינה גרוניא רוניה חה פולינה".split()}
LISTW=LISTN-{cl(z) for z in "גריגורי גארי מוריץ ויטיא ליטמאן פליק מוניה".split()}
def known(w): w=cl(w); return w in LISTN or w in ALLF or w in KW or w in MEN_ or _m[w]+_w[w]>1
def person(o,g,last):
    """one of the list: name, woman?, birth, death, article, what's said of them in brackets"""
    p=' '.join(re.findall(r'\(([^()]*(?:\([^()]*\))?[^()]*)\)|\[([^\[\]]+)\](?!\])',o) and [a or b for a,b in re.findall(r'\(([^()]*(?:\([^()]*\))?[^()]*)\)|(?<!\[)\[([^\[\]]+)\](?!\])',o)] or [])
    a=re.search(r'\[\[([^\]|]+)(?:\|([^\]]*))?\]\]',o); s=re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]',r'\1',o); s=re.sub(r'\(.*\)|\[.*\]|\(.*$','',s)
    tail=''; m=re.search(r"\s(אשת|נישאה ל|נשואה ל|רעיית|שנישאה ל)\s*(.*)",s)
    if m: tail='אשת '+m[2]; s=s[:m.start()]
    fem=bool(re.match(r"\s*ו?(?:מרת|הרבנית|גב')\s",s)); s=re.sub(r"^\s*ו?(?:הרב|ר'|מרת|הרבנית|גב'|הת'|הילד|הילדה|עו\"ד)\s+",'',s); s=re.sub(r"\s(?:ז\"ל|ע\"ה|הי\"ד|שליט\"א|אב\"ד.*|רב\s.*|נולד.*|נפטר.*|יליד.*)$",'',s.strip()); s=s.replace('-',' ').strip(" '\"")
    w=s.split()
    if w and w[0][0]=='ו' and len(w[0])>2 and (not known(w[0]) or _m[cl(w[0])]+_w[cl(w[0])]<3) and known(w[0][1:]): w[0]=w[0][1:]
    if w and re.match(r'(?:רבי|אדמו"ר|הרבי|קריית|קרית|כפר)$',w[0]) or a and a[1] not in art and not re.search(' ',a[1]) or s in TOWN: return None
    if not 1<=len(w)<=4 or not known(w[0]) or cl(w[0]) in NOTN-{'אשר'} or any(not re.match(r"[א-ת][א-ת\"']*$",z) for z in w): return None
    q=p+' '+tail; f0=cl(w[0]); f=1 if fem or re.match('בנות|אחיות|אחות',g) or f0 in LISTW else 0 if g in('בניו','בניהם','בניה','בנים','אחיו','אחיה') and not(f0 in KW and _w[f0]>_m[f0]) and not(_w[f0]>2*_m[f0]) else None
    if f is None or f==0 or not re.match('בנות|אחיות|אחות',g):
        if re.match(r'\s*(?:אשתו|זוג|נישא ל|נשאה לשרה)',q): f=0
        elif re.search(r'נולדה|נפטרה|נישאה|נשאה|ילידת|אשת(?!ו)|בעלה|התחתנה',q): f=1
        elif re.search(r'נולד(?!ה)|נפטר(?!ה)|נישא(?!ה)|יליד(?!ת)|אשתו|זוג|ילדיו|התחתן',q): f=0
    if f is None: f=1 if _w[f0]>_m[f0] else 0
    b=dd=None; y=gyear(re.split(r"אשתו|בעלה|זוג'|נישא|בנו|ילדי|התחתן|אשת",q)[0])
    if y:
        dy=gyear((re.search(r'נפטר.*',q) or [''])[0]); by=[z for z in y if z not in dy]
        b=by[0] if by else None; dd=dy[0] if dy else y[1] if len(y)>1 else None
    return ' '.join(w),f,b,dd,(a[1] if a else None),q
def under(i,rel,s,src,depth=0):
    """the people of a list, put under i ('ch') or beside i ('sib')"""
    g=rel[0]; sib=g[:2]=='אח' ; items=cut_(s); got=[person(o,g,None) for o in items]
    # (a comma after the word: only a list if two of them are names)
    if rel[1]!=':' and sum(1 for z in got if z)<2: return
    pf=pm=None
    if sib:
        if not depth and X[i]['pf'] is None and any(got): X[i]['pf']=new('',0)
        pf=X[i]['pf']; pm=X[i]['pm']
    else:
        sp=[tp(y) for y in X[i]['sp']]; o=sp[0] if len(sp)==1 and not TWOW.search(src) else None; pf,pm=(i,o) if not X[i]['f'] else (o,i)
    if pf is None and pm is None: return
    K=lambda:[z for z in range(len(X)) if up[z]==z and (pf is not None and X[z]['pf'] is not None and tp(X[z]['pf'])==tp(pf) or pf is None and X[z]['pm'] is not None and tp(X[z]['pm'])==tp(pm))]
    kids=K()
    for z,o in zip(got,items):
        if not z: log['several: left'].append((o[:60],s[:60])); continue
        n,f,b,d,a,q=z; w=toks(n); j=None
        if a and a in art: j=tp(art[a]); 
        if j is None: j=next((k for k in kids if (X[k].get('he') and compat(w[:1],given(k)[:1]) and compat(w,given(k)) or X[k]['mp'] and any(alike(x,cl(n).split()[0]) for m in X[k]['mp'] for x in MP[m]['k'].split()[:1])) and not(b and X[k].get('b') and abs(b-X[k]['b'])>3)),None)
        if j is not None:
            if j not in kids:
                if X[j]['pf'] is None and pf is not None and j!=tp(pf): X[j]['pf']=pf; stat['several: joined']+=1
            else: stat['several: there']+=1
        else:
            j=new(n,f,b=b,d=d); X[j]['pf']=pf; X[j]['pm']=pm; stat['several: new']+=1; kids.append(j)
            log['several: new'].append((n,'f' if f else 'm',b,d,X[tp(pf)].get('he') if pf is not None else X[tp(pm)].get('he'),src[:22],o[:70]))
        if not X[j].get('b') and b: X[j]['b']=b
        if not X[j].get('d') and d: X[j]['d']=d
        # what the brackets tell: a wife, a husband, their children
        m=re.search(r"(?:אשתו|זוג'|זוגתו|בעלה|אשת|נישא ל|התחתן עם|נישאה ל|נשאה? ל)[\s,:\-]*(?:מרת\s|ר'\s|הרב\s|בן דודה\s)?([א-ת'\"\- ]+)",q)
        if m:
            h=re.split(r"\sב\"ר|\sבן\s|\sבת\s|\sאחות|\sוחי|\sב[א-ת]+$|\sמ[א-ת]{4,}$|\sחתונה",m[1])[0].replace('-',' ').strip(); h=re.sub(r"^ל(?=[א-ת]{3})",'',h) if not known(h.split()[0] if h.split() else '') else h
            if h.split() and len(h.split())<=3 and known(h.split()[0]) and (cl(h.split()[0]) in KW)==(not X[j]['f']) or h.split() and X[j]['f'] and len(h.split())<=3 and known(h.split()[0]):
                y=mate(j,h,'',None,'several: spouse',h)
                if y is not None and X[y]['f'] and not X[y].get('art') and not X[y]['mp']: X[y]['he']=X[y]['first']=h
                if y is not None: log['several: spouse'].append((X[j]['he'],X[y]['he'],q[:80]))
        for r in list(GRP.finditer(q))[:1]:
            if depth<2: under(j,(r[1],':'),q[r.end():],src,depth+1)
TWOW=re.compile(r'בזוו"ש|בזוו"ר|מזוו"ר|בזיווג|מזיווג')
LINEP=collections.defaultdict(dict)
for ix,f in enumerate(FACT):
    if len(f)<8 or f[7] is None or ix not in FN: continue
    t=f[0]
    while t[0]=='#': t=FACT[int(t[1:])][0]
    LINEP[t].setdefault(f[7],node(FN[ix]))
SKIPL={}
for t in B:
    if t not in art: continue
    me=tp(art[t]); L=B[t]['hl']
    for j,(d,l) in enumerate(L):
        l=re.sub(r"'''?",'',l)
        if ',' not in l and ':' not in l: continue
        dp=0; spots=[]
        for m in GRP.finditer(l):
            if l[:m.start()].count('(')>l[:m.start()].count(')') or l[:m.start()].count('[')>l[:m.start()].count(']'): continue
            spots.append(m)
        for n,m in enumerate(spots):
            if m[2]=='' : continue
            if m.start()==0 or not LINEP[t].get(j):
                if m.start()>0 : continue
                # whose: the article's own, or the line's above
                if d<=1: i=me
                else:
                    u=next((q for q in range(j-1,-1,-1) if L[q][0]<d),None); i=LINEP[t].get(u) if u is not None and L[u][0]>0 else me if u is not None else None
            else: i=LINEP[t][j]
            if i is None or X[i].get('gone') or i in SPEC: continue
            e=spots[n+1].start() if n+1<len(spots) else len(l)
            # (his own years are the ones before the list)
            if m.start()>0 and not X[tp(i)].get('art') and not X[tp(i)]['mp']:
                own_=gyear(l[:m.start()]); al=gyear(l)
                for q in('b','d'):
                    if X[tp(i)].get(q) in al and X[tp(i)][q] not in own_: X[tp(i)][q]=None; stat['several: years cleared']+=1
            under(tp(i),(m[1],m[2]),l[m.end():e],t)
# ---- "born to Aharon and Sima Kvasha" read as one man's name: she's his wife, and the mother
SURW=set('יפה מיכל אפרת הגר האגר מינדל מרגלית פרל מאראזאוו בר גיל'.split())
KIDS=collections.defaultdict(list)
for i in range(len(X)):
    if up[i]!=i or X[i].get('gone'): continue
    for k in('pf','pm'):
        if X[i][k] is not None: KIDS[tp(X[i][k])].append(i)
for i in range(len(X)):
    x=X[i]
    if up[i]!=i or x.get('gone') or x['f'] or x['mp'] or x.get('art') or i in SPEC or x.get('own') or not KIDS[i]: continue
    w=(x.get('he') or '').split(); q=[n for n in range(1,len(w)) if cl(w[n]) in KW and _w[cl(w[n])]>=2 and _w[cl(w[n])]>2*_m[cl(w[n])] and cl(w[n]) not in SURW]
    if not q or any(cl(w[n]) in cl(X[k].get('he') or '').split()[1:] for n in q for k in KIDS[i]): continue
    n=q[0]; m=[z for z in w[n:q[-1]+1]]; b=[z for z in w[:n] if z!='ול']+w[q[-1]+1:]
    if m==['שבע']: m=['בת','שבע']
    x['he']=' '.join(b); stat['father and mother in one']+=1; have=[tp(y) for y in x['sp'] if X[tp(y)].get('he') or X[tp(y)]['mp']]
    if not have:
        y=new(' '.join(m),1,first=' '.join(m)); X[y]['sp'].add(i); x['sp'].add(y)
        for k in KIDS[i]:
            if X[k]['pm'] is None or not X[tp(X[k]['pm'])].get('he') and not X[tp(X[k]['pm'])]['mp']: X[k]['pm']=y
    log['father and mother in one'].append((' '.join(w),x['he'],' '.join(m),[X[z].get('he') for z in have]))
# ---- one person told of in two articles, by hand: (his name, his father's or his child's) twice
def one(i,j):
    i,j=tp(i),tp(j)
    if i==j: return
    a,b=X[i],X[j]; up[j]=i; a['mp']=a['mp']+[z for z in b['mp'] if z not in a['mp']]
    for q in('he','b','d','art','desc','née'):
        if not a.get(q) and b.get(q): a[q]=b[q]
    for q in('pf','pm'):
        if a[q] is None: a[q]=b[q]
    a['sp']|=b['sp']
def ones(n,f): return [i for i in range(len(X)) if up[i]==i and not X[i].get('gone') and cl(X[i].get('he') or '')==cl(n) and f(i)]
def kidsof(i): return [k for k in range(len(X)) if up[k]==k and not X[k].get('gone') and any(X[k][q] is not None and tp(X[k][q])==i for q in('pf','pm'))]
def samekids(i):
    """two children by one name, the same people met twice: one"""
    ks=kidsof(i)
    for n,a in enumerate(ks):
        for b in ks[n+1:]:
            if up[a]==a and up[b]==b and X[a]['f']==X[b]['f'] and compat(given(a),given(b)) and not(X[a].get('art') and X[b].get('art')) and not(X[a]['mp'] and X[b]['mp']): one(a,b) if X[a].get('art') or not X[b].get('art') else one(b,a)
a_=lambda t:tp(art[t])
# (Menachem Mendel, Shmuel Michel Trainin's son-in-law, is Shmuel Gurary's son)
g=[k for k in kidsof(a_('שמואל גוראריה')) if (X[k].get('he') or '').startswith('מנחם מענדל')]; l=[k for k in kidsof(a_('שמואל מיכל טריינין')) if (X[k].get('he') or '').startswith('לאה')]
if g and l:
    h=[tp(y) for y in X[l[0]]['sp']]; w=[tp(y) for y in X[g[0]]['sp']]
    if h: one(g[0],h[0])
    if w: one(l[0],w[0])
    X[tp(g[0])]['sp']={tp(l[0])}; X[tp(l[0])]['sp']={tp(g[0])}; samekids(tp(g[0]))
# (R' Yehoshua Asher Roitblat, father of Avrohom and of Devorah Kievman)
r=[i for i in range(len(X)) if up[i]==i and re.search('יהושע אשר רויטבל',X[i].get('he') or '')]
if len(r)==2:
    r.sort(key=lambda i:'משעדליץ' in X[i]['he']); one(r[0],r[1]); w=sorted({tp(y) for y in X[r[0]]['sp']},key=lambda y:-len(X[y].get('he') or ''))
    if len(w)==2: one(w[0],w[1])
samekids(a_('אברהם זאב שרפשטיין'))
# (the name he took for himself, and his sons)
for t,e in(('אליהו כי טוב','Eliyahu Kitov'),('שלום צבי כי טוב','Sholom Tzvi Kitov')): X[a_(t)]['own']=(e,t); X[a_(t)]['sur']=('Kitov','כי טוב')
for k in kidsof(a_('אליהו כי טוב')):
    if X[k].get('he')=='עודד כי טוב': X[k]['own']=('Oded Kitov','עודד כי טוב'); X[k]['sur']=('Kitov','כי טוב')
# ---- the years, by the box of the English Chabadpedia: where there are none, and where it knows the very day
def byear(t):
    t=re.sub(r'<[^>]*>|\{\{[^{}]*\}\}','',nq(t)); y=[int(z) for z in re.findall(r'\b(5[0-7]\d\d)\b',t)]
    if re.search(r'(?i)between|before|after|\bor\b|unknown|early|late |\d-\d\d(?!\))',t) or len(set(y))>1: return None,0
    g=[int(z) for z in re.findall(r'\b(1[5-9]\d\d|20[0-2]\d)\b',t)]; day=bool(re.search(r'(?:January|February|March|April|May|June|July|August|September|October|November|December)',t))
    if y: return y[0],day
    if g and day and re.search(r'(?:January|February|March|April|May|June|July|August)',t): return g[0]+3760,1
    return None,0
for t,i in art.items():
    if t not in B or i in SPEC: continue
    i=tp(i); x=X[i]
    for q,f in(('b','birth_date'),('d','death_date')):
        v=B[t]['e'].get(f)
        if not v: continue
        y,day=byear(v)
        if not y or x.get(q)==y: continue
        if not x.get(q) or x[q]==1 or day and re.search(r'5[0-7]\d\d',v) or q=='b' and x['b']==byear(B[t]['e'].get('death_date') or '')[0]: log['year'].append((t,q,x.get(q),y,v[:60])); stat['year '+('put right' if (x.get(q) or 0)>1 else 'new')]+=1; x[q]=y
        if re.search(r'(?i)\bc\.|circa|about|approx',v) and x[q]==y: x['q']=x.get('q','')+q
for i in range(len(X)):
    x=X[i]
    if up[i]!=i or (x.get('b') or 0)<5300: continue
    # (a birth year his father's own can't be squared with, in a list of children: a slip in the line)
    for q in('pf','pm'):
        p=X[tp(x[q])] if x[q] is not None else None
        if p and (p.get('b') or 0)>5300 and not x.get('art') and not 14<=x['b']-p['b']<=75: log['year left out'].append((x.get('he'),x['b'],p.get('he'),p['b'])); x['b']=None; break
# (his wife taken for a man: "Golda")
for i in range(len(X)):
    x=X[i]
    if up[i]!=i or x['f'] or x.get('art') or x['mp'] or i in SPEC or not x['sp'] or not x.get('he'): continue
    if any(not X[tp(y)]['f'] and X[tp(y)].get('art') for y in x['sp']) and cl(x['he'].split()[0]) in KW and _m[cl(x['he'].split()[0])]<2: x['f']=1; stat['a wife']+=1
MOT={C.F[k][0] for k in range(len(C.F)) if C.F[k][1]=='mot'}
for i in range(len(X)):
    x=X[i]
    if up[i]!=i or x.get('gone') or x['pf'] is None or x['pm'] is None or i in DOC or i in SPEC or x.get('line') or x.get('art') in MOT: continue
    F_=tp(x['pf']); m=tp(x['pm'])
    if F_ in TWO and not X[m].get('art'): x['pm']=None; stat['mother left open']+=1; log['mother left open'].append((X[F_].get('he'),x.get('he'),X[m].get('he')))
# ---- the owner's own (Dec 31): Shlomo Zalman Lifshitz of Kfar Chabad, Yitzchok Peretz's son, Binyomin Levin's son-in-law, Binyomin's father: one man
def couple(i,j): X[i]['sp'].add(j); X[j]['sp'].add(i)
def own_(he,f,en,dad=None,mom=None,b=None,**k): i=new(he,f,own=(en,he),b=b,**k); X[i].update(pf=dad,pm=mom); return i
sl=next(k for k in kidsof(a_('יצחק פרץ ליפשיץ')) if X[k].get('he')=='שלמה זלמן ליפשיץ'); cl_=next(i for i in ones('חיה לאה ליפשיץ',lambda i:X[i].get('own')))
one(sl,tp(X[a_('בנימין ליפשיץ')]['pf'])); [one(sl,h) for h in list(X[cl_]['sp'])]; X[sl]['sp']={cl_}; X[cl_]['sp']={sl}; X[a_('בנימין ליפשיץ')]['pm']=cl_
yy=own_('יוסף יחיאל ליפשיץ',0,'Yosef Yechiel Lifshitz',sl,cl_); own_('צביקה ליפשיץ',0,'Tzvika Lifshitz',sl,cl_)
mu=own_('מושקא פלינט',1,'Mushka Flint',yy); X[mu]['née']='ליפשיץ'; yf=next(i for i in range(len(X)) if up[i]==i and (X[i].get('he') or '')=='יעקב שמעון פלינט' and X[i]['pf'] is not None and 'אברהם מיכאל' in (X[tp(X[i]['pf'])].get('he') or '')); couple(mu,yf); own_('מנחם מענדל פלינט',0,'Menachem Mendel Flint',yf,mu,5769,q='b')
for k in kidsof(a_('יצחק פרץ ליפשיץ')):
    for h,n,e in(('רבקה','רבקה בן מנחם','Rivka Ben Menachem'),('יפה שיינדל שמעון','יפה שיינדל שמעון','Yaffa Shaindel Shimon')):
        if (X[k].get('he') or '')==h: X[k].update(he=n,own=(e,n),**{'née':'ליפשיץ'})
# (Dovid Altein's son Shlomo)
da=next(i for i in range(len(X)) if up[i]==i and (X[i].get('he') or '')=='דוד אלטיין'); own_('שלמה אלטיין',0,'Shlomo Altein',da,tp(next(iter(X[da]['sp']))),5768,q='b')
# (Shraga Feivel Browd's son Levi, and his son Shmuel)
fb=next(i for i in range(len(X)) if up[i]==i and (X[i].get('he') or '')=='שרגא פייוול בראוד'); fm=tp(next(iter(X[fb]['sp']))); X[fb]['sur']=('Browd','בראוד')
lb=own_('לוי בראוד',0,'Levi Browd',fb,fm); 
yj=next(i for i in range(len(X)) if up[i]==i and (X[i].get('he') or '')=='יוסף יצחק יוניק'); bj=own_('בת שבע בראוד',1,'Batsheva Browd',yj,next((tp(y) for y in X[yj]['sp']),None)); X[bj]['née']='יוניק'; couple(lb,bj)
own_('שמואל בראוד',0,'Shmuel Browd',lb,bj,5769,q='b')
# (Yosef Yitzchok Levin of Palo Alto, Sholom Dovber Popack's son-in-law, is Dovber's son)
d=[k for k in kidsof(a_('שלום דובער פופאק')) if (X[k].get('he') or '').startswith('דינה')]; m=[i for i in range(len(X)) if up[i]==i and any('117564' in MP[z]['ls'] and MP[z]['k']=='Yosef Levin' for z in X[i]['mp'])] if 'MP' in globals() else []
print('Levin of Palo Alto',d,m)
if d and m:
    h=[tp(y) for y in X[d[0]]['sp']]; w=[tp(y) for y in X[m[0]]['sp']]
    for y in h: one(m[0],y)
    for y in w: one(d[0],y)
    X[m[0]]['sp']={d[0]}; X[d[0]]['sp']={m[0]}; X[m[0]]['pf']=own_('דובער לוין',0,'Dovber Levin')
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'marriages.py')).read())
pickle.dump((X,up,fam,mi,SPEC),open(S+'tree2.pkl','wb'))
if __name__=='__main__':
    print(dict(stat))
    import random; random.seed(1)
    for k,v in log.items(): print('##',k,len(v)); [print('   ',*x,sep=' | ') for x in random.sample(v,min(int(__import__('os').environ.get('SHOW','30')),len(v)))]
