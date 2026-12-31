# A person's whole name, out of the opening line of his article: the title often has less ("שמחה צירקינד", and the article opens "הרב שמחה ירחמיאל צירקינד").
# full(title) -> [given names, all of them], family name as the title has it; None when the opening tells no more than the title. Used by keep2.py.
import re,os,csv,json,difflib
from spell import *
from names import *
CH='/home/user/chabadpedia/'
PATH={r['title']:r['path'] for r in csv.DictReader(open(CH+'index.tsv',encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE)}
nq=lambda s:re.sub(r"[\"״׳'’‘“”‎‏]",'',s)
# (what stands before a name or between its words, and isn't one)
TITLE=set(nq('''הרב הרבנית הרה"ח הרה"ג הרה"צ הרה"ק הרהמ"ש הגה"ח הגה"ק הגאון החסיד ר' רבי ר' מרת גברת ד"ר פרופ' פרופסור מר הת' התמים האדמו"ר אדמו"ר השליח המשפיע הרבי כ"ק רבנית רביה הגב' ר"ר הר"ר מהר"י עו"ד אלוף סרן
 הלוי הכהן הלי הכ"ץ סג"ל לבית הי"ד ז"ל ע"ה שליט"א שיחי' זצ"ל זצוק"ל הזקן''').split())
# (in the opening before the family name, and no name of his: another family name, whose son, what he was called; the towns' rebbeim have theirs there)
NOT=set(nq('''בן ב"ר כי נ א' חכם סגי נהור מני בלוי כהן כהנא שחטר סלאנים וואליברינקי פלאטקעס שניאורסון וילנסקי רוטנברג רוטנבערג הורביץ הורוביץ ליפשיץ בורוכוביץ' פרידמן בעל טברסקי שיינעס גוטליב''').split())|{'אבא'}
SKIPT={'אברהם ליפסקר','גילי שושן','יעקב מיוחס'}   # ("אברהם לוי ליפסקר": a Levi; "יעקס פנחס": a slip)
def opening(t):
    if t not in PATH: return ''
    s=open(CH+PATH[t],encoding='utf8').read()[:9000]; n=1
    while n: s,n=re.subn(r'\{\{[^{}]*\}\}','',s)
    s=re.sub(r'\[\[(?:קובץ|תמונה|File|Image):(?:[^\[\]]|\[\[[^\]]*\]\])*\]\]|<ref[^>]*/>|<ref.*?</ref>|<!--.*?-->','',s,flags=re.S)
    s=re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]',r'\1',s).lstrip()
    m=re.search(r"'''(.+?)'''",s[:400],flags=re.S); return re.sub(r"'''?|\n",' ',m[1]).strip() if m and m.start()<60 else ''
like=lambda a,b:cl(a)==cl(b) or bool(skel(cl(a))&skel(cl(b)))
def full(t,why=None):
    b=re.sub(r'\bדו?ב[ -]בער\b','דובער',re.sub('[\u0591-\u05c7]','',opening(t))); T=re.sub(r'\([^)]*\)','',t).split()
    if not b or len(T)<2: return None
    w=[z.strip(',.;:-–') for z in re.sub(r'\([^)]*\)|"[^"]{2,}"(?= )',' ',b).replace('-',' ').split()]; T=' '.join(T).replace('-',' ').split()
    k=2 if len(T)>2 and T[-2] in('בן','אבו','בר','די','דה','שם','הר','אבן','לב') else 1; L=T[-k:]; G=[z for z in T[:-k] if nq(z) not in TITLE]
    j=next((n for n in range(len(w)-k,0,-1) if all(like(x,y) for x,y in zip(w[n:n+k],L))),None)
    if j is None: j=next((n for n in range(len(w)-1,0,-1) if difflib.SequenceMatcher(None,nq(w[n]),nq(L[-1])).ratio()>=.7),None) if k==1 else None
    if j is None: return None
    g=[z for z in w[:j] if z and nq(z) not in TITLE]
    new=[z for z in g if not any(like(z,y) for y in G)]
    if len(g)<=len(G) or t in SKIPT or any(nq(z) in NOT for z in new) or L[-1][:1]=='מ' and re.search('^מ(?!א?ר|א?י|ל|נ|ו?ז|ח|ש|ט|ק|ב|צ|ע|ד|ג|ס|כ|ה|ו)',L[-1]): return None
    # (the third: every name of the title is there, and the first one first: a middle name was left out, and not "Mendel" for Menachem Mendel)
    return g,L,all(any(like(x,y) for y in g) for x in G) and bool(G) and nq(g[0])==nq(G[0])
if __name__=='__main__':
    P=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../web/data/family.json')))['p']; n=0
    for i,x in enumerate(P):
        if not x.get('a'): continue
        r=full(x['a'])
        if r: n+=1; print(('CARD' if r[2] else 'PROF')+(' map ' if x.get('c') else ' --- '),x['n'][0],'|',x['a'],'|',' '.join(r[0]),'+',' '.join(r[1]),'|',(x.get('u') or ['',''])[1])
    print(n)
