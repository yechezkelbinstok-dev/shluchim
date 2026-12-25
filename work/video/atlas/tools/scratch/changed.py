# which 500-frame pieces of each clip have another picture under the new plan: names on (towns, lands) and the lands' ways
import json,sys,numpy as np
A,B=sys.argv[1:3]; N={1:[('alter_rebbe',0,22377),('mitteler_rebbe',22377,4795),('tzemach_tzedek',27172,5176),('maharash',32348,1801),('rashab',34149,10320),('frierdiker_rebbe',44469,10613)],2:[('rr1930',0,15881),('poland',15881,7090),('france',22971,6401),('chicago',29372,2859),('paris',32231,4400)]}
for p in (1,2):
    a,b=(json.load(open(f'{q}/names_plan/part{p}.json')) for q in (A,B)); za,zb=(np.load(f'{q}/names_plan/ways{p}.npz') for q in (A,B)); T=sum(n for *_,n in N[p]); bad=np.zeros(T+1,bool); why={}
    def on(r): 
        o=np.zeros(T+1,bool)
        for x,y,*_ in (r or {}).get('on',[]): o[max(0,x-40):y+40]=1
        return o
    def mark(m,n):
        nonlocal_=np.nonzero(m)[0]; bad[nonlocal_]=1
        for k in np.unique(nonlocal_//500): why.setdefault(int(k),set()).add(n)
    for n in set(a['towns'])|set(b['towns']):
        x,y=a['towns'].get(n),b['towns'].get(n)
        if x!=y:
            if x and y and {k:v for k,v in x.items() if k!='on'}=={k:v for k,v in y.items() if k!='on'}: d=on(x)^on(y); mark(np.convolve(d,np.ones(161),'same')>0,n)
            else: mark(on(x)|on(y),n)
    la,lb=({(q['name'],q['d'][0]):q for q in P['lands'].values()} for P in (a,b))
    for n in set(la)|set(lb):
        x,y=la.get(n),lb.get(n); k='w'+f'{n[0]}|{n[1]}'.replace('\n','~')
        if (x or {}).get('on')!=(y or {}).get('on'): mark(np.convolve(on(x)^on(y),np.ones(161),'same')>0,n[0])
        if k in za.files and k in zb.files and x and y:
            d=np.abs(za[k]-zb[k]).max(1)>.3; f=za['fr'][d]; m=np.zeros(T+1,bool)
            for v in f: m[max(0,v-12):v+12]=1
            mark(m&on(x),n[0])
        elif (k in za.files)!=(k in zb.files): mark(on(x)|on(y),n[0])
    for c,o,n in N[p]:
        K=[k for k in range(0,n,500) if bad[o+k:o+min(n,k+500)].any()]
        if K: print(c,' '.join(f'{k:05d}' for k in K),'|',sorted({w.replace('\n',' ') for q in why for w in why[q] if any((o+k)//500<=q<=(o+k+499)//500 for k in K)}))
