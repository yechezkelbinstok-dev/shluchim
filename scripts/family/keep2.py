import pickle,collections,json
from en import *
import en
from spell import *
X,up,fam,mi,SPEC=pickle.load(open(S+'tree2.pkl','rb')); MP=json.load(open(S+'mp.json'))
def tp(i):
    while up[i]!=i: i=up[i]
    return i
# (one person who stood twice: twice.py's pairs, found on a first pass of the tree)
SAME=S+'same.json'; import os
if os.path.exists(SAME) and not os.environ.get('NOSAME'):
    for i,j in json.load(open(SAME)):
        i,j=tp(i),tp(j)
        if i==j: continue
        a,b=X[i],X[j]; up[j]=i; a['mp']=a['mp']+[z for z in b['mp'] if z not in a['mp']]; a['sp']=a['sp']|b['sp']
        for q in set(b)-{'mp','sp','gx','gone'}:
            if a.get(q) in(None,'',[]) or q in('b','d') and a.get(q)==1 and b.get(q): a[q]=b[q] if b.get(q) is not None else a.get(q)
    for i in range(len(X)):
        if up[i]==i: X[i]['sp']={tp(y) for y in X[i]['sp']}-{i}
# (the l'chaim and wedding posts: lchaim.py's list, made of the tree without them)
LCH=S+'lch.json'; NEWL=[]
if os.path.exists(LCH) and not os.environ.get('NOSAME') and not os.environ.get('NOLCH'):
    def one_(i,j):
        i,j=tp(i),tp(j)
        if i==j: return i
        a,b=X[i],X[j]; up[j]=i; a['mp']=a['mp']+[z for z in b['mp'] if z not in a['mp']]; a['sp']=a['sp']|b['sp']
        for q in set(b)-{'mp','sp','gx','gone'}:
            if a.get(q) in(None,'',[]) or q in('b','d') and a.get(q)==1 and b.get(q): a[q]=b[q] if b.get(q) is not None else a.get(q)
        return i
    def man_(q,i=None):
        # (gl: the given names as the post has them; née2: her family's name as it's spelled there)
        if i is None: X.append({'pf':None,'pm':None,'sp':set(),'f':q['f'],'mp':[],'art':None,'b':None,'d':None,'desc':''}); up.append(len(up)); i=len(up)-1
        x=X[i]; x['gl']=q['g']; x['first']=x['he']=q['g'][1] or q['g'][0]; NEWL.append(i)
        if q['f']:
            if x['pf'] is None: x['née']=q['s'][1] or q['s'][0]; x['née2']=q['s']
        elif not(x['pf'] is not None and q.get('pf') is None): x['sur']=q['s']; x['he']+=' '+(q['s'][1] or q['s'][0])
        for z in('pf','pm'):
            if q.get(z) is not None and x[z] is None: x[z]=tp(q[z])
        if q.get('nd') is not None: dad_(q['nd'],i)
        return i
    ND_=[]; NDI={}
    def dad_(n,i):
        if X[i]['pf'] is not None: return
        if n not in NDI: NDI[n]=man_(ND_[n])
        X[i]['pf']=NDI[n]
    for o in json.load(open(LCH)):
        if o['k']=='fathers': ND_=o['l']; continue
        if o['k']=='nd': dad_(o['nd'],tp(o['a'])); continue
        if o['k']=='join': one_(o['a'],o['b']); continue
        if o['k']=='dad':
            a=tp(o['a'])
            if X[a]['pf'] is None: X[a]['pf']=tp(o['pf']); X[a]['pm']=tp(o['pm']) if o.get('pm') is not None else None
            continue
        if o['k']=='couple':
            a,b=tp(o['a']),tp(o['b'])
            if o.get('name') and not X[b].get('he') and not X[b]['mp']: x=X[b]; x['gl']=o['name']; x['first']=x['he']=o['name'][1] or o['name'][0]; NEWL.append(b)
            if o.get('née'):
                x=X[b] if X[b]['f'] else X[a]
                if x['pf'] is None and not x.get('née'): x['née']=o['née'][1] or o['née'][0]; x['née2']=o['née']
        else:
            a,b=o['a'],o['b']; ia=tp(a) if isinstance(a,int) else None; ib=tp(b) if isinstance(b,int) else None
            la=tp(o['bl_a']) if 'bl_a' in o else None; lb=tp(o['bl_b']) if 'bl_b' in o else None   # (his nameless wife, her nameless husband)
            if ia is None: ia=man_(a,lb)
            elif lb is not None: ia=one_(ia,lb)
            if ib is None: ib=man_(b,la)
            elif la is not None: ib=one_(ib,la)
            a,b=ia,ib; X[a]['sp']=set(X[a]['sp'])|{b}; X[b]['sp']=set(X[b]['sp'])|{a}
        if not o.get('born'):
            for z in(a,b): X[z]['wed']=[o['d'],o['w'],o['u']]
    for i in range(len(X)):
        if up[i]==i: X[i]['sp']={tp(y) for y in X[i]['sp']}-{i}
