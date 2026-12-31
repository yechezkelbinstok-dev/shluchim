# the family file for the site: web/data/family.json, and web/data/family-map.json (for the map's profiles)
from keep2 import *
R='/home/user/shluchim/'
G=json.load(open(R+'web/data/centers.geojson')); HE_=json.load(open(R+'web/data/he.json'))
C={str(c['id']):c for f in G['features'] for c in f['properties'].get('centers') or []}
PS={}
for cid,c in C.items():
    for q in c.get('personnel') or []: PS.setdefault((cid,f"{(q.get('firstName') or '').strip()} {(q.get('lastName') or '').strip()}"),q)
def hw1(s,k):
    s=s.strip()
    if HE_[k].get(s): return HE_[k][s]
    w=[HE_[k].get(z) or HE_['first' if k=='last' else 'last'].get(z) or '' for z in s.split()]
    if not all(w): miss[s]+=1
    return ' '.join(w) if all(w) else ''
miss=collections.Counter()
kname=lambda q:f"{(q.get('firstName') or '').strip()} {(q.get('lastName') or '').strip()}"
BY=collections.defaultdict(dict)
for (a,k),q in PS.items(): BY[a][re.sub(r'\s+',' ',k).strip()]=q
def site(i):
    out=[]
    for x in X[i]['mp']:
        m=MP[x]
        for cid in m['ls']:
            q=BY.get(cid,{}).get(re.sub(r'\s+',' ',m['k']).strip())
            if q: out.append((cid,q))
    return out
order=sorted(K); N={i:n for n,i in enumerate(order)}
par=lambda i,k:(tp(X[i][k]) if X[i][k] is not None and tp(X[i][k]) in N else None)
sp=lambda i:sorted((s for s in SP[i] if s in N),key=(X[i].get('order') or []).index) if X[i].get('line') and X[i].get('order') else [s for s in SP[i] if s in N]
JOIN=re.compile(r'\s+')
rec={}
# ---- a married daughter whose husband isn't told of, by her own married name ("בתו, חנה זלדה מינקוביץ"): her father's is her maiden name.
# (GIV2: a second given name after all, read by hand; SUR2: a man's given name that's her family name)
GIV2=set('טשרנא סלאוע איטקע סויבל רייזע מעניא יטי באדאנא ריזה פריידה סולה פייגה דאבע אסיא מיכלה שינדל ראשל צילקא מרה ציבעל פרכה נוניה ריבא גליקל שולא לביאה טשיפא וויטא מכלא רייזיל יענטע ויכנה הנקא דובע עזיזא לאנא מאשע פרומט עטקה פראדאל רימא נינא סאסיע אידלא יענטע יוטע רילע רישקא ראסי קאווקה קרנדל שלום שצערא לינשה הלן'.split())
SUR2=set('שמואלי וולף אביעד וינברג שניאור קרביץ יקיר עמרם ליס דוד שיף מאיר יהודה בנימין ארון רחמים וואלף קאפל דרור ארנולד הרץ זוהר לב אסף אלישיב דיאמנט רם לוי אמיתי חן יפה'.split())
def wed_(i):
    if i in WED: return WED[i]
    WED[i]=''; x=X[i]
    if not x['f'] or x['mp'] or x.get('art') or i in SPEC or x.get('own') or x.get('first') or x.get('née'): return ''
    p=par(i,'pf'); h=re.sub(r'\s+(?:פאולו|פילדלפיה|מפומונה)$','',x.get('he') or '')
    if p is None or len(cl(h).split())<2: return ''
    if any(last(q)[0] for q in sp(i)): return ''
    o=last(p)[1]; f,l=split(h,1); w=cl(h).split()
    if not o or skel(w[-1])&skel(cl(o).split()[-1] if cl(o) else ''): return ''
    if h.endswith('מור יוסף'): l='מור יוסף'
    if not l and w[-1] in SUR2: l=w[-1]
    if not l or w[-1] in GIV2: return ''
    x['he']=h; t=[z for z in h.split() if cl(z)]; WED[i]=' '.join(t[-len(l.split()):]); return WED[i]
