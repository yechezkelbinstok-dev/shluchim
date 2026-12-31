# second marriages (owner, Dec 31, of Eliyahu Chaim Roitblat's sons: "they're half brothers how did you not catch that"): read by hand, all the
# articles that tell of one, 397 of them. Run inside both.py. A line: whose article; then for each wife her children, as the tree has their names.
# "+name=née": a wife who wasn't on the tree; "?1" "?2": the first, the second, whose name isn't told; "*" all the children; "~" nobody says whose.
M='''
אליהו חיים רויטבלט | ?1: שמריהו | חיה שרה: יוסף יצחק
רפאל וילשאנסקי | חווה: דבורה
אריה הורביץ | ?1: ישעיה, אהרן, וואלף, יוכבד | דבורה: שלמה מנחם מענדל
צבי אליהו מלוב | חנה רחל: מנחם, אביגיל
אברהם זאב שרפשטיין | רויזא: שרגא צמח | +אידא: אלימלך | אסתר: עזריאל, מרדכי אליעזר
אלחנן דובער מאראזאוו | ?1: דוד אריה, רחל לאה, שרה, שמואל, פנחס | +חיה ברכה: מענדל, צבי הירש, משה, שלום
אברהם זלצמן | ברכה: * | +איידעלע:
אליעזר גרייבר | ?1: יצחק אייזיק | ?2: זלמן, איסר, צבי הירש, פנחס, חיה, יוכבד
אברהם שניאורסון (נכד אדמו"ר הצמח צדק) | +רבקה=גולדנברג:
אברהם פרשן | שרה גיטל: דב, אסתר חנה | איטא ברכה: יהושבע, יוסף שאול
מרדכי זאב וולף קוניקוב | +בת שבע: *
משה אליהו גרליצקי | חנה עטקא: *
מנחם נחום גורלניק | זעלדא: שלמה | צילה: מינה זעלדא
משה קזרנובסקי (מוהילוב) | +שפרה סימא: שמואל, נעקא מלכה | שפרה: *
מרדכי מענדל קדנר | פריידא גיטל: *
לוי יצחק שניאורסון (בן ברוך שמואל) | קריינא: שמריהו, שניאור צבי הירש | +שרה: 
נפתלי הורנשטיין | ~: *
נתן וואגעל (ירושלים) | איטה: * | ?2:
יצחק גולדשמיד | שפרה מרים: יחיאל מיכל
יהושע ליין | מאשה: אהרן לייב, פריידל, גוטל | רישא: *
יוסף רוזין | +רבקה=גורפינקל: *
יוסף גולדשטיין (חמעלניק) | +פערל רייזל: *
ישראל חסדן | עלקא: *
יצחק מרדכי פבזנר | ~: * | +אסתר=פראדקין:
יצחק שלמה בלוי | שיינא אסתר: *
יהודה לייב שניאורסון (בן אדמו"ר הצמח צדק) | ?1=פריידס: שלום דובער, שלמה שניאור | שרה: שמריה נח | ~: רחל, רבקה
יוסף יהודה מרטון | חנה גיטל: אורי | +שיינדל: יצחק חיים, פנחס | ~: דבורה, יעקב, שלומית
בן ציון שגלוב | חיה קלרה: *
בנימין שיימן | הינדא: *
שניאור זלמן פלסר | ~: *
שניאור זלמן זליגסון | קיילא: שמואל לוי | +קלרה חיה=קרמר: סילביה
שמעון הרשקוביץ | ?2: יששכר
שניאור זלמן סלונים | חנה מינא: סימה
שניאור שלמה זלמן סלונים | שרה גרוניא: *
שניאור זלמן שמוטקין (ורשה) | לאה רייזל: יהודה, ליבא | +מלכה=מינץ: יוסף שלמה, רבקה, חנה פייגא, שלום דובער, מענדל, ראשקע, פרומא
שניאור זלמן פונדמינסקי | רבקה: חיים אברהם, רחל אידל | שרה פייגא: ציפורא, יוסף יהודה, גיטל, דבורה, נחמה
שניאור שניאורסון (חתן אדמו"ר הצמח צדק) | ראדע: פרומה, חוה אסתר, רבקה זלטה | גולדה: יהודא, ברוך
שמואל לייב פרוס | שטערנא: דובער, זוסיא, חיים | ?2: ישראל
חיים שמריהו גוראריה | חיה שיינא: *
חיים משה שניאורסון | אסתר: שלום, חנה, פייגא, רחל, שטערנא | שטערנא חיה: לוי יצחק, פריידא ביילא
ישראל נח שניאורסון | פריידא: שניאור דובער, פרלה
גרשון שוסטרמן | רחל לאה: * | +חנה רחל:
אשר מרגליות | רחל לאה: יעקב, הינדה, ליבא, מרדכי, גיטה, מלכה | חיה שרה: חוה, שיינא
יוסף יהודה ליב שמרלינג | ציפורה ליבא: סימקה, חיה לאה | שטערנא: חיים יצחק, שניאור זלמן, אברהם
ברוך צבי רייניץ | פסיה: משה, יהושע | +רחל=גורג: יהונתן, רבקה, יוסף חיים, אהר, ציפורה, לוי, אילה
יחזקאל שרגא הלברשטאם | +טאבע=ליפשיץ: נפתלי | +דבורה=זילברשטיין: משה | חנה רחל: אברהם שלום, אריה לייביש
מנחם מענדל שניאורסון (בן אדמו"ר המהר"ש) | בתיה: ישראל דובער, מוסיא, חנה | ?3: בנימין, שרה
אשר סאסאנקא | ?=שרה: רחל | פרידא מעניא: יוסף יצחק
אהרן ליבין | ביילא: *
אברהם חיים רוזנבוים | +יעטא: * | +לאה:
זוסמן רבקין | יהודית: *
ראובן דונין | +איריס=קליין:
'''
def kid_(k,w):
    x=X[k]; h=' '+(x.get('he') or '')+' '; return re.search(r"[\s\-]"+re.escape(w),h) is not None