# (what the teshuros tell: teshuros.txt, read by hand)
import teshuros as TS_
if not os.environ.get('NOSAME') and not os.environ.get('NOLCH'):
    pickle.dump((X,up,MP),open(S+'tsh.pkl','wb'))
    if not os.environ.get('NOTSH'):
        # (photos of those with no article of their own: family-photos.json has them by the way to them, as here)
        FC_={k:(TS_.Tree(X,up,MP).res(k),v[0]) for k,v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../data/family-photos.json'))).items() if k[0]=='['}
        T_=TS_.apply(X,up,MP); json.dump({str(tp(i)):v for i,v in T_.facts.items() if v},open(S+'tsh.json','w'),ensure_ascii=False); NEWL+=[i for i in T_.new if tp(i)==i]
        WAY_=T_.ways()   # (each one's way to him, for the changes the owner makes on the page: export.py)
        for k,(i,v) in FC_.items():
            if i is None: i=T_.res(k)
            if i is None: print('PHOTO OF NOBODY',k)
            else: X[tp(i)]['face']=v
        if __name__=='__main__':
            print('teshuros',dict(T_.c))
            for b_ in T_.bad: print('   !!',*b_,sep=' | ')
# (a couple the l'chaims put there and a teshura or a notice tells of too: they stood twice)
if not os.environ.get('NOSAME') and not os.environ.get('NOLCH') and not os.environ.get('NOTSH'):
    import same as Z_,difflib,re
    # (a wife's maiden name on the map: two couples of one name aren't one when it isn't the other wife's family)
    _w=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../web/data/centers.geojson')
    NEE_={(str(c['id']),' '.join(f"{q.get('firstName') or ''} {q.get('lastName') or ''}".split())):q['nee'] for f in json.load(open(_w))['features'] for c in f['properties']['centers'] for q in c.get('personnel') or [] if q.get('nee')}
    EL_=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'english.json')))['last']
    def eg_(i):
        """[given, family, her own family's], English; or None"""
        x=X[i]; n=(x.get('née2') or [''])[0] or next((NEE_[c,' '.join(MP[m]['k'].split())] for m in x['mp'] for c in MP[m]['ls'] if (c,' '.join(MP[m]['k'].split())) in NEE_),'')
        if x.get('gl'): return [x['gl'][0],(x.get('sur') or [''])[0],n]
        w=(x['own'][0] if x.get('own') else MP[x['mp'][0]]['k'] if x['mp'] else '').split()
        if not w: return None
        s=(x.get('sur') or [''])[0] or ('' if x.get('whole') and x.get('own') else w[-1]); g=' '.join(w)
        return [g[:-len(s)].strip() if s and g.endswith(s) else g,s,n]
    def own_(i):
        """her own family's name: the maiden name told, or her father's (from the Hebrew where he has no English)"""
        a=(eg_(i) or ['','',''])[2]
        if a or X[i]['pf'] is None: return a
        f=tp(X[i]['pf']); a=(eg_(f) or ['',''])[1]; w=re.sub(r'\([^)]*\)','',X[f].get('art') or X[f].get('he') or '').split()
        l=cl(w[-1]) if len(w)>1 else ''
        return a or l and (AS_WRITTEN.get(l) or LASTX.get(l) or EL_.get(l) or elast(l)[0])
    def hg_(i): return [TS_.n_(w) for w in (X[i].get('he') or '').split()]
    def gv_(i,j):
        a,b=eg_(i),eg_(j)
        if a and b: return Z_.ok(Z_.gk(a[0]),Z_.gk(b[0]))
        a,b=hg_(i),hg_(j); return bool(a and b) and a[0]==b[0]
    def fm_(i,j,k=1):
        """one family name? None: one of them isn't told"""
        a,b=eg_(i),eg_(j)
        if a and b and a[k] and b[k]: return Z_.sur(a[k],b[k])
        a,b=hg_(i),hg_(j); return a[-1]==b[-1] if k==1 and len(a)>1 and len(b)>1 else None
    def pr_(i,j):
        for q in('pf','pm'):
            a,b=X[i][q],X[j][q]
            if a is None or b is None: continue
            a,b=tp(a),tp(b)
            if a!=b and X[a].get('he') and X[b].get('he') and not gv_(a,b): return False
        a,b=X[i].get('b'),X[j].get('b'); return not(a and b and a!=b)
    new_={tp(i) for i in T_.new}-{tp(i) for i in T_.parted}; cs_=[(i,j) for i in range(len(X)) if up[i]==i and not X[i].get('gone') and not X[i]['f'] for j in {tp(y) for y in X[i]['sp']} if X[j]['f'] and not X[j].get('gone')]
    W_=[(i,j) for i,j in cs_ if X[i].get('gl') or X[j].get('gl') or X[i].get('wed')]
    for h,w in [c for c in cs_ if c[0] in new_ or c[1] in new_]:
        for i,j in W_:
            h,w,i,j=tp(h),tp(w),tp(i),tp(j)
            if (h,w)==(i,j) or not(h==i or gv_(h,i) and fm_(h,i)) or not(w==j or gv_(w,j)) or not pr_(h,i) or not pr_(w,j): continue
            if w!=j:
                a,b=own_(w),own_(j)
                if a and b and not Z_.sur(a,b) and difflib.SequenceMatcher(None,Z_.vow(a),Z_.vow(b)).ratio()<.6: print('   not one couple:',X[h].get('he'),'+',X[w].get('he'),'| née',a,'and',b); continue
            print('   twice, by hand and by a l\'chaim',X[h].get('he'),'+',X[w].get('he'),'|',X[i].get('he'),'+',X[j].get('he'))
            if w!=j: T_.one(w,j)
            if h!=i: T_.both(h,i)
