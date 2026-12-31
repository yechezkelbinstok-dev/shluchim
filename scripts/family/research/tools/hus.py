import sys,re,json,pickle,collections
sys.path.insert(0,'/home/user/shluchim/scripts/family'); sys.argv=['x']
from en import *
from cross import FN,O
import cross as CR
X,up,fam,mi,SPEC=pickle.load(open(S+'tree2.pkl','rb')); GX={x['gx']:i for i,x in enumerate(X) if 'gx' in x}
def tp(i):
    while up[i]!=i: i=up[i]
    return i
def node(g):
    while 'to' in O[g]: g=O[g]['to']
    return tp(GX[g])
W=re.compile(r"(?:נשאה|נישאה|נשואה|התחתנה|נשא|נישא|התחתן|נשוי)(?![א-ת])([^.;]{0,60}?)\s(?:ל|עם |את )((?:הרב |ר' |רבי |מרת )?[א-ת'\"\- ]{2,60}?\sב\"ר\s[^.,;()]{3,50})")
seen=collections.Counter(); ex=collections.defaultdict(list)
for k,g in FN.items():
    f=CR.F[k]
    if f[1] not in('dau','sis','son','bro'): continue
    try: n=node(g)
    except KeyError: continue
    d=nq(f[5] or '') if 'nq' in globals() else f[5] or ''
    m=W.search(f[2]+' '+d)
    if not m: continue
    sp=[X[tp(y)].get('he') for y in X[n]['sp'] if not X[tp(y)].get('gone')]
    c='none' if not sp else 'oneword' if all(len((s or '').split())<2 for s in sp) else 'has'
    seen[f[1],c]+=1; ex[f[1],c].append((X[n].get('he'),sp,m[1],m[2]))
print(seen)
for k in ex:
    if k[1]!='has': print(k); [print('   ',z) for z in ex[k][:14]]
print([ (z) for z in ex['dau','has'][:12]])
# all facts whose text has ב"ר
print(sum('ב"ר' in (f[5] or '') for f in CR.F),'facts with b"r')