WED={}
# (a name that ends in a given name, "his son Michoel Gershon": the family name is the father's; and one spelled apart from the father's in his line alone, as the father's)
LASTGIV=set('גרשון זוסמן פרץ ליפמאן ליפמן יוזפא וולף נחום הערץ הירץ פייטל אלימלך בייניש געציל דוד שאול צדוק קיילע בונם חייקל הלל ולדימיר ישראל גריגורי מנדל זאנגוויל הלוי הכהן יוזיק לב'.split())
import difflib
def bon_(w): w=re.sub(r"[\"'׳״\-‎]",'',w); w=re.sub('[אהיועב]','',w.replace('צ','ז').replace('ץ','ז').replace('ש','ס').replace('ת','ט').replace('כ','ק').replace('ח','ק').replace('ן','נ').replace('ף','פ').replace('ם','מ')); return re.sub(r'(.)\1+',r'\1',w)
def fathers_(i,seen):
    """'given', 'spell' or ''"""
    x=X[i]; p=par(i,'pf')
    if x.get('art') or x.get('own') or x.get('gl') or x.get('sur') or i in SPEC or p is None or p in seen or site(i) or len((x.get('he') or '').split())<2: return ''
    w=x['he'].split()[-1]; z=last(p,seen+(i,))
    if not z[1] or not z[0] or z[1]=='הכהן': return ''
    f=z[1].split()[-1]
    if cl(w) in LASTGIV and cl(w)!=cl(f): return 'given'
    l=split(x['he'],x['f'])[1]
    if x['f'] or not l or len(l.split())!=1 or len(z[1].split())!=1 or l[0]=='מ' and l[1:2] and l not in z[1] and bon_(l)!=bon_(f): return ''
    a,b=elname(l)[0].lower(),z[0].lower()
    return 'spell' if bon_(l)==bon_(f) or difflib.SequenceMatcher(None,l,f).ratio()>=.72 or difflib.SequenceMatcher(None,a,b).ratio()>=.8 else ''
# (a letter standing for a name on the map, "Yitzchok D. Groner": the name itself, by his own article; FULL, by where he's told of; or what the letter always is
#  beside such a name. One nobody tells is left off: "Chaya Perman")
FULL={'Avrohom E. Plotkin':'Avrohom Eliyahu/אברהם אליהו','Yitzchok M. Lifshitz':'Yitzchok Meir/יצחק מאיר','Aryeh M. Sufrin':'Aryeh Moshe/אריה משה','Zalman A. Kantor':'Zalman Aharon/זלמן אהרן',
 'Shimon H. Posner':'Shimon Hillel/שמעון הלל','Shimon S. Z. Gruzman':'Shimon Shneur Zalman/שמעון שניאור זלמן','Shalom D. Greenberg':'Shalom Dovber/שלום דובער'}
BESIDE={('yosef','y'):'Yitzchok/יצחק',('yosef','i'):'Yitzchok/יצחק',('yoseph','y'):'Yitzchok/יצחק',('yossef','y'):'Yitzchok/יצחק',('menachem','m'):'Mendel/מענדל',('mendel','m'):'Menachem/מנחם',('zalman','s'):'Shneur/שניאור',
 ('schneur','z'):'Zalman/זלמן',('sterna','s'):'Sarah/שרה',('chaya','m'):'Mushka/מושקא',('sholom','b'):'Ber/בער',('tzvi','h'):'Hirsh/הירש',('devorah','l'):'Leah/לאה',('yehudah','l'):'Leib/ליב'}