# (a man with one wife: she's the mother of his children, a woman's one husband the father; not where a second marriage is told of, or the years don't fit)
if 1:
    TWO_=re.compile('בזיווג|מזיוו|בזו"ר|בזו"ש|מזו"ר|מזו"ש|בזוו|מזוו|נישואיו השני|נישואיה השני|נישא בשנית|התחתן בשנית|נישאה בשנית|אשתו השני|אשתו הראשונ|אשתו השלישית|אם חורגת|אמו החורגת|גרוש')
    AT_={}
    for l in open('/home/user/chabadpedia/index.tsv',encoding='utf-8'):
        c=l.rstrip('\n').split('\t')
        if len(c)>3: AT_[c[2]]='/home/user/chabadpedia/'+c[3]
    _t={}
    def two_(i):
        a=X[i].get('art')
        if not a or a not in AT_: return False
        if a not in _t:
            try: _t[a]=bool(TWO_.search(open(AT_[a],encoding='utf-8').read()))
            except OSError: _t[a]=False
        return _t[a]
    nm_=0
    for i in range(len(X)):
        if up[i]!=i or i in SPEC and X[i]['pf'] is None or X[i].get('line') or X[i].get('gone') or X[i].get('nofill'): continue
        x=X[i]; f=tp(x['pf']) if x['pf'] is not None else None; m=tp(x['pm']) if x['pm'] is not None else None
        if (f is None)==(m is None): continue
        a=f if f is not None else m; s=[y for y in {tp(y) for y in X[a]['sp']} if not X[y].get('gone')]
        if len(s)!=1 or X[a].get('line') or two_(a) or two_(s[0]) or two_(i) or s[0]==i or bool(X[s[0]]['f'])==bool(X[a]['f']): continue
        q=X[s[0]]; b=x.get('b')
        if b and q.get('b') and not 15<=b-q['b']<=(52 if q['f'] else 65) or b and (q.get('d') or 0)>1 and b>q['d']+(0 if q['f'] else 1): continue
        x['pm' if f is not None else 'pf']=s[0]; nm_+=1
    print('the other parent, by one marriage',nm_)
