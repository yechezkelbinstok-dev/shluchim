# Chabadpedia's family sections -> facts: people (by article, or by the line naming them) and who's whose
import os,re,json,collections
R='/home/user/chabadpedia/'
nq=lambda s:s.replace('״','"').replace('׳',"'").replace('–','-').replace('—','-').replace('\u200f','').replace('\u200e','').replace('\xa0',' ')
idx={}
for r,_,fs in os.walk(R+'articles'):
    for f in fs:
        if f.endswith('.wiki'): idx[nq(f[:-5])]=os.path.join(r,f)
red={}
for l in open(R+'redirects.tsv'):
    p=l.rstrip('\n').split('\t')
    if len(p)>1: red[nq(p[0])]=nq(p[1].split('#')[0])
def res(t):
    t=nq(t).replace('_',' ').strip()
    for _ in range(4):
        if t in idx: return t
        if t in red: t=red[t]; continue
        return None
def strip_t(s):   # nested {{...}} out, refs and comments out
    out=[];d=0;i=0
    while i<len(s):
        if s.startswith('{{',i): d+=1;i+=2;continue
        if s.startswith('}}',i) and d: d-=1;i+=2;continue
        if not d: out.append(s[i])
        i+=1
    s=''.join(out); s=re.sub(r'<ref[^>]*/>|<ref.*?</ref>|<!--.*?-->','',s,flags=re.S); return re.sub(r'<[^>]+>','',s)
