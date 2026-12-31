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
# ---------- English
ENO=re.compile(r'Family|References|External|Further|See Also|Works|Legacy|Commemorat|Books|Discograph|Descend|Students|Passing|Lineage|Titles|Niggun|Criticism|Edited|Songs|Writings|Teachings|Character|Murder|Attack',re.I)
MO='|'.join(m[0].replace(' ?','[ -]?') for m in MON)
PRE=r"(?:(?P<w>[Ii]n|[Oo]n|[Aa]t|[Bb]y|[Dd]uring|[Tt]owards?|[Aa]round|[Aa]bout|[Ss]ince|[Ff]rom|[Uu]ntil|[Uu]p to|[Bb]efore|[Aa]fter|[Aa]s of|[Ss]tarting in|[Bb]eginning in|[Bb]etween|[Tt]hroughout|circa)\s+)?"
MID=r"(?:(?:the\s+)?(?:beginning|end|start|middle|summer|winter|spring|fall|autumn|month|night|day|eve|year|years|early|late|second half|first half|close|latter part|Shabbos|Rosh Chodesh|Chol HaMoed|Motzaei|Erev|festival|yom tov|holiday)\s*(?:of\s+)?)*(?:the\s+)?"
DE=re.compile(r"(?P<c>,\s+)?\b"+PRE+MID+r"(?P<md>(?:(?:\d{1,2}(?:st|nd|rd|th)?(?: of)?|Rosh Chodesh|Shushan|Hoshanah Rabbah|Purim|Chanukah|Pesach|Sukkos|Shavuos|Simchas Torah|Rosh Hashanah),?\s+)?(?:(?:"+MO+r"),?\s+)?(?:of\s+)?)"+r"(?P<y>5[2-7]\d\d)(?:s\b)?(?P<r>\s*(?:[–-]|to|until|through|till|and)\s*(?:the\s+)?(?:year\s+)?(?:(?:"+MO+r")\s+)?(?P<y2>5[2-7]\d\d|\d\d)\b(?!\d))?(?P<z> school year| academic year)?(?P<c2>,)?")
PART=re.compile(r"^(?:was|were) (?=(?:(?:officially|formally|also|later|then|subsequently|again|finally|eventually) )?(?:\w+ed|sent|chosen|taken|forced|made|given|brought|found|caught|put|seen|drawn|thrown|shot|driven)\b(?! (?:to be|in being)))")
VERB=re.compile(r"^(?:(?:also|then|later|first|again|officially|eventually|once|personally|finally|subsequently|immediately|soon|returned|formally|merited to|succeeded in|temporarily|initially|already|continued to|began to|helped) )*(?:\w+ed|was|were|had|has|went|became|began|came|left|took|held|gave|made|met|led|wrote|built|taught|bought|brought|ran|spent|won|sent|set|put|got|saw|found|fell|fled|drew|kept|lost|sold|spoke|stood|told|undertook|rose|sat|chose|grew|bore|sang|fought|hid|heard|did|serves|lives|works|directs|heads|runs)\b")
BAD=re.compile(r"\b(?:Yechi|divorc|convict|fraud|abus|lawsuit|indict|scandal|controvers|dispute|allegat|sued|suicid|cancer|illness|disease|quarrel|slander|accus|fell ill|stroke|heart attack|hospitali|coma\b|mental|Moshiach|kingship|psak din|ruling that the Rebbe|was born|passed away|died|was buried|buried|obituar)",re.I)
VAGUE=re.compile(r"\b(?:that (?:year|time|period|day)|this|these|those|such|the (?:latter|former|two|above)|there(?:in|upon|by)?|it|its|them|it was|the following|the same)\b")
ABB=re.compile(r"\b(R|Dr|St|Mr|Mrs|Rabbi|Prof|No|vol|c|p|pp|ed|Rev|Jr|Sr|[A-Z])\.\s")
def esent(t):
    t=ABB.sub(lambda m:m[1]+'\x00 ',t); return [z.replace('\x00','.') for z in re.split(r'(?<=[.!?])["”’]?\s+(?=[“"\'A-Z])',t)]
EDGE=re.compile(r",? (?:where|who|whom|which|while|whose|although|though|so that|in order to|because|as well as|together with|along with|alongside|following|including|thereby|until|under the|with the|and (?:later|then|also|subsequently|thereafter|was|in|he|his|she|\w+ed)|after|before)\b|; |: |, (?=and |but |a |an |the |one |where|then )| – | - ")
def trim_e(t,n=112):
    # (and the last clause goes when it only leads on: ", where he ...")
    t=t.strip(' ,;.–-')
    if len(t)<=n: return t
    k=[m.start() for m in EDGE.finditer(t) if 28<m.start()<=n]
    if not k: return ''
    # (not inside quotation marks or brackets)
    for q in k[::-1]:
        z=t[:q].strip(' ,;.–-')
        if z.count('“')==z.count('”') and z.count('(')==z.count(')'): return z
    return ''