FST={cl(h) for h in HF.values()}|{cl(w) for w in FIX}
ONES=[a for a,b in json.load(open(S+'ones.json'))]
FEMX=(set(ONES)-{w for w in ONES if w in xL})|set(FIRSTX)
EN=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'english.json')
if __import__('os').path.exists(EN) and not __import__('os').environ.get('NOEN'):
    _e=json.load(open(EN)); [LASTX.setdefault(a,b) for a,b in _e['last'].items()]; [FIRSTX.setdefault(a,b) for a,b in _e['first'].items()]
def split(n,f=0):
    w=cl(n).split()
    if len(w)<2: return cl(n),''
    if len(w)>=3 and w[-2] in('שם','הר','בן','אבו','בר','די','דה','משי','דון','מור','הלוי','הכהן') or ' '.join(w[-2:])=='אבן ישראל': return ' '.join(w[:-2]),' '.join(w[-2:]).replace('הלוי ','').replace('הכהן ','')
    # (a second given name isn't a last name: Chaya Mushka, Yosef Yitzchok)
    if w[-1] in FST and w[-1] not in xL or f and w[-1] in FST|FEMX or w[-1] in FST and len(w)==2 and not cL.get(next(iter(xL.get(w[-1],{'':0})),''),0)>2: return ' '.join(w),''
    return ' '.join(w[:-1]),w[-1]
def ename(w,f=None):
    # one given name
    if w in SKIP: return '',True
    if f and w in FEMN: return FEMN[w],True
    if f is not None and not f and w in MALN: return MALN[w],True
    if w in FIRSTX: return FIRSTX[w],True
    e=efirst(w)
    if not e[1] and elname(w)[1]: return elname(w)
    return e
def elname(l):
    if not l: return '',True
    if l in AS_WRITTEN: return AS_WRITTEN[l],True
    if l.startswith('הר '): return 'Har '+elast(l[3:])[0],True
    if l in LASTX: return LASTX[l],True
    if l in TOWN: return 'of '+TOWN[l],True
    if l in FIRSTX: return FIRSTX[l],True
    return elast(l)
NF={cl(k):v for k,v in NAMEFIX.items()}
for i,x in enumerate(X):
    if up[i]!=i or x['mp'] or not x.get('he') or i in SPEC: continue
    h=re.sub(r'\s+',' ',x['he'].replace("'''",' ')).strip(); x['he']=NF.get(cl(h),h); w=x['he'].split()
    while w and cl(w[-1]) in OFF: w.pop()
    h=' '.join(w); h=NF.get(cl(h),h); x['he']=re.sub(r"^חי'? ",'חיה ',h) if x['f'] else h
