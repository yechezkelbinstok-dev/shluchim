# The Anash obituaries against the tree: who on the tree they are about, and the year he passed away.
#
# An obituary gives the name, the day, the wife or husband, and the married children with the towns
# they live in. The children are what makes a match sure: two of them by name in the right family is
# not a coincidence. The day is written without a year, so the year comes from the day the notice
# was published, turned into a Jewish year.
#
#   python3 -I tree.py NAMED.json > obits-tree.json
import json,os,re,sys,collections,datetime
from pyluach import dates
R='/home/user/shluchim/'
P=json.load(open(R+'web/data/family.json'))['p']
def bones(w):
    w=w.lower()
    return re.sub(r'(?!^)[aeiouyh]','',re.sub(r'(.)\1+',r'\1',re.sub(r'w','v',re.sub(r'ck|c|q','k',re.sub(r'ph','f',re.sub(r'sch|sh','s',re.sub(r'ch|kh','h',re.sub(r'tz|ts','z',w))))))))or w
# keyed by the first name and the family name, because a middle name is written in one place and
# left out in another, and the spelling of neither is fixed
def key(e):
    w=re.sub(r'[^A-Za-z ]','',e or '').split()
    return (bones(w[0]),bones(w[-1])) if len(w)>1 else None
BY=collections.defaultdict(list)
for i,p in enumerate(P):
    k=key((p.get('n') or [''])[0])
    if k: BY[k].append(i)
def kidsof(i):
    out=[]
    for j,q in enumerate(P):
        if i in (q.get('p') or []): out.append(j)
    return out
KID=collections.defaultdict(list)
for j,q in enumerate(P):
    for a in (q.get('p') or []):
        if isinstance(a,int) and 0<=a<len(P): KID[a].append(j)
MON={'tishrei':1,'cheshvan':2,'marcheshvan':2,'kislev':3,'teves':4,'tevet':4,'teveth':4,'shevat':5,'shvat':5,
     'adar':6,'adar i':6,'adar ii':7,'nissan':8,'nisan':8,'iyar':9,'iyyar':9,'sivan':10,'tammuz':11,'tamuz':11,
     'av':12,'menachem av':12,'elul':13}
def hyear(post,d):
    """the Jewish year the notice falls in: from the day it was published"""
    try: y,m,dd=(int(x) for x in post.split('-')[:3])
    except Exception: return None
    try: return dates.GregorianDate(y,m,dd).to_heb().year
    except Exception: return None
a=json.load(open(sys.argv[1]))
real=[x for x in a if re.match(r'^\s*BD',x['title'],re.I) or x.get('d') or x.get('age')]
sure=[];part=[];no=[]
for x in real:
    nm=x['name']
    if len(nm.split())<2: continue
    hits=BY.get(key(nm),[])
    fam=bones(nm.split()[-1]) if nm.split() else ''
    want={bones(c[0]) for c in (x.get('children') or []) if c and c[0]}
    sp=(x.get('wife') or x.get('husb') or [''])[0]
    best=None
    for i in hits:
        kn=[((P[k].get('n') or [''])[0] or '').split() for k in KID.get(i,[])]
        ks={bones(w[-1]) for w in kn if w}
        gv={bones(w[0]) for w in kn if w}
        agree=len(want & (ks|gv))
        spouse=0
        for j in (P[i].get('s') or []):
            if isinstance(j,int) and sp and bones(sp) in bones(((P[j].get('n') or [''])[0] or ' ')): spouse=1
        sc=agree*2+spouse
        if best is None or sc>best[0]: best=(sc,i,agree,spouse)
    y=hyear(x.get('post',''),x.get('d',''))
    rec={'name':nm,'u':x['u'],'day':x.get('d',''),'year':y,'kids':len(x.get('children') or []),'born':x.get('b','')}
    if best and (best[2]>=2 or (best[2]>=1 and best[3])):
        rec['tree']=best[1]; rec['on']=P[best[1]]['n'][0]; rec['has_year']=bool(P[best[1]].get('d')); sure.append(rec)
    elif best and best[0]>0:
        rec['tree']=best[1]; rec['on']=P[best[1]]['n'][0]; part.append(rec)
    else: no.append(rec)
print('obituaries that are really obituaries :',len(real),file=sys.stderr)
print('  sure on the tree                    :',len(sure),'   of them the tree has no year for:',sum(1 for r in sure if not r['has_year']),file=sys.stderr)
print('  one thing agrees                    :',len(part),file=sys.stderr)
print('  nothing to go on                    :',len(no),file=sys.stderr)
json.dump({'sure':sure,'part':part,'none':no},sys.stdout,ensure_ascii=False)
