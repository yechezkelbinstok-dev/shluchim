# What a teshura holds inside: the families, not the cover.
#
# A teshura is usually a booklet about the family: a chapter of their toldos, the yichus written
# out, letters, and the names and years of the doros before. This reads the body of each for what
# the tree can use - who is whose son or daughter, when a man was born and when he passed away,
# whom he married, and the lists of children a family prints of itself.
#
# It works by finding the word first - בן, נולד, נלב"ע, נשא - and then reading a short window of
# words either side of it, never a pattern that can wander over a whole page. On a booklet of a
# million letters that is the difference between a second and forever.
#
#   python3 -I body.py DIR_OF_TEXT > body.json
import re,os,sys,json,collections
BIDI=''.join(chr(c) for c in (0x200e,0x200f,0x202a,0x202b,0x202c,0x202d,0x202e,0x2066,0x2067,0x2068,0x2069,0x00ad))
H='\u05d0-\u05ea'
TTL={'כ"ק','אדמו"ר','הרה"ח','הרה"ת','הרה"ג','הרה"ק','הרב','הר','ר','מוהר"ר','מהר"ר','מרת','הגה"ח','הגאון','החסיד','הת','התמים','מו"ה','ה"ה','הרה"צ'}
END={'ע"ה','ז"ל','נ"ע','הי"ד','זצ"ל','זי"ע','שליט"א','שיחי','תחי','נ"י','זצוקללה"ה','ע”ה'}
WORD=re.compile('['+H+'][' + H + '\'"]*')
# The tree's own Hebrew given names say where a name starts and where ordinary words begin. Without
# this the window swallows whatever stands beside the name - "after the passing of", "by", "sat".
GIVEN=set()
try:
    for _q in json.load(open('/home/user/shluchim/web/data/family.json'))['p']:
        _h=(_q.get('n') or ['',''])[1]
        if _h:
            for _w in _h.split():
                _w=_w.strip('\u05f3\'"\u05f4')
                if len(_w)>1: GIVEN.add(_w)
except Exception: pass
STOP=set('\u05e9\u05dc \u05d0\u05ea \u05d0\u05e9\u05e8 \u05d5\u05d0\u05ea \u05d4\u05d9\u05d4 \u05d4\u05d5\u05d0 \u05e2\u05dd \u05d0\u05dc \u05e2\u05dc \u05db\u05d9 \u05dc\u05d0\u05d7\u05e8 \u05d0\u05e6\u05dc \u05d0\u05da \u05d6\u05d4 \u05d9\u05e9\u05d1 \u05d1\u05ea \u05d1\u05df \u05d4\u05e8\u05d1\u05d9 \u05d0\u05d3\u05de\u05d5"\u05e8 \u05e9\u05dc\u05d5 \u05e9\u05dc\u05d4 \u05d0\u05d7\u05e8\u05d9 \u05dc\u05e4\u05e0\u05d9 \u05d1\u05d9\u05ea \u05e2"\u05d4 \u05d6"\u05dc \u05d6\u05d5\u05d2\u05ea\u05d5 \u05d0\u05e9\u05ea \u05d0\u05e9\u05ea\u05d5 \u05d4\u05e8\u05d1\u05e0\u05d9\u05ea \u05de\u05d7\u05e1\u05d9\u05d3\u05d9 \u05d1\u05e2\u05dc \u05d1\u05e2\u05dc\u05d4 \u05d7\u05ea\u05df \u05db\u05dc\u05d4 \u05d1\u05e0\u05d9\u05d5 \u05d1\u05e0\u05d5\u05ea\u05d9\u05d5 \u05d0\u05d7\u05d9\u05d5 \u05d0\u05d7\u05d5\u05ea\u05d5'.split())

def clean(s):
    s=s.translate({ord(c):None for c in BIDI}).replace('\u05f3',"'").replace('\u05f4','"')
    return re.sub(r'[^\S\n]+',' ',s)
def words(seg):
    return WORD.findall(seg)
def back(seg,n=6):
    """the name that ends where seg ends: titles off the front, honorifics off the back"""
    w=words(seg)[-n-3:]
    while w and w[-1].strip('\'"') in END: w.pop()
    out=[]
    for t in reversed(w):
        c=t.strip('\'"')
        if c in TTL: break
        if c in END: break
        if len(c)<2 and not out: break
        out.insert(0,t)
        if len(out)>=n: break
    while out and out[0].strip('\'"') in TTL: out.pop(0)
    return ' '.join(out).strip()
def fwd(seg,n=6):
    """the name that starts where seg starts"""
    w=words(seg)[:n+3]; out=[]
    for t in w:
        c=t.strip('\'"')
        if c in TTL:
            if out: break
            continue
        if c in END: break
        if len(c)<2 and not out: continue
        out.append(t)
        if len(out)>=n: break
    return ' '.join(out).strip()
def ok(n):
    w=[x.strip('\'"') for x in n.split()]
    if not (1<=len(w)<=5) or len(n)>40: return False
    if any(len(x)<2 for x in w): return False
    if any(x in STOP for x in w): return False
    return (not GIVEN) or w[0] in GIVEN        # (a name begins with a name)
