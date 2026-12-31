# listed.py's rows -> one line for each pair worth joining: OK (by itself) / ?? (to read)
import sys; sys.argv=['x','999']; sys.path.insert(0,'tools')
import listed as L, collections, re, json
P=L.P; MP=L.MP; giv=L.giv; nz=L.nz
byL=collections.defaultdict(list); byT=collections.defaultdict(list)
R=[]
for sc,mi,k,w,pls,i,n,why,ln in L.rows:
    if n is not None and P[n].get('to') is not None:
        n=P[n]['to']
    if n==i: continue
    if n is not None and P[n].get('x'): continue
    # both on the tree with different fathers: two people
    a=P[n] if n is not None else None; b=P[i]
    fa=(a.get('p') or [None,None])[0] if a else None; fb=(b.get('p') or [None,None])[0]
    if fa is not None and fa>=0 and fb is not None and fb>=0 and fa!=fb: continue
    if a and a.get('a') and b.get('a'): continue
    e=b['n'][0]; g1=giv(' '.join(k.split()[:-1])); g2=giv(' '.join(e.split()[:-1]))
    full=g1==g2; wife='wife' in why; other='otherwife' in why; rare='rare' in why
    place=sum(1 for z in why if z not in('wife','otherwife','rare'))
    city=any(q[2] and q[2] in why for q in pls); reg=any(q[4] and q[4] in why for q in pls); cty=any(q[6] and q[6] in why for q in pls)
    # his wife's names, all alike
    wn=[P[j]['n'][0] for j in b.get('s',[]) if (P[j].get('n') or [''])[0]]
    wf=False
    if w and wn:
        for z in wn:
            x,y=giv(' '.join(w.split()[:-1])),giv(' '.join(z.split()[:-1]))
            if x and y and (x<=y or y<=x): wf=True
    R.append(dict(mi=mi,k=k,w=w,pls=pls,i=i,n=n,full=full,wife=wife,wf=wf,other=other,rare=rare,city=city,reg=reg,cty=cty,ln=ln,sc=sc))
def strong(r): return (r['wf'] and not r['other'])*3+(r['wife'])*1+r['city']*4+r['reg']*2+r['cty']*1+r['full']*1+r['rare']*1-(r['other'] and not r['wf'])*4
for r in R: r['st']=strong(r); byL[r['mi']].append(r); byT[r['i']].append(r)
out=[]
for r in R:
    l=sorted((q['st'] for q in byL[r['mi']] if q is not r),reverse=True); t=sorted((q['st'] for q in byT[r['i']] if q is not r),reverse=True)
    r['l2']=l[0] if l else -9; r['t2']=t[0] if t else -9
    if r['st']<4: continue
    ok=(r['wf'] and r['wife'] or r['city']) and r['st']>r['l2'] and r['st']>r['t2'] and (r['rare'] or r['full'] or r['city'])
    out.append((ok,r))
if __name__=='__main__':
    out.sort(key=lambda z:(not z[0],-z[1]['st'],z[1]['k'].split()[-1]))
    for ok,r in out:
        i=r['i']; f=(P[i].get('p') or [None])[0]
        print('OK' if ok else '??',r['st'],r['l2'],r['t2'],'| @%s|%s'%(r['pls'][0][0] if r['pls'] else '-',r['k'].replace(' ','_')),'+',r['w'],'|',' / '.join('%s %s'%(q[1],(q[3] or q[5] or '').replace('US-','')) for q in r['pls'])[:70],'|tree','#%d'%r['n'] if r['n'] is not None else '-','|| #%d'%i,P[i]['n'][0],'f '+P[f]['n'][0] if f is not None and f>=0 else '','w '+','.join(P[j]['n'][0] or '?' for j in P[i].get('s',[])),'|',' // '.join(dict.fromkeys(l for l in r['ln'] if l))[:110])
    print(sum(1 for z in out if z[0]),len(out))
