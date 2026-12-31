# after tree.py: the Beis Harav by hand, names cleaned of stray words, children and wives listed twice joined, then checks
import pickle,collections,sys,json
from en import *
X,up,fam,mi=pickle.load(open(S+'tree.pkl','rb')); MP=json.load(open(S+'match.json'))['mp']; O=json.load(open(S+'graph2.json'))
def tp(i):
    while up[i]!=i: i=up[i]
    return i
log=collections.Counter(); notes=[]
def split(n):
    w=cl(n).split()
    if len(w)<2: return cl(n),''
    if len(w)>=3 and w[-2] in('שם','בן','אבו','בר','די','דה','משי','הלוי','הכהן'): return ' '.join(w[:-2]),' '.join(w[-2:]).replace('הלוי ','').replace('הכהן ','')
    return ' '.join(w[:-1]),w[-1]
def above(i,j):
    seen=set(); q=[tp(i)]
    while q and len(seen)<200:
        x=q.pop()
        for k in('pf','pm'):
            if X[x][k] is not None:
                y=tp(X[x][k])
                if y==tp(j): return True
                if y not in seen: seen.add(y); q.append(y)
    return False
def merge(i,j,force=False):
    i,j=tp(i),tp(j)
    if i==j: return i
    a,b=X[i],X[j]
    if not force:
        if above(i,j) or above(j,i): return None
        if a.get('art') and b.get('art'): return None
        if a['mp'] and b['mp'] and not set(a['mp'])&set(b['mp']): return None
        if a.get('b') and b.get('b') and abs(a['b']-b['b'])>2: return None
    if not force and (b.get('art') and not a.get('art') or b['mp'] and not a['mp'] and not a.get('art') or len(b.get('he') or '')>len(a.get('he') or '') and not a.get('art') and not a['mp'] and not b['mp']): i,j,a,b=j,i,b,a
    up[j]=i; a['mp']=a['mp']+[x for x in b['mp'] if x not in a['mp']]
    for k in('he','en','b','d','art','desc'):
        if not a.get(k) and b.get(k): a[k]=b[k]
    a['sp']|=b['sp']
    for k in('pf','pm'):
        if b[k] is not None:
            if a[k] is None: a[k]=b[k]
            elif tp(a[k])!=tp(b[k]): merge(a[k],b[k])
    return i
def live(): return [i for i in range(len(X)) if up[i]==i and not X[i].get('gone')]
def norm():
    for i in live():
        x=X[i]
        for k in('pf','pm'):
            if x[k] is not None:
                x[k]=tp(x[k])
                if x[k]==i or X[x[k]].get('gone'): x[k]=None
        x['sp']={y for y in (tp(z) for z in x['sp']) if y!=i and not X[y].get('gone')}
    for i in live():
        for y in X[i]['sp']: X[y]['sp'].add(i)
norm()
A={X[i]['art']:i for i in live() if X[i].get('art')}
a=lambda t:tp(A[t])
ART=dict(A)
def gone(i): X[tp(i)]['gone']=1
def wed(i,j): X[tp(i)]['sp'].add(tp(j)); X[tp(j)]['sp'].add(tp(i))
def kids_():
    k=collections.defaultdict(set)
    for i in live():
        for q in('pf','pm'):
            if X[i][q] is not None: k[tp(X[i][q])].add(i)
    return k
