# a man's wife who has the name of his mother or of his son's wife (first name and maiden name or first name alone with same née)
import json
d=json.load(open('/home/user/shluchim/web/data/family.json')); P=d['p']
kids={}
for i,p in enumerate(P):
    for q in p.get('p') or []:
        if q is not None: kids.setdefault(q,[]).append(i)
def nm(i): return P[i]['n'][1] or P[i]['n'][0]
def first(i): return (P[i]['n'][0] or '').split()[0:1], (P[i]['n'][1] or '').split()[0:1]
def nee(i): return P[i].get('m')
out=[]
for i,p in enumerate(P):
    if p.get('x'): continue
    for w in p.get('s') or []:
        oth=[('mother',m) for m in (p.get('p') or []) if m is not None and P[m].get('x')]
        for k in kids.get(i,[]):
            if not P[k].get('x'): oth+=[('son wife',s) for s in P[k].get('s') or []]
        for k in (p.get('p') or []):
            if k is not None and not P[k].get('x'):
                for b in kids.get(k,[]):
                    if b!=i and not P[b].get('x'): oth+=[('brother wife',s) for s in P[b].get('s') or []]
        for t,o in oth:
            if o==w: out.append(('SAME PERSON',t,i,w,o)); continue
            a,b=P[w]['n'],P[o]['n']
            fa=[set((a[0] or '').lower().split()[:-1]),set((a[1] or '').split()[:-1])]; fb=[set((b[0] or '').lower().split()[:-1]),set((b[1] or '').split()[:-1])]
            same=(fa[0]&fb[0]) or (fa[1]&fb[1])
            na,nb=nee(w),nee(o)
            if same and na and nb and (na==nb or (na[1] and na[1]==nb[1]) or na[0]==nb[0]): out.append(('NEE',t,i,w,o))
            elif same and t!='brother wife' and fa[1]==fb[1]: out.append(('name',t,i,w,o))
for r in out:
    k,t,i,w,o=r
    print(k,'|',t,'|','#%d %s'%(i,P[i]['n'][0]),'| wife #%d %s née %s'%(w,P[w]['n'][0],nee(w)),'| other #%d %s née %s'%(o,P[o]['n'][0],nee(o)),'|',P[i].get('a') or '')
