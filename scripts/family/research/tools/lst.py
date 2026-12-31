# lst.py "Tennenhaus" ...: the map's listings by a name, and whether each stands on the tree (work0's X)
import pickle,json,sys,re
S='/tmp/claude-0/s/483723518809/scratchpad/'
X,up,MP=pickle.load(open(S+'w/work0/tsh.pkl','rb')); IDS=json.load(open(S+'w/work0/ids.json')); num={v:k for k,v in enumerate(IDS)}
P=json.load(open(S+'w/fam0.json'))['p']
def tp(i):
    while up[i]!=i: i=up[i]
    return i
own={}
for i,x in enumerate(X):
    if tp(i)==i and not x.get('gone'):
        for m in x['mp']: own[m]=i
if __name__=='__main__':
    sys.path.insert(0,S+'tools'); import f as F
    for q in sys.argv[1:]:
        w=q.split(); print('==',q); n=0
        for m,e in enumerate(MP):
            k=e['k'] or ''; v=k.split()
            b1={F.nf(z) for z in v}; b2={F.sk(z) for z in v}
            if all(F.nf(z) in b1 or F.sk(z) in b2 for z in w):
                i=own.get(m); r=num.get(i) if i is not None else None; n+=1
                if n<=25: print(' ',m,k,e['ls'],{a:b for a,b in e.items() if a not in('k','ls') and b},'| X',i,'#'+str(r) if r is not None else 'not kept', X[i].get('he') if i is not None else '')