def heads(k): return X[k].get('he') or '/'.join(MP[m]['k'] for m in X[k]['mp'])
MISS=[]; USED=set()
def wife2(i,s):
    """his wife by that name, or a new one"""
    add=s[0]=='+'; s=s.lstrip('+'); s,_,ne=s.partition('='); W_=[tp(y) for y in X[i]['sp'] if not X[tp(y)].get('gone')]
    if s[0]=='?':
        y=None
        y=next((w for w in W_ if not X[w].get('he') and not X[w]['mp'] and w not in USED),None)
        if s=='?': s=ne; ne=''
        if y is None: y=new('',1); couple(i,y)
        if s and s[0]!='?': X[y]['he']=f'{s} {SURN(i)}'; X[y]['first']=s
        X[y]['keep']=1; USED.add(y)
        if ne: X[y]['née']=ne
        return y
    y=min((w for w in W_ if (X[w].get('he') or '').startswith(s)),key=lambda w:len(X[w]['he']),default=None)  # (Shifra, not Shifra Sima)
    if y is None and not add: y=next((w for w in W_ if re.sub('[הא ]','',X[w].get('he') or '').startswith(re.sub('[הא ]','',s))),None)
    if y is None:
        if not add: MISS.append(('no wife',X[i].get('he'),s,[X[w].get('he') for w in W_])); return None
        y=new(f'{s} {SURN(i)}',1); X[y]['first']=s; couple(i,y)
    X[y]['keep']=1
    if ne and not X[y].get('née') and X[y]['pf'] is None: X[y]['née']=ne
    return y
def marriages():
    for l in M.strip().split('\n'):
        t,*L=[z.strip() for z in l.split('|')]
        if t not in art: MISS.append(('no article',t)); continue
        i=a_(t); KS=kidsof(i); done=set()
        for z in L:
            w,_,c=z.partition(':'); w=w.strip(); y=None if w=='~' else wife2(i,w)
            if w!='~' and y is None: continue
            for n in [q.strip() for q in c.split(',') if q.strip()]:
                k=[q for q in KS if q not in done and (n=='*' or kid_(q,n))]
                if not k: MISS.append(('no child',t,n,[heads(q) for q in KS if q not in done]))
                for q in k: X[q]['pm']=y; done.add(q)
# ("X in his second marriage": the words are no part of the name)
for i in range(len(X)):
    h=X[i].get('he') or ''
    if up[i]==i and not X[i].get('art'):
        if re.search(r'\s(?:בזיווג|ובזוו)',h): X[i]['he']=re.sub(r'\s+ו?(?:בזיווג|בזוו).*$','',h)
        elif re.fullmatch(r'מזוו"[רש](?: אקסלרוד| סוסניצר)?',h): X[i]['he']=''
# (Menachem Nochum Gorelnik married Zelda Garelik and then her sister Tzila: one man)
for i in range(len(X)):
    if up[i]==i and (X[i].get('he') or '')=='מנחם נחום גורלניק' and not X[i].get('art'): one(a_('מנחם נחום גורלניק'),i)
marriages()
# ---- others found on the way
# (Menachem Nochum the Mitteler Rebbe's son: Meir Zaitzev and Rechel are his wife's, by her first husband; Hodel is his son Levi Yitzchok's wife)
mn=a_('מנחם נחום שניאורסון (בן אדמו"ר האמצעי)'); sf=a_('שרה פריידא שניאורסון'); mz=new('מרדכי זייצעף',0); couple(mz,sf)
for k in kidsof(sf):
    if re.match('מאיר זייצ|רעכל',X[k].get('he') or ''): X[k]['pf']=mz; X[k]['pm']=sf
