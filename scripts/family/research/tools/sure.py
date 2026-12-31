import json,re,collections
S='/tmp/claude-0/s/934799549803/scratchpad/'
O=json.load(open(S+'yz/o2n.json')); LP=json.load(open(S+'mz/final.json'))['p']; N=json.load(open('/home/user/shluchim/web/data/family.json'))['p']; L=json.load(open(S+'yz/list.json'))
by=collections.defaultdict(list); R=[]
for z in open(S+'yz/sure.txt').read().split(';'):
    m=re.match(r'\s*(\d+) d (.+?)\s*$',z); o=m[1]; dt=m[2]; y=int(dt[-4:]); n=O.get(o); 
    if n is None: print('LOST',o,LP[int(o)]['n']); continue
    if N[n]['n'][0]!=LP[int(o)]['n'][0]: print('name',LP[int(o)]['n'][0],'->',N[n]['n'][0])
    pd=N[n].get('d'); 
    if pd and pd not in(1,y): print('YEAR',n,N[n]['n'],pd,y)
    if N[n].get('b') and N[n]['b']>1 and not 1<y-N[n]['b']<112: print('AGE',n,N[n]['n'],N[n]['b'],y)
    by[y].append((n,dt)); R.append(n)
o=[]
for y in sorted(by): o.append(f'== yiz-{y} | COLlive, Yizkor: the souls we lost in {y} | https://collive.com/yizkor-the-souls-we-lost-in-{y}'); o+= [f'#{n} : ; d {d}' for n,d in by[y]]
open(S+'t8.txt','w').write('\n'.join(o)+'\n'); print(len(R),len(set(R)))