# ---- the Beis Harav (each from his own article)
AR=a('רבי שניאור זלמן מליאדי (אדמו"ר הזקן)'); MR=a('רבי דובער שניאורי (אדמו"ר האמצעי)'); TT=a('רבי מנחם מענדל שניאורסון (אדמו"ר הצמח צדק)'); MS=a('רבי שמואל שניאורסון (אדמו"ר המהר"ש)'); RS=a('רבי שלום דובער שניאורסון (אדמו"ר הרש"ב)'); FR=a('רבי יוסף יצחק שניאורסאהן (אדמו"ר הריי"צ)'); RB=a('רבי מנחם מענדל שניאורסאהן (אדמו"ר שליט"א)')
CMR=a('הרבנית חיה מושקא שניאורסון'); STA=a('סטערנא (אשת אדמו"ר הזקן)'); SHM=a('שיינא (אשת אדמו"ר האמצעי)'); CMT=a('חיה מושקא שניאורסון (אשת אדמו"ר הצמח צדק)'); RIV=a('רבקה שניאורסון (אשת אדמו"ר המהר"ש)'); STM=a('הרבנית שטערנא שניאורסון (אשת אדמו"ר המהר"ש)'); SSR=a('שטערנא שרה שניאורסון (אשת אדמו"ר הרש"ב)'); ND=a('נחמה דינה שניאורסון (אשת אדמו"ר הריי"צ)'); DL=a('דבורה לאה (בת אדמו"ר הזקן)'); SS=a('שלום שכנא אלטשולר'); AHA=a('אהרן אלכסנדרוב משקלוב (חתן אדמו"ר האמצעי)')
bad=[i for i in X[RIV]['sp'] if X[i].get('he')=='פריידא']; print('Maharash misnamed',bad)
for b in bad: X[b]['he']=None; X[b]['pf']=None; merge(MS,b,True)
for t,r in (('הרבי הריי"צ בילדותו וצעירותו',FR),('הרבי בילדותו וצעירותו',RB)):
    if t in A: X[a(t)]['art']=None; X[a(t)]['pf']=None; merge(r,a(t),True)
for i in live():
    h=X[i].get('he') or ''
    if h=='ו של אדמו"ר הריי"צ': merge(FR,i,True)
    if h=='הצמח צדק': 
        k=[j for j in live() if X[j]['pf'] is not None and tp(X[j]['pf'])==i]
        merge(TT,i,True) if k else gone(i)
if 'פעולותיהם של אדמו"רי חב"ד בסדר כרונולוגי' in A: gone(a('פעולותיהם של אדמו"רי חב"ד בסדר כרונולוגי'))
X[MR]['pf'],X[MR]['pm']=AR,STA; X[TT]['pf'],X[TT]['pm']=SS,DL; X[CMT]['pf'],X[CMT]['pm']=MR,SHM; X[MS]['pf'],X[MS]['pm']=TT,CMT; X[RS]['pf'],X[RS]['pm']=MS,RIV; X[FR]['pf'],X[FR]['pm']=RS,SSR; X[CMR]['pf'],X[CMR]['pm']=FR,ND; X[RB]['pf']=a('לוי יצחק שניאורסאהן (אב הרבי)'); X[RB]['pm']=a('חנה שניאורסון') if 'חנה שניאורסון' in A else X[RB]['pm']
sar=[i for i in live() if X[i]['pf'] is not None and tp(X[i]['pf'])==MR and (X[i].get('he') or '').startswith('שרה אלכסנדרוב')]
if sar: X[RIV]['pm']=sar[0]; X[RIV]['pf']=AHA; wed(AHA,sar[0])
for i,j in((AR,STA),(MR,SHM),(TT,CMT),(MS,RIV),(MS,STM),(RS,SSR),(FR,ND),(RB,CMR),(DL,SS),(a('לוי יצחק שניאורסאהן (אב הרבי)'),a('חנה שניאורסון'))): wed(i,j)
norm()
for w,h in ((a('חנה שניאורסון'),a('לוי יצחק שניאורסאהן (אב הרבי)')),(ND,FR),(DL,SS),(STA,AR),(SHM,MR),(CMT,TT),(SSR,RS),(CMR,RB)):
    for s in list(X[w]['sp']): 
        if s!=tp(h): merge(h,s,True)
norm()
def only(p,keep,sp):
    for k in list(kids_()[tp(p)]):
        if not (X[k].get('art') or X[k].get('he') in keep): X[k]['pf']=X[k]['pm']=None; notes.append(('left out',X[tp(p)].get('he'),X[k].get('he')))
    for y in list(X[tp(p)]['sp']):
        if y not in {tp(z) for z in sp}: X[tp(p)]['sp'].discard(y); X[y]['sp'].discard(tp(p))
only(AR,(),(STA,)); only(MR,(),(SHM,)); only(TT,('הרה"ק רבי יעקב מארשא',),(CMT,)); only(MS,(),(RIV,STM)); only(RS,(),(SSR,)); only(FR,('שיינא הורנשטיין',),(ND,)); only(RB,(),(CMR,)); only(a('לוי יצחק שניאורסאהן (אב הרבי)'),(),(a('חנה שניאורסון'),))
norm()
# (an article of one word is of the Tanach's Esther or Moshe, not of a family's)
for i in live():
    t=X[i].get('art') or ''
    if t and ' ' not in t.strip(): notes.append(('one-word article',t,[X[k].get('he') for k in kids_()[i]][:6],[X[z].get('he') for z in X[i]['sp']][:4])); X[i]['art']=None
