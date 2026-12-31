# a person told of only as somebody's father (mother): no parents, no card, no article; and another by that name who has a family but not that child
import json,re,collections,sys
P=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/home/user/shluchim/web/data/family.json'))['p']
K=collections.defaultdict(list)
for i,x in enumerate(P):
    for q in x.get('p') or []:
        if q>=0: K[q].append(i)
par=lambda i:[q for q in P[i].get('p') or [] if q>=0]
n=lambda i:P[i]['n'][0] or '?'
hs=lambda w:re.sub(r"[\"'׳״’‎]",'',w).replace('וו','ו').replace('יי','י')
import itertools
def sg(i):
    e,h=P[i]['n']; k=(P[i].get('k') or [1,1])[1]; w=[hs(t) for t in h.split()]
    if len(w)<=k: return None
    return tuple(w[len(w)-k:]),w[:len(w)-k]
SG=[sg(i) for i in range(len(P))]
BY=collections.defaultdict(list)
for i,s in enumerate(SG):
    if s: BY[re.sub('[אהוי]','',' '.join(s[0]))].append(i)
NICK=[{'דובער','דוב','בער','ברל','בערל'},{'מנחם','מענדל','מנדל','מענדי','מנדי'},{'יוסף','יוסי','יוסל','יאסי'},{'יצחק','איצקה','יצי','איציק'},{'שניאור','זלמן','זלמי','שניאור'},{'לוי','לייב','ליב','לייבל'},{'יהודה','לייב','ליב','יודי','לייבל','ליבל'},{'חיה','מושקא','מושקי'},{'אברהם','אברמי','אברהמל'},{'שלום','שולם'},{'ישראל','סרולי'},{'יעקב','יענקי','יענקל'},{'שרה','שרי'},{'דבורה','דבורי'},{'אהרן','אהרון','ארל'},{'משה','מוישי','מושי'}]
def tk(ws):
    o=set(ws)
    return o
def ok(a,b):
    """one a part of the other's names, or a nickname of it"""
    a,b=tk(a),tk(b)
    if a<=b or b<=a: return 2 if a==b else 1
    s,l=(a,b) if len(a)<=len(b) else (b,a)
    if all(t in l or any(t in q and q&l for q in NICK) for t in s): return 1
    return 0
def gen(i):
    x=P[i]
    if x.get('b'): return x['b'],0
    o=[]
    for d,l in ((-27,K[i]),(0,x.get('s') or []),(27,par(i))):
        for j in l:
            if P[j].get('b'): o.append(P[j]['b']+d)
    if o: return sum(o)/len(o),1
    for d,l in ((-27,K[i]),(0,x.get('s') or []),(27,par(i))):
        for j in l:
            for d2,l2 in ((-27,K[j]),(0,P[j].get('s') or []),(27,par(j))):
                for k in l2:
                    if k!=i and P[k].get('b'): o.append(P[k]['b']+d+d2)
    return (sum(o)/len(o),2) if o else (None,9)
G=[gen(i) for i in range(len(P))]
if __name__=='__main__':
    st=[i for i,x in enumerate(P) if SG[i] and not par(i) and not x.get('c') and not x.get('a') and K[i]]
    print('told of only as a parent:',len(st)); c1=[];c2=[]
    for i in st:
        c=[]
        for j in BY[re.sub('[אהוי]','',' '.join(SG[i][0]))]:
            if j==i or bool(P[j].get('x'))!=bool(P[i].get('x')) or not ok(SG[i][1],SG[j][1]): continue
            a,b=G[i],G[j]
            if a[0] and b[0] and abs(a[0]-b[0])>(12 if a[1]+b[1]<2 else 25): continue
            if par(j) or P[j].get('c') or P[j].get('a') or K[j] or P[j].get('s'): c.append(j)
        if len(c)==1: c1.append((i,c[0]))
        elif c: c2.append((i,c))
    print('one by that name:',len(c1),' several:',len(c2))
    json.dump([c1,c2],open('/tmp/claude-0/s/934799549803/scratchpad/stubs.json','w'))
