# The lines of yichus the teshuros give, set against the tree.
#
# For each "X is the son of Y", the tree is asked whether it has both of them and whether it already
# knows they are father and son. The ones it has but has not joined are the find: a father and a son
# both standing on the tree with nothing between them, and a booklet that says there is.
#
#   python3 -I kin.py BODY.json > kin.json
import json,os,re,sys,collections
R='/home/user/shluchim/'
P=json.load(open(R+'web/data/family.json'))['p']
H='\u05d0-\u05ea'
def hb(s):
    s=re.sub(r'[\u0591-\u05c7\u05f3\u05f4\'"]','',s or '')
    return re.sub(r'[\u05da\u05dd\u05df\u05e3\u05e5]',lambda m:'\u05db\u05de\u05e0\u05e4\u05e6'['\u05da\u05dd\u05df\u05e3\u05e5'.index(m.group())],s)
TTL={'רבי','הרב','הרה','ר','כ"ק','אדמו"ר','הרהח','הרהת','מרת','הגאון','החסיד','הקדוש','המשפיע'}
def bare(n):
    w=[x for x in re.sub(r'["\']','',n).split() if x not in TTL]
    w=[x for x in w if not re.match(r'^[מב]['+H+r']{4,}$',x) or len(w)<2]   # (of such-a-place: not a name)
    return [hb(x) for x in w]
# Every name on the tree is written both ways, so the tree itself says which Hebrew family name goes
# with which English one. That is what lets a Hebrew name in a teshura find an English name here.
HE2EN=collections.defaultdict(collections.Counter)
for p_ in P:
    n=p_.get('n') or ['','']
    e=re.sub(r'[^A-Za-z ]','',n[0] or '').split(); h=re.sub(r'["\']','',n[1] or '').split()
    if len(e)>1 and len(h)>1: HE2EN[hb(h[-1])][e[-1].lower()]+=1
HEFAM={k:v.most_common(1)[0][0] for k,v in HE2EN.items() if v}
def bones(w):
    w=w.lower()
    return re.sub(r'(?!^)[aeiouyh]','',re.sub(r'(.)\1+',r'\1',re.sub(r'w','v',re.sub(r'ck|c|q','k',re.sub(r'ph','f',re.sub(r'sch|sh','s',re.sub(r'ch|kh','h',re.sub(r'tz|ts','z',w))))))))or w
ENFAM=collections.defaultdict(list)
for i,p_ in enumerate(P):
    e=re.sub(r'[^A-Za-z ]','',(p_.get('n') or [''])[0] or '').split()
    if len(e)>1: ENFAM[bones(e[-1])].append(i)

BY=collections.defaultdict(list)
for i,p in enumerate(P):
    h=(p.get('n') or ['',''])[1]
    if not h: continue
    w=[hb(x) for x in re.sub(r'["\']','',h).split()]
    if w: BY[(w[0],w[-1])].append(i)
    if len(w)==1: BY[(w[0],w[0])].append(i)
def look(n):
    """the first name and the family name both, because one name alone pairs strangers"""
    w=bare(n)
    if len(w)<2: return []
    out=list(BY.get((w[0],w[-1]),[]))
    en=HEFAM.get(w[-1])                    # (the family name as the tree writes it in English)
    if en:
        for i in ENFAM.get(bones(en),[]):
            h=[hb(x) for x in re.sub(r'["\']','',(P[i].get('n') or ['',''])[1] or '').split()]
            if h and h[0]==w[0]: out.append(i)
    return list(dict.fromkeys(out))
def fam(n):
    w=bare(n)
    return w[-1] if len(w)>1 else ''
def samefam(a,b):
    fa,fb=fam(a),fam(b)
    if not fa or not fb: return False
    if fa==fb: return True
    ea,eb=HEFAM.get(fa),HEFAM.get(fb)
    return bool(ea and eb and bones(ea)==bones(eb))
b=json.load(open(sys.argv[1]))
have=[];link=[];part=[];none=[]
for f,r in b.items():
    for a,rel,c in r.get('kin',[])+[[x[0],'ben' if x[1]=='ben' else 'bas',x[2]] for x in r.get('ben',[])]:
        if rel in ('son','ben'): kid,par=a,c
        elif rel in ('daughter','bas'): kid,par=a,c
        elif rel=='father': kid,par=c,a
        elif rel=='mother': kid,par=c,a
        else: continue
        K,Pa=look(kid),look(par)
        rec={'f':f,'child':kid,'parent':par,'rel':rel}
        if not K or not Pa:
            rec['seen']=[len(K),len(Pa)]; (part if (K or Pa) else none).append(rec); continue
        joined=[(i,j) for i in K for j in Pa if j in (P[i].get('p') or [])]
        if joined: rec['tree']=joined[0]; have.append(rec)
        elif samefam(kid,par):    # (one family on both sides, or it is two strangers)
            rec['child_on']=K[:3]; rec['parent_on']=Pa[:3]; link.append(rec)
        else: rec['seen']=[len(K),len(Pa)]; part.append(rec)
print('lines of yichus read        :',len(have)+len(link)+len(part)+len(none),file=sys.stderr)
print('  the tree already joins them:',len(have),file=sys.stderr)
print('  both on the tree, not joined:',len(link),file=sys.stderr)
print('  only one of them on the tree:',len(part),file=sys.stderr)
print('  neither on the tree         :',len(none),file=sys.stderr)
json.dump({'have':have,'link':link,'part':part,'none':none},sys.stdout,ensure_ascii=False)
