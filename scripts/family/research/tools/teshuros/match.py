# The couples the teshuros name, set against the tree.
#
# Each teshura is one wedding: his name, her name, both families, and the day. The tree is asked
# whether it already has that couple; where it does, the teshura confirms them and can give the day
# of the wedding, and where it does not, here is a couple and a date nobody has put on yet.
#
#   python3 -I match.py FRONT.json > match.json
import json,os,re,sys,collections
R='/home/user/shluchim/'
P=json.load(open(R+'web/data/family.json'))['p']
def bones(w):
    w=w.lower()
    return re.sub(r'(?!^)[aeiouyh]','',re.sub(r'(.)\1+',r'\1',re.sub(r'w','v',re.sub(r'ck|c|q','k',re.sub(r'ph','f',re.sub(r'sch|sh','s',re.sub(r'ch|kh','h',re.sub(r'tz|ts','z',w)))))))) or w
def hb(s):
    s=re.sub(r'[\u0591-\u05c7\u05f3\u05f4\'"]','',s or '')
    return re.sub(r'[ךםןףץ]',lambda m:'כמנפצ'['ךםןףץ'.index(m.group())],s)
MATE={}
BYH=collections.defaultdict(list)     # first hebrew given name -> people
for i,p in enumerate(P):
    h=(p.get('n') or ['',''])[1]
    if h: BYH[hb(h.split()[0])].append(i)
SUR=collections.defaultdict(set)      # english surname bones -> people
for i,p in enumerate(P):
    e=(p.get('n') or [''])[0]
    if e and len(e.split())>1: SUR[bones(e.split()[-1])].add(i)
def mates(i):
    return [j for j in (P[i].get('s') or []) if isinstance(j,int) and 0<=j<len(P)]
a=json.load(open(sys.argv[1]))
ok=[x for x in a if x.get('chosson') and x.get('kallah')]
sure=[];one=[];none=[]
for x in ok:
    hn=hb(x['chosson'].split()[0]); kn=hb(x['kallah'].split()[0])
    fams={bones(w) for w in x['n'] if len(w)>2}
    men=[i for i in BYH.get(hn,[]) if not P[i].get('x')]
    women=[i for i in BYH.get(kn,[]) if P[i].get('x')]
    ws=set(women); pairs=[]
    for i in men:
        for m in mates(i):
            if m in ws: pairs.append((i,m))
    fit=[(i,m) for i,m in pairs if (fams & {bones(((P[i].get('n') or [''])[0] or ' ').split()[-1])}) or not fams]
    if fit: sure.append({**x,'tree':fit[:3]})
    elif pairs: one.append({**x,'tree':pairs[:3]})
    else: none.append(x)
print('couples from the teshuros :',len(ok),file=sys.stderr)
print('  both on the tree, married, family agrees :',len(sure),file=sys.stderr)
print('  both on the tree and married, family not :',len(one),file=sys.stderr)
print('  not a couple on the tree                 :',len(none),file=sys.stderr)
json.dump({'sure':sure,'loose':one,'new':none},sys.stdout,ensure_ascii=False)