def initials(i,q,en,he):
    ew=en.split(); low=[re.sub('[^a-z]','',w.lower()) for w in ew]; ini=[bool(re.fullmatch(r'[A-Z]\.?',w)) for w in ew]
    if not any(ini) or all(ini): return en,he
    z=FULL.get(kname(q))
    if z: return tuple(z.split('/'))
    hw=he.split(); hw=hw if len(hw)==len(ew) else ['']*len(ew)
    f=[w for w in split(X[i].get('he') or '',X[i]['f'])[0].split() if cl(w)] if X[i].get('art') else []; oe=[]; oh=[]
    for n,w in enumerate(ew):
        if not ini[n]: oe.append(w); oh.append(hw[n]); continue
        # (his article's own name at that place, if it begins with that letter)
        c=[]
        if len(f)>=len(ew):
            for k in (n,n+len(f)-len(ew)):
                e=ename(cl(f[k]),X[i]['f'])[0]
                if e and (e[0]==w[0] or (e[0],w[0]) in {('Y','I'),('I','Y'),('S','Z')}): c.append((e,f[k]))
        near=[low[m] for m in (n-1,n+1) if 0<=m<len(ew)]; b=next((BESIDE[(x,w[0].lower())] for x in near if (x,w[0].lower()) in BESIDE),None)
        if c: oe.append(c[0][0]); oh.append(c[0][1])
        elif b: e,h=b.split('/'); oe.append(e); oh.append(h)
    INI.append((kname(q),' '.join(oe),' '.join(oh))); return ' '.join(oe),' '.join(w for w in oh if w) if he else he
INI=[]
def first(i):
    s=site(i)
    if s:
        q=s[0][1]; a=q.get('firstNameHe') or hw1((q.get('firstName') or ''),'first')
        # (a name the map has no Hebrew for: as his article has it)
        if not a and X[i].get('he'): f,l=split(X[i]['he'],X[i]['f']); a=f
        return initials(i,q,(q.get('firstName') or '').strip(),a)
    if X[i].get('gl') and i not in SPEC: return X[i]['gl'][0],X[i]['gl'][1]
    if X[i].get('first') and i not in SPEC: h=X[i]['first']; return ' '.join(ename(cl(w),1)[0] for w in h.split()),h
    h=X[i].get('he') or ''
    if not h: return '',''
    f,l=split(h,X[i]['f']); q=wed_(i)
    if l and fathers_(i,())=='given': f=cl(h); l=''
    if X[i]['f'] and l and cl(l) in GIV2 and not q: f=' '.join([z for z in cl(h).split()]); l=''
    if q: h=X[i]['he']; l=q; f=' '.join(cl(h).split()[:-len(cl(q).split())])
    w=f.split()
    en=' '.join(z for z in (ename(x,X[i]['f'])[0] for x in w) if z)
    # (the Hebrew as written, less the family name)
    t=[x for x in re.sub(r'^(הרב|ר\'|רבי|הרבנית|מרת) ','',h).split() if cl(x) and cl(x) not in SKIP-{'הלוי','הכהן'}]
    n=len(l.split()) if l else 0
    return en,' '.join(t[:-n] if n else t)
# (surnames the machine spelled wrongly, for those not on the map: as the families write them there)
WORD={'אזדבא':'Osdoba','פריז':'Paris','הומינר':'Uminer','טייכטל':'Teichtal','ערנטרוי':'Ehrentreu','ארנטרוי':'Ehrentreu','זילברשטרום':'Zilberstrom','לבנהרץ':'Levenharts',
 'טברדוביץ':'Tvardovitz','גלויברמן':'Glauberman','גבירץ':'Gvirtz','ציפל':'Zippel'}