# ---- names: stray words off
FST={cl(h) for h in HF.values()}|{cl(w) for w in FIX}
PL={cl(v) for k,d in H.items() if isinstance(d,dict) and k not in('first','last') for v in d.values() if isinstance(v,str) and 2<len(cl(v))<22}
print({k:len(v) for k,v in H.items() if isinstance(v,dict)},len(PL))
LEAD={'ו','של','רב','ר','חתנו','הר','מרת','לאשה','לאישה','בזיווג','שני','שלישי','ראשון','ביתו','בתו','בנו','לבית','הגביר','הסופר','השוחט','המשפיע','השליח','השלוחים','את','עם','לרבנית','הרבנית','הרהק','הרהח','הרהג','הרהת','מוהר','מוהרר','האברך','החסיד','הבחור','הת','גב','גברת','מר','דר','הרב','כולי','ואחיינו','בברכת','וגיסו','אחיו','גיסו','אשתו','זוגתו','רעייתו','רעיתו','נשוי','היתה','הייתה','היה','השנייה','הראשונה','השניה','השלישית','הרביעית','בילדותו','יבלחט','המחותן'}
CUT={'שהי','לבית','נכדתו','נכדו','מנכבדי','שנמנה','שליח','שליחה','שלוחי','שלוחים','ממ','על','ובן','ובת','במשפחה','משמשים','משמש','כשלוחי','למשפחת','התחתנה','התחתן','נישאה','עלי','וכך','על','שנת','לפני','מזקני','ניצול','הסמוכה','בדרך','בישיבת','משגיח','עורך','והמחנך','והתחתן','מחסידי','מחשובי','חתן','חתנו','אחיינו','בן','בת','נולד','נולדה','נפטר','נפטרה','רעיית','אשת','ז"ל','ע"ה','הי"ד','הידוע','בעל','יליד','תושב','תושבי','איש','מורה','מנהל','מנהלת','רבה','רבו','אב','ראש','משפיע','נכד','דודו','דודתו','אחותו','לאחר','שהיה','במוסדות','כ'}
JUNK=set('המהרש האמצעי הצמח הריי"צ הרשב רעננה תאנה הזקן כפר סידני ניו קראון לוס רעיה נולדו נישאו'.split())
CITY=[x.split() for x in ('קראון הייטס','לוס אנגלס','כפר חבד','נחלת הר חבד','קרית גת','קריית גת','קרית מלאכי','ראשון לציון','ניו יורק','בית שמש','ביתר עילית','פתח תקוה','תל אביב','באר שבע','בני ברק')]
def clean(h,f):
    if not h: return ''
    h=re.sub(r"[|\[\]=]|\{\{.*",' ',h); h=re.sub(r'\bמשתמש:','',h); w=h.split()
    if any(x in h for x in('http','קובץ')): return ''
    n=len(w)
    while w and (cl(w[0]) in LEAD or cl(w[0])==''): w.pop(0)
    for q in range(1,len(w)):
        if cl(w[q]) in('בן','בת') and q+1<len(w) and w[q+1] not in('הרב',"ר'",'רבי','הרה"ח','ר׳') and len(w)-q<=2: continue
        if cl(w[q]) in CUT and not(cl(w[q])=='בן' and q+1<len(w) and cl(w[q+1]) in('ציון','שושן','ישי','גוריון','טולילא','זכרי','חמו','אבו','עטר','שמחון','לולו','דוד','נון','סעדון','שבת','חיים') or cl(w[q])=='בעל' ): w=w[:q]; break
    for c in CITY:
        t=[cl(x) for x in w]
        if len(w)>len(c) and t[-len(c):]==c: w=w[:-len(c)]
    # "of Vitebsk": off the end, where it's not his only name
    if len(w)>=2 and re.match(r"^מ[א-ת]{3,}",cl(w[-1])) and cl(w[-1]) not in FST and cl(w[-1]) not in xL and cl(w[-1])[1:] in PL|{'ירושלים','ליובאוויטש','ליאדי','ליאזנא','שיוף','בזפלוב'}: w=w[:-1]
    if w and re.match(r'^ת[א-ת]{0,2}"[א-ת]$',w[0]): return ''
    if w and all(cl(x)[1:] in FST and cl(x)[:1]=='ו' and cl(x) not in FST for x in w[:1]): w[0]=w[0][1:]
    if len(w)<=2 and cl(' '.join(w)) in PL|{'ניקולייב','וורשה','ווארשא','רוסטוב','מוסקבה','לנינגרד'} and cl(w[0]) not in FST: return ''
    h=' '.join(w).strip(' -,.')
    if f and w and cl(w[0])[:1]=='ל' and cl(w[0]) not in FST and cl(w[0])[1:] in FST: h=h[1:]
    return h