# (the children known by name alone: the name out of the line it stood in)
TITL=set("התמים הנערה הגברת החזן השליחה השליח הגב גב השופט פרופ הצלם הגאון החייל המוהל הצייר החסידי הדיין השמש השגריר דר הפרופסור פרופסור הצדקנית מרת המשגיח הרב ר רבי שוב הת הבכורה הבכור החסיד המשפיע הצדיק הנסתר הרבנית מר יבלחטא יבלחט הסופר המחנך המחנכת העסקן התאום השחקן העיתונאי עיתונאי הקרדיולוג המשבק ומחנך האדמור למחצה הכתב".split())
HEAD=re.compile(r'^(?:עורך הדין|חוקר התלמוד|איש התקשורת|לוחם האצ"ל|המרא דאתרא|הדיין|החייל בצבאות ה\'|בתו|בנו|בכורו|בכורתו|וכלתו|וחתנו|בעל המנגן|משורר הרוסי|בזוו"ש|מזוו"ש)\s+')
CUT=re.compile(r'\s+(?:(?:נהרג|נישא|גביר|הרב|משפחת|חורגו|נשא|נרצח|נפטר|התחתנ|ילידת?|זכתה|זכה|מחסידות|מחברי|שליח|שליחים|שלוח|בזיוו?ג|מזיוו?ג|בזוו|בזוו"ר|בתומכי|המכהנ?|המשמש|שנולדה?|שהספיקה|שנשאה?|שנשוי|בתאונת|בשואה|בצבאות|להתחתן|יקום|שיחי|מבוגרי|סבו|לומד|רעיית?|רעייתו|אשת|אשתו|בעלה|וחתנו|ובעלה|ומחנך|ומרצה|ר"מ|י"ג|ע"י|ע"ה|ז"ל|ה\'|הי"ד|מהעיר|אחות|אביו של|בת הרב|בן הרב|ב"ר|בי\'|בה\')[א-ת"\']*(?=\s|$).*|[-–].*)$|[(,/].*$|-(?:שליח|לוד|מיאמי|ירושלים).*$')
BAD=re.compile(r'^(?:\?|יחידו|התינוקת?|נוסף|נוספת|אחת|אחד|שלא|ממלא|חינוך|בית|שמו|תינוקת?|ואחיותיו|בנותיו|בנות|בנים|בניו|ילד|ילדה|ילדים|בן|בת(?! שבע| ציון| חן| אל)|מאביו|מאמו|מזיווג|מזווג|חסיד|לא|עוד|כל|המשגיח|רבי|מ|ראשון|שני|הוא|היא|צעירה?|סבו|חמיו|התחתנ[הו]|נישא[הו]?|נשאה?|תכננה|לפי|בעל|ומחנך|יקום|חורגו|משפחת)(?:\s|$)')
ENDW=set("השנייה השני שני שלישי ראשון זל עה סידני ברזיל מיאמי מונסי קליפורניה מלבורן טורונטו מונטריאול פלורידה בפלורידה ברוסטוב בשואה במדיסון פוסטוויל לונדון ירושלים בעלה עוד תוך המשמש ומחנך ומרצה רוחני עולם".split())
def tidy(h):
    h=re.sub(r"'''|[<>?]",' ',h).replace('׳',"'").replace('״','"'); h=re.sub(r'^מ"מ(?=\s)','מנחם מענדל',h); h=re.sub(r'\s+ב"ר\s+\S+(?=\s+\S)','',h)
    h=re.sub(r'\s+(?:שו"ב|מאנ"ש|האדמו"ר|רופא|פעיל|ששרד|ילדים|מנחלת|אף|ברימ"ט|טבי|בתר[א-ת"]+)(?=\s|$).*$','',h)
    if re.match(r'^[מב]?זוו"[שר]\s+\S+$',h): return ''
    h=re.sub(r'\s+',' ',h).strip(" .,:;-")
    while True:
        g=HEAD.sub('',h); w=g.split()
        while len(w)>1 and cl(w[0]) in TITL: w.pop(0)
        g=' '.join(w)
        if g==h: break
        h=g
    h=CUT.sub('',h).strip(" .,:;-"); w=h.split()
    while len(w)>1 and cl(w[-1]) in ENDW: w.pop()
    # (a family name of two words, twice: "שם טוב שם טוב")
    for k in(1,2):
        if len(w)>2*k and w[-k:]==w[-2*k:-k]: w=w[:-k]
    # (husband and wife in one line: "שמואל פישר מושקא פישר")
    if len(w)>3 and w[-1] in w[1:-2]: w=w[:w.index(w[-1])+1]
    h=' '.join(w); return '' if BAD.match(h) or not cl(h) else h
