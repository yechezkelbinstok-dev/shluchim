# chp.py "regex" [n] : where Chabadpedia says it (article: the text around); -t: titles only
import sys,re,os,glob,json,pickle
C='/tmp/claude-0/s/483723518809/scratchpad/w/chp.pkl'
if not os.path.exists(C):
    sys.path.insert(0,'/home/user/shluchim/scripts/family'); T={}
    for f in glob.glob('/home/user/chabadpedia/**/*',recursive=True):
        if os.path.isfile(f) and '/.git/' not in f and not f.endswith(('.md','.py')):
            try: T[os.path.relpath(f,'/home/user/chabadpedia')]=open(f,encoding='utf8').read()
            except Exception: pass
    pickle.dump(T,open(C,'wb'))
T=pickle.load(open(C,'rb')); a=[z for z in sys.argv[1:] if z[0]!='-' or len(z)>2]; r=re.compile(a[0]); n=int(a[1]) if len(a)>1 else 12; w=int(a[2]) if len(a)>2 else 160; k=0
for t,s in T.items():
    if t.endswith('.tsv') or t.startswith(('categories/','drafts/','tools/')): continue
    if '-t' in sys.argv:
        if r.search(t): print(t,len(s)); k+=1
    else:
        for m in r.finditer(s):
            print(f'[{t}]',re.sub(r'\s+',' ',s[max(0,m.start()-w):m.end()+w])); print(); k+=1
            if k>=n: break
    if k>=n: break
