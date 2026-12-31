# the finished file checked by itself: links both ways, years, loops
import json,collections
D=json.load(open('/home/user/shluchim/web/data/family.json')); p=D['p']; M=json.load(open('/home/user/shluchim/web/data/family-map.json')); bad=collections.Counter(); ex=collections.defaultdict(list)
def no(k,*a): bad[k]+=1; ex[k].append(a)
nm=lambda i:p[i]['n'][0] or f'#{i}'
for i,x in enumerate(p):
    for y in x.get('s',[]):
        if i not in p[y].get('s',[]): no('marriage told one way',nm(i),nm(y))
        if bool(x.get('x'))==bool(p[y].get('x')): no('couple of one sex',nm(i),nm(y))
    if 'p' in x:
        f,m=x['p']
        if f>=0 and p[f].get('x'): no('father is a woman',nm(i),nm(f))
        if m>=0 and not p[m].get('x'): no('mother is a man',nm(i),nm(m))
        for q in (f,m):
            if q>=0 and x.get('b') and p[q].get('b') and not 14<=x['b']-p[q]['b']<=75: no('age of parent',nm(i),x['b'],nm(q),p[q]['b'])
        if f>=0 and x.get('b') and (p[f].get('d') or 0)>1 and x['b']>p[f]['d']+1: no('born after father',nm(i),x['b'],nm(f),p[f]['d'])
    if (x.get('b') or 0)>2300 and (x.get('d') or 0)>1 and not 0<=x['d']-x['b']<=112: no('lifetime',nm(i),x['b'],x['d'])
    s={i};q=[i]
    while q:
        for r in p[q.pop()].get('p',[]):
            if r==i: no('own forefather',nm(i)); q=[]; break
            if r>=0 and r not in s: s.add(r); q.append(r)
    if 'p' in x and min(x['p'])>=0 and x['p'][1] not in p[x['p'][0]].get('s',[]): no('parents not a couple',nm(i),nm(x['p'][0]),nm(x['p'][1]))
print(len(p),dict(bad)); [print(k,v[:9]) for k,v in ex.items()]
M.pop('_f',None)
for k,v in M.items():
    if len(v)<3: continue   # (a former head: his number alone)
    me,f,m=v[:3]
    if [f,m]!=(p[me].get('p') or [-1,-1]): print('map file differs',k); break
rb=next(x for x in p if x['n'][0]=='The Rebbe'); print([p[q]['n'][0] for q in rb['p']],[[p[s]['n'][0] for s in p[q]['s']] for q in rb['p']])
# ---- who stands where he shouldn't: a man on the tree twice, a listing by itself, the owner's own family (each was once wrong)
import doubles
N=doubles.new(p); print('couples who may stand twice (doubles.py):',len(N)); [print('  ',q,r,a,' == ',b) for q,r,a,b,i,j in N[:12]]
for n in('Yechezkel Binstok',):   # (the page opens at him)
    w=[i for i,x in enumerate(p) if x['n'][0]==n]
    if len(w)!=1 or min(p[w[0]].get('p') or [-1])<0 or not p[w[0]].get('c'): print('!! THE ONE THE PAGE OPENS AT:',n,'stands',len(w),'times;',[(bool(p[i].get('p')),p[i].get('c')) for i in w])
L=collections.Counter(tuple(c) for x in p for c in x.get('c') or []); tw=[k for k,v in L.items() if v>1]; print('listings two people have:',len(tw),tw[:6])
kd={q for x in p for q in x.get('p') or [] if q>=0}; by=collections.Counter(x['n'][0] for x in p)
print('listed on the map, tied to nobody, and another by that name stands on the tree:',sum(1 for i,x in enumerate(p) if x.get('c') and not x.get('s') and max(x.get('p') or [-1])<0 and i not in kd and by[x['n'][0]]>1))