live=[i for i in range(len(X)) if up[i]==i and not X[i].get('gone')]
# (a wife whose family name stood where her own should have: "Zirkind Zirkind")
for i in live:
    h=cl(X[i].get('he') or '')
    if X[i]['f'] and h and len(h.split())==1 and not X[i]['mp'] and i not in SPEC:
        q=[tp(y) for y in X[i]['sp']]+[tp(X[i][k]) for k in('pf','pm') if X[i][k] is not None]
        if any(len(cl(X[z].get('he') or '').split())>1 and skel(cl(X[z]['he']).split()[-1])&skel(h) for z in q) and h not in FST: X[i]['he']=''
kids=collections.defaultdict(set)
for i in live:
    for k in('pf','pm'):
        if X[i][k] is not None: kids[tp(X[i][k])].add(i)
SP={i:{tp(y) for y in X[i]['sp']} for i in live}
blood=lambda i:bool(kids[i]) or X[i]['pf'] is not None or X[i]['pm'] is not None
adj={i:set(kids[i])|{tp(X[i][k]) for k in('pf','pm') if X[i][k] is not None}|SP[i] for i in live}
# (the owner, Dec 31: "all major chabad": so also the Chassidim whom nothing joins to anybody on the map:
# everyone with an article under one of Chabadpedia's lists of Chassidim, shluchim, rabbonim, mashpi'im or talmidim)
import re as _r
LIST=_r.compile(r'^(חסידים (?:ב|מ)תקופת|חסידים ש|חסידי חב"ד|שלוחים|בוגרי (?:תומכי|ישיבת|תורת)|משפיעים|רבני (?:חב"ד|קהילות חב"ד)|מנהלי מוסדות חב"ד|עסקנים חב"דיים|סופרים חב"דיים|גבירים חב"דיים|ראשי ישיבות חב"ד|אישים בכפר חב"ד|אישים בקראון הייטס|אישים בנחלת הר חב"ד|אישים הטמונים בחלקת חב"ד)')
CB='/home/user/chabadpedia/'; CHAB=set()
for r in open(CB+'index.tsv',encoding='utf8'):
    r=r.rstrip('\n').split('\t')
    if r[1]=='0' and any(LIST.match(c.strip()) for c in _r.findall(r'\[\[(?:קטגוריה|Category):([^\]|]+)',open(CB+r[3],encoding='utf8').read())): CHAB.add(r[2])
# (every shliach on the map, and every Chossid with an article, whether or not anything is known of his family: nobody is left off for
# that. Not these, which are no one man; nor those who were never Lubavitchers)
NOMAN=set("""רשימת תלמידי הקבוצה|האוכלוסיה החב"דית|השלוחים לארץ הקודש|התאומים מצרפת|Chabad on Campus|זקני אנ"ש|מאסרי חסידים ברוסיה הסובייטית|יציאת רוסיה תש"ו|ישיבת מחנה ישראל|בית דין רבני חב"ד בארץ הקודש|בית דין צדק קראון הייטס|שלשת הרועים|תומכי תמימים לודז (פולין)|חב"ד בקמפוס (ישראל)|חסידי אדמו"ר הזקן""".split('|'))
OUT=set("""דודו פישר|איסר יהודה אונטרמן|מנחם זמבה|מאיר עמית|פרידריך וישינסקי|יעקב כ"ץ (פוליטיקאי)|יוסף בא-גד|יונתן זקס|יצחק קראוס|בן ציון דינור|שולי רנד|שמואל רשבסקי|יצחק הוטנר|יצחק כדורי|יעקב ישראל הרצוג|שמואל יזהר|האריס סידלסקי""".split('|'))
CHAB|=set("""הבעל שם טוב|אליהו בייטלמן|אלתר אשר ריבלין|ברוך פריזנט|גרשון צבי רוזנשטיין|דוד בבינה|דוד טייבלום|דניאל סמדג'ה|חיים זאב וואלף רבינוביץ|יהושע זעליג פרסיץ (מוסקבה)|יעקב סלומון|מיכאל שניידר|נחום זוין|עודד קרבצ'יק|שניאור זלמן שניאורסון (מוויעליז, לודז')""".split('|'))
seen={i for i in live if X[i]['mp'] or X[i].get('free') or X[i].get('art') in CHAB and (blood(i) or SP[i] or X[i]['art'] not in NOMAN|OUT)}; q=list(seen)
while q:
    for y in adj[q.pop()]:
        if y not in seen: seen.add(y); q.append(y)
