# l3.py N...: each man with his wives, her father, and every line about the two
import sys,json,pickle
P=json.load(open('w/cur.json')); P=P['p'] if isinstance(P,dict) else P
tx=pickle.load(open('w/tx.pkl','rb'))
def nm(i): return (P[i].get('n') or ['?','?'])[0] or '?'
def fa(i):
    f=(P[i].get('p') or [None])[0]; return nm(f)+'#%d'%f if f is not None and f>=0 else '-'
def pr(i): return '%s–%s'%(P[i].get('b') or '',P[i].get('d') or '') if P[i].get('b') or P[i].get('d') else ''
for a in sys.argv[1:]:
    i=int(a.lstrip('#'))
    while P[i].get('to') is not None: i=P[i]['to']
    x=P[i]; print('#%d'%i,nm(i),x['n'][1],pr(i),'art' if x.get('a') else '','@'+'/'.join(str(c[0]) for c in x.get('c',[])) if x.get('c') else '','| f',fa(i),'| k',', '.join(nm(k) for k in range(len(P)) if False))
    L=[('',t) for t in tx.get(i,[])]
    for s in x.get('s',[]):
        print('   w #%d'%s,nm(s),'| f',fa(s)); L+=[('w',t) for t in tx.get(s,[])]
    for t in x.get('t',[]): pass
    for o,t in L[:6]: print('     ',o,t[0],'|',t[1],'|',(t[5] or '')[:150])