chg=[]
for i in live():
    x=X[i]
    if x.get('art') and not re.search(r'^(הרב |ר\' )',x.get('he') or ''): continue
    h=x.get('he') or ''; c=clean(h,x['f'])
    if len(cl(c).split())==1 and cl(c) in LEAD|CUT|JUNK: c=''
    if c!=h: chg.append((h,c)); x['he']=c
print('names cleaned',len(chg)); json.dump(chg,open(S+'cleaned.json','w'),ensure_ascii=False)
# ---- one father, two children of one and the same name: one child told of twice
def fkey(i,parent=None):
    h=X[i].get('he') or ''
    if not h: return None
    w=cl(h).split(); f,l=split(h)
    pl_=split(X[parent].get('he') or '')[1] if parent is not None else ''
    if len(w)>1 and (skel(w[-1])&skel(pl_) if pl_ else False) or len(w)>1 and w[-1] not in FST: w=w[:-1] if len(split(h)[1].split())<2 else w[:-2]
    return ' '.join(sorted(base(t) for t in w)) or None
two=[]
for rnd in range(4):
    n=0; K=kids_()
    for p,ks in list(K.items()):
        if up[p]!=p: continue
        g=collections.defaultdict(list)
        for k in ks:
            if up[k]==k: g[(X[k]['f'],fkey(k,p))].append(k)
        for (f,k),v in g.items():
            if not k or len(v)<2: continue
            for y in v[1:]:
                if merge(v[0],y) is not None: n+=1; two.append((X[p].get('he'),k))
        norm_=0
    norm()
    for i in live():
        s=sorted(X[i]['sp'],key=lambda y:(-len(X[y]['mp']),not X[y].get('art'),-len(X[y].get('he') or '')))
        for q in range(len(s)):
            for r in range(q+1,len(s)):
                u,v=tp(s[q]),tp(s[r])
                if u==v: continue
                fu,fv=fkey(u),fkey(v)
                pu,pv=X[u]['pf'],X[v]['pf']
                if (fu and fu==fv) or (not fv and not X[v]['mp'] and len(s)==2 and (pv is None or pu is None or tp(pu)==tp(pv)) and not (pv is not None and X[tp(pv)].get('he') and split(X[tp(pv)]['he'])[1] and X[u].get('art'))):
                    if merge(u,v) is not None: n+=1; log['spouses joined']+=1
    norm(); log['joined']+=n
    if not n: break
print('children told of twice',len(two),two[:12],dict(log))
# ---- a man under a woman's name, a woman under a man's: by the given names of the map's people and the articles
GG=json.load(open('/home/user/shluchim/web/data/centers.geojson')); cs={0:collections.Counter(),1:collections.Counter()}
for f in GG['features']:
    for x in f['properties'].get('centers') or []:
        for p in x.get('personnel') or []:
            t=(p.get('title') or '').lower(); z=1 if t.startswith(('mrs','rebbetzin','ms','miss')) else 0 if t.startswith('rabbi') else None
            h=HF.get(((p.get('firstName') or '').split() or [''])[0]) or ''
            if z is not None and h: cs[z][cl(h)]+=1
def says(i):
    if X[i]['mp']: return int(bool(X[i]['f']))
    w=[t for t in cl(split(X[i].get('he') or '')[0]).split()]
    if not w or w[0]=='מיכל': return None
    v=[0 if cs[0][t]>5*max(cs[1][t],.3) else 1 if cs[1][t]>5*max(cs[0][t],.3) else None for t in w]
    return None if {0,1}<=set(v) else v[0]
