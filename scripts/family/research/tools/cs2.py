# compact: card person || article person | the line of the article that names him
import re,json,pickle,sys,collections
d=json.load(open('/home/user/shluchim/web/data/family.json')); P=d['p']; T=dict(pickle.load(open('/tmp/claude-0/s/934799549803/scratchpad/corpus.pkl','rb')))
kids=collections.defaultdict(list)
for i,p in enumerate(P):
    for q in p.get('p') or []:
        if q>=0: kids[q].append(i)
R=[]; 
for l in open(sys.argv[1]):
    m=re.match(r'(\w+) (\d+) #(\d+) (.*?)(\[\[.*?\]\])\s+\|\|  #(\d+) (.*)',l)
    if m: R.append((m[1],int(m[2]),int(m[3]),m[4],m[5],int(m[6]),m[7]))
cnt=collections.Counter(r[2] for r in R); lo,hi=int(sys.argv[2]),int(sys.argv[3]); want=set(sys.argv[4].split(',')); n=0
def line(i,j):
    hs=(P[i]['n'][1] or '').split(); hj=(P[j]['n'][1] or '').split()
    if not hj: return ''
    A=[q for q in (P[j].get('p') or []) if q>=0]; 
    for s in P[j].get('s') or []: A+=[q for q in (P[s].get('p') or []) if q>=0]+[s]
    A+=[j]+kids.get(j,[])[:3]
    best=''
    for q in A:
        a=P[q].get('a')
        if not a or q==i: continue
        s=T.get(a) or ''
        for h in re.finditer(re.escape(hj[-1]),s):
            st=s.rfind('\n',0,h.start())+1; en=s.find('\n',h.end()); z=re.sub(r'\s+',' ',s[st:en if en>0 else None])
            if any(w in z for w in hj[:-1]): 
                k=z.find(hj[-1]); z=z[max(0,k-60):k+75]; return a[:24]+': '+z
    return ''
for t,c,i,x,tw,j,y in R:
    if t not in want or cnt[i]>3: continue
    n+=1
    if not lo<=n<=hi: continue
    tw='/'.join(dict.fromkeys(re.findall(r"\['([^']*)'",tw.replace('"',"'"))))
    print(f"{i} {x.strip()} [{tw}] || {j} {re.sub(r'[ |]+$','',y)} || {line(i,j)}")
print(n)
