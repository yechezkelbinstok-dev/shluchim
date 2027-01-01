# What a teshura says of itself on its first pages: whose simcha it is, whose names, and when.
#
# Nearly every teshura opens with a פתח דבר that thanks the guests and names the chosson and kallah,
# or the bar mitzvah bochur, in full; the header above it carries the Hebrew date. The surnames are
# in the file's own name. Together that is a wedding, with both given names, both families and the
# day - which is what the tree wants from these.
#
#   python3 -I front.py DIR_OF_TEXT > front.json
import re,os,sys,json,unicodedata
GIVEN=set()
try:
    _P=json.load(open('/home/user/shluchim/web/data/family.json'))['p']
    for _q in _P:
        for _w in (_q.get('n') or [''])[1].split():
            if len(_w)>1: GIVEN.add(_w.strip('\u05f3\'"\u05f4'))
    for _q in _P:                                   # (and a family name is a family name)
        _m=_q.get('m')
        if _m: GIVEN.discard(_m[1] if isinstance(_m,list) and len(_m)>1 else '')
except Exception: pass
BIDI=''.join(chr(c) for c in (0x200e,0x200f,0x202a,0x202b,0x202c,0x202d,0x202e,0x2066,0x2067,0x2068,0x2069,0x00ad))
def clean(s):
    s=s.translate({ord(c):None for c in BIDI})
    s=s.replace('\u05f3',"'").replace('\u05f4','"').replace('\u201d','"').replace('\u2019',"'")
    return re.sub(r'[ \t]+',' ',s)
LET='אבגדהוזחטיכלמנסעפצקרשת'
YR=re.compile(r"ה?'?(?:ה"+'"'+r"?)?תש[״\"']?[א-ת]{1,2}[״\"']?[א-ת]?")
MON=r"(?:תשרי|מרחשון|חשון|כסלו|טבת|שבט|אדר(?:\s*[אב]|\s*ראשון|\s*שני)?|ניסן|אייר|סיון|סיוון|תמוז|מנחם[- ]?אב|אב|אלול)"
D1="אבגדהוזחט"
DAY=r"(?:(?:[״\"]?[" + D1 + r"]['׳]?)|(?:[יכ][״\"]?[" + D1 + r"]?['׳]?)|(?:ל['׳]?)|(?:ט[״\"]?[וז]))"
DATE=re.compile(r"\b("+DAY+r")\s+("+MON+r")\s*,?\s*("+r"ה?'?תש[\"״']?[א-ת]{1,2}[\"״']?[א-ת]?"+r")?")
# the people
# The cover says it plainly: תשורה משמחת הנישואין של <him> ו<her> <surname>. That one line carries
# both names, so it is read first; the פתח דבר inside is the fallback.
TTL=r"(?:הת'|הת\u05f3|התמים|הרה\"ת|הרה\"ח|הרה\"ג|הרב|הר'|ר'|מרת|מר|הבחור|הכלה|החתן|הבתולה|הכבודה|המהוללה|הכלה\s+מרת|שי'|שיחי'|שיחיו|תחי'|שתחי'|הי'ו|נ\"י|שליט\"א|ע\"ה|הכהן|הלוי)"
COVER=re.compile(r"(?:משמחת|לרגל|לכבוד)\s*(?:ה)?(?:נישואין|נישואי|נשואין|חתונת)\s*(?:של)?\s*(.{3,90}?)(?=\n|תשורה|יחי\s|$)",re.S)
BMC=re.compile(r"(?:משמחת|לרגל|לכבוד)\s*(?:ה)?בר[\s-]*מצו?ה\s*(?:של)?\s*(.{3,60}?)(?=\n|תשורה|יחי\s|$)",re.S)
def strip_t(s):
    s=re.sub(r"[\u0591-\u05c7]","",s)
    for _ in range(9):
        s2=re.sub(r"(?:^|\s)"+TTL+r"(?=\s|$)"," ",s)
        if s2==s: break
        s=s2
    return re.sub(r"\s+"," ",s).strip(" .,\u05be-")
