# src.py N [N ...]: every line an article has about a person (number of fam0), as the parser read it: (article, relation, line)
import sys,json,pickle,os,collections
S='/tmp/claude-0/s/483723518809/scratchpad/'; Q=S+'w/tx.pkl'
if not os.path.exists(Q):
    W='/home/user/shluchim/work/family/'
    F=json.load(open(W+'facts.json'))['facts']; FN={int(k):v for k,v in json.load(open(W+'fn.json')).items()}; O=json.load(open(W+'graph2.json'))
    X,up,fam,mi,SPEC=pickle.load(open(S+'w/work0/tree2.pkl','rb')); IDS=json.load(open(S+'w/work0/ids.json')); Y,up2,MP=pickle.load(open(S+'w/work0/tsh.pkl','rb'))
    def tp(i,u):
        while u[i]!=i: i=u[i]
        return i
    N={i:n for n,i in enumerate(IDS)}; GX={x['gx']:i for i,x in enumerate(X) if 'gx' in x}
    TX=collections.defaultdict(list)
    for k,g in FN.items():
        while 'to' in O[g]: g=O[g]['to']
        if g not in GX: continue
        n=N.get(tp(tp(GX[g],up),up2))
        if n is not None: TX[n].append(F[k])
    pickle.dump(dict(TX),open(Q,'wb'))
TX=pickle.load(open(Q,'rb'))
if __name__=='__main__':
    P=json.load(open(S+'w/fam0.json'))['p']
    for a in sys.argv[1:]:
        n=int(a.lstrip('#')); print(f'#{n}',*P[n]['n'],'|',P[n].get('a') or '')
        for f in TX.get(n,[]): print('   ',f[0],'|',f[1],'|',(f[5] or '')[:230] if len(f)>5 else f[1:])