def last(i,seen=()):
    # (his or her own family name: as written; or the father's)
    if i in seen: return '',''
    if X[i].get('sur'): return X[i]['sur']
    if X[i].get('line'): return '',''
    if i in SPEC: return {'The Alter Rebbe':('',''),'The Mitteler Rebbe':('Schneuri','שניאורי')}.get(SPEC[i][0],('Schneerson','שניאורסון')) if not X[i]['f'] else ('','')
    s=site(i)
    if s and not X[i]['f']: q=s[0][1]; return (q.get('lastName') or '').strip(),hw1((q.get('lastName') or ''),'last')
    if s and X[i]['f']:
        q=s[0][1]
        if q.get('nee'): return q['nee'],q.get('neeHe') or hw1(q['nee'],'last')
    p=par(i,'pf')
    h=X[i].get('he') or ''; f,l=split(h,X[i]['f']) if h and not s else ('','')
    if X[i]['f'] and p is not None: return last(p,seen+(i,))
    if l and p is not None and fathers_(i,seen): return last(p,seen+(i,))
    if l: 
        t=[x for x in h.split() if cl(x)]; return ('Schapiro' if X[i].get('art')=='ירחמיאל גדליה שפר' else AS_WRITTEN.get(cl(l)) or WORD.get(cl(l))) or elname(l)[0],' '.join(t[-len(l.split()):])
    if p is not None: return last(p,seen+(i,))
    # (a man told of by his given name alone: his sons' family name, or the maiden name his daughter is told by, or his wife's, if they agree)
    if not X[i]['f'] and h and len(cl(h).split())<=3 and not X[i].get('art') and not X[i].get('own'):
        c=[]
        for k in kids[i]:
            if k not in N or k in seen or X[k].get('own') or k in SPEC: continue
            if X[k]['f']: c+=[(elname(cl(X[k]['née']))[0],X[k]['née'])] if X[k].get('née') else []
            elif site(k): z=site(k)[0][1]; c.append(((z.get('lastName') or '').strip(),hw1((z.get('lastName') or ''),'last')))
            elif X[k].get('he'):
                z=split(X[k]['he'])[1]
                if z and z not in TOWN and z[0]!='מ' and z not in ('השוחט','הרב','כהן','לוי'): t=[y for y in X[k]['he'].split() if cl(y)]; c.append((WORD.get(cl(z)) or elname(z)[0],' '.join(t[-len(z.split()):])))
        for w in SP[i]:
            if w in N and X[w].get('he') and not X[w].get('art') and not X[w]['mp'] and not X[w].get('first'):
                l1=split(X[w]['he'],1)[1]; pw=par(w,'pf'); lp=split(X[pw]['he'])[1] if pw is not None and X[pw].get('he') else ''
                if l1 and cl(l1) not in GIV2 and l1 in xL and not(lp and skel(lp)&skel(l1)) and pw is not None and lp: c.append((WORD.get(cl(l1)) or elname(l1)[0],l1))
        if c and skel(cl(h).split()[-1])&skel(cl(c[0][1]).split()[-1] if cl(c[0][1]) else ''): return '',''
        if c and all(same(c[0],z) for z in c[1:]): FROM[i]=c[0]; return c[0]
    return '',''
FROM={}
# (second husbands no article of their own tells of: Shifra Goldberg's, after the crash of 5734; Sarah Sawilowsky's, told of last)
LASTH={'אברהם רייך','ישראל מרדכי רפן'}
same=lambda a,b:bool(a[1] and b[1] and (cl(a[1])==cl(b[1]) or skel(cl(a[1]))&skel(cl(b[1]))) or a[0] and a[0]==b[0])
def whole(i,r):
    """his whole name, English and Hebrew, when he's shown by less of it: his father's article has "Tzemach Menachem Mendel", his card "Mendel" """
    x=X[i]; h=x.get('full') or x.get('he') or ''; en,he=r['en'],r['he']; k=r.get('k') or [1,1]
    if not h or not he or not en or i in SPEC or x.get('line') or x.get('gl') and not x.get('mid') or not(x['mp'] or x.get('full')) or 0 in k: return None
    f,l=split(h,x['f']); w=[z for z in re.sub(r'^(הרב|ר\'|רבי|הרבנית|מרת) ','',h).split() if cl(z) and cl(z) not in SKIP]; sh=he.split()[:-k[1]]; se=en.split()[:-k[0]]; sr=he.split()[-k[1]:]
    if x['f'] and len(w)>1 and cl(w[-1]) in GIV2 and not skel(cl(w[-1]))&skel(cl(sr[-1])): g=w   # (a daughter told of by her given names alone)
    else: g=w[:-len(l.split())] if l else w[:-1]
    g=[z for z in g if not re.search(r'["״]|^דידן$',z)]; jn=lambda s:re.sub('[וי ]','',cl(' '.join(s)))
    for n in(2,1):   # (the family name once more: "Shem Tov" Shemtov, "Friedman" Friedman)
        if len(g)>n and jn(g[-n:])==jn(sr): g=g[:-n]
    if len(g)<=len(sh) or not sh: return None
    e=[ename(cl(z),x['f'])[0] for z in g]
    if not all(e): return None
    return [' '.join(e+en.split()[-k[0]:]),' '.join(g+sr)]
