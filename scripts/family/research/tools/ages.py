# ages.py: years that can't be together: each one's year of birth is held between what his own dates, his wedding, his parents' wedding, his children's years allow; says where the two ends cross
import json,re,pickle,collections,sys
W='/home/user/shluchim/work/family/'; S='/tmp/claude-0/s/483723518809/scratchpad/'
P=json.load(open('/home/user/shluchim/web/data/family.json'))['p']; I=json.load(open(W+'info.json')); IDS=json.load(open(W+'ids.json')); num={v:k for k,v in enumerate(IDS)}
I={int(k):v for k,v in (I.items() if isinstance(I,dict) else enumerate(I)) if v}
X,up,MP=pickle.load(open(W+'tsh.pkl','rb'))
Y=re.compile(r'\b(5[2-7]\d\d)\b')
wed={}   # (a,b) -> year
one={}   # a -> year of his (first) wedding where the wife isn't told
for i,v in I.items():
    for e in v.get('e') or []:
        if e[2]=='Married':
            y=Y.search(e[0] or '')
            if not y: continue
            y=int(y[1])
            if len(e)>4 and isinstance(e[4],int): wed[tuple(sorted((i,e[4])))]=y
            else: one[i]=min(y,one.get(i,9999))
def tp(i):
    while up[i]!=i: i=up[i]
    return i
for l in json.load(open(W+'lch.json')):
    if l.get('k')=='couple' and l.get('d') and isinstance(l['a'],int) and isinstance(l['b'],int):
        a,b=num.get(tp(l['a'])),num.get(tp(l['b']))
        if a is not None and b is not None: wed.setdefault(tuple(sorted((a,b))),int(l['d'][:4])+3760)
# (pairs of lch: found by the couple's names on the tree)
nm=lambda r:(P[r]['n'][0] or '?')+'#%d'%r
own={}
for i,x in enumerate(P): own.setdefault(x['n'][0],[]).append(i)
for l in json.load(open(W+'lch.json')):
    if l.get('k')=='pair' and l.get('d'):
        def g(s):
            v=l[s]
            if isinstance(v,int): r=num.get(tp(v)); return [r] if r is not None else []
            return own.get(' '.join(z for z in(v['g'][0],v['s'][0]) if z),[])
        A,B=g('a'),g('b')
        c=[(a,b) for a in A for b in P[a].get('s',[]) if (b in B or not isinstance(l['b'],int) and P[b]['n'][0].split()[:1]==(l['b']['g'][0] or '').split()[:1])]
        if len(c)==1: wed.setdefault(tuple(sorted(c[0])),int(l['d'][:4])+3760)
print(len(wed),'weddings of two,',len(one),'of one')
N=len(P); lo=[0]*N; hi=[9999]*N; wl=['']*N; wh=['']*N
def L(i,v,w):
    if v>lo[i]: lo[i]=v; wl[i]=w; return 1
    return 0
def H(i,v,w):
    if v<hi[i]: hi[i]=v; wh[i]=w; return 1
    return 0
for i,x in enumerate(P):
    b=x.get('b') or 0; d=x.get('d') or 0
    if b>3000: L(i,b,f'b {b}'); H(i,b,f'b {b}')
    if d>3000: H(i,d,f'd {d}'); L(i,d-108,f'd {d}')
    if i in one: H(i,one[i]-15,f'm {one[i]}'); L(i,one[i]-60,f'm {one[i]}')
for (a,b),y in wed.items():
    for i in(a,b): H(i,y-15,f'm {y}'); L(i,y-75,f'm {y}')
bad=[]
def run():
    ch=1; n=0
    while ch and n<60:
        ch=0; n+=1
        for i,x in enumerate(P):
            f,m=(x.get('p') or [-1,-1])
            for q,mn,mx in((f,15,82),(m,14,54)):
                if q<0: continue
                if lo[q]>3000 and lo[q]<=hi[q]: ch|=L(i,lo[q]+mn,f'{nm(q)} ({wl[q]})')
                if hi[q]<9999 and lo[q]<=hi[q]: ch|=H(i,hi[q]+mx,f'{nm(q)} ({wh[q]})')
                if hi[i]<9999 and lo[i]<=hi[i]: ch|=H(q,hi[i]-mn,f'child {nm(i)} ({wh[i]})')
                if lo[i]>3000 and lo[i]<=hi[i]: ch|=L(q,lo[i]-mx,f'child {nm(i)} ({wl[i]})')
            if f>=0 and m>=0:
                y=wed.get(tuple(sorted((f,m))))
                if y: ch|=L(i,y,f'parents {nm(f)} {nm(m)} m {y}')
            if f>=0 and (P[f].get('d') or 0)>3000: ch|=H(i,P[f]['d']+1,f'father {nm(f)} d {P[f]["d"]}')
            if m>=0 and (P[m].get('d') or 0)>3000: ch|=H(i,P[m]['d'],f'mother {nm(m)} d {P[m]["d"]}')
run()
R=[(lo[i]-hi[i],i) for i in range(N) if lo[i]>hi[i]]
for k,i in sorted(R,reverse=True): print(k,'|',nm(i),'| not before',lo[i],wl[i],'| not after',hi[i],wh[i])
print(len(R))