sexed=[]
for i in live():
    x=X[i]; z=says(i); s=int(bool(x['f']))
    if z is None or z==s or x['mp']: continue
    m=[says(y) for y in x['sp']]
    if x.get('art') or z in [1-t for t in m if t is not None] or not x['sp']: x['f']=z; sexed.append((x['he'],'now','F' if z else 'M'))
    else: sexed.append((x['he'],'no name')); x['he']=None
for i in live():
    x=X[i]
    if x['pf'] is not None and X[x['pf']]['f']:
        a,b=x['pf'],x['pm']; x['pm']=a; x['pf']=b if b is not None and not X[b]['f'] else None
    if x['pm'] is not None and not X[x['pm']]['f']:
        if x['pf'] is None: x['pf']=x['pm']
        x['pm']=None
norm(); print('sexes',sexed)
# ---- pages that only list namesakes aren't people
for i in live():
    if 'פירושונים' in (X[i].get('art') or ''): X[i]['art']=None
# ---- a spouse told of twice under two forms of the name: Dina and Nechama Dina, one father
JW=set('כהן האדמור שליחת הצעת סיון בידרמן ליברמן'.split())
def giv(i):
    f,l=split(re.sub('^בן דודה הרב( ר\' ?)?','',X[i].get('he') or '')); w=cl(f).split()
    if len(w)==1 and w[0] in JW: return set(),l
    return {base(t) for t in w},l
def samelast(a,b): return not a or not b or bool(skel(a)&skel(b))
joined2=[]
for rnd in range(3):
    n=0
    for i in live():
        s=sorted(X[i]['sp'],key=lambda y:(not giv(y)[0],-len(X[y]['mp']),not X[y].get('art'),-len(X[y].get('he') or '')))
        for q in range(len(s)):
            for r in range(q+1,len(s)):
                u,v=tp(s[q]),tp(s[r])
                if u==v or X[u].get('art') and X[v].get('art') and X[u]['art']!=X[v]['art']: continue
                (A,la),(B,lb)=giv(u),giv(v); pu,pv=X[u]['pf'],X[v]['pf']
                sub=bool(A and B and (A<=B or B<=A))
                one=pu is not None and pv is not None and tp(pu)==tp(pv)
                near=pu is not None and pv is not None and (giv(pu)[0]<=giv(pv)[0] or giv(pv)[0]<=giv(pu)[0] or X[pu]['f']!=X[pv]['f']) and samelast(split(X[pu].get('he') or '')[1],split(X[pv].get('he') or '')[1]) and split(X[pu].get('he') or '')[1]
                if one or sub and X[u]['f'] and (near or pu is None or pv is None) or sub and not X[u]['f'] and samelast(la,lb) and (pu is None or pv is None or near):
                    he=max((X[u].get('he') or '',X[v].get('he') or ''),key=lambda h:(bool(giv(u if h==X[u].get('he') else v)[0]),len(h) if len(h)<40 else 0))
                    if near and not one and X[pu]['f']!=X[pv]['f']:
                        w=pu if X[pu]['f'] else pv; m=pv if w==pu else pu; X[u]['pf'],X[u]['pm']=m,w; X[v]['pf']=None; wed(m,w)
                    joined2.append((X[i].get('he'),X[u].get('he'),X[v].get('he'),bool(one)))
                    z=merge(u,v,True)
                    if he and not X[z]['mp'] and not X[z].get('art'): X[z]['he']=he
                    n+=1
    norm()
    if not n: break
print('spouses under two names',len(joined2)); [print('  ',j) for j in joined2]
# ---- a father who's a woman, a mother who's a man
bad=collections.Counter()
for i in live():
    for k,f in(('pf',0),('pm',1)):
        y=X[i][k]
        if y is not None and bool(X[y]['f'])!=bool(f):
            bad[k]+=1
            if not X[y]['mp'] and not X[y].get('art'): X[y]['f']=f; X[y]['fixed']=1
            else: notes.append((k,X[i].get('he'),X[y].get('he'),X[y].get('art'),[MP[m]['k'] for m in X[y]['mp']]))