for i in order:
    x=X[i]; f=first(i); r={}
    hus=[s for s in sp(i)] if x['f'] else []
    s=site(i)
    if i in SPEC:
        en,he=SPEC[i]
        if x.get('line'): r['k']=[0,0]
    elif not (f[0] or f[1]):
        p=par(i,'pf'); en=he=''
    else:
        if x['f']:
            own=last(i); hl=('','')
            if x.get('née') and par(i,'pf') is None and (not s or x.get('née2') and not s[0][1].get('nee')): own=tuple(x.get('née2') or (elname(cl(x['née']))[0],x['née']))
            if s: q=s[0][1]; hl=((q.get('lastName') or '').strip(),hw1((q.get('lastName') or ''),'last'))
            elif len(hus)>=1:
                # (whose name she's under in her own article, or the last husband's)
                # (two husbands: the one an article tells of, or the map; not one whose family name isn't told; or LASTH's)
                hus=sorted(hus,key=lambda h:((X[h].get('he') or '') in LASTH,any(last(h)),bool(X[h].get('art') or X[h]['mp']),X[h].get('he') or ''))
                ls=[last(h) for h in hus]; h=x.get('he') or ''; l=split(h,1)[1]
                pick=next((z for z in ls if l and same(z,(elname(l)[0],l))),None); hl=pick or ls[-1]
                if any(h in SPEC for h in hus): hl=('','')
            if not hl[0] and wed_(i): q=wed_(i); hl=(WORD.get(cl(q)) or elname(cl(q))[0],q)
            l=hl if hl[0] else own
            if own[0] and hl[0] and not same(own,hl): r['n']=own
            elif own[0] and hl[0] and s and s[0][1].get('nee'): r['n']=own
        else: l=last(i)
        r['k']=[len(l[0].split()) if f[0] else 0,len(l[1].split()) if f[1] else 0]
        # (the family name already stood at the end of the given ones)
        g=f[1].split() if f[1] else []; e_=f[0].split() if f[0] else []
        if len(g)>1 and l[1] and skel(cl(g[-1])) & skel(cl(l[1]).split()[-1]) and cl(g[-1]) not in GIV2: f=(' '.join(e_[:-1]) if len(e_)>1 else f[0],' '.join(g[:-1])); r['k']=[len(l[0].split()) if f[0] else 0,len(l[1].split()) if f[1] else 0]
        elif len(e_)>1 and e_[-1]==l[0]: f=(' '.join(e_[:-1]),f[1])
        en=' '.join(z for z in (f[0],l[0]) if z); he=' '.join(z for z in (f[1],l[1]) if z)
    if x.get('own'): en,he=x['own']; r['k']=[0,0] if x.get('whole') else r.get('k')
    if x['f'] and x.get('own') and x.get('née') and (x.get('née2') or not r.get('n')) and en: r['n']=tuple(x.get('née2') or (elname(cl(x['née']))[0],x['née']))
    # (she goes by her own family name, Esther Binstok: no "née" of the same name)
    if x['f'] and x.get('own') and r.get('n') and not x.get('née') and he and cl(r['n'][1])==cl(he.split()[-1]): r.pop('n')
    r['en'],r['he']=en,he
    q=whole(i,r)
    # (a middle name goes on the card; on the map he stands as he's listed there, and one who goes by a later name, Mendel for Menachem Mendel, by that: the whole name is on the profile)
    if q and x.get('mid') and not x['mp'] and not x.get('own') and x.get('art') not in KNOWN: r['en'],r['he']=q
    elif q: r['u']=q
    rec[i]=r
out=[]; houses={}
# (Chabadpedia often gives no year of passing: whoever was born over 115 years ago isn't shown as living. The Rebbe's years are set in fixtree.py: Chabadpedia doesn't write his passing.)
for i in order:
    if (X[i].get('b') or 9999)<5787-115 and not X[i].get('d'): X[i]['d']=1