named=lambda i:bool(X[i].get('he') or X[i].get('en') or X[i]['mp'])
def thin(i,K):
    # nothing hangs on him: no article, not on the map, no children, and his wife (her husband) no more than a name
    if X[i]['mp'] or X[i].get('art') or X[i].get('free') or kids[i]&K: return False
    return all(not X[s]['mp'] and not X[s].get('art') and not kids[s]&K and X[s]['pf'] is None for s in SP[i]&K)
K=set(seen)
while True:
    d={i for i in K if thin(i,K)}
    if not d: break
    K-=d
# (and every child by name, though nothing more is told of him, with his wife or her husband: "he had 13 kids", the owner of
# a family that showed 2; whatever his age)
OLD=set(K); KIDS2=set()
for i in K:
    if i not in SPEC and not X[i]['mp'] and not X[i].get('art') and X[i].get('he') and not X[i].get('own') and not X[i].get('gl') and not re.match('רב |רבה |רבי ',X[i]['he']):
        h=tidy(X[i]['he'])
        if h!=X[i]['he'] and h and cl(h.split()[-1]) in FST and not X[i]['f']:
            c=collections.Counter(cl(X[z]['he']).split()[-1] for z in live if X[z]['pf'] is not None and tp(X[z]['pf'])==i and X[z].get('art') and not X[z]['f'] and len(X[z]['he'].split())>1)
            if c: h+=' '+c.most_common(1)[0][0]
        if h and cl(h)!=cl(X[i]['he']) and len(h.split())>1: print('TIDY',X[i]['he'],'=>',h); X[i]['he']=h
