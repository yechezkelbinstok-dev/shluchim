# More of each one's profile (owner, Dec 31, of the first profiles: "This is BASIC BASIC INFO!!!! there's prob a treasure trove of more info
# u can add no? Or would that create AI slop risk?"). Nothing is written here: facts are taken out of the articles as they stand.
#   years   his life by years: the sentences of the article that have a year, the date set apart and the sentence cut to what happened
#   learned, taught, member, kvutzah, left Russia, arrested, mesader kiddushin, army, whose chassid: Chabadpedia's categories (and, for where
#           he learned, the yeshivos linked where the article says he learned)
#   semicha whom he had it from     pictures   the pictures in the article, with what's written under them
# Before info.py, which puts them in web/data/people. -> work/family/bio.json {article: {...}}, every text [English, Hebrew] or a list of each
import sys,re,json,csv,os,collections
HERE=os.path.dirname(os.path.abspath(__file__)); S=os.environ.get('FAM','/home/user/shluchim/work/family')+'/'; R='/home/user/shluchim/'; CH='/home/user/chabadpedia/'; CB=CH+'en/'
_a=sys.argv; sys.argv=['x']
from cross import H2E,E2H,eres
exec(open(HERE+'/parse.py').read().split('def name(')[0])   # (idx, res, strip_t, nq, year)
numof=gem   # (letters to a number; info.py's gem is the other way)
src=open(HERE+'/info.py').read(); exec(src[src.index("LK=re.compile("):src.index("# ---------- dates")]); exec(src[src.index("MON=["):src.index("HMON=re")])
S=os.environ.get('FAM','/home/user/shluchim/work/family')+'/'; R='/home/user/shluchim/'
rd=lambda f:csv.DictReader(open(f,encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE)
EPATH={r['title']:r['path'] for r in rd(CB+'index.tsv')}; HPATH={r['title']:r['path'] for r in rd(CH+'index.tsv')}
B=json.load(open(S+'box.json')); P=json.load(open(R+'web/data/family.json'))['p']; ART=[p['a'] for p in P if p.get('a')]
BY={}
for n,p in enumerate(P):
    if p.get('a'): BY.setdefault(p['a'],n)
def year(s): y=numof(re.sub(r'[^א-ת]','',re.sub(r"^ה'",'',s))); return 5000+y if 300<=y<=800 else None
def cut(t,heads):
    """the article's text, without the sections of `heads`"""
    out=[]; skip=False
    for l in t.split('\n'):
        m=re.match(r'^(=+)\s*(.*?)\s*=+\s*$',l)
        if m and len(m[1])==2: skip=bool(heads.search(m[2]))
        elif not skip and not m and not re.match(r'\s*[*#:|{!]|\[\[(?:File|Image|קובץ|תמונה|Category|קטגוריה)',l): out.append(l)
    return '\n'.join(out)
def flat(t):
    t=re.sub(r'<gallery.*?</gallery>|<ref[^>]*/>|<ref.*?</ref>|<!--.*?-->|<poem>.*?</poem>','',t,flags=re.S)
    for _ in range(4): t=re.sub(r'\{\{[^{}]*\}\}','',t)
    t=re.sub(r'\[\[(?:File|Image|קובץ|תמונה):(?:[^\[\]]|\[\[[^\]]*\]\])*\]\]','',t); return t
# ---------- Hebrew
HNO=re.compile(r'משפח|קישורים|לקריאה|ראו גם|ספריו|חיבור|צאצא|ילדיו|הערות|הנצח|מתלמידיו|פטירת|פטירה|ייחוס|ניגונ|ביקורת|מכתבי|כתביו|ספרים|דיסק|אלבומ|שירי|רצח|הסתלקות|לזכרו|גלריה|תמונות')
HMN={'תשרי':'תשרי','חשוון':'חשוון','חשון':'חשוון','מרחשוון':'חשוון','מרחשון':'חשוון','כסלו':'כסלו','כסליו':'כסלו','טבת':'טבת','שבט':'שבט','אדר':'אדר','ניסן':'ניסן','אייר':'אייר','סיון':'סיוון','סיוון':'סיוון','תמוז':'תמוז','מנחם אב':'מנחם אב','מנחם-אב':'מנחם אב','אב':'אב','אלול':'אלול'}
HM='|'.join(sorted(HMN,key=len,reverse=True)); HY=r"(?:ה')?ת[קרשת]?[א-ת]{0,3}[\"״][א-ת](?![א-ת\"״])"
DH=re.compile(r"(?<![א-ת\"״'])(?P<w>החל מ|מאז |עד |לפני |אחרי |לאחר |סביב |בסביבות |בערך |לקראת |[ובמלכ]{0,2})(?P<mid>(?:(?:ה|ב|מ|ל)?(?:שנת הלימודים|שנת|שנות|שנים|השנים|קיץ|חורף|אביב|חודש|חודשי|סוף|ראשית|תחילת|אמצע|שלהי|ערב|מוצאי|שבת|אסרו חג|יום|מחצית|פרוס|עיצומה של|במהלך|מהלך|סיום)\s+)*)(?P<md>(?:ב?(?:ראש חודש|ר\"ח|שושן פורים|פורים|חנוכה|פסח|חג הפסח|סוכות|חג הסוכות|שבועות|חג השבועות|שמחת תורה|ל\"ג בעומר|[א-ל][\"׳'][א-ט]?|[יכל][\"״][א-ט]|ט\"[וז])\s+(?:ל?חודש\s+)?)?(?:ב?(?:"+HM+r")(?:\s+א'|\s+ב'|\s+ראשון|\s+שני)?,?\s+)?(?:ב?שנת\s+)?)(?P<y>"+HY+r")(?P<r>\s*(?:[–-]|עד(?:\s+שנת|\s+ל)?|ועד(?:\s+שנת)?)\s*(?P<y2>"+HY+r"))?")
BADH=re.compile(r"יחי אדונ|התגרש|גירוש|הורשע|הונאה|שערורי|פולמוס|מחלוקת|סכסוך|תביע|נתבע|התאבד|סרטן|מחלה|מחלת|חלה ב|אושפז|לקה ב|אירוע מוחי|התקף לב|נולד|נפטר|נטמן|נקבר|הסתלק|פסק דין שהרבי|משיח|קבלת מלכות|מלכות הרבי|השמצ|האשמ|נרצח")
_V='נישא|נישאה|התחתן|התחתנה|נשא לאישה|נשא לאשה|נשא את|השתדך|עבר|עברה|עלה|עלתה|היגר|היגרה|התיישב|התיישבה|השתקע|השתקעה|קבע את|התמנה|נתמנה|מונה|מונתה|התמנתה|נבחר|נבחרה|נשלח|נשלחה|יצא|יצאה|נסע|נסעה|ייסד|יסד|ייסדה|יסדה|הקים|הקימה|פתח|פתחה|נאסר|נאסרה|נעצר|נכלא|שוחרר|השתחרר|הוגלה|נידון|נדון|נשפט|גויס|התגייס|הוסמך|קיבל|קיבלה|החל|החלה|התחיל|התחילה|כיהן|כיהנה|שימש|שימשה|היה מ[א-ת]+|היה ה[א-ת]+|למד|למדה|נכנס|נכנסה|התקבל|התקבלה|נתקבל|לימד|לימדה|הוציא לאור|פרסם|סיים|סיימה|חזר|חזרה|שב|שבה|הצטרף|הצטרפה|עזב|עזבה|הגיע|הגיעה|ירש|מילא את מקום|מילא את מקומו|ברח|ברחה|נמלט|נמלטה|הבריח את|עבד|עבדה|ניהל|ניהלה|בנה|השיק|השיקה|חיבר|כתב|ערך|השתתף|ביקר|ביקרה|נפגש|פרש|התגורר|התגוררה|גר|חי|הוזמן|הוכתר|חנך|רכש|קנה|פעל|פעלה|הדפיס|הלחין|הופיע|הופקד|הועבר|הועמד|הוצב|יזם|ארגן|קבע|נקרא|נענה|זכה ל[א-ת]+|זכתה ל[א-ת]+|הרבי שלח|הרבי מינה|הרבי הורה|הרבי סידר|הרבי בירך|סידר'.split('|')
OKH=re.compile(r"(?<![א-ת])(?:"+'|'.join(sorted(_V,key=len,reverse=True))+r")(?![א-ת\"'׳״])")
# (the verb is somebody else's: "his father left", "the yeshivah went into debt", "the book came out"; or a woman's in a man's article)
OTHER=re.compile(r"^(?:יצא לאור|יצאה לאור|נקראה? (?:ה|על)|זכה הספר|הגיעה? (?:מכתב|הוראה|מענה|ה)|נכנסה? (?:ה|לתוקף)|נוסדה?|\S+ (?:אביו|אמו|אימו|אחיו|אחותו|בנו|בתו|אשתו|רעייתו|חותנו|חמיו|סבו|זקנו|זקינו|בעלה|אביה|אמה|אימה|אחיה|אחותה|בנה|בתה|חותנה|הוריו|הוריה|הרבי|הרב|ר'|רבי|הישיבה|הספר|המשפחה|הקהילה|המכון|הארגון|העיתון|הבניין|בית הספר|השלטונות|הנאצים|הגרמנים|אדמו\"ר|כ\"ק|הממשלה|העיר|המוסד|הקו|הגיליון|הקובץ|המחתרת|הצבא)(?![א-ת])(?! (?:ל|ש?ב)))")
MALE_=re.compile(r"^(?:נישאה|התחתנה|עברה|עלתה|היגרה|התיישבה|השתקעה|מונתה|התמנתה|נבחרה|נשלחה|יצאה|נסעה|ייסדה|יסדה|הקימה|פתחה|נאסרה|קיבלה|החלה|התחילה|כיהנה|שימשה|היתה|למדה|נכנסה|התקבלה|לימדה|סיימה|חזרה|שבה|הצטרפה|עזבה|הגיעה|ברחה|נמלטה|עבדה|ניהלה|השיקה|ביקרה|התגוררה|פעלה|זכתה)(?![א-ת])")
def lab_h(m):
    y=year(m['y'])
    if not y or not 5400<=y<=5790: return None
    y2=year(m['y2']) if m['y2'] else None; g=lambda k:gem(k%1000)
    if y2: return (y,f'{g(y)}–{g(y2)}') if y<y2<=y+60 else None
    md=re.sub(r'(?:^|\s)ב?שנת\s*$','',m['md'].strip(' ,')).strip(' ,'); md=re.sub(r'ב(?='+HM+')','',md); md=re.sub(r'^ב(?=ראש|ר"ח|פורים|חנוכה|פסח|סוכות|שבועות)','',md); mid=m['mid'] or ''
    if re.search('שנות',mid) and not md: return None
    s=' '.join(filter(None,[fin_h(md),g(y)])); w=m['w'].strip()
    return y,{'החל מ':'מ־','מאז':'מ־','עד':'עד ','לפני':'לפני ','אחרי':'אחרי ','לאחר':'אחרי ','סביב':'בערך ','בסביבות':'בערך ','בערך':'בערך ','לקראת':''}.get(w,'')+s
# ---------- his life by the years, out of the Hebrew article: only the kinds of thing below, each in words set here once (no sentence of the
# article is told); what isn't one of these, or names a place or a mosad that isn't known by its name in both languages, is left out
from say import arg_h,parse_he,say as told,town,mosad,INSTHQ,TOWNH,hq,bh,norm_e,INST,LEADH
CLAUSE=re.compile(r"\s+ו(?=(?:"+'|'.join(sorted((v for v in _V if '[' not in v),key=len,reverse=True))+r")(?![א-ת\"'׳״]))")
NUM={'שנה':1,'שנתיים':2,'שלוש':3,'שלש':3,'ארבע':4,'חמש':5,'שש':6,'שבע':7,'שמונה':8,'שמונֶה':8,'תשע':9,'עשר':10,'חמש עשרה':15,'עשרים':20,'עשרים וחמש':25,'שמונה עשרה':18,'שתים עשרה':12,'שלוש עשרה':13}
FILL=r"(?:(?:על ידי|ע\"י) (?:כ\"ק )?(?:ה?רבי|אדמו\"ר)(?: [א-ת]{1,3}\"[א-ת]| הקודם)?(?: שליט\"א)? ?|(?:על ידי|ע\"י) (?:הרב|ר'|מזכירו|מזכיר הרבי) [א-ת'\"]+(?: [א-ת'\"]+){0,3} (?=ל|כ)|רשמית |באופן רשמי |גם |שוב |לראשונה |בפועל |ביחד עם \S+ |יחד עם \S+ |במקום (?:אביו|חותנו|חמיו) |עם (?:משפחתו|רעייתו|אשתו) |לתפקיד |בתפקיד |להיות |לכהן |לשמש |לעבוד |לפעול |לעמוד |לעסוק |כאחד )*"
from say import THE
from say import THEN,AREA,fam
the=lambda e:'the '+e if e.split(', ')[0] in THE or THEN.search(e) and not re.match(r'(?:the|Tomchei|Beis|Yeshiva|Cheder|Machon|Chabad)\b',e,re.I) else e
YES_=('i','n'); GENP=re.compile(r"^(?:הרבי|הישיבה|המקום|העיר)$")
def named(s,i,kinds,pre='בל'):
    """the first thing of these kinds named from i on (within a few words), with its letter before it"""
    for m in list(re.finditer(r"(?:^|(?<=\s))(?=\S)",s[i:i+75]))[:7]:
        j=i+m.start(); w=s[j:j+1]
        if re.match(r'(?:ש|אשר |כאשר |לאחר |אחרי |לפני |כדי )',s[j:]): return None,j
        if w not in pre and not re.match(r'ה?(?:ישיב|תומכי)',s[j:]): continue
        a,e=arg_h(s,j)
        if a and a.k in kinds and a.e and a.h: return a,e
        if a and a.k not in kinds and a.k in 'ty': return None,e
    return None,i
NOWHICH=re.compile(r"^(?:Learned in|Founded|On the staff of|On the hanhalah of|Taught in|Rav of|Mashpia in|Maggid shiur in|Gabbai of|Director of|Member of|Menahel ruchni of) (?:the )?(?:Beis (?:Ha)?Medrash|Kollel(?: Avreichim)?|Minyan|Chavrusa|Publishing|Machane Yisroel|Machne Israel|Tomchei Temimim|Beis Chayeinu|Yeshivas Chabad Lubavitch|Lubavitcher Yeshiva|HaMaor|Library|Cheder|Yeshiva|Chabad of .*|Beis Din Rabbonei Chabad|Haoros .*|Vaad HaKohol and .*)$")
WASIN=re.compile(r"^(?:Member of Beis Din Rabbonei Chabad|Founded Chabad of)")
def onename(e,h):
    """a branch of Tomchei Temimim: "Tomchei Temimim Kremenchug", but "Tomchei Temimim in Russia"; None where it doesn't say which"""
    if NOWHICH.match(e) and not WASIN.match(e): return None
    return fam(e,h)
def pl2(a,p='ב'): return bh(a.h,p)
OPENS=[(re.compile(r"(?:את )?(?:ה)?"+x+r"(?: ה?ראשו(?:ן|נה))?(?: (?:ה?חב\"די(?:ת)?|חב\"ד|של חב\"ד|ליובאוויטש|לילדים|לבנות|לבנים|חדשה?|יהודית?|יהודי|קטנה|גדולה))*(?= )"),e,h) for x,e,h in ((r'בית[ -]?ה?חב"ד|בית חב"ד','a Chabad house','בית חב״ד'),(r'סניף (?:ה?ישיבה|של ישיבת) ?\S*|ישיבת תומכי תמימים|ישיבת חב"ד|ישיבה|ישיבת','a yeshiva','ישיבה'),(r'בית[ -]?ה?כנסת|בית[ -]?ה?מדרש','a shul','בית כנסת'),(r'תלמוד[ -]ה?תורה|ת"ת|חיידר|חדר','a cheder','תלמוד תורה'),(r'כולל(?: אברכים)?','a kollel','כולל'),(r'מקוו?ה(?: טהרה)?|מקווה טהרה','a mikveh','מקווה'),(r'גן(?: ה?ילדים)?|גני ילדים|מעון(?: יום)?|פעוטון','a gan','גן ילדים'),(r'בית[ -]?ה?ספר','a school','בית ספר'),(r'(?:מחנה|קעמפ)(?: ה?קיץ| גן ישראל)?','a camp','מחנה קיץ'),(r'קהילה|קהילת חב"ד','a Chabad kehillah','קהילת חב״ד'),(r'בית[ -]?ה?דפוס','a print shop','בית דפוס'),(r'סמינר|מדרשה|מדרשיה','a seminary','סמינר'),(r'מסעדה(?: כשרה)?','a kosher restaurant','מסעדה כשרה'))]
def kinds(z,fem,man):
    """one clause, from its verb on -> [English, Hebrew, the one he married (or None)] or None"""
    q=z.replace('״','"').replace('׳',"'").replace('־','-'); f=lambda m,w:w if fem else m
    # married
    if re.match(r"(?:נישא(?:ה)?(?! (?:ה?נאום|דברים))|התחתנ?(?:ן|ה)|נשא (?:לאישה|לאשה|את(?! (?:ה?נאום|ה?נאומו|דבר\S*|ה?משא|ה?עול|ה?תפקיד|ה?משרה|מדבר)))|בא(?:ה)? בברית ה?נישואי|נערכה? חתונת)",q) and not re.search(r'בשנית|בשניה|בשנייה|בזיווג שני|זיווג שני',q):
        s=[j for j in P[man].get('s') or [] if P[j]['n'][0] or P[j]['n'][1]]
        if len(s)>1:   # (more than one: whichever he names)
            t=[j for j in s if (P[j]['n'][1] or '').split(' ')[0] and re.search(r"(?<![א-ת])"+re.escape(P[j]['n'][1].split(' ')[0]),z)]; s=t if len(t)==1 else []
            if not s: return None
        return ['Married',f('נישא','נישאה'),s[0] if len(s)==1 else None]
    # Kvutzah; one of the talmidim hashluchim; learned
    if re.match(r"(?:נסע|נסעה|למד|יצא|הגיע|שהה|נכנס|עבר|טס|נשלח|החל ללמוד|המשיך|עשה|היה ב|חזר|שב|הצטרף|זכה)(?![א-ת])",q) and re.search(r"(?<![א-ת])(?:שנת ה|במסגרת ה|לשנת ה|בשנת ה|ל|ב|ה)['\"]?קבוצה['\"]?(?![א-ת])(?! (?:ה?(?:ראשונה|שני|שלישית|של|נוספ|שנשלח|גדולה)))",q) and re.search(r"770|ללמוד|למד|נסע|יצא|שנת|חצר|לרבי|ניו יורק|לימוד",q): return ['Kvutzah at 770','קבוצה ב־770',None]
    if re.search(r"תלמיד(?:ים)?[ -]ה?שלוח|תמימי?ם?[ -]ה?שלי?ח|בחורי?ם?[ -]ה?שלי?ח|(?:בשליחות|לשליחות|כשליח|שליח)(?: הרבי| חינוכי\S*)?(?: ללמוד)? [בל]?(?:ישיב|תומכי)",q):
        a,_=named(q,0,('i','t'))
        if a and a.e!='770': return ['Talmid hashliach in '+a.e,'מהתלמידים השלוחים '+pl2(a),None]
        return None
    m=re.match(r"(?:(?:נסע|נסעה|עבר|עברה|החל|החלה|התחיל|התחילה|נשלח|נשלחה|המשיך|המשיכה|הגיע|הגיעה|יצא|יצאה|נכנס|נכנסה|התקבל|התקבלה|נתקבל|חזר|חזרה|הצטרף|שב|הלך|היה|הייתה) )?(?:ללמוד|את לימודיו|את לימודיה|לימודיו|למד|למדה|כתלמיד|תלמיד|התחנך|התחנכה)(?![א-ת])",q) or re.match(r"(?:נכנס|נכנסה|התקבל|התקבלה|נתקבל|עבר|עברה|הצטרף|נשלח|נסע|חזר|הגיע)(?: כתלמיד)?(?= (?:ל|אל )ה?(?:ישיב|תומכי|מתיבתא|תלמוד תורה|חיידר))",q)
    if m and not re.search(r"^.{0,40}(?:ללמד|לימד|כר\"מ|כמשפיע|כמשגיח|כמגיד|להורות)",q):
        a,_=named(q,m.end(),('i','n'))
        if a and a.e!='Tomchei Temimim': return ['Learned '+('at ' if a.e=='770' else 'in ')+a.e,f('למד ','למדה ')+pl2(a),None]
        return None
    m=re.match(r"(?:(?:נכנס|החל|החלה|עבר|התחיל|התחילה|נשלח) )?(?:ללמד|לימד|לימדה)(?![א-ת])",q)
    if m:
        a,_=named(q,m.end(),('i','n')); return ['Taught '+('at ' if a.e=='770' else 'in ')+a.e,f('לימד ','לימדה ')+pl2(a),None] if a and a.e!='Tomchei Temimim' else None
    m=re.match(r"הצטרפ?(?:ף|ה) ל(צוות|סגל|הנהלת|הנהלה|חבר ה?הנהלה)(?: ה?(?:הוראה|מורים|חינוכי|הנהלה|רוחנית|ניהולי|ר\"מים))* (?:של )?",q)
    if m:
        a,_=arg_h(q,m.end()); return [('On the hanhalah of ' if 'הנהל' in m[1] else 'On the staff of ')+a.e,('בהנהלת ' if 'הנהל' in m[1] else 'בצוות ')+a.h,None] if a and a.k in 'in' and a.e and a.h and a.e!='Tomchei Temimim' else None
    # semicha
    if re.match(r"(?:הוסמך|נסמך|קיבל (?:סמיכה|הסמכה|היתר הוראה|סמיכת חכמים|תעודת סמיכה|את הסמיכה|סמיכות))",q) and not re.search(r"^.{0,30}(?:שוחט|שחיטה|שו\"ב|סופר|מוהל|רוקח|רופא|תואר)",q): return ['Semicha','סמיכה לרבנות',None]
    # Eretz Yisroel; out of Russia
    if re.match(r"(?:עלה|עלתה|היגר|היגרה|הגיע|הגיעה|עבר|עברה)(?: עם \S+| יחד עם \S+| לבדו)* (?:ל|אל )?(?:ארצה|ארץ ישראל|ארץ הקודש|ארה\"ק|ישראל|מדינת ישראל)(?! (?:ל?ביקור|לביקור|כדי|לתקופה|לכמה))",q): return ['Came to Eretz Yisroel',f('עלה','עלתה')+' לארץ הקודש',None]
    if re.search(r"(?<!ארץ )(?:יציאת רוסי[הא]|הבריחה הגדולה)",q[:80]) and re.match(r"(?:יצא|יצאה|הצטרף|הצטרפה|ברח|ברחה|עזב|עזבה|נמלט|היה|עבר|זכה)",q): return ['Left Russia',f('יצא','יצאה')+' מרוסיה',None]
    if re.match(r"(?:יצא|יצאה|עזב|עזבה|ברח|ברחה|נמלט|נמלטה|הצליח לצאת|זכה לצאת|הגיע)(?: עם \S+| יחד עם \S+)* (?:את |מ|מתוך )?(?:ברית המועצות|ברה\"מ|רוסיה|בריה\"מ)(?! ל?(?:ביקור|שליחות))",q): return ['Left Russia',f('יצא','יצאה')+' מרוסיה',None]
    # arrested, released, sent away
    if re.match(r"(?:נאסר|נאסרה|נעצר|נעצרה|נכלא|נכלאה|נתפס)(?![א-ת])",q):
        a,_=named(q,5,('t',),'ב'); return ['Arrested'+(' in '+the(a.e) if a else ''),f('נאסר','נאסרה')+(' '+pl2(a) if a else ''),None]
    if re.match(r"(?:שוחרר|שוחררה|השתחרר|השתחררה)(?![א-ת])",q) and not re.search(r"צבא|צה\"ל|בית חולים|בית הרפואה|שירות",q): return ['Released',f('שוחרר','שוחררה'),None]
    m=re.match(r"(?:נידון|נדון|נשפט|נגזרו? עלי[וה])(?: ל| )?(?:מאסר (?:של )?|תקופה של |עונש של )?(\d+|[א-ת]+(?: עשרה| וחמש)?) שנ",q)
    if m:
        k=int(m[1]) if m[1].isdigit() else NUM.get(m[1].lstrip('ל')) or NUM.get(m[1]); return [f'Sentenced to {k} years',f('נידון','נידונה')+f' ל־{k} שנה' if k>10 else f('נידון','נידונה')+f' ל־{k} שנים',None] if k and k>2 else None
    if re.match(r"(?:הוגלה|הוגלתה|נשלח(?:ה)? ל(?:גלות|סיביר|מחנה|מחנות|הגלי?ה))",q):
        a,_=named(q,4,('t',),'ל'); return ['Exiled'+(' to '+the(a.e) if a else ''),f('הוגלה','הוגלתה')+(' '+pl2(a,'ל') if a else ''),None]
    # army
    m=re.match(r"(?:גויס|גוייס|התגייס|נלקח|שירת|שרת)(?![א-ת]).{0,20}?(צה\"ל|(?:ל|ב)?צבא(?: ה?(?:אדום|רוסי|סובייטי|הצאר))?)",q)
    if m:
        red=re.search('אדום|סובייטי',m[1]); idf=re.search('צה"ל',m[1]); rus=re.search('רוסי|הצאר',m[1])
        if red: return ['Drafted into the Red Army','גויס לצבא האדום',None]
        if idf: return ['Drafted into the IDF','התגייס לצה״ל',None]
        if rus: return ['Drafted into the Russian army','גויס לצבא הרוסי',None]
        return None
    # the Rebbe
    if re.match(r"(?:נכנס|נכנסה|זכה|זכתה|התקבל|התקבלה|היה|הייתה|קיבל)(?![א-ת]).{0,25}?יחידות",q): return ['First yechidus','יחידות ראשונה',None] if re.search(r'ראשונה',q[:70]) else ['Yechidus','יחידות',None]
    if re.match(r"(?:נסע|נסעה|הגיע|הגיעה|ביקר|ביקרה|טס|זכה|בא|באה)(?![א-ת]).{0,40}?(?:לרבי|אל הרבי|אצל הרבי|לחצרות קדש|לחצר הרבי|לחצרות)",q) and re.search(r'לראשונה|בפעם הראשונה|פעם ראשונה',q[:90]) and not re.search(r'הריי"צ|הרש"ב|הקודם',q[:90]): return ['First came to the Rebbe','לראשונה אצל הרבי',None]
    # on shlichus
    if re.match(r"(?:יצא(?:ה)?|נשלח(?:ה)?|נסע(?:ה)?|עבר(?:ה)?|הגיע(?:ה)?|הצטרפ?(?:ף|ה)|מונ(?:ה|תה)|התמנ(?:ה|תה)|נתמנה|החל(?:ה)?|התחיל(?:ה)?|הוצב)(?![א-ת])",q) and re.search(r"(?<![א-ת])(?:ל|ב|כ|ה|של|את )?(?:שליחות|שליחותו|שליחותם|שליחותה|שליח|שליחה|שלוחת|שלוחי|שלוחים|שליחו|שליחתו)(?![א-ת])",q[:80]) and not re.search(r"שליחות (?:מיוחדת|חד|קצרה|לתקופה|זמנית|של המוסד)|לשבועיים|לחודש|לביקור|לתקופת|לחודשיים|לכמה|ראשי(?:ת)? (?:של|ב)",q[:90]):
        a,_=named(q,3,('t',))
        if a and a.e not in('770',): return ['Went on shlichus to '+the(a.e),f('יצא','יצאה')+' לשליחות '+pl2(a),None]
        return None
    m=re.match(r"נשלח(?:ה)? (?:ב(?:הוראת|שליחות) |ע\"י |על ידי )(?:כ\"ק )?(?:(אדמו\"ר (?:ה?ריי\"צ|ה?מהוריי\"צ)|הרבי ה?(?:ריי\"צ|קודם))|(אדמו\"ר ה?(?:מהו?ר)?רש\"ב|אדמו\"ר הרש\"ב|הרבי הרש\"ב)|(אדמו\"ר(?! [א-ת]*[הז])|הרבי(?! [א-ת]{1,4}\"[א-ת]))) ",q)
    if m:
        a,_=named(q,m.end()-1,('t','i'),'ל'); w=('the Frierdiker Rebbe','אדמו״ר הריי״צ') if m[1] else ('the Rebbe Rashab','אדמו״ר הרש״ב') if m[2] else ('the Rebbe','הרבי')
        return ['Sent by '+w[0]+' to '+the(a.e),f('נשלח','נשלחה')+' על ידי '+w[1]+' '+pl2(a,'ל'),None] if a and a.e not in('770','Tomchei Temimim','United States') else None
    # what he was made, or was
    m=re.match(r"(?:מונה|מונתה|התמנה|התמנתה|נתמנה|נתמנתה|נבחר|נבחרה|הוכתר|נתקבל|התקבל|התקבלה|כיהן|כיהנה|שימש|שימשה|היה|היתה|הייתה|עבד|עבדה|החל|החלה|התחיל|התחילה|הצטרף|חזר|הפך|נעשה)(?![א-ת]) "+FILL,q)
    if m and m.end()<len(q):
        r=q[m.end():]; r=re.sub(r"^(?:ל|כ)(?=[א-ת][א-ת\"])",'',r) if not re.match(r"(?:כתב|לשכת)",r) else r; v=q[:m.end()].split(' ')[0]
        R,_=parse_he(r[:110]); j=r.find(' ')
        if R and R[0].a and not getattr(R[0],'cut',0) or R and R[0].a and R[0].a[-1].k!='t':
            R=R[0]; R.a=[a for a in R.a if a.e and a.h and a.k!='y'][:2]
            if any(a.k in 'tinu' for a in R.a) and R.r!=['shliach'] and parse_start(r,R):
                e,h=told(R,1 if fem else 0)
                if e and h: return [e,h,None]
        if R and isinstance(R,list): R=R[0]
        if not isinstance(R,list) and R.r==['shliach'] and [a for a in R.a if a.k=='t'] and parse_start(r,R):
            a=[a for a in R.a if a.k=='t'][0]; return ['Shliach in '+the(a.e),f('שליח ','שליחה ')+pl2(a),None]
        return None
    # founded, opened
    m=re.match(r"(?:ייסד|יסד|ייסדה|יסדה|הקים|הקימה|פתח|פתחה|היה ממייסדי|היה ממקימי|היה בין מייסדי|היה בין מקימי|השיק|השיקה)(?![א-ת]) (?:(?:יחד |ביחד )?עם [^,.]{3,70}?,? (?=את )|עם \S+ |יחד עם \S+ (?:\S+ )?|במקום |שם |בעיר )?",q)
    if m:
        r=q[m.end():]; o=re.match(r'(?:את )?',r).end(); a,e=arg_h(r,o)
        for x,en,he in OPENS:
            k=x.match(r)
            if k:
                t,_=named(r,k.end(),('t',),'ב')
                if t: return ['Opened '+en+' in '+the(t.e),f('פתח ','פתחה ')+he+' '+pl2(t),None]
                break
        if a and a.k in YES_ and a.e and a.h and a.e!='770': return ['Founded '+the(a.e),f('ייסד את ','ייסדה את ')+a.h,None]
        return None
    # moved
    m=re.match(r"(?:עבר|עברה|השתקע|השתקעה|התיישב|התיישבה|קבע את (?:מגוריו|מושבו|דירתו)|היגר|היגרה|חזר|חזרה|שב|שבה|התגורר|התגוררה|גר|גרה|ברח|ברחה|נמלט|נמלטה|הגיע|הגיעה|נסע|נסעה|ירד)(?![א-ת])(?: (?:עם|יחד עם|ביחד עם) (?:משפחתו|אביו|הוריו|אשתו|רעייתו|בני משפחתו|אמו|אחיו|משפחתה|בעלה|הוריה))?(?: (?:להתגורר|לגור|לדור|למקום מגוריו|ולהתגורר|להשתקע))?(?= )",q)
    if m:
        a,e=named(q,m.end(),('t',)); v=m[0].split(' ')[0]; live=re.search(r'להתגורר|לגור|לדור|להשתקע',m[0])
        if not a or a.e=='770' or len(q[m.end():e].split())>5: return None
        r=q[e:]
        if re.search(r'ראשונה',q[:e+25]) and v in('הגיע','הגיעה','נסע','נסעה','עבר','עברה'): return None
        if v in('נסע','נסעה','הגיע','הגיעה') and not live and (not re.match(r"\s*(?:$|[,.;]|עם משפחתו|יחד עם משפחתו)",r) or v.startswith('נסע')): return None
        if re.match(r"\s*(?:ל|על מנת ל|כדי ל)(?:ביקור|תקופה|חודש|כמה|שבוע|חתונ|טיפול|ניתוח|בקר|פגוש|השתתף|תשרי|חגי)",r): return None
        if a.e in('Eretz Yisroel',): return ['Came to Eretz Yisroel',f('עלה','עלתה')+' לארץ הקודש',None] if v not in('חזר','חזרה','שב','שבה') else ['Returned to Eretz Yisroel',f('חזר','חזרה')+' לארץ הקודש',None]
        if v in('חזר','חזרה','שב','שבה'): return ['Returned to '+the(a.e),f('חזר ','חזרה ')+pl2(a,'ל'),None]
        if v in('ברח','ברחה','נמלט','נמלטה'): return ['Fled to '+the(a.e),f('ברח ','ברחה ')+pl2(a,'ל'),None] if re.search(r' (?:ל|אל )',q[:e]) else None
        if v in('התגורר','התגוררה','גר','גרה'): return ['Lived in '+the(a.e),f('התגורר ','התגוררה ')+pl2(a),None]
        return ['Moved to '+the(a.e),f('עבר ','עברה ')+pl2(a,'ל'),None]
    return None
def parse_start(r,R):
    """the role stands right at the head of the words (not one further on, in another clause)"""
    from say import RXH
    m=RXH.match(re.sub(r'^(?:אחד |אחת |גם |ה)*(?:מ(?=[א-ת]{4}))?','',r)) or RXH.match(r); return bool(m) and m.lastgroup in R.r
def alive(man,y,k):
    """the year is one of his own years: a wedding not under thirteen, nothing before he was born or after he passed away"""
    b,d=P[man].get('b') or 0,P[man].get('d') or 0
    return not(b>3000 and y<b+(12 if k=='Married' else 0 if re.match(r'Came|Moved|Left|Fled|Went|Lived|Returned',k) else 3) or d>3000 and y>d)
RANK={'Married':9,'Went on':9,'Shliach':8,'Rav':8,'Founded':7,'Came to':8,'Left Russia':8,'Arrested':7,'Released':6,'Exiled':6,'Kvutzah':7,'Sentenced':6,'Opened':6,'Rosh':8,'Mashpia':7,'Moved':5,'Learned':5,'Semicha':5,'First':5,'Talmid':5,'Yechidus':1,'Lived':2,'Returned':3}
def life(a):
    p=HPATH.get(a)
    if not p: return []
    man=BY[a]; fem=bool(P[man].get('x')); t=open(CH+p,encoding='utf8').read(); nm=re.search(r"'''([^'\n]+)'''",t); own='|'.join(sorted({re.escape(w) for w in re.findall(r"[א-ת][א-ת\"'-]+",(nm[1] if nm else '')+' '+bare(a))},key=len,reverse=True)) or 'xxxx'
    SUB=re.compile(r"^(?:(?:הוא|היא)\s+|(?:הרב|רבי|ר'|הר\"ר|מרת|הרבנית|ד\"ר)?\s*(?:(?:"+own+r")\s+)+)(?=[א-ת])")
    # (a mosad or a town linked under another name: by its own)
    def lk(m):
        x=bare(m[1]); w=m[2] or x
        return w if hq(w) in INSTHQ or hq(w) in TOWNH else x if hq(x) in INSTHQ or hq(x) in TOWNH else w
    OWNV=re.compile(r"^([א-ת]+) (?:(?:הרב|ר'|רבי|הר\"ר) )?(?:(?:"+own+r")(?: |$))+")
    body=flat(cut(t,HNO)); body=re.sub(r"^.*?'''.*$",'',body,count=1,flags=re.M); out=[]
    for para in body.split('\n'):
        para=LK.sub(lk,para); para=re.sub(r"(?:ל|ב|ש?ב)?(?:ה?ישיבת |ה?ישיבה )?תומכי תמימים(?: ה?מרכזית| המרכזי)?(?:,| -| –)?(?: ש?(?:ב|ל)חצר(?:ו של)? הרבי| ש?בחצרות קדשנו)?(?: -| –)? (?:ש?ב[-־ ]?|- ?)?770",' ב־770',para); para=re.sub(r"(?:ה?ישיבת |ה?ישיבה )תומכי תמימים ה?מרכזית(?: ש?(?:ב|ל)חצר(?:ו של)? הרבי| ש?בחצרות קדשנו)?",'770',para); para=re.sub(r"'''?|<[^>]+>|\[https?://\S+ ([^\]]*)\]",lambda m:m[1] or '',para).replace('&nbsp;',' ').replace('—',' – ')
        para=re.sub(r"\s\([^()]*\b(?:1[5-9]|20)\d\d[^()]*\)",'',para); para=re.sub(r'\s+',' ',para)
        for s in re.split(r'(?<=[א-ת"\')])[.!?]\s+(?=[א-ת"\'])',para):
            for c in re.split(r"(?:,\s+|;\s+|\s+(?=ו))(?=ו?(?:(?:ב|מ)(?:שנת|קיץ|חורף|חודש|סוף|תחילת|שנים)|לקראת(?: שנת)?)\s+(?:[א-ת'\"]+\s+){0,2}?"+HY+")",s):
                m=DH.search(c)
                if not m or BADH.search(c): continue
                l=lab_h(m); d=lab_en(m)
                if not l or not d: continue
                pre=c[:m.start()].rstrip(' ,'); post=c[m.end():].lstrip(' ,')
                if re.search(r"(?<![א-ת])(?:(?:ש?ילי?ד(?:ת|י|ות)?|ש?נולדה?|ש?נפטרה?)(?: [א-ת'\"״]+){0,2}|ל?פטירת\S*(?: [א-ת'\"״]+){0,5})[\s(,]*$",pre): continue   # (whose year of birth or passing it is)
                at0=not pre; z=(pre+' \x01 '+post).strip() if pre else post   # (\x01: where the year stood)
                z=re.sub(r'\s+([,.;])',r'\1',z).strip(' ,;.'); k=SUB.match(z); z=z[k.end():] if k else z
                z=re.sub(r'^ו(?=(?:התמנה|מונה|עבר|נסע|נישא|התחתן|החל|היה|הקים|ייסד|למד|שימש|כיהן|נשלח|יצא|עלה)(?![א-ת]))','',z); q=OKH.search(z)
                if not q or q.start()>70: continue
                if q.start():
                    b=z[:q.start()].strip(' ,')
                    if re.match(r"(?:אביו|אמו|אימו|אחיו|בנו|בתו|אשתו|רעייתו|הוריו|הוריה|חמיו|חותנו|סבו|סבתו|זקנו|זקינו|אבי|אם|אחי|חתנו|חתן|נכדו|נכדתו|כלתו|בנם|בתם|אביה|אמה|אימה|בעלה|אחותו|אחותה|אחיה|גיסו|גיסתו|דודו|דודתו|משפחתו|הם |שני|כל|חסידי|ר'|רבי|הרב|מר |מרת)(?![א-ת])",b) or re.search(r"(?<![א-ת])(?:אשר|לא|כי|ש[א-ת]{0,2})$",b): continue
                    if re.search(r'''(?<![א-ת])(?:ה?רבי|אדמו"ר [א-ת"]+|הרש"ב|הריי"צ|הצמח צדק)$''',b): continue
                    z=z[q.start():]
                if OTHER.match(z): continue
                if not re.match(r'(?:עברה|עלתה) המשפחה',z) and bool(MALE_.match(z))!=fem and (fem or MALE_.match(z)): continue
                CC=CLAUSE.split(z); mk=0 if at0 else next((i for i,q in enumerate(CC) if '\x01' in q),0); CC=[re.sub(r'\s+',' ',q.replace('\x01',' ')).strip() for q in CC]
                for n,w in enumerate(CC[:3]):
                    if n and (OTHER.match(w) or bool(MALE_.match(w))!=fem and (fem or MALE_.match(w))): break
                    r=kinds(OWNV.sub(r'\1 ',w.strip(' ,')).strip(),fem,man)
                    if r and r[0]=='Married' and pre and re.search(r"(?:נישא|התחתן|התחתנה|נשא (?:לאישה|לאשה|את))(?![א-ת]).*(?<![א-ת])(?:אשר (?:היה|היתה|הייתה|הרבי|שימש|כיהן|נשלח|נבחר)|אחד מ\S*|מ(?:חברי|ראשי|קבוצת|גדולי|חסידי)|ש(?:היה|היתה|הייתה|הרבי|עסק\S*|שימש|כיהן|נשלח|נבחר|פעל|למד|הגיע|עלה|ייסד|נולד\S*|נפטר\S*))(?![א-ת])",pre): continue   # (what's told of her father)
                    if r and not alive(man,l[0],r[0]): continue
                    if r and n<mk and not(n==mk-1 and re.match('Left Russia|First came to the Rebbe|Came to Eretz',r[0]) and re.match('הגיע|התיישב|השתקע|התקבל|עלה|עלתה',CC[mk]) and 'עד ש' not in w): continue   # (told before the year is: it was earlier)
                    k=r and r[0] and r[1] and onename(r[0],r[1])
                    if k: out.append([l[0],d,l[1],*k,r[2]])
    # (each thing once: the first time it's told; in the order of the years)
    seen=set(); o=[]
    for z in sorted(enumerate(out),key=lambda q:(q[1][0],q[0])):
        z=z[1]; k=z[3] if not z[3].startswith(('Yechidus','Arrested','Released')) else z[3]+str(z[0])
        if k in seen: continue
        seen.add(k); o.append(z)
    if len(o)>16: keep=sorted(range(len(o)),key=lambda i:(-next((v for k,v in RANK.items() if o[i][3].startswith(k)),6),i))[:16]; o=[z for i,z in enumerate(o) if i in keep]
    return [[z[1],z[2],z[3],z[4]]+([z[5]] if z[5] is not None else []) for z in o]
HMON_E={'תשרי':'Tishrei','חשוון':'Cheshvan','כסלו':'Kislev','טבת':'Teves','שבט':'Shevat','אדר':'Adar','ניסן':'Nissan','אייר':'Iyar','סיוון':'Sivan','תמוז':'Tammuz','מנחם אב':'Menachem Av','אב':'Menachem Av','אלול':'Elul'}
def lab_en(m):
    """the same date in English"""
    y=year(m['y'])
    if not y or not 5400<=y<=5790: return None
    y2=year(m['y2']) if m['y2'] else None
    if y2: return f'{y}–{y2}' if y<y2<=y+60 else None
    md=re.sub(r'(?:^|\s)ב?שנת\s*$','',m['md'].strip(' ,')).strip(' ,'); mid=m['mid'] or ''; w=m['w'].strip(); e=''
    if re.search('שנות',mid) and not md: return None
    k=re.search(r'('+HM+r")(?:\s+(א'|ב'|ראשון|שני))?",md)
    if k:
        mo=HMON_E.get(HMN.get(k[1],''),''); mo+={"א'":' I','ראשון':' I',"ב'":' II','שני':' II'}.get(k[2],'') if k[2] else ''; d=md[:k.start()].strip(' ,'); d=re.sub(r'^ב|(?:ל?חודש|ב)$','',d).strip()
        if re.match(r"(?:ראש חודש|ר\"ח)",d): e='Rosh Chodesh '+mo
        else:
            n=numof(re.sub(r'[^א-ת]','',d)) if d and re.fullmatch(r"[א-ל]?[א-ט]?['\"״׳]?[א-ט]?['׳]?",d) else 0; e=(f'{n} ' if 0<n<31 else '')+mo
    elif md:
        for h,x in (('שושן פורים','Shushan Purim'),('פורים','Purim'),('חנוכה','Chanukah'),('פסח','Pesach'),('סוכות','Sukkos'),('שבועות','Shavuos'),('שמחת תורה','Simchas Torah'),('ל"ג בעומר','Lag BaOmer')):
            if h in md: e=x; break
    pre={'החל מ':'From ','מאז':'From ','עד':'Until ','לפני':'Before ','אחרי':'After ','לאחר':'After ','סביב':'About ','בסביבות':'About ','בערך':'About '}.get(w,'')
    return pre+(e+' ' if e else '')+str(y)
# ---------- the categories
CATE=collections.defaultdict(list)
for r in csv.reader(open(CB+'categories.tsv',encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE):
    if len(r)>1: CATE[r[0]].append(r[1])
CHE={}
for f in os.listdir(CB+'categories'):
    m=re.search(r'\[\[he:קטגוריה:([^\]]+)\]\]',open(CB+'categories/'+f,encoding='utf8').read())
    if m: CHE[f[:-5]]=m[1].replace('_',' ').strip()
def cats(a): return CATE.get((B.get(a) or {}).get('en'),[])
ERA=['Alter Rebbe','Mitteler Rebbe','Tzemach Tzedek','Rebbe Maharash','Rebbe Rashab','Rebbe Rayatz','Rebbe']
ERN=['The Alter Rebbe','The Mitteler Rebbe','The Tzemach Tzedek','The Rebbe Maharash','The Rebbe Rashab','The Frierdiker Rebbe','The Rebbe']; ERI=[next(i for i,p in enumerate(P) if p['n'][0]==n) for n in ERN]
LEFT={'Chassidim Who Left Russia in the Great Escape':['In the great escape, 5706–5707','בבריחה הגדולה, תש״ו–תש״ז']}
CRAFT={'Shochtim':['Shochet','שוחט'],'Mohalim':['Mohel','מוהל'],'Soferei STaM':['Sofer','סופר סת״ם'],'Chazzanim':['Chazzan','חזן'],'Dayanim':['Dayan','דיין'],'Baalei Menagnim':['Baal menagen','בעל מנגן'],'Baalei Tefillah':['Baal tefillah','בעל תפילה'],'Gabbaim':['Gabbai','גבאי'],'Composers':['Composer','מלחין'],'Chozrim':['Chozer','חוזר'],'Shadarim':['Shadar','שד״ר'],'Chevra Kadisha Members':['Chevra kadisha','חברא קדישא'],'Doctors':['Doctor','רופא'],'Musicians':['Musician','מוזיקאי'],'Artists':['Artist','צייר'],'Badchanim':['Badchan','בדחן']}
def nice(e,h): return [cap(fin_e(e)),fin_h(h)]
# (in a list by itself: the one way each is said; '' where it says nothing, a nameless talmud torah, or isn't a place he learned in or a body he was on)
ALONE={'the Mir Yeshiva':['Mir','ישיבת מיר'],'the Slabodka Yeshiva':['Slabodka','ישיבת סלובודקה'],'the Volozhin Yeshiva':['Volozhin','ישיבת וולוז׳ין'],'Chevron yeshiva':['Chevron','ישיבת חברון'],'the Petropolis Yeshiva':['Yeshiva Petropolis','ישיבת פטרופוליס'],'Tomchei Temimim Daas':['Yeshivas Daas Rechovot','ישיבת דעת רחובות'],'Tomchei Temimim Bedford':['Tomchei Temimim, Bedford and Dean','תומכי תמימים, בדפורד ודין'],
 'the Chabad School in Brosh':['Chabad school Brosh','בית ספר חב״ד ברוש'],'Chabad school in Brosh':['Chabad school Brosh','בית ספר חב״ד ברוש'],'the Vocational School Nachlas Har Chabad':['Beis Sefer LeMelacha Nachlas Har Chabad','בית הספר למלאכה נחלת הר חב״ד'],'the Bemachane Tzivos Hashem Newspaper':['BeMachane Tzivos Hashem','במחנה צבאות השם'],'the Chabad Yeshiva in Rechovot':['Tomchei Temimim Rechovot','תומכי תמימים רחובות'],'the Chabad Yeshiva of Detroit':['Yeshivas Chabad Detroit','ישיבת חב״ד דטרויט'],
 'the Talmud Torah in Lubavitch':['Talmud Torah, Lubavitch','תלמוד תורה, ליובאוויטש'],'Achei Temimim Rochester':['Achei Temimim Rochester','אחי תמימים רוצ׳סטר'],'Yeshivas Chabad Tzfas':['Yeshivas Chabad Tzfas','ישיבת חב״ד צפת'],'Yeshivas Chabad Haifa':['Yeshivas Chabad Haifa','ישיבת חב״ד חיפה'],'Yeshivas Chabad Nof HaGalil':['Yeshivas Chabad Nof HaGalil','ישיבת חב״ד נוף הגליל'],'Lubavitch Youth Organization':['Lubavitch Youth Organization','צעירי אגודת חב״ד בארצות הברית'],
 **{k:'' for k in ('Talmud Torah','Achei Temimim','Mitzvah tanks')}}
NOLEARN={'Tzemach Tzedek - Yerushalayim','Colel Chabad','Tzeirei HaShluchim','Tiferes Zekeinim Levi Yitzchok 770','Beis HaRam Nachlas Har Chabad'}
def facts(a):
    o={}; C=cats(a); learned=[]; at=[]; mem=[]
    for c in C:
        h=CHE.get(c,'')
        m=re.match(r'(?:Alumni|Graduates) of (.+)',c); k=re.match(r'(?:בוגרי|תלמידי|בוגרות)\s+(.+)',h)
        if m and not re.match(r'(?:Chassidic|Religious|Litvish|Lithuanian|Hesder|Non-|Other|Various|Yeshivos|Zionist|Chabad)',m[1]): learned.append([m[1],k[1] if k else '']); continue
        m=re.match(r'(?:Staff|Faculty) of (.+)',c); k=re.match(r'(?:צוות|סגל)\s+(.+)',h)
        if m: at.append([m[1],k[1] if k else '']); continue
        m=re.match(r'Members of (.+)',c); k=re.match(r'(?:חברי|חבר)\s+(.+)',h)
        if m and not re.search('Moshiach',c): mem.append([cap(re.sub('^the ','',m[1])),k[1] if k else '']); continue
        m=re.match(r'Kvutza (5\d\d\d)$',c)
        if m: o['kv']=int(m[1]); continue
        m=re.match(r'Chassidim Who Left Russia in the (5\d\d0)s$',c)
        if m: o['left']=[f'In the {m[1]}s','בשנות ה'+{5680:'פ״א',5690:'צדי״קים',5710:'יו״דים',5720:'כ״פים',5730:'למ״דים',5740:'מ״מים',5750:'נו״נים'}.get(int(m[1]),'')] if int(m[1])>5700 else o.get('left'); continue
        if c in LEFT: o['left']=LEFT[c]
        if c=='Descendants of the Alter Rebbe' or c.startswith('Patrilineal Descendants of the Alter'): o['desc']=ERI[0]
        if c=='People for Whom the Rebbe Was Mesader Kiddushin': o['mk']=ERI[6]
        if c=='Chassidim Arrested in the Soviet Union': o['jail']=['In the Soviet Union','בברית המועצות']
        if c=='Chabad Chassidim Who Served in the IDF': o['army']=['IDF','צה״ל']
        if c=='Chassidim Who Served in the Red Army': o['army']=['The Red Army','הצבא האדום']
        if c in CRAFT: o.setdefault('craft',[]).append(CRAFT[c])
    er=[i for i,z in enumerate(ERA) if f'Chassidim in the Era of the {z}' in C]
    if any(i<6 for i in er): o['era']=[ERI[i] for i in er]
    if not o.get('left'): o.pop('left',None)
    # the yeshivos linked where the article says he learned
    p=HPATH.get(a)
    if p:
        t=flat(cut(open(CH+p,encoding='utf8').read(),HNO))
        for s in re.split(r'\n|(?<=[א-ת"\')\]])\.\s',t):
            m=re.search(r'(?<![א-ת])ו?(?:למד|למדה|התחנך|התחנכה|ללמוד|לימודיו|נכנס ל\[\[ישיב|תלמיד ב)(?![א-ת])',s)
            if not m: continue
            for l in LK.finditer(s):
                h=res(l[1]) if re.match(r'\s*(?:ה?ישיב|תומכי|תורת אמת|אהלי תורה|אחי תמימים|חדר|תלמוד תורה|בית חנה|בית רבקה|מתיבתא|כולל )',l[1]) else None
                if not h or re.search('רשת|תורה חינוך|ישיבות|תומכי תמימים$',h): continue
                e=H2E.get(nq(h).replace('_',' ').strip()); learned.append([e or '',h])
        m=re.search(r"(?:הוסמך|סמיכה|הסמכה|סמיכתו|נסמך)(?![א-ת])[^.\n]{0,70}?(?:על ידי|ע\"י|מאת|אצל|מה|מ)\s*((?:(?:ה?רב|רבי|ר'|הגאון|הגה\"ח|הרה\"ג|הרבנים|ו?מהרב|ו?הרב|,|ו|מ)*\s*(?:הרב |ר' )?\[\[[^\]]+\]\][^\[\].\n]{0,14})+)",t)
        if m:
            w=[res(z[1]) for z in LK.finditer(m[1])]; w=[z for z in w if z and (z in BY or H2E.get(z)) and not re.search('ישיב|תומכי|כולל|בית דין|תש|מכון|רבנות',z)]
            if w: o['sem']=[BY[z] if z in BY else nice(bare(H2E[z]),bare(z)) for z in dict.fromkeys(w)]
    def tidy(l,no=()):
        q=[]
        for e,h in l:
            z=mosad(e,h); z=z and z[0] not in no and onename('Learned in '+z[0],z[1]); z=z and ALONE.get(z[0][11:],[z[0][11:],z[1]])
            if z and z not in q: q.append(z)
        return q
    for k in ('learned','at','mem'): o.pop(k,None)
    if learned: o['learned']=tidy(learned,NOLEARN)[:9]
    if at: o['at']=tidy(at)
    if mem: o['mem']=tidy(mem)
    return {k:v for k,v in o.items() if v}
# ---------- the pictures in his article, each with what's written under it
def md5path(f):
    import hashlib
    f=f.strip().replace(' ','_'); f=f[:1].upper()+f[1:]; d=hashlib.md5(f.encode()).hexdigest(); return f'{d[0]}/{d[:2]}/{f}'
def shots(t):
    """the pictures in a page: [file, what's written under it]"""
    o=[]
    for m in re.finditer(r'\[\[(?:קובץ|תמונה|File|Image):([^\]|\[]+?\.(?:jpe?g|png))\s*((?:\|(?:[^\[\]]|\[\[[^\]]*\]\])*)?)\]\]',t,re.I): o.append((m[1],m[2]))
    for g in re.findall(r'<gallery[^>]*>(.*?)</gallery>',t,re.S):
        for l in g.split('\n'):
            m=re.match(r'\s*(?:(?:קובץ|תמונה|File|Image):)?([^|]+?\.(?:jpe?g|png))\s*(?:\|(.*))?$',l,re.I)
            if m: o.append((m[1],'|'+(m[2] or '')))
    r=[]
    for f,c in o:
        x=[z.strip() for z in re.split(r'\|(?![^\[]*\]\])',c) if z.strip()]; x=[z for z in x if not re.match(r"(?:ממוזער|שמאל|ימין|מרכז|ללא|thumb|left|right|center|frame|\d+(?:x\d+)?\s*(?:px|פיקסלים)|x\d+|upright|זעיר|alt=)",z)]
        r.append([md5path(f),f,x[-1] if x else ''])
    return r
FACES=json.load(open(R+'data/family-photos.json'))
NOPIC=re.compile(r'לוגו|logo|סמליל|עיתון[ _]הגאולה',re.I)   # (the block for the paper read ^עיתון הגאולה 38, which never matched: the file has underscores)
# A Rebbe's page carries none of the hachrazah. That anash hold the Rebbe to be Moshiach is not the
# mishichistim - that is simply what Lubavitchers hold, and the Rebbe asking for Moshiach is the
# Rebbe's own inyan, so a photo of him urging it stays. What does not is the hachrazah itself, the
# yechi and the mlech hamoshiach in print, which is the needless declaration, not the belief.
REBBE_NO=re.compile(r'יחי[ _]אדוננו|מלך[ _]המשיח|חי[ _]וקיים|המשיח[ _]שליט',re.I)   # (their slogans, not the word Moshiach: the Rebbe asking for Moshiach is the Rebbe's own)
REBBEIM={q['a'] for q in P if q.get('r') and q.get('a')}   # (read off the tree: whoever held a nesius)
def pics(a):
    p=HPATH.get(a); e=(B.get(a) or {}).get('en'); q=EPATH.get(e)
    h=shots(open(CH+p,encoding='utf8').read()) if p else []; en={k:c for k,f,c in shots(open(CB+q,encoding='utf8').read()) if c} if q else {}
    b=B.get(a) or {}; bh,be=b.get('h') or {},b.get('e') or {}; mf=re.sub(r'^.*?:|\|.*$|\]\]','',str(bh.get('תמונה') or be.get('image') or '')).strip(); main=md5path(mf) if re.search(r'\.(?:jpe?g|png)$',mf,re.I) else ''
    # (the box's own picture first. The one his face on the tree is cut from isn't shown again when it's that one, or has nothing written under it)
    face=md5path(FACES[a][1]) if a in FACES and FACES[a][1:] else main if P[BY[a]].get('f') else ''
    r=[]; seen={face} if face and (face==main or not any(k==face and c for k,f,c in h)) else set()
    if main: h=[[main,mf,str(bh.get('תיאור') or '')]]+h; en.setdefault(main,str(be.get('caption') or ''))
    for k,f,c in h:
        if NOPIC.search(f+c+en.get(k,'')) or k in seen: continue
        if a in REBBEIM and REBBE_NO.search(f+c+en.get(k,'')): continue
        seen.add(k); z=fin_h(plain(c)); y=re.sub(r'(5[67]\d\d) \(\d{4}(?:-\d+)?\)',r'\1',fin_e(plain(en.get(k,''))))
        r.append([k,cap(y) if 3<len(y)<150 and not re.search('[א-ת]',y) else '',z if 3<len(z)<150 and not re.search(r'[{}]',z) else ''])
    return r
def one(a):
    o=facts(a); y=life(a)
    if y: o['y']=y
    g=pics(a)
    if g: o['g']=g
    return a,o
if __name__=='__main__':
    from multiprocessing import get_context
    k=[a for a in dict.fromkeys(ART) if not a.startswith('רבי מנחם מענדל שניאורסון')]
    with get_context('fork').Pool(min(4,os.cpu_count() or 1)) as pool: out={a:o for a,o in pool.imap(one,k,64) if o}
    json.dump(out,open(S+'bio.json','w'),ensure_ascii=False)
    c=collections.Counter(k for o in out.values() for k in o); w=collections.Counter(z[2].split(' ')[0] for o in out.values() for z in o.get('y') or [])
    print('bio',len(out),dict(c)); print('events',sum(w.values()),'for',c['y'],w.most_common(60))