# (photos: a head shliach's own, as the map matches them, photos.json; the Rebbeim's)
FACES=json.load(open(R+'data/family-photos.json'))
PHOTO=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'photos.json')))
# (nesius, Hebrew years, as Chabadpedia in English counts it: from the day of the histalkus before; 0: no end, "5710–", owner, Dec 31)
NESIUS={'The Maggid of Mezritch':(5521,5533),'The Alter Rebbe':(5533,5573),'The Mitteler Rebbe':(5573,5588),'The Tzemach Tzedek':(5588,5626),'The Rebbe Maharash':(5626,5643),'The Rebbe Rashab':(5643,5680),'The Frierdiker Rebbe':(5680,5710),'The Rebbe':(5710,0)}
FACE={'The Alter Rebbe':'alter-rebbe','The Mitteler Rebbe':'mitteler-rebbe','The Tzemach Tzedek':'tzemach-tzedek','The Rebbe Maharash':'rebbe-maharash','The Rebbe Rashab':'rebbe-rashab','The Frierdiker Rebbe':'frierdiker-rebbe','The Rebbe':'the-rebbe'}
CI=HE_['cities']
sib=collections.defaultdict(list)
for i in order:
    x=X[i]; r=rec[i]; s=site(i)
    o={'n':[r['en'],r['he']]}
    if x.get('art') in KNOWN: o['n'][0]=KNOWN[x['art']]
    if x['f']: o['x']=1
    if r.get('k') not in (None,[1,1]): o['k']=r['k']
    if r.get('u') and x.get('art') not in KNOWN: o['u']=r['u']
    if r.get('n') and not r['n'][0].startswith('of ') and not(x['pf'] is not None and X[x['pf']].get('art')=='הבעל שם טוב'): o['m']=list(r['n'])
    if x.get('b'): o['b']=x['b']
    if x.get('d'): o['d']=x['d']
    elif s and any(q.get('isDeceased') for _,q in s): o['d']=1
    f,m=par(i,'pf'),par(i,'pm')
    if f is not None or m is not None: o['p']=[N[f] if f is not None else -1,N[m] if m is not None else -1]
    if x['f'] or True:
        z=[N[y] for y in sp(i)]
        if z: o['s']=z
    if s:
        o['c']=[[cid,kname(q)] for cid,q in s]
        for cid,q in s:
            c=C[cid]; city=c.get('city') or ''; city={'Roma':'Rome'}.get(city,city); houses[cid]=[city,CI.get(city,city)]
    if x.get('art'): o['a']=x['art']
    f=next((PHOTO[k] for k in (f'{cid}|{kname(q)}' for cid,q in s or []) if k in PHOTO),None)
    if f: o['f']=f'heads/{f}'
    elif i in SPEC and SPEC[i][0] in FACE: o['f']=f'rebbeim/{FACE[SPEC[i][0]]}'
    elif x.get('art') in FACES: o['f']=f"people/{FACES[x['art']][0]}"   # his own picture on Chabadpedia, cropped to the face
    elif x.get('face'): o['f']='people/'+x['face']   # (from the article of one of his family)
    if o['n'][0] in NESIUS:
        o['r']=list(NESIUS[o['n'][0]])
        if not o.get('d'): o['d']=NESIUS[o['n'][0]][1]
    out.append(o)
json.dump(order,open(S+'ids.json','w'))   # (for twice.py)
# ---- the families with the most on shlichus: a couple's children, grandchildren and great-grandchildren on the map
ON={n for n,o in enumerate(out) if o.get('c') and not o.get('d')}
KID=collections.defaultdict(list)
for n,o in enumerate(out):
    for q in set(o.get('p',[])):
        if q>=0: KID[q].append(n)
def down(n,g):
    s=set(); lay=[n]
    for _ in range(g):
        lay=[k for z in lay for k in KID[z] if k not in s]; s|=set(lay)
    return s
top=[]; used=set()
# (a family tree in general, not only who is on shlichus: by all the family, owner, Dec 31)
cand=sorted(((len(down(n,3)),n) for n,o in enumerate(out) if not o.get('x') and o['n'][0]),reverse=True)
for c,n in cand:
    if c<8 or order[n] in SPEC: continue
    d=down(n,3); 
    # (one whose family is one son's: the son's)
    if any(len(down(k,3))>=.8*c for k in KID[n]): continue
    if len(d&used)>=.5*c: continue
    used|=d; top.append([n,c])
    if len(top)==60: break