YB=lambda s,v:next((y for m in re.finditer(v+r'[^.;()]{0,45}?(ת[א-ת]{0,2}"[א-ת])(?![א-ת])',s) for y in [5000+sum({'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,'כ':20,'ל':30,'מ':40,'נ':50,'ס':60,'ע':70,'פ':80,'צ':90,'ק':100,'ר':200,'ש':300,'ת':400}.get(c,0) for c in m[1])] if 5450<=y<=5790 and y!=5600),None)
for rnd in range(6):   # (his children, theirs, and on)
    n0=len(K)
    def child(i): return any(X[i][k] is not None and tp(X[i][k]) in OLD for k in('pf','pm'))
    for i in live:
        if i in K or not child(i): continue
        if not X[i]['mp'] and not X[i].get('art') and X[i].get('he') and not X[i].get('gl'): X[i]['he']=tidy(X[i]['he'])
        ds=X[i].get('desc') or ''; ds=' '.join(ds) if isinstance(ds,list) else ds
        ds=re.split(r'(?:ילדי(?:ו|ה|הם)|בני(?:ו|ה|הם)|בנותי(?:ו|ה|הם)|להם בנים|לו ילדים)\s*[:,]',ds)[0]   # (not his children's years)
        if not X[i].get('b') and not X[i].get('art') and not X[i]['mp']:
            X[i]['b']=YB(ds,'(?:נולדה?|יליד[הת]?)')
            # (a woman's own: "his daughter Rivka - passed away 5779, wife of ... - passed away 5776")
            if not X[i].get('d'):
                w3='נפטרה|נהרגה|נרצחה'; X[i]['d']=(YB(ds,'(?:'+w3+')') if re.search(w3,ds) else YB(ds,'(?:נפטר|נהרג|נרצח)(?!ה)') if not X[i]['f'] else None)
            # (a year in that line that's somebody else's)
            for q in(X[tp(X[i][z])] for z in('pf','pm') if X[i][z] is not None):
                if X[i]['b'] and (q.get('b') and not 15<=X[i]['b']-q['b']<=70 or (q.get('d') or 0)>1 and X[i]['b']>q['d']+1): X[i]['b']=None
                if (X[i].get('d') or 0)>1 and q.get('b') and X[i]['d']<q['b']+13: X[i]['d']=None
            if (X[i].get('d') or 0)>1 and X[i]['b'] and not 0<=X[i]['d']-X[i]['b']<=105: X[i]['b']=X[i]['d']=None
        s=[y for y in SP[i] if y not in K]
        for y in s:
            if not X[y]['mp'] and not X[y].get('art') and X[y].get('he') and not X[y].get('gl'): X[y]['he']=tidy(X[y]['he'])
        s=[y for y in s if X[y].get('he') or X[y]['mp']]
        if X[i].get('he') or X[i]['mp'] or X[i].get('own') or any(X[y].get('he') and len(X[y]['he'].split())>1 or X[y]['mp'] or X[y].get('art') for y in SP[i]): KIDS2.add(i); KIDS2|=set(s)
    K|=KIDS2
    OLD=set(K)
    if len(K)==n0: break
for _ in(0,1): K|={i for i in map(tp,NEWL) if i in adj and adj[i]&K}
# (a nameless one stays only as the link: a child's mother isn't needed, a husband's wife who has a father here is)
while True:
    d=set()
    for i in K:
        if named(i) or X[i].get('keep') and kids[i]&K: continue
        if X[i]['f'] and X[i]['pf'] is not None and SP[i]&K: continue
        if not X[i]['f'] and kids[i]&K and SP[i]&K and all(X[s]['pf'] is not None for s in SP[i]&K): continue
        d.add(i)
    if not d: break
    K-=d
# (his whole name, as his article opens with it: the title often leaves out a middle name, "Simcha Zirkind" for Simcha Yerachmiel; owner, Dec 31)
# (not in the two passes before the last, whose names twice.py and lchaim.py match by)
import fullname as FN_
for i in K if not os.environ.get('NOSAME') and not os.environ.get('NOLCH') else ():
    if not X[i].get('art') or i in SPEC or X[i].get('line'): continue
    _r=FN_.full(X[i]['art'])
    if _r and len(_r[0])+len(_r[1])>len((X[i].get('full') or '').split()): X[i]['full']=' '.join(_r[0]+_r[1]); X[i]['mid']=_r[2]
if __name__=='__main__':
    print(len(seen),len(K),'map',sum(1 for i in K if X[i]['mp']),'nameless',sum(1 for i in K if not named(i)))
    ex={}; c=collections.Counter(); cf=collections.Counter()
    for i in K:
        if X[i]['mp'] or not X[i].get('he') or i in SPEC: continue
        f,l=split(X[i]['he'],X[i]['f'])
        if l and not elname(l)[1]: c[l]+=1
        for w in f.split():
            if not ename(w,X[i]['f'])[1]: cf[w]+=1; ex[w]=X[i]['he']
    print(len(c),sum(c.values()),len(cf),sum(cf.values()))
    print('LAST',' '.join(a+(f':{b}' if b>1 else '') for a,b in c.most_common())); print('FIRST',' ;; '.join(a+(f':{b}' if b>1 else '')+' <'+ex[a]+'>' for a,b in cf.most_common()))