KS=kidsof(mn); sd=[k for k in KS if (X[k].get('he') or '').startswith('שאול ד')]; [one(sd[0],k) for k in sd[1:]]; X[sd[0]]['pm']=sf
ly=a_("לוי יצחק שניאורסון (נייז'ין)"); ho=[tp(y) for y in X[ly]['sp']]; [one(ho[0],y) for y in ho[1:]]; ho=tp(ho[0]); X[ho]['sp']={ly}; X[ly]['sp']={ho}; X[ho].pop('née',None); X[mn]['sp']={y for y in map(tp,X[mn]['sp']) if y!=ho}
# (Eliyahu Yosef Rivlin's daughter-in-law wasn't his wife; Dovber Ettinger's first wife was Rivlin's daughter, his second Aharon Zelig Ashkenazi's)
er=a_('אליהו יוסף ריבלין'); br=a_('בנימין ריבלין'); [X[y]['sp'].discard(er) for y in map(tp,X[er]['sp']) if y in map(tp,X[br]['sp'])]; X[er]['sp']={y for y in map(tp,X[er]['sp']) if y not in map(tp,X[br]['sp'])}
de=a_('דובער אטינגר'); cs=next(tp(y) for y in X[de]['sp'] if (X[tp(y)].get('he') or '').startswith('חיה שרה')); w1=new('',1); couple(de,w1); X[w1].update(pf=er,keep=1); X[cs]['pf']=new('אהרן זעליג אשכנזי',0); X[cs]['pm']=None; X[cs]['née']='אשכנזי'
for k in kidsof(de): X[k]['pm']=cs if re.match('אהר|הענ',X[k].get('he') or '') else None
# (Mushka Devorah: her first husband Nachman Epstein, her second Menachem Mendel Levin)
md=a_('מושקא דבורה אפשטיין - לוין'); ne=next(tp(y) for y in X[md]['sp']); ml=new('מנחם מענדל לוין',0); couple(md,ml)
for k in kidsof(md): X[k]['pf']=ml if re.match('דוד ליב|חמדה',X[k].get('he') or '') else ne
for t,s in(('יהודה לייב שניאורסון (בן אדמו"ר הצמח צדק)','שמריה'),): k=[k for k in kidsof(a_(t)) if (X[k].get('he') or '').startswith(s)]; [one(next(z for z in k if X[z].get('art')),z) for z in k if not X[z].get('art')]
sk_=[tp(y) for y in X[a_('יהודה לייב שניאורסון (בן אדמו"ר הצמח צדק)')]['sp'] if (X[tp(y)].get('he') or '').startswith('שרה')]
for y in sk_: X[y].pop('née',None); X[y]['pf']=None
for y in X[a_('זוסמן רבקין')]['sp']:
    if (X[tp(y)].get('he') or '').startswith('אוריאלה'): X[tp(y)]['own']=('Uriela Rivkin','אוריאלה רבקין')
print('MARRIAGES, not found',*MISS,sep='\n   ')
# (Krol of Kfar Chassidim, "son of R' Yisroel Dov, son of R' Avrohom Shaul": Shaul is no family name; his son Shlomo Noach is Gita Feiga Landa's husband)
kr=a_('מרדכי שמואל קרול'); X[kr]['sur']=('Krol','קרול'); X[tp(X[kr]['pf'])]['own']=('Yisroel Dov','ישראל דב')
sn=[i for i in range(len(X)) if up[i]==i and (X[i].get('he') or '')=='שלמה נח קרול']
for i in sn[1:]: one(sn[0],i)
X[tp(sn[0])]['sur']=('Krol','קרול'); X[tp(sn[0])]['d']=5759
# ---- fathers told of by given names alone, which the machine took for a family name: their sons' family name (read by hand, Dec 31)
NAMEF="""הלל כצמן|משה זלמן הכהן
גרשון חנוך העניך אייכהורן|יעקב יצחק הכהן
אלי כהן|גבריאל עמנואל
צדיק נסופר (צ'ארלי)|ישראל אליעזר הלוי
זלמן זזמר|שמואל הכהן
זאב סירוטה (ניו יורק-קריית מלאכי)|נפתלי הערץ
דוד צבי הילמן|אשר
דוד זקליקובסקי (קראון הייטס)|אברהם
איסר זלמן מלצר|ברוך פרץ
אברהם אזדבא|שלום זאלע
אליעזר גרייבר|יעקב
משה בנימין מייטין|ברוך שמעון הלוי
מאיר גרינברג|יהושע פאלק
מאיר צבי סטמבלר (טשקנט)|זלמן מענדיל
מנחם מענדל חרמ"ץ|שמואל דוד פלטיאל
מנחם יעקב רייניץ|משה קלמן
משה שמואל הרטמן|יחזקאל
משה אליעזר קריימער|יחיאל מיכל הלוי
נטע ברכהן|אלכסנדר זוסמן הכהן
יעקב בן ציון יורקוביץ'|ברוך בועז
יעקב עוזר דוברוב|אליקים געציל
יהושע העכט|צבי אלימלך
יונה לויטס|אברהם פסח הלוי
יהודה לייב הורביץ|אברהם אליעזר הלוי
יחיאל שרגא תרשיש|יצחק הלוי
יעקב משה פריעדמאן|מאיר ישראל איסר הכהן
יעקב פרידמן|נפתלי הירץ
יוסף דן קירשנברג|איסר הלוי
שלום שפלטר|צבי אלימלך
שמואל אלעזר שאולזון|אלתר חיים פרץ
שמעון משה דיסקין (לכוביץ')|יהושע זליג
שאול ונקרט|אברהם גדל
שניאור זלמן יודייקין|יהודה אייזל
שמואל קדיש ברטנובסקי|מרדכי הכהן
שלמה דרימר|קלונימוס קלמן
שלמה רוזנברג|שמעיה
חיים משולם זלמן ניימרק|משה דוב
חיים שניאור זלמן איטקין (נעוול)|פנחס זאב וואלף
אברהם אליהו פלאטקין|שמואל ליטמאן
שניאור זלמן יצחק וואלשאנאק|אלכסנדר זיסקינד
אליהו קווינט|אברהם יעקב הכהן"""
for l in NAMEF.split('\n'):
    t,g=l.split('|'); k=art.get(t)
    if k is None or X[tp(k)]['pf'] is None: print('NAMEF, not found',t); continue
    k=tp(k); f=tp(X[k]['pf'])
    if X[f].get('art') and X[f]['art'] not in(g,): print('NAMEF, an article',t,X[f]['art']); continue
    l_=X[k]['he'].split()[-1]; X[f]['he']=g+' '+l_; X[f].pop('own',None); X[f].pop('first',None)
