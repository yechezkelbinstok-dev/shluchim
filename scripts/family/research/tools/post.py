# post.py 'Edelman Matusof' 'Shifren' ...: l'chaim, wedding and mazal tov posts with those family names (or any words) in them
import json,sys,re
D='/home/user/shluchim/data/'; A=json.load(open(D+'lchaims.json')); M=json.load(open(D+'mazal.json')); L=[(e,'L') for e in A]+[(e,'E') for e in M['e']]
B=[(k,v) for k,v in M.items() if k!='e']
def s(z): return ' '.join(str(v) for v in z)
for q in sys.argv[1:]:
    w=[re.compile(r'\b'+x,re.I) for x in q.split()]; print('##',q); n=0
    for e,t in L:
        x=f"{s(e['g'])} [{e.get('gf','')}] + {s(e['k'])} [{e.get('kf','')}]"
        if all(r.search(x) for r in w):
            n+=1
            if n<=14: print('  ',t,e['d'],x)
    for k,v in B:
        for e in v if isinstance(v,list) else []:
            x=json.dumps(e,ensure_ascii=False)
            if all(r.search(x) for r in w):
                n+=1
                if n<=14: print('  ',k,x[:230])
