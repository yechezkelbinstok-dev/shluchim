import sys,pickle,re
T=dict(pickle.load(open('/tmp/claude-0/s/934799549803/scratchpad/corpus.pkl','rb')))
for a in sys.argv[1:]:
    t,_,k=a.partition('|'); L=[x for x in T if x==t] or [x for x in T if x.startswith(t)][:2]
    if not L: print('--',t,'?'); continue
    for x in L:
        s=T[x]; o=[]
        if k:
            for m in re.finditer(k,s):
                o.append(s[max(0,m.start()-70):m.end()+110].replace('\n',' / '))
                if len(o)>2: break
        else:
            m=re.search('==+ ?משפחתו',s); o=[s[m.start():m.start()+500].replace('\n',' / ')] if m else [s[:200]]
        print('--',x); [print('    ',z) for z in o]
