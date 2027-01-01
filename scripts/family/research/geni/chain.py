from clean import *
def path(a,t):   # from ours up to t
    prev={a:None};q=[a]
    for x in q:
        if x==t: break
        for y in up2.get(x,[]):
            if y not in prev: prev[y]=x;q.append(y)
    o=[];x=t
    while x is not None: o.append(x); x=prev[x]
    return o
def who(s,lo,hi): return 'g'+next(g for g,q in W.items() if 'hg' in q and s in q['g']+' '+q['f'] and lo<=(q['d'] or 0)<=hi)
D1=desc(up2); D0=desc(OLD)
def show(t,n=2):
    s=under2(D1,t); # the ones of ours the line enters through
    ent=[a for a in s if isinstance(a,int) and any(isinstance(q,str) and q in s or q==t for q in up2[a])]
    ent=sorted(((sum(1 for x in under2(D0,a)),a) for a in ent),reverse=True); print('##',name(t),years(t),'through',len(ent))
    for c,a in ent[:n]: print('  ',c,' <- '.join((name(x).split(' / ')[0][:34]+(str(years(x)[0] or '')+'-'+str(years(x)[1] or ''))) for x in reversed(path(a,t))))