# (what counts as something in his life: what isn't one of these stays in the article)
OKE=re.compile(r"^(?:Married|Moved|Settled|Relocated|Transferred|Appointed|Sent|Went|Travell?ed|Founded|Co-founded|Established|Opened|Immigrated|Emigrated|Escaped|Fled|Crossed|Arrested|Imprisoned|Released|Freed|Exiled|Deported|Sentenced|Drafted|Enlisted|Served|Elected|Re-elected|Ordained|Certified|Received|Began|Started|Became|Studied|Entered|Learned|Enrolled|Taught|Published|Completed|Graduated|Finished|Returned|Joined|Left|Arrived|Succeeded|Worked|Working|Directed|Led|Headed|Ran|Managed|Built|Launched|Organized|Edited|Authored|Compiled|Wrote|Visited|Participated|Took part|Attended|Retired|Dedicated|Helped (?:found|establish)|Lived|Living|Named|Invited|Chosen|Selected|Hired|Nominated|Made a|Was (?:one of|among|a |an |the |part of)|Awarded|Won|Recorded|Released|Founding|Took (?:over|on|up)|Assumed|Accepted|Held|Set up|Bought|Purchased|Reopened|Initiated|Inaugurated|Created|Engaged|Celebrated|Merited|Had (?:a )?yechidus|Met|Spent|Stayed|Accompanied|Brought|Escorted|Expelled|Conscripted|Rescued|Smuggled|Injured|Wounded|Lectured|Preached|Printed|Given|Granted|Crowned|Installed|Recruited|Assigned|Dispatched|Placed|Stationed|Stopped|Closed|Sold|Resigned|Stepped down|Introduced|Produced|Presented|Performed|Composed|Issued|Obtained|Earned|Qualified|Trained|Apprenticed|The Rebbe (?:sent|appointed|instructed|directed|asked|gave|blessed|officiated)|The Frierdiker Rebbe (?:sent|appointed|instructed|directed|asked|gave|blessed)|The Rebbe (?:Rashab|Maharash) (?:sent|appointed|instructed|directed|asked)|The Tzemach Tzedek (?:sent|appointed))\b")
DULL=re.compile(r"\b(?:when|until|while|for about|shortly) (?:he|she|they)\b|^Studied when|\((?:when|which)|\bdays later\b|\bthe survivors\b|\b(?:him|them|her)\b(?! (?:to|as|rav|rabbi|a |the |shliach|on |from |permission|semich))|\b(?:he|she|they)$|\b(?:his|her) (?:condition|health)\b")
def lab_e(m):
    y=int(m['y']); w=(m['w'] or '').lower(); md=re.sub(r'\s+',' ',re.sub(r'\bof\b|,|(?<=\d)(?:st|nd|rd|th)\b','',m['md'])).strip()
    if md:
        for q in MON:
            z=re.search(r'\b(?:'+q[0]+r')\b',md)
            if z: md=md[:z.start()]+(q[2] if len(q)>2 else q[0])+md[z.end():]; break
    y2=m['y2'] and (int(m['y2']) if len(m['y2'])==4 else y//100*100+int(m['y2']))
    if y2 and y<y2<=y+60: return y,f'{y}–{y2}'
    if y2: return None
    l=(md+' ' if md else '')+str(y)+('s' if re.search(r'5\d\d0s',m[0]) else '')
    pre={'since':'Since ','from':'From ','until':'Until ','up to':'Until ','before':'Before ','after':'After ','around':'Around ','about':'Around ','circa':'Around ','towards':'Around ','toward':'Around ','by':'By ','starting in':'From ','beginning in':'From ','as of':'From '}.get(w,'')
    return y,pre+l
def years_e(a):
    e=(B.get(a) or {}).get('en'); p=EPATH.get(e)
    if not p: return []
    t=open(CB+p,encoding='utf8').read(); nm=re.search(r"'''([^']+)'''",t); own=[w for w in re.findall(r"[A-Z][\w’'-]+",(nm[1] if nm else '')+' '+e) if w not in('Rabbi','Rebbe','The','Reb')]
    own='|'.join(sorted({re.escape(w) for w in own},key=len,reverse=True)) or 'xxxx'
    SUB=re.compile(r"^(?:(?:[Hh]e|[Ss]he|(?:The )?(?:Rabbi|R['’]|Reb|Rebbetzin|Mrs\.?|Dr\.?|Prof(?:essor|\.)?)?\s*(?:(?:"+own+r")\s*)+|Rabbi (?:"+own+r"))\s+)(?=.)")
    LEAD=re.compile(r"^(?:[Aa]fter|[Ff]ollowing|[Ww]hen|[Ww]hile|[Aa]s|[Aa]t|[Uu]pon|[Ww]ith|[Tt]ogether with|[Dd]uring|[Dd]espite|[Dd]ue to|[Bb]ecause|[Bb]efore|[Oo]n|[Ii]n|[Uu]nder|[Tt]hrough|[Bb]y|[Aa]long|[Oo]nce|[Uu]ntil|[Ff]or|[Ss]hortly|[Ss]ome|[Aa]lready|[Ll]ater|[Tt]hen|[Aa]fterwards?|[Ss]ubsequently|[Aa]round|[Oo]ver|[Hh]aving|[Ww]hereupon|[Aa]nd|[Aa]lso|[Ii]nitially|[Aa]lthough|[Hh]e also)\b[^;]*?,?\s(?=(?:he|she)\s)")
    body=flat(cut(t,ENO)); body=re.sub(r'^.*?\'\'\'.*$','',body,count=1,flags=re.M)   # (the opening tells it all in short)
    out=[]
    for para in body.split('\n'):
        para=LK.sub(lambda m:m[2] or bare(m[1]),para); para=re.sub(r"'''?|<[^>]+>|\[https?://\S+ ([^\]]*)\]",lambda m:m[1] or '',para).replace('&nbsp;',' ').replace('—',' – ')
        para=re.sub(r"(5\d{3}(?:s|[–-]\d{2,4})?) \([^()]*\)",r'\1',para); para=re.sub(r"((?:"+MO+r")(?: 5\d{3})?|\d{1,2} (?:"+MO+r")) \((?:[^()]*\d[^()]*|"+'|'.join(GM)+r")\)",r'\1',para); para=re.sub(r'\s+',' ',para)
        for s in esent(para):
            for c in re.split(r"(?:,\s+(?:and|but)?\s*(?:then\s+|later\s+)?|;\s+|\s+and\s+(?:then\s+|later\s+)?)(?=(?:[Ii]n|[Oo]n|[Dd]uring|[Ss]ince|[Ff]rom|[Aa]t)\s+(?:the\s+)?(?:[\w-]+\s+){0,4}?5[2-7]\d\d\b)",s):
                m=DE.search(c)
                if not m or BAD.search(c): continue
                l=lab_e(m)
                if not l: continue
                pre=c[:m.start()].rstrip(' ,'); post=c[m.end():].lstrip(' ,')
                z=(pre+' '+post).strip() if pre and post else pre or post
                z=re.sub(r'\s+([,.;])',r'\1',z).strip(' ,;')
                if LEAD.match(z): z=z[LEAD.match(z).end():]
                k=SUB.match(z)
                if k: z=z[k.end():]
                elif not VERB.match(z) and not re.match(r'(?:The Rebbe|The (?:Frierdiker|Previous) Rebbe|His |Her |The [A-Z])',z): continue
                if k and not VERB.match(z): continue
                z=re.sub(r"^merited to (\w+)",r'\1',z); z=PART.sub('',z); z=re.sub(r"^(?:also|then|later|subsequently|first|therefore|thus|afterwards?) ",'',z)
                z=re.sub(r"(?:the )?(?:Central )?(?:Yeshivas? )?Tomchei Te?mimim(?: Central)?(?: [Yy]eshiva\w*)?(?:,? (?:in|at) (?:the )?(?:Rebbe['’]s court|court of the Rebbe))?(?:,? (?:at|in|-|–) |, | )770\b",'770',z); z=re.sub(r"(?:the )?Central (?:Yeshivas? )?Tomchei Te?mimim(?: [Yy]eshiva\w*)?(?: (?:in|at) (?:the )?(?:Rebbe['’]s court|court of the Rebbe))?",'770',z); z=z.replace('Tmimim','Temimim'); z=re.sub(r'\b[Kk]vutza\b','Kvutzah',z); z=re.sub(r'[“"](Kvutzah)[”"]',r'\1',z); z=re.sub(r'\s*\((?:born|b\.)?\s*\)','',z)
                z=trim_e(z)
                if not out and re.search(r'\b(?:in|to|of|at) the (?:city|town|place|community|yeshivah?|institution)\b(?! (?:of|in) )',z) and not re.search(r'(?<=\w )[A-Z]\w+',z.split('the ')[0]): continue
                if len(z)<12 or VAGUE.search(z) or re.search(r'\b5[2-7]\d\d\b',z) and len(z)<30 or re.search(r"\b(?:and|or|the|a|of|to|in|with|for|by|his|her|from|as|at)$",z): continue
                z=re.sub(r',? (?:who|which|where|and|whom)(?: (?:was|is|had))?$','',z); z=re.sub(r'"([^"]+)"',r'“\1”',z)
                if '"' in z: continue
                z=cap(re.sub(r'^was (?=(?:working|living|studying|teaching|serving)\b)','',fin_e(z)))
                if not OKE.match(z) or DULL.search(z): continue
                if z and z.count('“')==z.count('”'): out.append((l[0],l[1],cap(z)))
    return pick(out)
W_E=[(5,r"^(?:Married|Appointed|Founded|Established|Opened|Arrested|Released|Immigrated|Moved|Elected|Went on|Sent by|Sent as|The Rebbe (?:sent|appointed))|shlichus|aliyah"),(4,r"^(?:Sent|Began|Became|Left|Settled|Arrived|Ordained|Received|Served|Named|Exiled|Sentenced|Drafted)|yechidus|semichah"),(3,r"^(?:Studied|Entered|Traveled|Published|Returned|Joined|Taught|Built|Completed)")]
W_H=[(5,r"^(?:נישא|התחתן|נשא|התמנה|מונה|נתמנה|ייסד|יסד|הקים|פתח|נאסר|נעצר|שוחרר|עלה|עבר|נבחר|יצא|נשלח|הרבי)|שליחות|עלתה|נישאה"),(4,r"^(?:החל|היה|עזב|השתקע|הגיע|הוסמך|קיבל|כיהן|שימש|הוגלה|נידון|גויס)|יחידות|סמיכה"),(3,r"^(?:למד|נכנס|נסע|פרסם|חזר|הצטרף|לימד|בנה|סיים)")]
def pick(ev,n=16):
    """in order of the years; no two the same; the main ones where there are many"""
    seen=[]; o=[]
    for y,l,t in ev:
        w=set(re.findall(r"[\w’'״׳א-ת]{4,}",t.lower()))
        if any(yy==y and len(w&q)>=.6*min(len(w),len(q)) for yy,q in seen): continue
        seen.append((y,w)); o.append((y,l,t))
    if len(o)>n:
        he=re.search('[א-ת]',o[0][2]); W=W_H if he else W_E; sc=[next((v for v,r in W if re.search(r,z[2])),1) for z in o]; keep=sorted(range(len(o)),key=lambda i:(-sc[i],i))[:n]; o=[z for i,z in enumerate(o) if i in keep]
    o=sorted(enumerate(o),key=lambda z:(z[1][0],z[0])); return [[l,t] for _,(y,l,t) in o]
# ---------- Hebrew
HNO=re.compile(r'משפח|קישורים|לקריאה|ראו גם|ספריו|חיבור|צאצא|ילדיו|הערות|הנצח|מתלמידיו|פטירת|פטירה|ייחוס|ניגונ|ביקורת|מכתבי|כתביו|ספרים|דיסק|אלבומ|שירי|רצח|הסתלקות|לזכרו|גלריה|תמונות')
HMN={'תשרי':'תשרי','חשוון':'חשוון','חשון':'חשוון','מרחשוון':'חשוון','מרחשון':'חשוון','כסלו':'כסלו','כסליו':'כסלו','טבת':'טבת','שבט':'שבט','אדר':'אדר','ניסן':'ניסן','אייר':'אייר','סיון':'סיוון','סיוון':'סיוון','תמוז':'תמוז','מנחם אב':'מנחם אב','מנחם-אב':'מנחם אב','אב':'אב','אלול':'אלול'}
HM='|'.join(sorted(HMN,key=len,reverse=True)); HY=r"(?:ה')?ת[קרשת]?[א-ת]{0,3}[\"״][א-ת](?![א-ת\"״])"
DH=re.compile(r"(?<![א-ת\"״'])(?P<w>החל מ|מאז |עד |לפני |אחרי |לאחר |סביב |בסביבות |בערך |לקראת |[ובמלכ]{0,2})(?P<mid>(?:(?:ה|ב|מ|ל)?(?:שנת הלימודים|שנת|שנות|שנים|השנים|קיץ|חורף|אביב|חודש|חודשי|סוף|ראשית|תחילת|אמצע|שלהי|ערב|מוצאי|שבת|אסרו חג|יום|מחצית|פרוס|עיצומה של|במהלך|מהלך|סיום)\s+)*)(?P<md>(?:ב?(?:ראש חודש|ר\"ח|שושן פורים|פורים|חנוכה|פסח|חג הפסח|סוכות|חג הסוכות|שבועות|חג השבועות|שמחת תורה|ל\"ג בעומר|[א-ל][\"׳'][א-ט]?|[יכל][\"״][א-ט]|ט\"[וז])\s+(?:ל?חודש\s+)?)?(?:ב?(?:"+HM+r")(?:\s+א'|\s+ב'|\s+ראשון|\s+שני)?,?\s+)?(?:ב?שנת\s+)?)(?P<y>"+HY+r")(?P<r>\s*(?:[–-]|עד(?:\s+שנת|\s+ל)?|ועד(?:\s+שנת)?)\s*(?P<y2>"+HY+r"))?")
BADH=re.compile(r"יחי אדונ|התגרש|גירוש|הורשע|הונאה|שערורי|פולמוס|מחלוקת|סכסוך|תביע|נתבע|התאבד|סרטן|מחלה|מחלת|חלה ב|אושפז|לקה ב|אירוע מוחי|התקף לב|נולד|נפטר|נטמן|נקבר|הסתלק|פסק דין שהרבי|משיח|קבלת מלכות|מלכות הרבי|השמצ|האשמ|נרצח")
VAGH=re.compile(r"(?<![א-ת])(?:שם|זה|זו|זאת|אלו|אלה|כך|אותה|אותו|הנ\"ל|מכן|כאן|לשם|משם)(?![א-ת])")
_V='נישא|נישאה|התחתן|התחתנה|נשא לאישה|נשא לאשה|נשא את|השתדך|עבר|עברה|עלה|עלתה|היגר|היגרה|התיישב|התיישבה|השתקע|השתקעה|קבע את|התמנה|נתמנה|מונה|מונתה|התמנתה|נבחר|נבחרה|נשלח|נשלחה|יצא|יצאה|נסע|נסעה|ייסד|יסד|ייסדה|יסדה|הקים|הקימה|פתח|פתחה|נאסר|נאסרה|נעצר|נכלא|שוחרר|השתחרר|הוגלה|נידון|נדון|נשפט|גויס|התגייס|הוסמך|קיבל|קיבלה|החל|החלה|התחיל|התחילה|כיהן|כיהנה|שימש|שימשה|היה מ[א-ת]+|היה ה[א-ת]+|למד|למדה|נכנס|נכנסה|התקבל|התקבלה|נתקבל|לימד|לימדה|הוציא לאור|פרסם|סיים|סיימה|חזר|חזרה|שב|שבה|הצטרף|הצטרפה|עזב|עזבה|הגיע|הגיעה|ירש|מילא את מקום|מילא את מקומו|ברח|ברחה|נמלט|נמלטה|הבריח את|עבד|עבדה|ניהל|ניהלה|בנה|השיק|השיקה|חיבר|כתב|ערך|השתתף|ביקר|ביקרה|נפגש|פרש|התגורר|התגוררה|גר|חי|הוזמן|הוכתר|חנך|רכש|קנה|פעל|פעלה|הדפיס|הלחין|הופיע|הופקד|הועבר|הועמד|הוצב|יזם|ארגן|קבע|נקרא|נענה|זכה ל[א-ת]+|זכתה ל[א-ת]+|הרבי שלח|הרבי מינה|הרבי הורה|הרבי סידר|הרבי בירך|סידר'.split('|')
OKH=re.compile(r"(?<![א-ת])(?:"+'|'.join(sorted(_V,key=len,reverse=True))+r")(?![א-ת\"'׳״])")
DULH=re.compile(r"(?<![א-ת])(?:אליו|אליה|אותם|אותן|להם|ביניהם|ביניהן|הנזכר|האמור|כנ\"ל|היו)(?![א-ת])|(?<![א-ת])(?:לו|לה|עליו|עליה|בו|בה|ממנו|אצלו|הבאה|הבא|שלו|וזמן קצר|נוספים|לפני|כדי|מסוימת|תקופת מה)$|שבו$|שבה$|:$|:\.|בין ו|עם עבר")
VH=re.compile(r"^(?:לא |גם |אף |שוב |כבר )?(?:נ[א-ת]{2,5}|ה[תוחצשקעגרסטמדבכזא][א-ת]{2,5}|י[א-ת]{2,4}|[א-ת]{3,5}|זכה ל[א-ת]+)(?= )")
EDH=re.compile(r",? (?:ש(?:ם|בה|בו|היה|היתה|הייתה|הוא|היא|הפך|כיהן|שימש)|אשר|כאשר|תוך|בזמן ש|לאחר|וכן|ואף|וגם|ולאחר|ולימים|ובהמשך|כדי|על מנת|יחד עם|בעקבות|ו(?:ב|ה|נ|ש|ל|י|פ|ק|ע|ח)[א-ת]{2,})(?![א-ת])|, | - | – |; |: ")
# (the verb is somebody else's: "his father left", "the yeshivah went into debt", "the book came out"; or a woman's in a man's article)
OTHER=re.compile(r"^(?:יצא לאור|יצאה לאור|נקראה? (?:ה|על)|זכה הספר|הגיעה? (?:מכתב|הוראה|מענה|ה)|נכנסה? (?:ה|לתוקף)|נוסדה?|\S+ (?:אביו|אמו|אחיו|אחותו|בנו|בתו|אשתו|רעייתו|חותנו|חמיו|סבו|בעלה|אביה|הרבי|הרב|ר'|רבי|הישיבה|הספר|המשפחה|הקהילה|המכון|הארגון|העיתון|הבניין|בית הספר|השלטונות|הנאצים|הגרמנים|אדמו\"ר|כ\"ק|הממשלה|העיר|המוסד|הקו|הגיליון|הקובץ|המחתרת|הצבא)(?![א-ת])(?! (?:ל|ש?ב)))")
MALE_=re.compile(r"^(?:נישאה|התחתנה|עברה|עלתה|היגרה|התיישבה|השתקעה|מונתה|התמנתה|נבחרה|נשלחה|יצאה|נסעה|ייסדה|יסדה|הקימה|פתחה|נאסרה|קיבלה|החלה|התחילה|כיהנה|שימשה|היתה|למדה|נכנסה|התקבלה|לימדה|סיימה|חזרה|שבה|הצטרפה|עזבה|הגיעה|ברחה|נמלטה|עבדה|ניהלה|השיקה|ביקרה|התגוררה|פעלה|זכתה)(?![א-ת])")
def trim_h(t,n=100):
    t=t.strip(' ,;.–-')
    if len(t)<=n: return t
    for q in [m.start() for m in EDH.finditer(t) if 24<m.start()<=n][::-1]:
        z=t[:q].strip(' ,;.–-')
        if len(re.findall(r'(?<![א-ת])["“]',z))==len(re.findall(r'["”](?![א-ת])',z)) and z.count('(')==z.count(')'): return z
    return ''
def lab_h(m):
    y=year(m['y'])
    if not y or not 5400<=y<=5790: return None
    y2=year(m['y2']) if m['y2'] else None; g=lambda k:gem(k%1000)
    if y2: return (y,f'{g(y)}–{g(y2)}') if y<y2<=y+60 else None
    md=re.sub(r'(?:^|\s)ב?שנת\s*$','',m['md'].strip(' ,')).strip(' ,'); md=re.sub(r'ב(?='+HM+')','',md); md=re.sub(r'^ב(?=ראש|ר"ח|פורים|חנוכה|פסח|סוכות|שבועות)','',md); mid=m['mid'] or ''
    dec=f'שנות ה־{g(y)}' if 0 else None
    if re.search('שנות',mid) and not md: return None
    s=' '.join(filter(None,[fin_h(md),g(y)])); w=m['w'].strip()
    return y,{'החל מ':'מ־','מאז':'מ־','עד':'עד ','לפני':'לפני ','אחרי':'אחרי ','לאחר':'אחרי ','סביב':'בערך ','בסביבות':'בערך ','בערך':'בערך ','לקראת':''}.get(w,'')+s
def years_h(a):
    p=HPATH.get(a)
    if not p: return []
    fem=bool(P[BY[a]].get('x')); t=open(CH+p,encoding='utf8').read(); nm=re.search(r"'''([^'\n]+)'''",t); own='|'.join(sorted({re.escape(w) for w in re.findall(r"[א-ת][א-ת\"'-]+",(nm[1] if nm else '')+' '+bare(a))},key=len,reverse=True)) or 'xxxx'
    SUB=re.compile(r"^(?:(?:הוא|היא)\s+|(?:הרב|רבי|ר'|הר\"ר|מרת|הרבנית|ד\"ר)?\s*(?:(?:"+own+r")\s+)+)(?=[א-ת])")
    body=flat(cut(t,HNO)); body=re.sub(r"^.*?'''.*$",'',body,count=1,flags=re.M); out=[]
    for para in body.split('\n'):
        para=LK.sub(lambda m:m[2] or bare(m[1]),para); para=re.sub(r"'''?|<[^>]+>|\[https?://\S+ ([^\]]*)\]",lambda m:m[1] or '',para).replace('&nbsp;',' ').replace('—',' – ')
        para=re.sub(r"\s\([^()]*\b(?:1[5-9]|20)\d\d[^()]*\)",'',para); para=re.sub(r'\s+',' ',para)
        for s in re.split(r'(?<=[א-ת"\')])[.!?]\s+(?=[א-ת"\'])',para):
            for c in re.split(r"(?:,\s+|;\s+|\s+(?=ו))(?=ו?(?:ב|מ)(?:שנת|קיץ|חורף|חודש|סוף|תחילת|שנים)\s+(?:[א-ת'\"]+\s+){0,2}?"+HY+")",s):
                m=DH.search(c)
                if not m or BADH.search(c): continue
                l=lab_h(m)
                if not l: continue
                pre=c[:m.start()].rstrip(' ,'); post=c[m.end():].lstrip(' ,'); 
                if m['w'].strip() in('ו',): pass
                z=(pre+' '+post).strip() if pre and post else pre or post
                z=re.sub(r'\s+([,.;])',r'\1',z).strip(' ,;.')
                k=SUB.match(z); z=z[k.end():] if k else z
                z=re.sub(r'ה?ישיבת תומכי תמימים(?: ה?מרכזית)?(?: (?:ב|ש?ב)חצר הרבי)?[,]?(?: [-–])? (?:ב[-־]?)?770','770',z); z=re.sub(r'(?<![א-ת])ב770','ב־770',z.replace('ב-770','ב־770')); z=re.sub(r'ל?לישיבת תומכי תמימים המרכזית|ישיבת תומכי תמימים המרכזית(?: בחצר הרבי)?',lambda m:'770' if not m[0].startswith('ל') else 'ל־770',z); z=re.sub(r'(?<![א-ת])([בלמ])770',r'\1־770',z); z=re.sub(r"במסגרת שנת ה['׳]?קבוצה['׳]?",'לשנת הקבוצה',z)
                z=re.sub(r'^ו(?=(?:התמנה|מונה|עבר|נסע|נישא|התחתן|החל|היה|הקים|ייסד|למד|שימש|כיהן|נשלח|יצא|עלה)\b)','',z); q=OKH.search(z)
                if not q or q.start()>70: continue
                # (what comes before the verb, "after his wedding", goes; but whose it is stays)
                if q.start():
                    b=z[:q.start()].strip(' ,')
                    if re.match(r"(?:אביו|אמו|אחיו|בנו|בתו|אשתו|רעייתו|הוריו|חמיו|חותנו|סבו|אביה|אמה|בעלה|אחותו|גיסו|דודו|משפחתו|הם |שני|כל|חסידי|ר'|רבי|הרב|מר |מרת)(?![א-ת])",b) or re.search(r"(?<![א-ת])(?:אשר|לא|כי|ש[א-ת]{0,2})$",b): continue
                    if re.search(r'''(?<![א-ת])(?:ה?רבי|אדמו"ר [א-ת"]+|הרש"ב|הריי"צ|הצמח צדק)$''',b): continue
                    z=z[q.start():]
                if OTHER.match(z): continue
                if not re.match(r'(?:עברה|עלתה) המשפחה',z) and bool(MALE_.match(z))!=fem and (fem or MALE_.match(z)): continue
                z=re.sub(r'\s*\(\s*\)','',z); z=trim_h(z)
                z=re.split(r'(?:,)? (?:שאז|ומאז|שבאותה|שבו|שבה|כשבמהל\S*|כשהוא|כשהיא|בעודו|בהיותו|פנה אליו)(?![א-ת])',z)[0] if len(z)>40 else z
                if len(z)<13 or VAGH.search(z) or DULH.search(z) or DH.search(z) and len(z)<24: continue
                if re.search(r"(?<![א-ת])(?:של|את|עם|על|ידי|אל|או|כי|ב|ל|כ|לאחר|בין|מתוך|לפי|הרב|ר'|רבי)$",z): continue
                z=re.sub(r'\s*\([A-Za-z][^()א-ת]*\)','',z); z=re.sub(r'(?<=[א-ת])[”“](?=[א-ת])','״',re.sub(r'(?<=[א-ת])[’‘](?=[\sא-ת])','׳',z))
                z=fin_h(z); z=re.sub(r'(?<![א-ת])([בלהמשוכ]?)"([^"]+)"(?![א-ת])',r'\1“\2”',z)
                if '"' in z or re.search('[A-Za-z]{4}',z): continue
                if z: out.append((l[0],l[1],z))
    return pick(out)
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
# (one name for one place; and what isn't a yeshivah he learned in, or a body he was on)
SAME={'The Journeys of Yeshivas Tomchei Temimim in Soviet Russia':['Tomchei Temimim in the Soviet Union','תומכי תמימים ברוסיה'],"Tomchei Temimim Melbourne - Yeshiva Gedolah 'Zal'":['Yeshivah Gedolah Melbourne','ישיבה גדולה מלבורן'],'Tomchei Temimim HaMerkazit 770':['Tomchei Temimim 770','תומכי תמימים 770'],'Central Tomchei Temimim':['Tomchei Temimim 770','תומכי תמימים 770'],
 'Tomchei Temimim Kutais':['Tomchei Temimim Kutaisi','תומכי תמימים קוטאיסי'],'Tomchei Temimim Maor Menachem Rehovot':['Tomchei Temimim Rechovot','תומכי תמימים רחובות'],'Oholei Torah Institutions Crown Heights':['Oholei Torah','אהלי תורה'],'Yeshivas Oholei Torah':['Oholei Torah','אהלי תורה'],'Kfar Chabad Committee':['Vaad Kfar Chabad','ועד כפר חב״ד'],'Vaad Kfar Chabad':['Vaad Kfar Chabad','ועד כפר חב״ד'],
 'Otzar HaChassidim':['Otzar HaChassidim','אוצר החסידים'],'Knesset':['Knesset','הכנסת'],'Umbrella Organization':['Irgun HaGag','ארגון הגג'],'Irgun HaGag':['Irgun HaGag','ארגון הגג'],"Va'ad LeVinyan HaOhel":['Committee for Building the Ohel','ועד לבנין האוהל'],'Yeshivas Toras Emes':['Toras Emes','תורת אמת'],'Yeshiva Gedola Toras Emes':['Toras Emes','תורת אמת'],'Toras Emes Jerusalem':['Toras Emes','תורת אמת'],
 'Siyum HaRambam Committee':['Siyum HaRambam Committee','ועד סיום הרמב״ם'],'Chassidic United Nations':['Chassidic UN','האו״ם החסידי'],'Chabad Mitzvah Tanks':['Mitzvah tanks','טנקי מבצעים'],'Chabad Mobile Units':['Mitzvah tanks','ניידות חב״ד']}
NOT_=re.compile(r"^(?:Synagogue|Zhlobin|Dokshitz|Nehalim|Achei Temimim Yeshivos|Sephardic Yeshivos|Colel Chabad|Kollel Avreichim|Tiferes Zekeinim.*|Defense Establishment)$")
def nice(e,h): return [cap(fin_e(e)),fin_h(h)]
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
            if w: o['sem']=[BY[z] if z in BY else nice(bare(H2E[z]),bare(z)) for z in dict.fromkeys(w)][:6]
    def tidy(l):
        q=[]; seen=set()
        for e,h in l:
            e=re.sub(r'^Yeshivas (?=Tomchei)','',bare(e)).replace('Tmimim','Temimim').replace('Central Tomchei Temimim 770','Tomchei Temimim 770').replace('Central Yeshivas Tomchei Temimim - 770','Tomchei Temimim 770').replace('Tomchei Temimim Central - 770','Tomchei Temimim 770').replace('Tomchei Temimim Central, 770','Tomchei Temimim 770').replace('Tzfas','Tzfat').replace('Yeshivah Gedolah','Yeshiva Gedolah'); h=re.sub(r'^ישיבת (?=תומכי|אהלי|תורת|חח)','',bare(h)).replace('המרכזית 770','770').replace('המרכזית','770') if h else ''
            if e in SAME: e,h=SAME[e]
            if NOT_.match(e) or re.fullmatch(r'(?:The |A )?(?:Kollel|Yeshiva|Cheder|Yeshivos|Talmud Torah|Yeshivah)',e) or h in('כולל','ישיבה','חדר','תלמוד תורה','ישיבות'): continue
            k=re.sub(r"[^a-z0-9]|yeshiv\w*|chassidei|crownheights|jerusalem|gedola",'',e.lower()) or h
            if not (e or h) or k in seen: continue
            seen.add(k); q.append(nice(e,h))
        return q
    if learned: o['learned']=tidy(learned)[:9]
    if at: o['at']=tidy(at)[:8]
    if mem: o['mem']=tidy(mem)[:6]
    return o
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
NOPIC=re.compile(r'לוגו|logo|סמל|חתימ|כתב יד|כתי"ק|מכתב|שער ה|כריכ|ספר(?! תורה)|מפה|מודעה|הזמנה|מצבה|מצבת|קבר|ציון|cover|headstone|grave|tomb|letter|handwrit|signature|title page|book|תעודה|פתק|צילום ה|קובץ|ציור|שטר|שלט|עיתון',re.I)
def pics(a):
    p=HPATH.get(a); e=(B.get(a) or {}).get('en'); q=EPATH.get(e)
    h=shots(open(CH+p,encoding='utf8').read()) if p else []; en={k:c for k,f,c in shots(open(CB+q,encoding='utf8').read()) if c} if q else {}
    b=B.get(a) or {}; main=re.sub(r'^.*?:|\|.*$|\]\]','',str((b.get('h') or {}).get('תמונה') or (b.get('e') or {}).get('image') or '')).strip(); main=md5path(main) if main else ''
    # (not the one his face on the tree is cut from)
    r=[]; seen={main,md5path(FACES[a][1]) if a in FACES and FACES[a][1:] else ''} if P[BY[a]].get('f') else set()
    for k,f,c in h:
        if NOPIC.search(f+c+en.get(k,'')) or k in seen: continue
        seen.add(k); z=fin_h(plain(c)); y=re.sub(r'(5[67]\d\d) \(\d{4}(?:-\d+)?\)',r'\1',fin_e(plain(en.get(k,''))))
        if not (y or z): continue
        r.append([k,cap(y) if 3<len(y)<150 and not re.search('[א-ת]',y) else '',z if 3<len(z)<150 and not re.search(r'[{}]',z) else ''])
    return r[:12]
def one(a):
    o=facts(a); e,h=years_e(a),years_h(a)
    if e or h: o['y']=[e,h]
    g=[] if P[BY[a]].get('x') else pics(a)   # (no pictures of women on the tree)
    if g: o['g']=g
    return a,o
if __name__=='__main__':
    from multiprocessing import get_context
    k=[a for a in dict.fromkeys(ART) if not a.startswith('רבי מנחם מענדל שניאורסון')]
    with get_context('fork').Pool(min(4,os.cpu_count() or 1)) as pool: out={a:o for a,o in pool.imap(one,k,64) if o}
    json.dump(out,open(S+'bio.json','w'),ensure_ascii=False)
    c=collections.Counter(k for o in out.values() for k in o); n=sorted(len(o['y'][0]) for o in out.values() if 'y' in o); nh=sorted(len(o['y'][1]) for o in out.values() if 'y' in o)
    print('bio',len(out),dict(c)); print('events: English',sum(n),'for',sum(x>0 for x in n),'Hebrew',sum(nh),'for',sum(x>0 for x in nh))