k=a_('ראובן ישראליוויטש'); X[k]['pf']=X[k]['pm']=None   # ("got close to R' Hillel Pevzner")
k=a_('שמעון שטילרמן'); f=X[k]['pf']; X[k]['pf']=new('ישעיה משולם זושא שטילרמן',0); X[k]['pm']=new('פייגא רחל',1); couple(X[k]['pf'],X[k]['pm'])
k=a_('גניה שניאורסון'); f=tp(X[k]['pf']); X[f]['he']='צבי הירש מאיר מילגרום'; m=X[k]['pm']
m=tp(m) if m is not None else new('שרה',1); X[m]['he']='שרה'; X[m].pop('own',None); X[m].pop('first',None); X[k]['pm']=m; couple(f,m); X[f]['b']=5703-60; X[f]['q']='b'
for z in list(X[f]['sp']):
    if tp(z)!=m: X[tp(z)]['gone']=1; X[f]['sp'].discard(z)
# (sons-in-law in a plain list of the sons: by another family name)
for t,g in(('מנחם מענדל מרדכי דייטש',('אלפנביין','פרדקין','כהנא')),('נפתלי הירץ קלצקין',('פיינברג',)),('חיים בן ציון רסקין',('גולדברג',))):
    p=a_(t); w=next((tp(y) for y in X[p]['sp']),None)
    for k in kidsof(p):
        if (X[k].get('he') or '').split()[-1:] and X[k]['he'].split()[-1] in g and not X[k]['f']:
            X[k]['pf']=X[k]['pm']=None; d_=next((tp(y) for y in X[k]['sp']),None) if g==('גולדברג',) else None
            if d_ is None: d_=new('מושקא' if g==('גולדברג',) else '',1)
            X[d_]['pf']=p; X[d_]['pm']=w; X[d_]['keep']=1; couple(k,d_)
for k in kidsof(a_('דוד מאיר דרוקמן')):
    if (X[k].get('he') or '').startswith('דוד שני'): X[k]['gone']=1; X[k]['pf']=X[k]['pm']=None   # ("second cousin of")
for i in range(len(X)):
    if up[i]==i and (X[i].get('he') or '')=='איתמר קרלין': X[i]['he']='איתמר בקרמן'
# ---- two shluchim of one name whom the match took for one man (houses far apart, or two wives on the map): parted by hand, Dec 31
def at_(cid,k,f=0): return next((tp(i) for i in range(len(X)) if up[i]==i and bool(X[i]['f'])==bool(f) and not X[i].get('gone') and any(cid in MP[m]['ls'] and MP[m]['k']==k for m in X[i]['mp'])),None)
def part(i,cids,j=None):
    """his listings at these houses go to another person (a new one)"""
    if j is None: j=new(None,X[i]['f']); X[j]['keep']=1
    for m in list(X[i]['mp']):
        q=MP[m]; a=[c for c in q['ls'] if c in cids]
        if not a: continue
        r=[c for c in q['ls'] if c not in cids]
        if r: q['ls']=r; MP.append({**q,'ls':a}); m2=len(MP)-1
        else: X[i]['mp'].remove(m); m2=m
        X[j]['mp']=X[j]['mp']+[m2]
    return j
def unwed(i,j): i,j=tp(i),tp(j); X[i]['sp']={y for y in X[i]['sp'] if tp(y)!=j}; X[j]['sp']={y for y in X[j]['sp'] if tp(y)!=i}
def wifeat(cid,k): return at_(cid,k,1)
# (Shmuel Gruzman of Migdal, and of Ashkelon)
g=a_('שמואל גרוזמן'); h=at_('118031','Shmuel Gruzman'); w=wifeat('118031','Rivka Gruzman'); part(g,{'607995'},h); w_=wifeat('118104','Bat-sheva Gruzman'); [unwed(g,y) for y in list(X[g]['sp']) if tp(y)!=w_]; r_=wifeat('607995','Rivkah Gruzman'); r_ is not None and r_!=w and one(w,r_)
# (Shimon Bergman of Nizhny Novgorod, and of Givat HaIrusim)
g=a_('שמעון ברגמן'); h=a_('שמעון ברגמן (גבעת האירוסים)'); w=wifeat('3031896','Sheina Chaya Mushka Bergman'); part(g,{'3031896'},h); unwed(g,w); couple(h,w)
y=wifeat('118301','Yael Bergman')
for z in [tp(z) for z in X[g]['sp']]:
    if tp(z)!=tp(y) and not X[tp(z)].get('he'): one(y,z)
