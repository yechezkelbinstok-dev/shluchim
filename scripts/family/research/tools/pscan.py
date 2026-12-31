import json,re,collections
D=json.load(open('/home/user/shluchim/web/data/family.json')); P=D['p']; I=json.load(open('/home/user/shluchim/work/family/info.json'))
def walk(o,path=''):
    if isinstance(o,str): yield path,o
    elif isinstance(o,list):
        for i,z in enumerate(o): yield from walk(z,path+f'/{i}')
    elif isinstance(o,dict):
        for k,z in o.items():
            if k!='n': yield from walk(z,path+'.'+k)
T=[(n,p,s) for n,o in I.items() for p,s in walk(o)]
def g(name,rx,f=lambda p:True,k=12):
    r=[(n,p,s) for n,p,s in T if f(p) and re.search(rx,s)]; print('\n--',name,len(r)); [print('   ',x) for x in r[:k]]
g('brackets/markup',r"\[\[|\]\]|\{|\}|''|<|\||‚")
g('hebrew in English slot',r'[א-ת]',lambda p:p.endswith('/0') and '.r/1' not in p and '.o/1' not in p)
g('West Bank etc',r'West Bank|Palestin|Judea|occupied|הגדה המ|פלסטין')
g('shlita',r'שליט״א|מלך המשיח|זי״ע')
g('middle dot',r'·|•')
g('living Rebbe',r'Moshiach|shlita',lambda p:p.startswith('.s') or p.startswith('.r'),30)
g('unbalanced',r'^[^(]*\)|\([^)]*$')
g('straight quotes',r'["\']')
g('long line',r'.{100,}',lambda p:p.startswith('.s'))
g('health, law',r'(?i)\bALS\b|cancer|convict|suicid|abus|fraud|scandal|missing|disease|accused|מחלת|הורשע|התאבד',lambda p:p.startswith('.s') or p.startswith('.r'),40)
print(collections.Counter(s.split()[0] for n,p,s in T if p=='.s/0' and s).most_common(70))
print(collections.Counter(' '.join(s.split()[:1]) for n,p,s in T if p=='.s/1' and s).most_common(110))
import sys
c=collections.Counter(D['pl'][p['l']][0] for p in P if 'l' in p); print(len(c),c.most_common(420))
print('no hebrew place',sum(1 for z in D['pl'] if not z[1]),[z[0] for z in D['pl'] if not z[1]][:150])
