import json,re,pickle,sys
d=json.load(open('/home/user/shluchim/web/data/family.json')); P=d['p']
T=dict(pickle.load(open('/tmp/claude-0/s/934799549803/scratchpad/corpus.pkl','rb')))
seen=set(); n=0; lo,hi=int(sys.argv[1]),int(sys.argv[2])
for l in open('wm.txt'):
    m=re.match(r"(\S+(?: PERSON)?) \| ([^|]+) \| #(\d+).*?\| wife #(\d+) .*? née (.*?) \| other #(\d+) .*? née (.*?) \| (.*)",l)
    k,t,i,w,ne,o,no,a=m.groups(); i,w,o=int(i),int(w),int(o)
    if t=='brother wife': continue
    if k=='name' and ne!='None' and no!='None': continue
    key=tuple(sorted((w,o)))
    if key in seen: continue
    seen.add(key); n+=1
    if not lo<=n<=hi: continue
    print('\n[%d]'%n,l.strip()[:330])
    fn=(P[w]['n'][1] or '').split()[0]
    arts=set()
    for x in (i,w,o)+tuple(P[o].get('s') or [])+tuple(q for q in (P[i].get('p') or []) if q is not None):
        if P[x].get('a'): arts.add(P[x]['a'])
    for a in arts:
        s=T.get(a) or ''
        for h in list(re.finditer(re.escape(fn),s))[:5]:
            print('   ',a,':',re.sub(r'\s+',' ',s[max(0,h.start()-75):h.end()+75]))
print(n)
