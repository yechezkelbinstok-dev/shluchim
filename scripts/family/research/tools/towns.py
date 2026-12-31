# the likely doubles again, with the towns the l'chaim posts give each one's children, and the towns of their own cards and homes
import sys,json,os,re
sys.argv=['x','/tmp/claude-0/s/934799549803/scratchpad/fam39743.json']; from st2 import *
D=json.load(open(F)); DD='/home/user/shluchim/data/'; A=json.load(open(DD+'lchaims.json')); M=json.load(open(DD+'mazal.json'))
from collections import defaultdict
nz=lambda s:re.sub(r'(.)\1+',r'\1',re.sub('[aeiouy]+','',re.sub(r"[^a-z]",'',(s or '').lower().replace('ch','h').replace('kh','h').replace('tz','z').replace('w','v').replace('c','k'))))
R=defaultdict(list)
for l in (A,M['e']):
    for z in l:
        for a,b in(('g','gf'),('k','kf')):
            if z.get(b): R[nz(z[a][1])].append((z[a][0],z[a][1],z[a][2] if len(z[a])>2 else '',z[b],z['d'][:4]))
def rows(i):
    """posts of i's children, by the child's name and the father's"""
    out=[]
    for k in K[i]:
        x=P[k]; e=x['n'][0].split()
        if not e: continue
        sur=(x.get('m') or [None])[0] or ' '.join(e[-(x.get('k') or [1])[0]:])
        g=nz(e[0])
        for a,s,t,f,y in R.get(nz(sur),[]):
            ga=[nz(q) for q in re.split(r'[^A-Za-z]+',a) if q and q!='_']
            if any(q and (q==nz(w)) for q in ga for w in e[:2]): out.append((a.replace(' _',''),t,f,y))
    return list(dict.fromkeys(out))
CT=lambda t:re.sub(r'\s+',' ',re.sub(r'[,(].*','',(t or ''))).strip().lower()
def pl2(i):
    x=P[i]; o=set()
    for c in x.get('c') or []: o.add(D['h'][c[0]][0].lower())
    if x.get('l') is not None: o.add((D['pl'][x['l']][0] or '').lower())
    return o-{''}
if __name__=='__main__':
    out=json.load(open('st2.json')); a=[]
    for w,i,j,b,m,e in out:
        ri,rj=rows(i),rows(j); ti={CT(r[1]) for r in ri}|pl2(i); tj={CT(r[1]) for r in rj}|pl2(j)
        for k in K[i]: ti|=set()
        a.append((w,i,j,m,e,sorted(ti-{''}),sorted(tj-{''}),ri[:5],rj[:5]))
    json.dump(a,open('st3.json','w'),ensure_ascii=False)
    same=[x for x in a if set(x[5])&set(x[6])]; print(len(a),'same town',len(same))
    for w,i,j,m,e,ti,tj,ri,rj in same: print(f"{w} e{e} of{m} | {i} {n(i)} {g(i) if 0 else ''}{[r[0]+' '+r[3]+' '+r[1][:18] for r in ri][:3]} >{[n(k) for k in K[i]][:4]} | {j} {n(j)} {ti} {tj} <{'&'.join(n(q) for q in par(j))} ={','.join(n(q) for q in P[j].get('s') or [])} >{[n(k) for k in K[j]][:5]} {[r[0]+' '+r[3]+' '+r[1][:18] for r in rj][:3]}"[:520])
