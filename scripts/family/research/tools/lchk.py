# lchk.py: l'chaims of the last years whose parents (or grandparents) are too young for it
import json,pickle,datetime
S='/tmp/claude-0/s/483723518809/scratchpad/'; W='/home/user/shluchim/work/family/'
P=json.load(open(S+'w/cur.json')); P=P['p'] if isinstance(P,dict) else P
IDS=json.load(open(S+'w/work0/ids.json')); num={v:k for k,v in enumerate(IDS)}
X,up,MP=pickle.load(open(S+'w/work0/tsh.pkl','rb'))
def tp(i):
    while up[i]!=i: i=up[i]
    return i
def N(i):
    r=num.get(tp(i))
    while r is not None and P[r].get('to') is not None: r=P[r]['to']
    return r
nm=lambda r:(P[r]['n'][0] or '?')+'#%d'%r
L=json.load(open(W+'lch.json')); n=0
kids={}
for i,x in enumerate(P):
    if x.get('to') is not None: continue
    for q in x.get('p') or []:
        if q is not None and q>=0: kids.setdefault(q,[]).append(i)
def born(r):   # (a year he can't be older than: his own, or his father's and mother's plus 17)
    b=P[r].get('b') or 0; c=[b] if b>4000 else []
    for q in P[r].get('p') or []:
        if q is not None and q>=0 and (P[q].get('b') or 0)>4000: c.append(P[q]['b']+18)
        elif q is not None and q>=0:
            for z in P[q].get('p') or []:
                if z is not None and z>=0 and (P[z].get('b') or 0)>4000: c.append(P[z]['b']+37)
    return max(c) if c else None
for l in [z for z in L if z.get('d')]:
    y=int(l['d'][:4])+3760
    ps=[]
    for s in('a','b'):
        v=l[s]
        if isinstance(v,int):
            r=N(v)
            if r is None or r<0: continue
            ps+=[(q,nm(r)) for q in (P[r].get('p') or []) if q is not None and q>=0]
        else:
            for q in('pf','pm'):
                if v.get(q) is not None:
                    r=N(v[q])
                    if r is not None and r>=0: ps.append((r,' '.join((v['g'][0] or '?',v['s'][0] or ''))))
    for r,c in ps:
        b=born(r)
        if b and y-b<37: n+=1; print(y,'|',c,'| child of',nm(r),'b. not before',b,'| makes',y-b,'|',l['u'])
print(n)