print('TOP',' ;; '.join(f"{out[n]['n'][0]} {c}" for n,c in top))
print('no Hebrew for',miss.most_common(30))
# ---- checks
nam=lambda o:o['n'][0]
print(len(out),'nameless',sum(1 for o in out if not o['n'][0]),'no English',sum(1 for o in out if o['n'][1] and not o['n'][0]),'no Hebrew',[o['n'][0] for o in out if o['n'][0] and not o['n'][1]][:20],sum(1 for o in out if o['n'][0] and not o['n'][1]))
print('men without a family name',sum(1 for o in out if not o.get('x') and len(o['n'][1].split())<2))
# (one family, one spelling: a father and his son, Nemes and Nemes, aren't נמס and נעמעס. An article's own spelling stays, and in English the map's;
# whoever has neither is spelled as his father, or as his son who has one; a wife as her husband)
def sur_(o,z):
    n=o.get('k',[1,1])[z]; w=o['n'][z].split(); return w[-1] if n==1 and len(w)>1 else ''
def respell(o,z,to):
    w=o['n'][z].split(); w[-1]=to; o['n'][z]=' '.join(w)
KIDS_=collections.defaultdict(list); NUM_={id(o):n for n,o in enumerate(out)}; one_=collections.Counter()
for o in out:
    if not o.get('x') and o.get('p') and o['p'][0]>=0: KIDS_[o['p'][0]].append(o)
def lead(o,z): return o.get('a') if z else o.get('c')
def keeps(o,z): return o.get('a') or not z and o.get('c')
qt_=lambda t:t.replace('״','"').replace('׳',"'").rstrip("'")
def like_(o,q,z):   # (the other language has them as one)
    if not z and {sur_(o,0),sur_(q,0)}&{'Neriah','Kravtchik'}: return False
    a,b=sur_(o,1-z),sur_(q,1-z); return a and qt_(a)==qt_(b) and not o.get('r') and sur_(o,z) and sur_(q,z) and qt_(sur_(o,z))!=qt_(sur_(q,z))
for o in out:   # (as his article's title has it: רוט, not the machine's רות; one title there is mistyped)
    w=re.sub(r'\s*\(.*','',o.get('a') or '').split(); q=sur_(o,1)
    if q=='דרבדמיקר': respell(o,1,'דרברמדיקר')
    elif len(w)>1 and q and not o.get('x') and qt_(w[-1])!=qt_(q) and bon_(w[-1])==bon_(q) and w[-1]!='דרבדמיקר': respell(o,1,w[-1]); one_['title']+=1
for n,o in enumerate(out):   # (up)
    for z in(0,1):
        if o.get('x') or keeps(o,z): continue
        c=[sur_(q,z) for q in KIDS_[n] if lead(q,z) and like_(o,q,z)]
        if c and len(set(c))==1: respell(o,z,c[0]); one_['father']+=1; o.update({} if z else {'en1':1})
q_=[n for n,o in enumerate(out) if not o.get('x') and not(o.get('p') and o['p'][0]>=0)]
while q_:   # (down)
    n=q_.pop()
    for o in KIDS_[n]:
        for z in(0,1):
            if not keeps(o,z) and (z or lead(out[n],0) or out[n].get('en1')) and like_(o,out[n],z): respell(o,z,sur_(out[n],z)); one_['son']+=1; o.update({} if z else {'en1':1})
        q_.append(NUM_[id(o)])
for o in out:
    if o.get('x')!=1: continue
    for z in(0,1):
        h=[out[y] for y in o.get('s') or [] if sur_(o,1-z) and sur_(out[y],1-z)==sur_(o,1-z)]
        if len(h)==1 and (z or not o.get('c')) and like_(o,h[0],z): respell(o,z,sur_(h[0],z)); one_['wife']+=1
    if o.get('m') and o.get('p') and o['p'][0]>=0:
        f=out[o['p'][0]]
        if o['m'][0]==sur_(f,0) and sur_(f,1) and len(o['m'][1].split())==1 and qt_(o['m'][1])!=qt_(sur_(f,1)): o['m'][1]=sur_(f,1); one_['née']+=1