def pair(seg,sur):
    """<him> and <her> <surname>: cut the titles, split at the vov, take the surname off her"""
    s=strip_t(seg)
    m=re.search(r"^(.{2,38}?)\s+\u05d5(\u05d0|\u05d1|\u05d2|\u05d3|\u05d4|\u05d5|\u05d6|\u05d7|\u05d8|\u05d9|\u05db|\u05dc|\u05de|\u05e0|\u05e1|\u05e2|\u05e4|\u05e6|\u05e7|\u05e8|\u05e9|\u05ea)(.{1,38})$",s)
    if not m: return {}
    him=m.group(1).strip(); her=(m.group(2)+m.group(3)).strip()
    her=re.sub(r"\s*\([^)]*\)\s*$"," ",her).strip()        # (a year in brackets after the name)
    for w in sur:                       # (the family name is in the file's name: take it off hers)
        her=re.sub(r"\s*"+re.escape(w)+r"\s*$","",her,flags=re.I)
    # the family name in Hebrew, which the file's English name cannot take off: it is the last word
    fam=""
    q=her.split()
    if len(q)>1 and len(q[-1])>2 and q[-1].strip("\u05f3'\"\u05f4") not in GIVEN:
        fam=q[-1]; her=" ".join(q[:-1])
    if not him or not her: return {}
    r={"chosson":him,"kallah":her}
    if fam: r["family"]=fam
    return r
CH=re.compile(r"(?:\u05d4\u05d7\u05ea\u05df|\u05d4\u05d1\u05d7\u05d5\u05e8)\s*(?:\u05d4\u05ea\u05de\u05d9\u05dd\s*)?(?:\u05de'|\u05e8')?\s*([^\n]{2,40}?)\s*(?:\u05e9\u05d9\u05d7\u05d9'|\u05e9\u05d9'|\u05e0\"\u05d9)")
KA=re.compile(r"(?:\u05d4\u05db\u05dc\u05d4|\u05d4\u05d1\u05ea\u05d5\u05dc\u05d4)\s*(?:\u05de\u05e8\u05ea)?\s*([^\n]{2,40}?)\s*(?:\u05ea\u05d7\u05d9'|\u05e9\u05ea\u05d7\u05d9')")
def who(t,sur):
    c=COVER.search(t)
    if c:
        r=pair(c.group(1),sur)
        if r: return r
    m=CH.search(t); n=KA.search(t); out={}
    if m: out["chosson"]=strip_t(m.group(1))
    if n: out["kallah"]=strip_t(n.group(1))
    if out.get("chosson") and out.get("kallah"): return out
    b=BMC.search(t)
    if b:
        q=strip_t(b.group(1))
        for w in sur: q=re.sub(r"\s*"+re.escape(w)+r"\s*$","",q,flags=re.I)
        if q: return {"bar mitzvah":q}
    return out
def kind(t):
    if re.search(r'בנישואי|לרגל נישואי|חתונת|כלולות',t): return 'wedding'
    if re.search(r'בר מצו?ה|בר-מצוה',t): return 'bar mitzvah'
    if re.search(r'בת מצו?ה',t): return 'bas mitzvah'
    if re.search(r'הולדת|ברית',t): return 'birth'
    if re.search(r'יארצייט|היארצייט|לזכרון|לע"נ',t): return 'yahrtzeit'
    return ''
def names(f):
    b=re.sub(r'\.(?:txt|pdf)$','',f)
    b=re.sub(r'\b5[67]\d\d\b','',b)
    w=[x for x in re.split(r'[-_]+',b) if len(x)>2 and not x.isdigit()]
    return [x.capitalize() for x in w]
def yr(f,t):
    m=re.search(r'\b(5[67]\d\d)\b',f)
    if m: return int(m.group(1))
    return None
out=[]
D=sys.argv[1]
for f in sorted(os.listdir(D)):
    if not f.endswith('.txt'): continue
    try: t=clean(open(os.path.join(D,f),encoding='utf8',errors='replace').read(14000))
    except Exception: continue
    r={'f':f[:-4],'k':kind(t),'n':names(f),'y':yr(f,t)}
    d=DATE.search(t)
    if d: r['d']=re.sub(r'\s+',' ',' '.join(x for x in d.groups() if x)).strip()
    r.update(who(t,r['n']))
    out.append(r)
json.dump(out,sys.stdout,ensure_ascii=False)