LINK=re.compile(r'\[\[([^\]|]+)(?:\|([^\]]*))?\]\]')
V={'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,'כ':20,'ל':30,'מ':40,'נ':50,'ס':60,'ע':70,'פ':80,'צ':90,'ק':100,'ר':200,'ש':300,'ת':400}
V.update({'ך':20,'ם':40,'ן':50,'ף':80,'ץ':90})   # (a year is written both ways: תר"מ, תר"ם)
gem=lambda s:sum(V.get(c,0) for c in s)
def year(s): y=gem(re.sub(r'[^א-ת]','',re.sub(r"^ה'",'',s))); return 5000+y if 300<=y<=800 else None
TIT=r"(?:הרב|ר'|ר|רבי|הרה\"ח|הרה\"ת|הרה\"ג|הרה\"צ|הגה\"ח|הגה\"צ|הגאון|החסיד|המשפיע|הת'|התמים|התמימים|השליח|השלוחה|מרת|הרבנית|הגב'|גב'|גברת|מר|ד\"ר|פרופ'|פרופסור|הילד|הילדה|הבחור|הקדוש|השו\"ב|הרבי|עו\"ד|האדמו\"ר|אדמו\"ר|המנוח|המנוחה|הר\"ר|הרבני|הנגיד|ה\"ה|העסקן|זוגתו|רעייתו|אשתו)"
TITX=re.compile(r'^(?:'+TIT+r"\s+|[,:\-]\s*)+")
STOP=re.compile(r"\s(?:ולאמו|ולאימו|ואמו|ואימו|ומרת|ולמרת|ולהרבנית|והרבנית|משגיח|מזכיר|מלמד|מחנך|מגיד|מנהלי|ממנהלי|מייסדי|אב לשושלת|ב[א-ת]{0,2}\"[א-ת] )|\s-\s|\s-|-\s|[,.;:()\n]|\s(?:אשת|רעיית|רעית|נשואה|נשוי|אשתו|זוגת|זוגתו|אלמנת|שליח|שליחה|שליחת|שלוח|משלוחי|משליחי|משפיע|ראש|מנהל|מנהלת|רב|רבה|רבו|יושב|מתגורר|מתגוררת|חתן|חתנו|ז\"ל|ע\"ה|הי\"ד|זצ\"ל|נפטר|נפטרה|נולד|נולדה|שהיה|שהייתה|שנישא|שנישאה|מחבר|עורך|חבר|מורה|גבאי|סופר|שוחט|לשעבר|היה|הוא|היא|ורעייתו|ואשתו|וזוגתו|חי|חיה ב|גר|גרה|דר|מייסד|מראשי|מנכ\"ל|יו\"ר|שנהרג|שנפטר|שנספה|מג\"ש|ר\"מ|תושב|מתושבי|מקהילת|בעל|יליד|לבית|בת|בן)(?=[\s,.:;)\-]|$)")
HUS=re.compile(r"(?:(?<!עם )(?<!ועם )ו?בעלה(?! של| היה|,? אחי| נפטר| נהרג| נרצח| נולד| הוא| שהיה| שימש| הראשון| השני)[,:]?|אשת|אשתו של|רעיית|רעית|רעייתו של|זוגת|זוגתו של|נשואה ל|נשואה עם|נישאה ל|אלמנת|אלמנתו של|אשת של)\s*(?:ה?שליח(?: הרבי)?(?: ב[א-ת'\"]+)?\s+|ה?משפיע\s+|ה?חסיד\s+)?(.+)$",re.S)
SONOF=re.compile(r"(?:חתן|חתנו של|חתן של|נשוי ל[^\n]{0,30}? בת(?:ו של)?|נישא ל[^\n]{0,40}? בת(?:ו של)?)\s+(.+)$",re.S)
def name(s):
    """-> (name text, article or None, rest)"""
    s=s.strip(); s=re.sub(r"^['\s,:\-]+",'',s); a=None
    m=TITX.match(s)
    if m: s=s[m.end():]
    s=s.lstrip(" '")
    m=LINK.match(s)
    if m:
        a=res(m.group(1)); base=nq(m.group(1)) if a is None else a
        if base.startswith('משתמש:'): base=nq(m.group(2) or base.split('/')[-1])
        nm=re.sub(r'\s*\(.*\)$','',base).strip(); disp=nq(m.group(2) or nm); rest=s[m.end():]
        k=STOP.search(' '+rest); ext=rest[:max(0,k.start()-1)] if k else rest
        if a is None and len(disp.split())>len(nm.split()): nm=disp
        return re.sub(TITX,'',nm).strip(" '"),a,rest[len(ext):].strip()
    k=STOP.search(s); nm=s[:k.start()] if k else s; rest=s[k.start():] if k else ''
    # (a link inside: the last name linked to its family's page, or the place)
    ls=[(res(x.group(1)),nq(x.group(1)),x.group(2)) for x in LINK.finditer(nm)]
    if '[[' in nm and ']]' not in nm: # a stop word inside a link's text
        j=s.find(']]'); nm=s[:j+2]; rest=s[j+2:]
    pl=LINK.sub(lambda x:nq(x.group(2) or re.sub(r'\s*\(.*\)$','',x.group(1))),nm)
    w=pl.strip(" '").split()   # "Yosef and Breindel Oirechman": the father
    for i in range(1,len(w)-1):
        if re.match(r'ו(?!ו)[א-ת]{2,}',w[i]): w=w[:i]+w[-1:]; break
    if len(w)>1 and re.match(r'ול[א-ת]{3,}',w[-1]) : w=w[:-1]
    # ("שלמה (שלומי) גרינוולד": the family name after what he's called)
    m=PARN.match(rest) if len(w)<4 and '[[' not in rest[:40] else None
    if m and not re.search(r"^(?:חתן|בת|בן|ב\"ר|אשת|נשוי|נפטר|נולד|אח|מ?לפנים|לשעבר|מנהל)|\d|ת[א-ת]\"[א-ת]",m[1].replace('ב"ר','')) and (_cl(m[2].split()[-1]) in LST or _cl(m[2]) in LST) and not re.match("(?:כפר|קראון|נחלת|בני|תל|באר|קרית|קריית|ארצות|ניו|לוס|בית|רמת|פתח|ראשון|עיר|שליח|רב|מנהל|מאנ|חבר|יושב|מחנך|משפיע)(?:[ \"]|$)",m[2]) and _cl(w[-1] if w else '') not in LST-FST: w=w+m[2].split(); rest=rest[m.end(2):]
    return ' '.join(w),None,rest
PARN=re.compile(r"\s*\(([^()]{1,32})\)\s+([א-ת][א-ת'\"\-]+(?: [א-ת'\"\-]+)?)(?=\s*(?:$|[,\-–.(]))")
import json as _j
_H=_j.load(open('/home/user/shluchim/web/data/he.json')); _cl=lambda s:re.sub(r"[\"'״׳]",'',s)
PL1={_cl(v).split()[0] for v in _H['cities'].values() if len(v)>2}|{'קראון','כפר','נחלת','קרית','קריית','בני','ירושלים','לוד','צפת','חיפה','רחובות','הרצליה','נתיבות','באר','תל','ניו','פריז','עפולה','נוף','חרקוב','קוקוטה','שיכון','ברוקלין','ארהב','ישיבות'}
FST={_cl(v) for v in _H['first'].values() if len(v)>2}
LST={_cl(v) for v in _H['last'].values()}
def tidy(n):
    n=re.sub(r"\[\[|\]\]|[{}\[\]|]",'',n); n=re.sub(r'\s*\(.*?\)\s*',' ',n)
    w=re.sub(r"^(?:(?:הנודע|המפורסם|הידוע|הפרטיזן|'הפרטיזן'|של|הרהח|החסידי|הוותיק)\s+)+",'',n).split()
    for i in range(1,len(w)):
        x=_cl(w[i])
        if i>=2 and re.match('[מב]',x) and x[1:] in PL1 and x not in FST and x not in LST: w=w[:i]; break
        if i>=1 and x[:1]=='ו' and x[1:] in FST and x not in FST and i==len(w)-1: w=w[:i]; break
        if i>=2 and re.match('שב[א-ת]{3}',x) and x not in LST or i>=1 and re.match('ת[רש][א-ת]{0,2}$',x) and '"' in w[i] or x in('בשנת','בעיר','בעיירה','בסביבות','בנו','בנם','הקודש','יחידו','עיר','העיר','הצבאי','מחשובי','מחסידי','חסיד','זצל','זצוקל','היד','אבד','מגזע','מצאצאי','ששימש','שהיה','ממשפחת','לבית','רבה','ורבנית','הקהילה','משפיע','שליח','מוותיקי','תשיד','תשנב','זל','עה','נע'): w=w[:i]; break
    return ' '.join(w)
REL=[('son',r'בנו|בנה|בנם|בנו בכורו|בנו הבכור|בנו הצעיר|בן'),('dau',r'בתו|ביתו|בתה|בתם|בתו היחידה|בתו הבכורה|בת'),('sil',r'חתנו|חתנה|חתנם|חתן'),('bro',r'אחיו|אחיה|אח'),('sis',r'אחותו|אחותה|אחות'),
     ('gis',r'גיסו|גיסה|גיס'),('fat',r'אביו|אביה'),('mot',r'אמו|אימו|אמה|אימה'),('fil',r'חותנו|חמיו|חותנה|חמיה'),('mil',r'חותנתו|חמותו'),('wif',r'רעייתו|אשתו|זוגתו|רעיתו|אשתו הראשונה|אשתו השנייה|אשתו השניה'),('hus',r'בעלה|אישהּ'),
     ('gch',r'נכדו|נכדתו|נכדה|נינו|נינתו|נכדתה|חתן בנו|חתן בתו|חתנו נכדו|נכד|בן נכדו|נכדיו'),('oth',r'דודו|דודתו|אחיינו|אחייניתו|מחותנו|כלתו|סבו|סבתו|בן דודו|בן אחיו|בן אחותו|קרובו|סבא|סבו מצד|מחותניו|תלמידו|דודנו|בן דודתו|בת דודתו')]
RELX=[(k,re.compile(r'^(?:'+v+r')(?=[\s,:\-.]|$)')) for k,v in REL]
SUBH=[('son',r'^(בניו|בניה|בנים|בנו|בניהם)$|^בניו מ|^מבניו$'),('dau',r'^(בנותיו|בנותיה|בנות|בתו|בנותיהם)$'),('sil',r'^(חתניו|חתניה|חתנים|חתנו|בנותיו וחתניו|חתניו ובנותיו)$'),('bro',r'^(אחיו|אחים|אחיה)$'),('sis',r'^(אחיותיו|אחיות|אחותו)$'),('gis',r'^(גיסיו|גיסו|גיסים)$'),
      ('chi',r'^(מבין צאצאיו$|מצאצאיו$|ילדיו|ילדיה|ילדים|צאצאיו|בניו ובנותיו|ילדיו מ.*|בניו וחתניו|ילדיהם|צאצאים)'),('gch',r'נכד|נינ'),('sib',r'^(אחיו ו?אחיותיו|אחיו ואחותיו|אחיו ואחותו|אחותו ואחיו|אחיותיו ואחיו|אחיה ואחיותיה|אחים ואחיות)')]
SEC=re.compile(r'^(=+)\s*([^=\n]*(?:משפח|צאצא|ילדיו|בני ביתו|קרובי)[^=\n]*?)\s*=+\s*$',re.M)
FEMT=re.compile(r"^(?:מרת|הרבנית|גב'|הגב'|גברת|השלוחה)\s")
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import names as NM
def fixf(n,t):
    # the father's name, up to his (and his son's) last name; a first name alone stays as it is
    n=re.sub(r"^(?:\S*\s)?(?:ה?רב|ר')\s+",'',n); w=n.split(); me=NM.skel(re.sub(r'\s*\(.*\)','',t).split()[-1])
    for i in range(1,len(w)):
        if NM.skel(w[i])&me: return ' '.join(w[:i+1])
    if NM.cl(n) in('חבד','הזקן','') : return ''
    if len(w)>1 and re.match('(?:ב|מה)[א-ת]{3}|שליד|הצארית|המקומיים|השנייה|השניה',w[-1]) and NM.cl(w[-1]) not in FST|LST: w=w[:-1]
    return ' '.join(w)
def wname(w):
    # his wife's first name, out of "עם", "את", "לרעייתו", a year's link
    w=re.sub(r'^.*\]\]','',w); w=re.sub(r'[\s\-|]+$','',w).strip()
    for _ in range(4):
        w=re.sub(r'^(?:מרת|למרת|עם|את|הרבנית|רעייתו|לרעייתו|זוגתו|לזוגתו|אשתו|נשא|נישא|התחתן|הכלה|בקנדה|ל|ת[א-ת]{0,2}"[א-ת])(?:\s+|$)','',w).strip()
        if w[:2]=='עם' and w[2:] in FST: w=w[2:]
        elif w[:1]=='ל' and w.split()[0] not in FST and w.split()[0][1:] in FST: w=w[1:]
        elif w.split()[:1] and 'ל'+w.split()[0] in FST and w.split()[0] not in FST: w='ל'+w
    return w
_K=r"(?:דודו|דודה|דודתו|דודתה|אחיו|אחיה|אחותו|אחותה|אחייניתו|אחיינו|גיסו|גיסתו|גיסה|גיסתה|אשתו|רעייתו|חמיו|חותנו|חותנתו|חמותו|סבו|סבתו|נכדו|נכדתו|נכדתה|מחותנו|בנו|בתו|בנה|בתה|חתנו|אביו|אמו)"
OTHX=re.compile(r"^\s*(?:בנה? של\s+)?(?:"+_K+r"(?=[\s,:.\-]|$)|דוד[הו]?\s+(?:אשתו|רעייתו|אביו|אמו)|(?:ה?חורגת?ו?|ה?חורג)(?=[\s,:]|$)|ה?(?:מאומץ|מאומצת)(?=[\s,:]|$)|חתן האדמו)")
ALSO=re.compile(r"^\s*,?\s*(?:ו"+_K+r"(?=[\s,:.\-]|$)|ובן דוד[הו]?(?:\s+(?:אשתו|רעייתו))?|ה?בעל[- ]ה?מנגן(?: החסידי)?|בעל בי?תו(?: [א-ת]+ -)?)[\s,:\-]*")
# (lines the Hebrew writes with the wrong word, or none: as the English has them, cross.py)
# lines the article itself words wrongly, or that read two ways: what they are, by hand
RFIX={('מנחם נחום שניאורסון בן אדמו"ר האמצעי','בנו, [אסתר] פייגא'):'dau',('מרדכי דובער לאקשין','אחיו, מרים'):'sis',('שניאור זלמן פונדמינסקי','ציפורא פיידא פילצר'):'dau',('אברהם טאוב','בנו של אחיינו, הרב אור-ח'):'oth'}
def rfix(t,l,k):
    for (a,b),v in RFIX.items():
        if a==t and l.startswith(b): return v
    return k
# a list of the children with no word for what they are ("*מרת ידידה - אשת ר' ...", "*ר' ישראל יוסף - מחנך"), under "his family":
# Moshe Zalman Schneerson's 21 (owner, Dec 31). His family name, or none: a son; "wife of", "Mrs.": a daughter; another family name: a son-in-law
OWNH=re.compile(r"^(?:בני )?(?:משפחתו|משפחתה|משפחה|משפחת|צאצאיו|צאצאיה|ילדיו|ילדיה|בניו|בניה|בניו ובנותיו|ילדיו וצאצאיו|מצאצאיו|צאצאיו וחתניו|ילדיו ומשפחתו|ילדיו וחתניו|בניו וחתניו)$"); PLAIN=[]
NOPL={'רבא','שמואל לייב לוין','ישראל נח בעליניצקי','חסידות זוויהל','יוסף חיים זוננפלד','יעקב יוסף מאוסטרהא'}   # (a father, nephews, parents, grandsons)
TTL=re.compile(r"^(?:(?:ה?רב|ר'|רבי|הרה\"ח|הרה\"ת|הרה\"ג|הת'|התמים|ד\"ר|הרב ד\"ר|פרופ'|מר|החסיד|הגאון|מרת|הרבנית|גב'|הגב'|גברת|השלוחה|השליח|הילדה|הילד)\s+)+")
def plain(l,t,b):
    x=re.sub(r"\[\[(?:[^\]|]*\|)?|\]\]",'',l); y=TTL.sub('',x); w=re.findall(r"[א-ת][א-ת'\"\-]*",re.split(r'[,(.:]| - | – |\d',y)[0])
    if not w or len(w)>6: return None
    c=[NM.cl(z) for z in w]; me=NM.skel(re.sub(r'\s*\(.*\)','',t).split()[-1]); ti=y!=x
    if re.match(r"ו?(?:דור|קרוב|בן|בת|נינ|נכד|משפח|מ?צאצא|אח[יו]|אחות|גיס|חות|חמ[יו]|דוד|מחות|תלמיד|אב[יו]|אמ[ו]|סב|כל|ה?בן|ה?בת|אשת|אלמנ|רעי|זוגת|בנ|ילד|חתנ|יתר|שאר|עוד|יש|היו|הוא|היא)",c[0]) and not ti and c[0] not in FST: return None
    if not ti and c[0] not in FST: return None
    if t in NOPL: return None
    own=re.sub(r'\s*\(.*\)','',t).split()
    if c[0]==NM.cl(own[0]) and (len(own)<3 or len(c)<2 or c[1]==NM.cl(own[1])) or re.search(r"(?:^|[,(]| - | – )\s*(?:אחיו|נכדו|נכדתו|נינו|נינה|גיסו|חותנו|חמיו|דודו|אביו|אמו|היו|היה נשוי)(?![א-ת]| של)|^נינה, ",x): return None
    if re.search(r'אשתו(?! של)|נשא (?:את|ל)|נישא ל',x): return 'son' if c[0] in FST else None
    if FEMT.match(x) and not HUS.search(x) and (any(NM.skel(z)&me for z in c[1:]) or re.search(r'\(בת ',x)): return None   # (his wife, or a daughter: it doesn't say)
    if FEMT.match(x) or HUS.search(x) or c[0] in FEMG and not ti: return 'dau'
    if any(NM.skel(z)&me for z in c[1:]): return 'son'
    return 'son' if all(z in FST or z in('דב','דוב','בער','הכהן','הלוי') for z in c) else None   # (another family name: a son-in-law, a grandson, a cousin: it doesn't say)
# (women's given names, as the lines with a word for them have them)
FEMG=set('אביגיל אבישג אדל אהובה אורה אטיל איטא איטה איטקה איידא איידל איידלא איילה אילה אלה אלטא אלטע אלישבע אלקה אמה אמו אמונה אסנת אסתי אסתר אפרת באשע בוניא ביילא ביילה בילא בינה בלה בלומא בלומה ברוריה בריינא בריינדל בריינה ברכה בתו בתיה גאולה גאלדא גוטע גולדא גולדה גיטא גיטל גילה גיסיא גליה דאבא דאבע דאברושא דבוניא דבוניה דבורה דובא דובה דורית דינה דיני דליה דרויזא דתו הגברת הדסה הודיה הינדא הינדה הינדי הניה הנערה הענא העניא הצדקנית הרבנית התינוקת זהבה זיסל זישא זלאטע זלדה זלטה זעלדא חביבה חגית חדוה חדווה חוה חווה חיה חיילא חייענא חיענא חנה חני חסיא חסיה טאובה טובה טויבא טויבע טייבל טייבע טילא טריינא טשערנא יאכיט יהודית יוכבד ימים יעל יענטא יענטע יפה לאה לובא לובה ליאורה ליבא ליבה ליבי ליזה מאטיל מאטל מאירה מאשא מאשה מוסיא מוסיה מוריה מושקא מושקי מזל מיכלא מינא מינדי מינדל מינה מירי מירל מלכה מנוחה מרגלית מריאשה מריישא מרים מרת נאוה נאווה נוספת נועה נחמה נעכא נעמה נעמי סאשע סוניא סוניה סופיה סטערנא סימא סימה עדינה עטא עטיל עטל עטקא עליזה עלקא ענת פיגא פיה פייגא פייגה פייגי פייגל פלה פנינה פסיה פעסיא פעריל פערל פערלא פערלה פעשא פראדל פרדה פרומא פרומה פרומע פרידא פרידה פריידא פריידה פריידל פרל פרלה צביה צייטא צילה ציפא ציפה ציפורה צירל צפורה קיילא קעניא קריינא קריינה ראדא ראדע ראשא ראשע רבנית רבקה רוזא רוזה רוחי רוחמה רות רותי רחל ריבה רייזא רייזי רייזל רינה ריקי ריקל רישא רעכיל שבע שולה שולמית שושנה שטערנא שטערנה שטרנא שטרנה שיינא שיינדל שיינה שיינע שירה שלומית שפרה שפרינצא שרה שרונה שרי תהילה תמר תמרא תרצה'.split())
people={}; facts=[]
for t,p in idx.items():
    raw=nq(re.sub('[\u200b-\u200f\u202a-\u202e\ufeff]','',open(p).read())); s=strip_t(raw)
    cats=re.findall(r'\[\[קטגוריה:([^\]|]+)',raw)
    P={'title':t,'name':re.sub(r'\s*\(.*\)$','',t)}
    for c in cats:
        m=re.match(r'אישים שנולדו בשנת (.+)',c); 
        if m: P['b']=year(m.group(1))
        m=re.match(r'אישים שנפטרו בשנת (.+)',c)
        if m: P['d']=year(m.group(1))
    m=re.search(r"'''[^\n]*",s); intro=LINK.sub(lambda x:x.group(2) or x.group(1),m.group(0))[:500] if m else ''
    P['intro']=intro
    m=re.search(r"\(([^()]*?)(?: - ([^()]*?))?\)",intro[:260])
    if m:
        y=[year(w) for w in re.findall(r"ה?'?ת[א-ת]{0,2}\"[א-ת]",m.group(1))]; y=[v for v in y if v]
        if y and (m.group(2) or 'יליד' in m.group(1) or 'נולד' in m.group(1)): P['b']=y[0]
    if P.get('b') and P.get('d') and P['b']>=P['d']: P.pop('b')
    if not P.get('d'):
        m=re.search(r"\([^()]*? - ([^()]*?)\)",intro[:260])
        if m:
            y=[year(w) for w in re.findall(r"ה?'?ת[א-ת]{0,2}\"[א-ת]",m.group(1))]; y=[v for v in y if v]
            if y: P['d']=y[-1]
    m=re.search(r'\[\[en:([^\]]+)\]\]',raw)
    if m: P['en']=m.group(1)
    fam=[c for c in cats if c.startswith('משפחת')]
    P['fam']=[c[6:] for c in fam]
    if any(re.search(r'^(נשים|נשות|אמהות|רבניות|שלוחות)|נשי חב"ד|^בנות',c) for c in cats) or re.search(r"(?:הרבנית|מרת|גב')\s*'''|''' ?\([^)]*\) (?:היא|הייתה|היתה)",s[:900]) or re.search(r"^'''[^']+'''[^.\n]{0,90}(?:הייתה|היתה|היא) ",intro): P['f']=1
    isP=bool(fam or P.get('b') or P.get('d') or any(re.search(r'^(חסידי|חסידים|אישים|שלוחי|משפיעים|רבני|רבנים|בוגרי|אדמו)',c) for c in cats))
    secs=[]; hds=[]
    for m in SEC.finditer(s):
        l=max(2,len(m.group(1))); e=re.search(r'^={2,%d}[^=]'%l,s[m.end():],re.M); secs.append(s[m.end():m.end()+(e.start() if e else 99999)]); hds.append(m.group(2).strip(' :'))
    # the opening of the life: born to..., married the daughter of...
    m=re.search(r"נולד(?:ה)?(?=\s)[^\n]{0,200}?\sל(?:אביו|הוריו|אביה|הוריה)?,?\s*(?:ה)?((?:"+TIT+r"|רב|מר|משפיע|שליח|חסיד)\s+[^\n]{3,200})",s)
    if m and not re.search(r'\.\s|(?<![א-ת])(?:בנו של|בן של|בנם של|נכדו|נכד|נינו|דור|חתנו|חתן|קרוי|נקרא|על שם|נשא|התחתן)(?![א-ת])',m.group(0)[:m.start(1)-m.start(0)]):
        seg=re.sub(r'^(?:רב|מר|משפיע|שליח|חסיד)\s+(?:ה?(?:'+TIT+r')\s+)?','',m.group(1)); n,a,rest=name(seg)
        if n and not a: n=fixf(tidy(n),t)
        if n and not a and re.match('(?:עיר|העיר|ראשי|הראשי|של|זה)(?: |$)',n): n=''
        if n and (a or 1<=len(n.split())<=6): facts.append([t,'fat',n if a else tidy(n),a,'','born'])
        mm=re.search(r"(?:ולאמו|ולאימו|ול|ואמו)\s*(?:מרת|הרבנית)?\s*([א-ת'\" ]{2,30}?)(?=[\s]*(?:[,.(\[]|בת ))",rest[:80])
        if mm: facts.append([t,'mot',mm.group(1).strip(),None,'','born'])
    m=re.search(r"(?:התחתן|נשא|נישא|השתדך|נישואיו|חתונתו|נישואין)[^.\n]{0,60}?(?:עם |את |ל(?=מרת|רעיי|זוגת|אשת))?(?:זוגתו |רעייתו |אשתו )?(?:מרת |הרבנית )?([^\s,.()\[]+(?: [^\s,.()\[]+){0,2}),? (?:ה?כלה )?\(?(?:בתו של|בתם של|בת של|בת|לבת) ("+TIT+r"\s*[^\n]{3,140})",s)
    if m:
        w=wname(m.group(1)); n,a,rest=name(m.group(2))
        if n and (a or 1<=len(n.split())<=6): facts.append([t,'fil',n if a else tidy(n),a,w if '|' not in w else tidy(re.sub(r'.*\]\]\s*(?:לרעייתו|עם|את)?\s*','',w)),'married'])
    ln=-1   # (the number of the line, as box.py counts them)
    for b,hd in zip(secs,hds):
        cur=None; st=[]   # st: the line each deeper line stands under ("** his son" is the son of the "*" above it, not of the article's man)
        for l in b.split('\n'):
            l=l.strip()
            if not l: continue
            if l[0] in "*=;'": ln+=1
            dep=len(re.match(r'\**',l).group(0))
            if not dep: st=[]
            while st and st[-1][0]>=dep: st.pop()
            up=st[-1][1] if st else None; upl=st[-1][2] if st else ''
            h=re.sub(r"[;'=:*]",'',l).strip()
            if l[0] in ";='" or (l.endswith(':') and not l.startswith('*')):
                hh=re.sub(r'\(.*?\)','',h).strip(); k=next((k for k,rx in SUBH if re.search(rx,hh)),None)
                if len(hh)<45: cur=k; 
                if len(hh)<45: continue
            bullet=l.startswith('*'); l0=l[0]; l=re.sub(r"^[*#:\s]+",'',l); l=re.sub(r"'''|''",'',l)
            if l.startswith(('[[קטגוריה','[[en:','[[קובץ','{|','|')): continue
            kind=None
            for k,rx in RELX:
                m=rx.match(l)
                if m: kind=k; l2=l[m.end():]; break
            if dep: st.append([dep,'x',l])
            if up=='x': continue
            if not kind and bullet and not cur and up is None and dep<=1 and OWNH.match(hd):
                k=plain(l,t,b)
                if k: PLAIN.append([t,k,l[:120]]); kind=k; l2=l; up=None
            if not kind:
                if not bullet or not cur or cur=='gch': continue
                if up is not None and not re.search(r'(?:ילדי|ילדיו|ילדיה|ילדיהם|בניו|בניהם|בנותיו|בנותיהם|בנותיה|בניה)[^.]{0,40}[:.]?$',upl): continue
                l2=l; kind=cur
                if kind in('chi','sib'):
                    fem=bool(FEMT.match(l) or HUS.search(l)); kind={'chi':'dau' if fem else 'son','sib':'sis' if fem else 'bro'}[kind]
                elif kind=='sil' and (FEMT.match(l) or HUS.search(l)): kind='dau'
                elif kind=='dau' and re.match(r"(?:הרב|ר'|רבי|הרה\"ח)\s",l) and not HUS.search(l): kind='sil'
            # (his cousin, his brother's son, his brother-in-law's son-in-law, a stepson: not his)
            if kind!='oth' and OTHX.match(l2): kind='oth'
            l2=ALSO.sub('',l2)
            if kind=='son' and (FEMT.match(l2.strip(' ,')) or re.match(r"[\s,]*[^-,(]{2,30}[,\s]+(?:אשת|רעיית)\s",l2)): kind='dau'
            kind=rfix(t,re.sub(r'\[\[(?:[^\]|]*\|)?|\]\]','',l),kind)
            if kind in('gch','oth') : continue
            who=t if up is None else '#%d'%up
            if up is not None and kind in('bro','sis','gis'):
                if facts[up][1] not in('bro','sis'): continue
                who=t
            sp='';spa=None
            l2=re.sub(r'^\s*(?:הבכור|הבכורה|הצעיר|הצעירה|היחיד|היחידה|הגדול|הגדולה|הקטן|מזיווג (?:ראשון|שני)|השני|השנייה|הראשון|הראשונה)\b','',l2)
            if kind in('dau','sis','wif'):
                h=HUS.search(l2)
                if h and kind!='wif':
                    sp,spa,_r=name(re.sub(r"^\s*(?:בן[- ]דוד[הו]|בן אחיה|בן אחותה|קרובה|קרוב משפחתה),?\s+",'',h.group(1))); n,a,rest=name(l2[:h.start()]); rest=_r+' '+rest
                else: n,a,rest=name(l2)
            else:
                n,a,rest=name(l2); h=SONOF.search(rest)
                if h and kind in('son','bro'): sp,spa,_=name(h.group(1))
            if (not n and not sp) or len(n.split())>7:
                if dep and not n and not sp: st[-1][1]=up   # ("his children:", and they below it)
                continue
            desc=LINK.sub(lambda x:x.group(2) or x.group(1),rest)[:160].strip(' -,.')
            facts.append([who,kind,n if a else tidy(n),a,sp if spa else tidy(sp),desc,spa,ln if l0 in "*=;'" else None])
            if dep: st[-1][1]=len(facts)-1
        isP=isP or bool(b.strip() and cur)
    if isP: people[t]=P
json.dump({'people':people,'facts':facts},open(__import__('os').environ.get('FAM','/home/user/shluchim/work/family')+'/facts.json','w'),ensure_ascii=False)
c=collections.Counter(f[1] for f in facts); l=collections.Counter(f[1] for f in facts if f[3]); print(len(people),'people;',len(facts),'facts',c.most_common()); print('linked',l.most_common())
print('PLAIN',len(PLAIN),collections.Counter(p[1] for p in PLAIN))
for p in PLAIN: print('PLAIN',*p,sep=' | ')
import random; random.seed(11)
for f in random.sample(facts,45): print(f)