for o in out: o.pop('en1',None)
print('one family, one spelling',dict(one_))
# (her maiden name in her father's own English spelling, where the Hebrew is one: Fischer's daughter isn't née Fisher)
nf=0
for o in out:
    if not o.get('m') or not o.get('p') or o['p'][0]<0: continue
    f=out[o['p'][0]]; k=f.get('k',[1,1]); e,h=(' '.join(f['n'][z].split()[-k[z]:]) if k[z] and f['n'][z] else '' for z in(0,1))
    if e and h==o['m'][1] and e!=o['m'][0] and o['m'][0] not in('Farouz','Wolles'): o['m'][0]=e; nf+=1
print('maiden names spelled as the father',nf)
print('Latin in the Hebrew',[o['n'] for o in out if re.search('[A-Za-z]',o['n'][1])][:10],'Hebrew in the English',[o['n'] for o in out if re.search('[א-ת]',o['n'][0])][:10])
print('city Hebrew missing',[k for k,v in houses.items() if v[0]==v[1]][:10],sum(1 for v in houses.values() if v[0]==v[1]))
# ---- everybody's way, for the changes the owner makes on the page (web/tree-edit.js): his own, or [whose way it goes on from, the next step]
WV=''; BUILT={}
if 'WAY_' in globals():
    wy={}
    for j,w in sorted(WAY_.items(),key=lambda z:z[0]!=tp(z[0])): wy.setdefault(tp(j),w)
    at_={w:N[i] for i,w in wy.items() if i in N}; W_=[]
    for i in order:
        w=wy.get(i,0); a,_,b=w.rpartition('>') if w else ('','',''); W_.append([at_[a],b] if a in at_ else w)
    print('no way to',sum(1 for w in W_ if not w),[rec[i]['en'] for i in order if i not in wy][:15])
    t_=json.dumps(W_,ensure_ascii=False,separators=(',',':')); WV=__import__('hashlib').md5(t_.encode()).hexdigest()[:8]
    open(R+'web/data/tree-ways.json','w').write('{"v":"'+WV+'","w":'+t_+'}')
    BUILT={k:(N[tp(j)] if j is not None and tp(j) in N else -1) for k,j in T_.edits.items()}
    print("the owner's own changes built in",len(BUILT))
json.dump({'_about':'The families of the shluchim, from Chabadpedia (copy of 24 Dec 2026) and the map. p: each person: n name [English, Hebrew], x 1 a woman, k words in the family name [English, Hebrew] where not one, m maiden name, b and d Hebrew years of birth and passing (d 1: passed away, year not known), p [father, mother], s husband or wife, c [house on the map, name there], r a Rebbe\'s nesius [from, to; 0 till today], a the Chabadpedia article, f a photo in web/img. h: the houses\' cities. t: the families with the most on shlichus [head, how many]. v: which tree-ways.json goes with it. e: the owner\'s own changes (tree-edits.json) built in already, and whom each added.','p':out,'h':houses,'t':top,**({'v':WV,'e':BUILT} if WV else {})},open(R+'web/data/family.json','w'),ensure_ascii=False,separators=(',',':'))
# the map's own: each listing [person, father, mother]
fm={}
for i in order:
    s=site(i)
    for cid,q in s:
        f,m=par(i,'pf'),par(i,'pm'); fm[re.sub(r'\s+',' ',f"{cid}|{(q.get('firstName') or '')} {(q.get('lastName') or '')}").strip()]=[N[i],N[f] if f is not None else -1,N[m] if m is not None else -1]
# (the fourth: his article on Chabadpedia, read on web/article.html; the fifth: his photo)
for k,v in fm.items():
    o=out[v[0]]; t=o.get('a')
    if t or o.get('f'): fm[k]=[*v,t or 0,*([o['f']] if o.get('f') else [])]
# (and photos of the fathers who aren't on the map themselves)
fm['_f']={str(v[1]):out[v[1]]['f'] for v in fm.values() if v[1]>=0 and out[v[1]].get('f') and not out[v[1]].get('c')}
json.dump(fm,open(R+'web/data/family-map.json','w'),ensure_ascii=False,separators=(',',':'))
import random
r=random.Random(5)
print(' ;; '.join(f"{o['n'][0]} / {o['n'][1]}"+(f" (née {o['m'][0]} / {o['m'][1]})" if o.get('m') else '') for o in r.sample(out,60)))