# (Mendel Krinsky is one, Needham and Brighton: Chabadpedia, his father's article; whose wife Sara Leah is, isn't told)
unwed(at_('278349','Mendel Krinsky'),wifeat('278349','Sara Leah Krinsky'))
# (Yisroel Segal of Kiryat Ata, Shlomo's son, and of Brunoy)
g=at_('117831','Israel Segal'); w=wifeat('117831','Chana Segal'); h=part(g,{'117831'}); unwed(g,w); couple(h,w)
# (Sarah, Asher Herson's wife, and Ari Herson's)
g=wifeat('5803940','Sarah Herson'); w=at_('5803940','Ari Herson'); h=part(g,{'5803940'}); unwed(g,w); couple(h,w)
# (Menachem Landa of Cupertino, and of Novato)
g=at_('1728117','Menachem Landa'); w=wifeat('1728117','Adina Landa'); h=part(g,{'1728117'}); v=part(w,{'1728117'}); couple(h,v)
# (Sholom Deitsch of Virginia, R' Yaakov Noach Kranz's son-in-law, and of Ridgefield)
g=at_('150725','Sholom Deitsch'); w=wifeat('150725','Chanah Deitsch'); h=part(g,{'150725'}); v=part(w,{'150725'}); couple(h,v)
# (Yossi Cohen of New Orleans, R' Chaim Shlomo's son, and of Levallois)
g=at_('431274','Yossi Cohen'); w=wifeat('431274','Chaya Mouchka Cohen'); h=part(g,{'431274'}); v=part(w,{'431274','4249078'}); couple(h,v)
# (Yisroel Cohen of Salford, R' Akiva's son, and Dovid Yisroel of Katzir)
g=at_('1013158','Dovid Yisrael Cohen'); w=wifeat('1013158','Chana Cohen'); h=part(g,{'1013158'}); v=part(w,{'1013158'}); couple(h,v)
# (Shneur Cohen of Manchester, R' Akiva's son, and of Rosh HaAyin)
g=a_('שניאור זלמן כהן (ראש העין)'); w=wifeat('4157734','Mushky Cohen'); v=part(w,{'4157734'}); f=a_('יוסף עקיבא כהן')
h=next((k for k in kidsof(f) if (X[k].get('he') or '').startswith('שניאור')),None); print('Shneur of Manchester',h)
if h is None: h=new(None,0); X[h]['pf']=f; X[h]['pm']=next((tp(y) for y in X[f]['sp']),None)
part(g,{'5774505','5811834','6621652','1179524'},h); unwed(g,w); couple(h,w); couple(g,v)
# (one couple by two spellings)
for a,b_ in((a_('יחזקאל הימלשטיין'),'יחזקאל הימלשטיין'),(a_('יצחק שניאורסון'),'יצחק שניאורסון')):
    for i in range(len(X)):
        if up[i]==i and i!=a and X[i].get('he')==b_ and not X[i].get('art') and X[i]['pf'] is None and {(X[tp(y)].get('he') or '').split(' ')[0] for y in X[i]['sp']}&{(X[tp(y)].get('he') or '').split(' ')[0] for y in X[a]['sp']}:
            ws=[tp(y) for y in X[a]['sp']]; wi=[tp(y) for y in X[i]['sp']]; one(a,i)
            if len(ws)==len(wi)==1 and tp(ws[0])!=tp(wi[0]): one(ws[0],wi[0])
# (names cut or run together)
for t,n in(('וסף יצחק גולדמן','יוסף יצחק גולדמן'),('סף יצחק גולדמן','יוסף יצחק גולדמן')):
    for i in range(len(X)):
        if up[i]==i and X[i].get('he')==t: X[i]['he']=n
gm=[i for i in range(len(X)) if up[i]==i and X[i].get('he')=='יוסף יצחק גולדמן' and any((X[tp(y)].get('née') or '')=='מאראזאוו' or X[tp(y)]['pf'] is not None and X[tp(X[tp(y)]['pf'])].get('he')=='מענדל מאראזאוו' for y in X[i]['sp'])]
for i in gm[1:]: one(gm[0],i)
print('Goldman',gm)
for i in range(len(X)):
    if up[i]!=i or X[i].get('gone'): continue
    h_=X[i].get('he') or ''
    if h_=='אהרן יפה מלכוויץ': X[i]['own']=('Aharon Yaffe Malchovitz',h_)
    if X[i]['pf'] is not None and X[tp(X[i]['pf'])].get('art')=='ישראל לייב ליפשיץ' and (h_.startswith('דוד')): X[i]['sur']=('Sadan-Lifshitz','סדן־ליפשיץ'); X[i]['own']=('Dovid Sadan-Lifshitz','דוד סדן־ליפשיץ')
k=a_('ישראל לוין'); 
for w in [tp(y) for y in X[k]['sp']]:
    if (X[w].get('he') or '').startswith('אסתר הדסה'): unwed(k,w)
