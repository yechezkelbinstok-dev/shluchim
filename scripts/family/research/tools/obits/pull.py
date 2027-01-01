# Anash.org's obituaries -> one record each: who, when he was born and passed away, parents, wife or husband,
# children with their towns, brothers and sisters.
#   the obituaries come from https://anash.org/wp-json/wp/v2/posts?categories=95&per_page=100&page=N (category 95 is Obituary),
#   kept outside the repo. Every person's name in them is bold; the bold becomes a « marker, and a name is read backwards from it.
#   python3 -I pull.py PATH/anash-obits.json   ->  PATH/anash-facts.json
import json,re,sys,os
D=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.environ.get('S','.'),'anash-obits.json')
O=json.load(open(D,encoding='utf8'))
TTL=r"(?:R['’]|Reb|Rabbi|Rav|Harav|Horav|Hagaon|Hagaon|Mrs\.?|Mr\.?|Dr\.?|Hatomim|Ms\.?|Miss|Hachossid|Prof\.?|Rebbetzin|Chazzan|Chazan|Mdm\.?|Madame|Dayan|Mashpia|Mashbak)"
OK=re.compile(r"^(?:[A-Z][\w’'ʼ.\-]*|\([A-Z][^)]*\)|“[^”]*”|'[^']*'|ben|bas|bar|ha|hakohen|halevi|de|von|van|del|da)$")
SUF=re.compile(r"[,;:]$")
def cl(s):
    s=re.sub(r'\s+',' ',(s or '').replace('«',' ')).strip(' ,.;:-–—')
    while 1:
        t=re.sub(r'^(?:'+TTL+r')\s+','',s,flags=re.I)
        if t==s: break
        s=t
    s=re.sub(r"[,\s]*(?:a[\"'”’]?h|z[\"'”’]?l|ob[\"'”’]?m|hy[\"'”’]?d|shlita|sheyichye|shyichye|zt[\"'”’]?l)\.?$",'',s,flags=re.I)
    s=s.strip(' ,.;:-–—')
    return '' if re.fullmatch(TTL+r'?',s,re.I) or len(s)<2 else s
def back(seg):
    """the name that ends where seg ends"""
    w=seg.split(' '); out=[]
    for t in reversed(w[-7:]):
        if not t: continue
        if SUF.search(t): break
        if not OK.match(t): break
        out.insert(0,t)
        if len(out)>=6: break
    return cl(' '.join(out))
TOWN=re.compile(r'^\s*(?:\(([^)]{2,60})\)|[–—-]\s*([^,;\n(]{2,40}(?:,\s*[A-Za-z. ]{2,20})?)|of\s+([A-Z][^,;\n(]{2,40}(?:,\s*[A-Za-z. ]{2,20})?)|,\s*(?:of\s+)?([A-Z][a-z]+(?:[ \-][A-Z][a-z]+)*(?:,\s*[A-Z]{2})?)(?=[,;.]|\s+and\b))')
def people(seg,cap=40):
    out=[]
    for m in re.finditer('«',seg):
        n=back(seg[:m.start()])
        if not n or len(n)<2: continue
        t=TOWN.match(seg[m.end():])
        town=cl(next((g for g in t.groups() if g),'')) if t else ''
        if re.match(r'^(?:n[eé]e)\b',town,re.I): town=''
        out.append([n,town])
        if len(out)>=cap: break
    return out
def after(x,pat,stop):
    m=re.search(pat,x,re.I)
    if not m: return ''
    r=x[m.end():]; s=re.search(stop,r,re.I)
    return r[:s.start()] if s else r[:800]
