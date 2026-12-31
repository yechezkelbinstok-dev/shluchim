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
    y=next((w for w in W_ if (X[w].get('he') or '').startswith(s)),None)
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