# ---- the Deitsch family's chart (the Garelik - Klein wedding's teshura, p. 34: teshura.com/teshurapdf/levi%20Garelik.pdf)
def she_(i,he,en,née): X[i].update(he=he,own=(en,he)); X[i]['née']=née
dy=a_('יוסף דייטש'); dc=next(tp(y) for y in X[dy]['sp'] if (X[tp(y)].get('he') or '').startswith('חנה דבורה')); vb=a_("ישראל בער מוועליז'"); ds=a_('שלום ישעיה דייטש'); dm=a_('מנחם מענדל דייטש')
sh=next(k for k in kidsof(dy) if (X[k].get('he') or '')=='אלטא שולא'); mr=next(tp(y) for y in X[sh]['sp']); mi_=next(tp(y) for y in X[ds]['sp']); one(mr,tp(X[mi_]['pf'])); mr=tp(mr); X[mr].update(he='מנחם מענדל רובין',own=('Menachem Mendel Rubin','מנחם מענדל רובין')); X[mi_]['pm']=sh; X[mi_]['b'],X[mi_]['d']=5680,5754
# (Tzivia Gopin and Alta Shula Schwartz, told of as sisters with no father named: his)
tg=a_('צביה גופין'); nf=tp(X[tg]['pf']); as_=[k for k in kidsof(nf) if (X[k].get('he') or '').startswith('אלטע שולה')]
if not X[nf].get('he'): one(ds,nf); X[ds]['he']='שלום ישעיה דייטש'
for k in kidsof(ds):
    if k!=tg and (X[k].get('he') or '').startswith("צבי'ה"): h1,h2=[tp(y) for y in X[tg]['sp']],[tp(y) for y in X[k]['sp']]; one(tg,k); [one(h1[0],y) for y in h2 if h1 and y!=h1[0]]
al=[k for k in kidsof(ds) if (X[k].get('he') or '').startswith('אלט')]
if len(al)==2:
    al.sort(key=lambda k:not any(X[tp(y)].get('art') for y in X[k]['sp'])); h1,h2=[tp(y) for y in X[al[0]]['sp']],[tp(y) for y in X[al[1]]['sp']]; one(al[0],al[1]); [one(h1[0],y) for y in h2 if h1 and y!=h1[0]]
for n in('זלמן','יוסף יצחק','אברהם משה','רחל לאה'):
    ks=sorted((k for k in kidsof(ds) if (X[k].get('he') or '').startswith(n)),key=lambda k:(not X[k].get('art'),-len(X[k].get('he') or '')))
    for k in ks[1:]:
        h1,h2=[tp(y) for y in X[ks[0]]['sp']],[tp(y) for y in X[k]['sp']]; one(ks[0],k); [one(h1[0],y) for y in h2 if h1 and len(h1)==len(h2)==1 and y!=h1[0]]
print('Deitsch',[X[k].get('he') for k in kidsof(ds)])
# (his son Avrohom Moshe's wife, Risha Gordon; his son-in-law Gavriel Gopin is R' Yeshaya's son: the articles)
am=next(k for k in kidsof(ds) if (X[k].get('he') or '').startswith('אברהם משה')); [one(am,i) for i in ones('אברהם משה דייטש',lambda i:i!=am and any((X[tp(y)].get('he') or '').startswith('רישא') for y in X[i]['sp']))]
gg=tp(next(iter(X[tg]['sp']))); [one(gg,k) for k in kidsof(a_('ישעיהו גופין')) if k!=gg and (X[k].get('he') or '').startswith('גבריאל')]
# (Yosef Yitzchok's children: his notice, crownheights.info/notices/2835)
yd=a_('יוסף יצחק דייטש'); cw=tp(next(iter(X[yd]['sp'])))
for he,f,en in(('פרומא איטא מאראזאוו',1,'Fruma Itta Morosow'),('אלטע הלר',1,'Alte Heller'),('ציפי רובשקין',1,'Tzippy Rubashkin'),('אליהו דייטש',0,'Eliyahu Deitsch'),('הינדי',1,'Hindy'),('חנוך דייטש',0,'Chanoch Deitsch'),('מושקי',1,'Mushky')):
    if not any((X[k].get('he') or '').split(' ')[0]==he.split(' ')[0] for k in kidsof(yd)): own_(he,f,en,yd,cw,**({'née':'דייטש'} if f and ' ' in he else {}))