STOP=r'\n\n|\bThe levaya\b|\bLevaya\b|\bShiva\b|\bBoruch\b|\bBaruch\b|\bThe family\b'
R=[]
for o in O:
    x=o['x']; rec={'u':o['u'],'post':o['d'],'title':o['t']}
    m=re.match(r'\s*(?:'+TTL+r'\s+)*(.+?),\s*(\d+)\s*(?:Months?|Years?)?\s*,?\s*(?:A[\"”’\']?H|OBM|Z[\"”’\']?L|HY[\"”’\']?D)?\s*$',o['t'],re.I)
    if m: rec['who'],rec['age']=cl(m[1]),int(m[2])
    else: rec['who']=cl(re.sub(r',?\s*(?:A[\"”’\']?H|OBM|Z[\"”’\']?L|HY[\"”’\']?D)\s*$','',o['t'],flags=re.I))
    MO=r'(Tishrei|Cheshvan|Marcheshvan|Kislev|Teves|Tevet|Shevat|Shvat|Adar(?:\s*(?:I|II|Aleph|Beis|Sheini))?|Nissan|Nisan|Iyar|Iyyar|Sivan|Tammuz|Menachem Av|Av|Elul)'
    m=re.search(r'passed away[^.\n]*?\b(\d{1,2})\s+'+MO+r'(?:[,\s]*(57\d\d))?',x,re.I) or re.search(r'\b(\d{1,2})\s+'+MO+r'[,\s]*(57\d\d)',x,re.I)
    if m: rec['d']=' '.join(p for p in m.groups() if p)
    m=re.search(r'\bborn\b[^.\n]{0,70}?\b(\d{1,2})\s+'+MO+r'[,\s]*(57\d\d)?',x,re.I)
    if m: rec['b']=' '.join(p for p in m.groups() if p)
    else:
        m=re.search(r'\bborn\b[^.\n]{0,90}?\b(5[67]\d\d)\b',x) or re.search(r'\bborn\b[^.\n]{0,90}?\b(1[89]\d\d|20[012]\d)\b',x)
        if m: rec['b']=m[1]
    seg=after(x,r'\bborn\b[^.\n]{0,110}?\bto\b',r'[.\n]') or after(x,r'\b(?:son|daughter) of\b',r'[.\n]')
    seg=re.split(r'\band (?:the )?(?:wife|husband) of\b|\bwho (?:served|was|passed)\b',seg,flags=re.I)[0] if seg else seg
    if seg:
        p=people(seg,3)
        if p: rec['parents']=p[:2]
    for k,p in (('wife',r'\bhis wife(?:,? of \d+ years)?,?\s*'),('husb',r'\bher husband(?:,? of \d+ years)?,?\s*')):
        m=re.search(p,x,re.I)
        if m:
            q=people(x[m.end():m.end()+90].split('\n')[0],2)
            if q: rec[k]=q[0]; break
    if 'wife' not in rec and 'husb' not in rec:
        m=re.search(r'\b(?:He|She) married\b',x,re.I)
        q=people(x[m.end():m.end()+90].split('\n')[0],2) if m else []
        if q: rec['wife' if re.search(r'\bHe married\b',x) else 'husb']=q[0]
    m=re.search(r'predeceased by (?:his|her) (?:husband|wife),?\s*',x,re.I)
    if m and not(rec.get('wife') or rec.get('husb')):
        q=people(x[m.end():m.end()+90].split('\n')[0],2)
        if q: rec['late_spouse']=q[0]
    seg=after(x,r'\b(?:and )?(?:their|his|her) (?:children|sons|daughters)(?:[^:\n]{0,40})?:?\s*',STOP) or after(x,r'\bsurvived by\b',STOP)
    if seg:
        seg=re.split(r'\bas well as\b|\band (?:over \d+ |more than \d+ |many )?(?:grand|great-grand)',seg,flags=re.I)[0]
        c=people(seg)
        if rec.get('wife'): c=[y for y in c if y[0]!=rec['wife'][0]]
        if rec.get('husb'): c=[y for y in c if y[0]!=rec['husb'][0]]
        if c: rec['children']=c
    seg=after(x,r'\b(?:also )?survived by[^.\n]{0,60}?(?:sibling|brother|sister)s?,?\s*',STOP)
    if seg:
        s=people(seg)
        if s: rec['sibs']=s
    R.append(rec)
json.dump(R,open(D.replace('anash-obits','anash-facts'),'w'),ensure_ascii=False,indent=0)
n=lambda k:sum(1 for r in R if r.get(k))
print(len(R),'obituaries | passing date',n('d'),'| born',n('b'),'| parents',n('parents'),'| spouse',n('wife')+n('husb'),'| children',n('children'),'| brothers/sisters',n('sibs'))
print('people named in all:',sum(len(r.get('children',[]))+len(r.get('sibs',[]))+len(r.get('parents',[])) for r in R))
