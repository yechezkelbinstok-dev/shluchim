import json,sys,collections
D=json.load(open('/home/user/shluchim/web/data/family.json')); p=D['p']; ch=collections.defaultdict(list)
for i,x in enumerate(p):
    for q in x.get('p',[]):
        if q>=0: ch[q].append(i)
def s(i): x=p[i]; return f"#{i} {x['n'][0]} / {x['n'][1]}"+(f" nee {x['m']}" if x.get('m') else '')+(f" [{x.get('b','')}-{x.get('d','')}]" if x.get('b') or x.get('d') else '')+(' *' if x.get('a') else '')+(' @' if x.get('c') else '')
def show(i,kids=True):
    x=p[i]; print(s(i)); 
    for q in x.get('p',[]): 
        if q>=0: print('   parent',s(q))
    for q in x.get('s',[]): print('   spouse',s(q),'| of',[s(z) for z in p[q].get('p',[]) if z>=0])
    if kids:
        for q in sorted(ch[i],key=lambda z:p[z].get('b') or 0): print('   child',s(q),'+',[p[z]['n'][0] for z in p[q].get('s',[])])
def find(t): t=t.lower(); return [i for i,x in enumerate(p) if t in (x['n'][0]+' / '+x['n'][1]).lower()]
if __name__=='__main__':
    for a in sys.argv[1:]:
        for i in ([int(a[1:])] if a[0]=='#' else find(a))[:12]: show(i)