rs=at_('150725','Sholom Deitsch'); X[rs].update(pf=yd,pm=cw); print('Ridgefield',X[rs])
zr=own_('זלמן יודא רובין',0,'Zalman Yuda Rubin'); ts=own_('ציפה שרה רובין',1,'Tzipa Sarah Rubin',vb); couple(zr,ts); X[mr].update(pf=zr,pm=ts)
hd=next(k for k in kidsof(dm) if (X[k].get('he') or '')=='הענדל דייטש'); hc=own_('חנה דבורה דייטש',1,'Chana Devorah Deitsch',mr,sh); X[hc]['née']='רובין'; couple(hd,hc); own_('ישראל בער רובין',0,'Yisroel Ber Rubin',mr,sh)
# (Maryasha Bodana, Hinda's sister, was R' Mendel Futerfas's mother; Bentzion Shemtov's and Zalman Serebryanski's wives, his sisters)
fm=tp(X[a_('מענדל פוטערפאס')]['pf']); mb=next(k for k in kidsof(a_('אברהם יצחק שגלוב')) if (X[k].get('he') or '').startswith('מאריאשא')); one(fm,next(tp(y) for y in X[mb]['sp'])); fm=tp(fm); X[fm]['sp']={mb}; X[mb]['sp']={fm}
for k in kidsof(fm): X[k]['pm']=mb
for w,he,en in((next(tp(y) for y in X[a_('בן ציון שם טוב')]['sp']),'אסתר גולדה שם טוב','Esther Golda Shemtov'),(next(tp(y) for y in X[a_('יהושע שניאור זלמן סרברנסקי')]['sp']),'ברכה סרברנסקי','Brocha Serebryanski')): she_(w,he,en,'פוטערפאס'); X[w].update(pf=fm,pm=mb)
# (Masha Arshinov of Petersburg, Yuri and Sonya Evreison's daughter: Mirel Deitsch was "my father's first cousin" (L'Chaim 750).
#  R' Yosef Deitsch's children are all named, so Yuri's mother was a Rubin; her name isn't told)
ev=new(None,0); X[ev].update(sur=('Evreison','יבריסון'),keep=1); em=new(None,1); X[em].update(pf=zr,pm=ts); couple(ev,em)
yu=own_('יורי יבריסון',0,'Yuri Evreison',ev,em); so=own_('סוניה יבריסון',1,'Sonya Evreison'); couple(yu,so)
ar=own_('אברהם ארשינוב',0,'Avrohom Arshinov',b=None); ma=own_('מאשה ארשינוב',1,'Masha Arshinov',yu,so); X[ma]['née']='יבריסון'; X[ma]['née2']=('Evreison','יבריסון'); couple(ar,ma)
zy=own_('זלמן יהודה ארשינוב',0,'Zalman Yehuda Arshinov',ar,ma); own_('יוסף יצחק ארשינוב',0,'Yosef Yitzchok Arshinov',ar,ma); own_('לוי ארשינוב',0,'Levi Arshinov',ar,ma,5765)
# (the Binstoks)
yb=own_('יעקב דוד בינשטוק',0,'Yaakov Dovid Binstok'); sb=own_('שרה בינשטוק',1,'Sarah Binstok'); X[sb]['née']='שולניק'; X[sb]['née2']=('Scholnick','שולניק'); couple(yb,sb)
own_('דוד ירדן בינשטוק',0,'David Yarden Binstok',yb,sb); own_('איתן שמחה בינשטוק',0,'Eiton Simcha Binstok',yb,sb); own_('ציפורה בינשטוק',1,'Tzipporah Binstok',yb,sb); own_('נחמה דינה בינשטוק',1,'Nechama Dina Binstok',yb,sb)
eb=own_('אסתר בינשטוק',1,'Esther Binstok',yb,sb); couple(zy,eb)  # (she goes by her own family name: owner, Dec 31)
own_('יחזקאל בינשטוק',0,'Yechezkel Binstok',yb,sb,5766,q='b'); own_('ישראל בינשטוק',0,'Yisroel Binstok',yb,sb,5769,q='b')
# ---- owner, Dec 31: the Bernsteins of Richmond Hill, the Jacobsons of Thornhill, the Silberbergs of London, Ontario, Notte Barber's son
def tie(i,cid,k):
    """his listing on the map"""
    m=next(n for n,q in enumerate(MP) if q['k']==k and cid in q['ls'])
    if m not in X[i]['mp']: X[i]['mp']=X[i]['mp']+[m]
def mapped(cid,k,he,en,f=0,dad=None,mom=None,**q):
    """he stands at this house on the map: on the tree already, or not yet"""
    i=at_(cid,k,f)
    if i is None: i=own_(he,f,en,dad,mom,**q); tie(i,cid,k); return i
    if dad is not None:
        o=X[i]['pf']; X[i].update(pf=dad,pm=mom)
        if o is not None and tp(o)!=tp(dad) and not X[tp(o)].get('art') and not X[tp(o)]['mp'] and len([z for z in kidsof(tp(o)) if z!=i])==0: one(dad,o)  # (the father the map names is him)
    X[i].update(he=he,own=(en,he),**q); return i
def childhe(i,h): return next(k for k in kidsof(i) if (X[k].get('he') or '').startswith(h))
def husb(i): return next(tp(y) for y in X[i]['sp'])
# (Toby Bernstein is R' Zalman Yuda Deitsch's, Mendel R' Bentzion's and Mrs. Rochel's: anash.org/mrs-rochel-bernstein-ah. Dovber: the owner;
#  Avremel, R' Nosson Deitsch's nephew: collive.com/kinus-for-nosson-in-toronto; Yisrolik, "of Richmond Hill": collive.com/lchaim-bernstein-kaplan)
tb=childhe(a_('זלמן יודא דייטש'),'טויבא'); bn=husb(tb); tie(tb,'118374','Toby Bernstein'); tie(bn,'118374','Mendel Bernstein')
bz=a_('בנציון ברנשטיין'); rb=mapped('117822','Rochel Bernstein','רחל ברנשטיין','Rochel Bernstein',1,d=5782); couple(bz,rb)
for k in kidsof(bz):
    X[k]['pm']=rb; h=X[k].get('he') or ''
    if h.startswith('דבורה לאה'): X[k].update(own=('Devorah Leah Vorst',h),née='ברנשטיין',née2=('Bernstein','ברנשטיין'))
    if h.startswith('ברכה'): X[k].update(own=('Bracha Muller',h),née='ברנשטיין',née2=('Bernstein','ברנשטיין'))