print('wrong sex',bad,len(notes)); [print('  ',n) for n in notes[:30]]
for i in live():
    x=X[i]
    if x['pf'] is not None and x['pf']==x['pm']:
        p=x['pf']; o=[z for z in X[p]['sp']]
        if X[p]['f']: x['pf']=o[0] if len(o)==1 else None
        else: x['pm']=o[0] if len(o)==1 else None
own=[X[i].get('he') for i in live() if above(i,i)]; print('own forefather',own)
yb=[(X[i].get('he'),X[i]['b'],X[X[i]['pf']].get('he'),X[X[i]['pf']]['b']) for i in live() if X[i].get('b') and X[i]['pf'] is not None and X[X[i]['pf']].get('b') and not 13<=X[i]['b']-X[X[i]['pf']]['b']<=85]; print('years',yb)
par2=[(X[i].get('he')) for i in live() if X[i]['pf'] is not None and X[i]['pf']==X[i]['pm']]; print('one parent twice',par2[:5])
for n,i in(('Alter Rebbe',AR),('Mitteler Rebbe',MR),('Tzemach Tzedek',TT),('Maharash',MS),('Rashab',RS),('Frierdiker',FR),('Rebbe',RB)):
    K=kids_(); i=tp(i); nm=lambda j:X[j].get('he') or '?'
    print(n,'| f',X[i]['pf'] is not None and nm(X[i]['pf']),'| m',X[i]['pm'] is not None and nm(X[i]['pm']),'| sp',[nm(s) for s in X[i]['sp']],'| kids',[nm(k) for k in K[i]])
i=tp(RB); c=[]
while i is not None: c.append(X[i].get('he')); i=X[i]['pf']
print('The Rebbe, father to father:',' ← '.join(map(str,c)))
SPEC={AR:('The Alter Rebbe','אדמו"ר הזקן'),MR:('The Mitteler Rebbe','אדמו"ר האמצעי'),TT:('The Tzemach Tzedek','הצמח צדק'),MS:('The Rebbe Maharash','אדמו"ר המהר"ש'),RS:('The Rebbe Rashab','אדמו"ר הרש"ב'),FR:('The Frierdiker Rebbe','אדמו"ר הריי"צ'),RB:('The Rebbe','כ״ק אדמו״ר זי״ע')}
c=collections.Counter()
for i in live():
    h=cl(X[i].get('he') or '')
    if h and not X[i]['mp'] and len(h.split())==1 and h not in FST: c[h]+=1
json.dump(c.most_common(),open(S+'ones.json','w'),ensure_ascii=False)
aa=lambda t:tp(ART[t])
SPEC.update({STA:('Rebbetzin Sterna','הרבנית סטערנא'),SHM:('Rebbetzin Sheina','הרבנית שיינא'),CMT:('Rebbetzin Chaya Mushka','הרבנית חיה מושקא'),RIV:('Rebbetzin Rivka','הרבנית רבקה'),STM:('Rebbetzin Sterna','הרבנית שטערנא'),SSR:('Rebbetzin Shterna Sarah','הרבנית שטערנא שרה'),ND:('Rebbetzin Nechama Dina','הרבנית נחמה דינה'),CMR:('Rebbetzin Chaya Mushka','הרבנית חיה מושקא'),aa('חנה שניאורסון'):('Rebbetzin Chana','הרבנית חנה'),aa('לוי יצחק שניאורסאהן (אב הרבי)'):('Reb Levi Yitzchok Schneerson','ר׳ לוי יצחק שניאורסאהן')})
for i,b,d in((AR,5505,5573),(MR,5534,5588),(TT,5549,5626),(MS,5594,5643),(RS,5621,5680),(FR,5640,5710),(RB,5662,5754),(aa('לוי יצחק שניאורסאהן (אב הרבי)'),5638,5704)): X[tp(i)]['b'],X[tp(i)]['d']=b,d
for x in X:
    if x.get('b')==5600 and (x.get('d') or 0)>5712: x['b']=None  # (ת"ר read off half a year)
for i in live():
    if (X[i].get('he') or '').split()[:1] in (['איילה'],['אילה']) : X[i]['f']=1
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'line.py')).read())
pickle.dump((X,up,fam,mi,{tp(k):v for k,v in SPEC.items()}),open(S+'tree2.pkl','wb'))