# A teshura writes the yichus as a chain: "R' Chaim Ber; his son R' Yisroel; his son's son R' Bentzion".
# So בנו and בתו carry far more than בן does, and בן itself is mostly the name Bentzion, which is why
# it only counts when a title follows it.
KIN=re.compile(r'\b(\u05d1\u05e0\u05d5|\u05d1\u05e0\u05dd|\u05d1\u05ea\u05d5|\u05d1\u05ea\u05dd|\u05d0\u05d1\u05d9\u05d5|\u05d0\u05de\u05d5|\u05d7\u05ea\u05e0\u05d5|\u05e0\u05db\u05d3\u05d5|\u05e0\u05db\u05d3\u05ea\u05d5|\u05d1\u05df\s+\u05d1\u05e0\u05d5)\b')
REL={'\u05d1\u05e0\u05d5':'son','\u05d1\u05e0\u05dd':'son','\u05d1\u05ea\u05d5':'daughter','\u05d1\u05ea\u05dd':'daughter',
     '\u05d0\u05d1\u05d9\u05d5':'father','\u05d0\u05de\u05d5':'mother','\u05d7\u05ea\u05e0\u05d5':'son-in-law',
     '\u05e0\u05db\u05d3\u05d5':'grandson','\u05e0\u05db\u05d3\u05ea\u05d5':'granddaughter','\u05d1\u05df \u05d1\u05e0\u05d5':'grandson'}
BEN=re.compile(r'\b\u05d1([\u05df\u05ea])\s+(?=\u05d4?\u05e8[\u05d4\'\"]|\u05de\u05d5\"\u05d4|\u05db\"\u05e7)')
BORN=re.compile(r'\bנולד(?:ה)?\b')
DIED=re.compile(r'נלב"ע|\bנפטר(?:ה)?\b|\bהסתלק\b')
WED=re.compile(r'\bנשא\s+(?:את|לאשה)\b|\bנישא(?:ה)?\s+ל')
KIDS=re.compile(r'(?:צאצאיהם|צאצאיו|ילדיהם|בניו ובנותיו|וא(?:י)?לו (?:הם )?צאצאי)[^\n]{0,8}:?\s*([^\n]{10,300})')
DATE=re.compile(r'[' + H + r']{1,2}["\'\u05f4\u05f3]?\s+(?:תשרי|מרחשון|חשון|כסלו|טבת|שבט|אדר(?:\s*[אב])?|ניסן|אייר|סיון|סיוון|תמוז|מנחם[- ]?אב|אב|אלול)[^\n]{0,14}')
def run(t):
    o={'ben':[],'kin':[],'born':[],'died':[],'wed':[],'kids':[]}
    for m in BEN.finditer(t):
        a=back(t[max(0,m.start()-90):m.start()]); b=fwd(t[m.end():m.end()+90])
        if ok(a) and ok(b) and len(a.split())>=2: o['ben'].append([a,'ben' if m.group(1)=='\u05df' else 'bas',b])
    for m in KIN.finditer(t):
        rel=REL[m.group(1)]; tail=t[m.end():m.end()+130]
        shel=re.match(r'\s*\u05e9\u05dc\b',tail)        # "בנו של X": the one named after is the parent
        a=back(t[max(0,m.start()-110):m.start()]); b=fwd(tail[shel.end():] if shel else tail)
        if not (ok(a) and ok(b) and len(a.split())>=2 and len(b.split())>=2): continue
        o['kin'].append([a,rel,b] if shel else [b,rel,a])
    for m in BORN.finditer(t):
        a=back(t[max(0,m.start()-90):m.start()]); d=DATE.search(t[m.end():m.end()+70])
        if not (ok(a) and len(a.split())>=2): a=fwd(t[m.end():m.end()+90])
        if ok(a) and len(a.split())>=2: o['born'].append([a,(d.group(0).strip() if d else re.sub(r'\s+',' ',t[m.end():m.end()+40]).strip())[:40]])
    for m in DIED.finditer(t):
        # it is written both ways: "<name> נפטר" and "נפטר <name>"
        a=back(t[max(0,m.start()-90):m.start()]); d=DATE.search(t[m.end():m.end()+70])
        if not (ok(a) and len(a.split())>=2): a=fwd(t[m.end():m.end()+90])
        if ok(a) and len(a.split())>=2: o['died'].append([a,(d.group(0).strip() if d else re.sub(r'\s+',' ',t[m.end():m.end()+40]).strip())[:40]])
    for m in WED.finditer(t):
        a=back(t[max(0,m.start()-90):m.start()]); b=fwd(t[m.end():m.end()+90])
        if ok(a) and ok(b): o['wed'].append([a,b])
    for m in KIDS.finditer(t):
        line=re.sub(r'\s+',' ',m.group(1)).strip()[:300]
        kk=[]
        for part in re.split(r'[,;\u05d5]?\s*(?:\u05d5|,|;|\u05d5\u05d0\u05ea)\s+',line):
            n=fwd(part,4)
            if ok(n) and len(n.split())>=1: kk.append(n)
        if kk: o['kids'].append({'said':line,'names':kk[:14]})
    for k in o:
        s=[];seen=set()
        for x in o[k]:
            j=json.dumps(x,ensure_ascii=False)
            if j not in seen: seen.add(j); s.append(x)
        o[k]=s
    return o
D=sys.argv[1]; res={}; tot=collections.Counter()
for f in sorted(os.listdir(D)):
    if not f.endswith('.txt'): continue
    t=clean(open(os.path.join(D,f),encoding='utf8',errors='replace').read())
    r=run(t)
    if any(r.values()):
        res[f[:-4]]=r
        for k,v in r.items(): tot[k]+=len(v)
print('booklets with something inside:',len(res),file=sys.stderr)
for k,c in tot.most_common(): print('  %-5s %6d'%(k,c),file=sys.stderr)
json.dump(res,sys.stdout,ensure_ascii=False)
