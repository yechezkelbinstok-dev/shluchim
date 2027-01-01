# Years from Geni for people the tree has none for.
#
# Geni was walked out from our own families, so its people are largely our people; data/geni-years.json
# holds the years for those the tree had none for. Who each row is was settled by matching Geni to the
# tree on name and year together, then spreading outward through parents, husbands, wives and children
# - a man whose father and wife both match is the right man, which a name alone never tells you.
#
# The rows are kept by his name and his parents' names, not by tree number: the tree is renumbered at
# every build, and a file keyed by number lands its facts on other people the next morning.
#
# A Hebrew year covers two Gregorian ones and Geni gives only the Gregorian year, so the Hebrew year
# is the Gregorian plus 3760. That is what the years already on the tree from this source use, in
# 2,893 cases of 2,992, so this stays with them rather than inventing a second convention.
import json,collections,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../')
Y=json.load(open(R+'data/geni-years.json'))['y']
F=json.load(open(R+'web/data/family.json')); P=F['p']
nm=lambda i:(P[i]['n'][0] or P[i]['n'][1] or '')
KID=collections.defaultdict(list)
for i,p in enumerate(P):
    for z in (p.get('p') or []):
        if z is not None and z>=0: KID[z].append(i)
BY=collections.defaultdict(list)
for i,p in enumerate(P):
    ps=[nm(z) for z in (p.get('p') or []) if z is not None and z>=0]
    BY[(nm(i),ps[0] if ps else '',ps[1] if len(ps)>1 else '')].append(i)
def sits(i,f,y):
    """does the year sit right with the rest of his family"""
    p=P[i]; b,d=p.get('b'),p.get('d')
    if f=='b':
        if d and not (0<d-y<=110): return False
        for z in (p.get('p') or []):
            if z is not None and z>=0 and P[z].get('b') and not (12<=y-P[z]['b']<=70): return False
        for z in KID.get(i,()):
            if P[z].get('b') and not (12<=P[z]['b']-y<=70): return False
    else:
        if b and not (0<y-b<=110): return False
        for z in KID.get(i,()):
            if P[z].get('b') and y<P[z]['b']: return False
    return True
c=collections.Counter(); hit=False
for name,fa,mo,b,d,who in Y:
    ids=BY.get((name,fa,mo)) or []
    if len(ids)!=1: c['nobody of that name and parents' if not ids else 'more than one of them']+=1; continue
    i=ids[0]
    for f,y in (('b',b),('d',d)):
        if not y: continue
        if P[i].get(f): c['the tree has one now']+=1; continue
        if not sits(i,f,y): c['quarrels with his family']+=1; continue
        P[i][f]=y; c['born added' if f=='b' else 'passing added']+=1; hit=True
for k,v in sorted(c.items()): print('%-34s %d'%(k,v))

# Parents Geni has for people on our tree who are missing one. Nearly all are mothers: the tree
# often carries a man's father and not his mother, and a family tree that names only fathers is
# half a tree. Only where that side is empty, never beside a parent already there, and Geni's empty
# stand-ins - Unknown, a bare question mark, a single letter - are left out.
A=json.load(open(R+'data/geni-parents.json'))['p']
WHO=collections.defaultdict(list)
for i,p in enumerate(P):
    WHO[(nm(i),tuple(sorted(nm(z) for z in (p.get('p') or []) if z is not None and z>=0)))].append(i)
a=collections.Counter()
for child,had,g,h,x,b,d,who in A:
    ids=WHO.get((child,tuple(sorted(had)))) or []
    if len(ids)!=1: a['not one child of that name']+=1; continue
    i=ids[0]; p=P[i]
    pr=p.get('p')
    if pr is None: pr=p['p']=[-1,-1]          # (a parent nobody knows is -1 here, not a blank)
    slot=1 if x else 0
    if pr[slot] is not None and pr[slot]>=0: a['that side is filled now']+=1; continue
    j=len(P)
    q={'n':[g,h]}
    if x: q['x']=1
    if b: q['b']=b
    if d: q['d']=d
    other=pr[1-slot]
    if other is not None and other>=0:
        q['s']=[other]; P[other].setdefault('s',[]).append(j)      # (his wife, and he hers)
    P.append(q); pr[slot]=j; a['parent added']+=1; hit=True
for k,v in sorted(a.items()): print('%-34s %d'%(k,v))
if hit: json.dump(F,open(R+'web/data/family.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
