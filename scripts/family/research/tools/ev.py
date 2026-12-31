# what the sources say of each likely double: the lines of the articles and the posts where either's name stands
import sys,json,re,os,glob,pickle
S='/tmp/claude-0/s/934799549803/scratchpad/'
C=S+'corpus.pkl'
if not os.path.exists(C):
    T=[]
    for r,_,fs in os.walk('/home/user/chabadpedia/articles'):
        for f in fs:
            t=open(os.path.join(r,f),errors='replace').read(); T.append((os.path.splitext(f)[0],re.sub(r"'''|''|\[\[(?:[^\]|]*\|)?|\]\]|<ref[^>]*/?>|</ref>",'',t)))
    pickle.dump(T,open(C,'wb'))
T=pickle.load(open(C,'rb'))
big=[];pos=[];o=0
for a,t in T: pos.append(o);big.append(t);o+=len(t)+1
big='\n'.join(big); import bisect
D='/home/user/shluchim/data/'; A=json.load(open(D+'lchaims.json')); M=json.load(open(D+'mazal.json'))
def alt(w):
    w=re.sub('[׳״’\'"]','',w)
    out=''
    for ch in w:
        out+={'ך':'[כך]','ם':'[מם]','ן':'[נן]','ף':'[פף]','ץ':'[צץ]'}.get(ch,ch)
        out+="['׳\"״]?"
    out=re.sub('וו','וו?',out)
    return out
def wiki(P,i,used,cap=4):
    h=P[i]['n'][1]; k=(P[i].get('k') or [1,1])[1]; w=h.split(); g,s=w[:-k],w[-k:]
    if not g: return []
    s=[x for x in s if x not in('הכהן','הלוי')] or s
    rx=re.compile(r'\s+'.join(map(alt,g))+r"[^\n.]{0,7}?"+r'\s+'.join(map(alt,s)))
    out=[]
    for m in rx.finditer(big):
        n=bisect.bisect(pos,m.start())-1
        if (n,m.start()//150) in used or T[n][0].startswith(('רשימת תלמידי','הרבי מליובאוויטש','תש')): continue
        used.add((n,m.start()//150)); a=T[n][0]
        out.append(f"{a}: …{big[max(0,m.start()-22):m.end()+34]}…".replace('\n',' / '))
        if len(out)>=cap: break
    return out
def posts(P,i,cap=4):
    e=P[i]['n'][0].split(); k=(P[i].get('k') or [1,1])[0]; s=e[-k:]; out=[]
    m=[re.compile(re.sub('[aeiouy]+','[aeiouy]*',re.sub(r'(.)\1',r'\1+',x.lower())),re.I) for x in s]
    f=e[0].lower()[:3]
    for l in (A,M['e']):
        for z in l:
            for a,b in(('g','gf'),('k','kf')):
                F=z.get(b) or ''
                if F and m[-1].fullmatch(z[a][1]) and f[:2] in F.lower(): out.append(f"{z['d'][:4]} {' '.join(z['g'])} [{z.get('gf','')}] + {' '.join(z['k'])} [{z.get('kf','')}]")
    return out[:cap]
if __name__=='__main__':
    P=json.load(open(S+'fam39743.json'))['p']
    for q in sys.argv[1:]:
        i,j=map(int,q.split(',')); u=set(); print(f"## {i} {P[i]['n'][0]} | {j} {P[j]['n'][0]}")
        for x in wiki(P,i,u,2)+wiki(P,j,u,2): print('   ',x[:200])
        for x in dict.fromkeys(posts(P,i,2)+posts(P,j,2)): print('   P',x[:120])