own_('אברהם ברנשטיין',0,'Avremel Bernstein',bn,tb); own_('ישראל ברנשטיין',0,'Yisrolik Bernstein',bn,tb); own_('דובער ברנשטיין',0,'Dovber Bernstein',bn,tb)
# (Levi Jacobson's wife is a Silberstein of Montreal: his page at jrcc.org, and R' Zushe Silberstein's article, "his son-in-law R' Levi Jacobson,
#  shliach in Toronto": they stood on the tree twice. Berel: the owner)
lj=at_('559415','Levi Jacobson'); nj=at_('559415','Nechama Dina Jacobson',1); zs=a_('יואל זושא זילברשטיין')
z2=next(k for k in kidsof(zs) if X[k]['f'] and any((X[tp(y)].get('he') or '').startswith("לוי ג") for y in X[k]['sp'])); h2=husb(z2); one(nj,z2); one(lj,h2)
X[lj]['sp']={nj}; X[nj]['sp']={lj}
own_('בערל יעקבסון',0,'Berel Jacobson',lj,nj,5766)
# ("Rabbi Spencer" is Mordechai Silberberg. Nechamie is a Rosler (the owner): R' Yitzchok's, by all signs, the only Lubavitch Roslers in Toronto; he's one
#  of the three directors of their Chabad House's charity. His parents and sisters: collive.com/tzvi-rosler-95-obm, collive.com/mrs-masha-rosler-83-obm.
#  Mushkie: collive.com/new-shluchim-to-london-ontario; Avremel: collive.com/ontario-shluchim-gather-for-kinus, collive.com/lchaim-silberberg-barber-2;
#  Leah: anash.org/chassidus-club-is-a-lifeline-for-young-shluchim; Spencer: the owner)
rs=husb(childhe(a_('זאב שילדקרויט'),'שטערנא שרה')); rw=husb(rs)
rt=own_('צבי יעקב רוסלר',0,'Tzvi Yaakov Rosler',d=5780); rm=own_('מאשה רוסלר',1,'Masha Rosler',d=5776); couple(rt,rm); X[rs].update(pf=rt,pm=rm)
for he,en in(('רבקי ארונוב','Rivky Aronow'),('שולמית צירקינד','Shulamit Zirkind'),('לאה דבורה שמוקלר','Leah Devorah Schmukler'),('נחמה רפפורט','Nechama Rapaport'),('חני רימלר','Chanie Rimler')): own_(he,1,en,rt,rm,née='רוסלר',née2=('Rosler','רוסלר'))
ms=mapped('119816','Rabbi Spencer','מרדכי זילברברג','Mordechai Silberberg'); ns=mapped('119816','Mrs. Spencer','נחמי זילברברג','Nechamie Silberberg',1,rs,rw); couple(ms,ns)
ys=mapped('119816','Yossi Swued','יוסי סוויד','Yossi Swued'); mk=mapped('119816','Mushkie Swued','מושקי סוויד','Mushkie Swued',1,ms,ns); couple(ys,mk)
avs=own_('אברהם זילברברג',0,'Avremel Silberberg',ms,ns); own_('לאה זילברברג',1,'Leah Silberberg',ms,ns); own_('ספנסר',0,'Spencer',ms,ns,5766,whole=1)  # (just Spencer: owner, Dec 31)
# (Notte Barber: Dovid by the owner; Mushka, "bas R' Nuti", Avremel Silberberg's wife. His grandparents are Eliyahu and Ita: collive.com/barber-family-completes-torah.
#  Their sons were Yitzchok, Avrohom and Dovber. Yitzchok's children are all told, Notte not among them; Libby, Avrohom's wife, had a grandfather Nosson
#  Notah, whom he'd be named for: collive.com/mrs-ella-seelfreund-96-obm)
cb=childhe(a_('אברהם דוד וילהלם'),"חי'ה שרה"); nb=husb(cb)
own_('דוד בארבער',0,'Dovid Barber',nb,cb); mb2=own_('מושקא זילברברג',1,'Mushka Silberberg',nb,cb); couple(avs,mb2)
yk=a_('יצחק ברבר'); eb2=tp(X[yk]['pf']); ib=own_('איטא ברבר',1,'Ita Barber'); couple(eb2,ib); X[yk]['pm']=ib
ab=own_('אברהם בארבער',0,'Avrohom Barber',eb2,ib); lb=own_('ליבי בארבער',1,'Libby Barber'); X[lb]['née']='זעלפריינד'; X[lb]['née2']=('Seelfreund','זעלפריינד'); couple(ab,lb); X[nb].update(pf=ab,pm=lb)
# (a father who's nameless, the mother having one husband, a named one: he's the father)
for i in range(len(X)):
    if up[i]!=i or X[i].get('gone') or X[i]['pf'] is None or X[i]['pm'] is None: continue
    f=tp(X[i]['pf']); h=[tp(y) for y in X[tp(X[i]['pm'])]['sp']]
    if not X[f].get('he') and not X[f]['mp'] and not X[f]['sp'] and len(set(h))==1 and h[0]!=f and X[h[0]].get('he'): X[i]['pf']=h[0]; print('nameless father',X[i].get('he'),X[h[0]]['he'])
json.dump(MP,open(S+'mp.json','w'),ensure_ascii=False)
