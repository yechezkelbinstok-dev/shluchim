# pairs2.py: the pairs of pairs.py that an article settles, by rule; the others left to be read.   out: w/pairs.auto (i j rule), w/pairs.read
import sys,re,json
sys.argv=[sys.argv[0]]+sys.argv[1:]
import pairs as Q
from pairs import *
AND=r"(?:[ ,\"'()א-ת]{0,40}?)"
def giv_s(i):
    w=P[i]['n'][1].split(); k=P[i].get('k',[1,1]); n=k[1] if len(k)>1 else 1; return [z for z in (w[:-n] if n and len(w)>n else w) if z not in SKIPW]
def famw(i):
    w=P[i]['n'][1].split(); k=P[i].get('k',[1,1]); n=k[1] if len(k)>1 else 1; return w[-1].rstrip("'׳") if n and len(w)>n else ''
def near(t,a,b,d=70):
    """both words within d letters of each other"""
    for m in re.finditer(re.escape(a),t):
        z=t[max(0,m.start()-d):m.end()+d]
        if re.search(r'(?<![א-ת])[ולמבה]{0,2}'+re.escape(b)+r'(?![א-ת])',z): return z
    return None
def rule(i,j):
    """i told with his children, j as a husband (or both): what an article says that makes them one"""
    a,b=P[i],P[j]; g=giv_s(i); out=[]
    for k in ch[i]:
        t=tx(k)
        if not t: continue
        head=t[:1500]
        for w in b.get('s',[]):
            if named(w) and w not in a.get('s',[]):
                gw=giv_s(w)
                if gw and len(gw[0])>1:
                    z=near(head,g[0],' '.join(gw),60) or (len(gw)>1 and near(head,g[0],gw[0],45) and near(head,g[0],gw[-1],60))
                    if z: out.append(('R1',z))
            f=par(w,0)
            if f is not None and named(f) and famw(f):
                z=near(t,' '.join(giv_s(f)[:1]),famw(f),30)
                if z and re.search('בת|אמו|סבו|חותנ|חתנ|נכד|זקנו',z): out.append(('R2',z))
        fj=par(j,0)
        if fj is not None and named(fj) and par(i,0) is None and famw(fj):
            z=re.search(re.escape(g[0])+r'[^.]{0,60}?'+re.escape(' '.join(giv_s(fj)))+r'[^.]{0,25}',t)
            if z and len(g)+len(giv_s(fj))>2: out.append(('R4',z[0]))
    for w in b.get('s',[]):   # (her father's article names his child: "the parents of R' X")
        f=par(w,0)
        if f is None: continue
        t=tx(f)
        for k in ch[i]:
            if t and named(k):
                gk=giv_s(k); fk=famw(k)
                if len(gk)and fk:
                    z=re.search(re.escape(' '.join(gk))+r' '+re.escape(fk),t)
                    if z and not (par(k,1) is not None and par(k,1)==w): out.append(('R3',t[max(0,z.start()-70):z.end()+20]))
    return out
if __name__=='__main__':
    auto=[]; rest=[]; used=set()
    for sex in(False,):
        for sc,n,i,j in pairs(sex):
            r=rule(i,j)+rule(j,i)
            eq=giv(i)==giv(j)
            if r and eq: auto.append((i,j,r[0][0],r[0][1],sc,n))
            else: rest.append((i,j,sc,n,r))
    print(len(auto),'settled',collections.Counter(z[2] for z in auto),len(rest),'left')
    json.dump(auto,open(W+'pairs.auto','w'),ensure_ascii=False); json.dump(rest,open(W+'pairs.read','w'),ensure_ascii=False)
    for i,j,r,z,sc,n in auto:
        fn=lambda q:(P[q]['n'][0] or '?') if q is not None and q>=0 else '-'
        print(r,f"#{i}/#{j} {P[i]['n'][0]} f:{fn(par(i,0))}/{fn(par(j,0))} s:{','.join(fn(q)+'<'+fn(par(q,0)) for q in P[i].get('s',[]))}/{','.join(fn(q)+'<'+fn(par(q,0)) for q in P[j].get('s',[]))} k:{len(ch[i])}/{len(ch[j])} ~{A.get(i,'?')}/{A.get(j,'?')} «{z[:120]}»")
