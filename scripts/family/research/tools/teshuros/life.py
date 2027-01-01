# What the teshuros say of a man's life: where he learned, what he went through under the Soviets,
# and where he lived.
#
# These are the seams the first reading left alone, and they are the biggest: 9,176 mentions of an
# arrest or an exile in 811 booklets, 3,661 of a yeshiva in 600, 4,105 of a town. Two of them are
# exactly what the gezh meter counts - Tomchei Tmimim in Russia, and standing up to the Soviets -
# so what is found here raises the reading of the families it is found for.
#
#   python3 -I life.py DIR_OF_TEXT > life.json
import re,os,sys,json,collections
HERE=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(HERE,'body.py'),encoding='utf8').read()
src=src[:src.index("D=sys.argv[1]")]
g={'__name__':'body'}; exec(compile(src,'body','exec'),g)
clean,back,fwd,ok=g['clean'],g['back'],g['fwd'],g['ok']
H='\u05d0-\u05ea'
JAIL=re.compile(r'\u05e0\u05d0\u05e1\u05e8|\u05d4\u05d5\u05d2\u05dc\u05d4|\u05e9\u05e0\u05d5\u05ea \u05de\u05d0\u05e1\u05e8|\u05dc\u05de\u05d7\u05e0\u05d4 \u05e2\u05d1\u05d5\u05d3\u05d4|\u05dc\u05e1\u05d9\u05d1\u05d9\u05e8|\u05d1\u05e1\u05d9\u05d1\u05d9\u05e8|\u05e0\u05e9\u05dc\u05d7 \u05dc\u05de\u05d7\u05e0\u05d4')
LEARN=re.compile(r'\u05dc\u05de\u05d3 \u05d1|\u05ea\u05dc\u05de\u05d9\u05d3 \u05d1|\u05d4\u05ea\u05e7\u05d1\u05dc \u05dc|\u05e0\u05db\u05e0\u05e1 \u05dc\u05d9\u05e9\u05d9\u05d1\u05ea')
LIVE=re.compile(r'\u05d4\u05ea\u05d2\u05d5\u05e8\u05e8 \u05d1|\u05de\u05ea\u05d2\u05d5\u05e8\u05e8 \u05d1|\u05e2\u05d1\u05e8 \u05dc|\u05d9\u05dc\u05d9\u05d3 ')
PLACE=re.compile(r'^[\u05d1\u05dc\u05de]?([' + H + r'][' + H + r'\'"]{2,18}(?:\s[' + H + r'][' + H + r'\'"]{2,18})?)')
TT=re.compile(r'\u05ea\u05d5\u05de\u05db\u05d9 \u05ea\u05de\u05d9\u05de\u05d9\u05dd')
# The towns are the ones the tree already knows, so a place is a place and not the next two words.
TOWNS=set()
try:
    import glob
    for _f in glob.glob('/home/user/shluchim/web/data/people/*.json'):
        for _v in json.load(open(_f,encoding='utf8')).values():
            for _x in (_v.get('l') or []):
                if isinstance(_x,list) and len(_x)>1 and _x[1]: TOWNS.add(_x[1])
            for _k in ('b','d'):
                _p=(_v.get(_k) or {}).get('p')
                if isinstance(_p,list) and len(_p)>1 and _p[1]: TOWNS.add(_p[1])
except Exception: pass
def town(s):
    w=s.split()
    for n in (3,2,1):
        if len(w)>=n:
            c=' '.join(w[:n]).strip('\u05f3\'"\u05f4,.')
            if c in TOWNS: return c
            if c[:1] in '\u05d1\u05dc\u05de' and c[1:] in TOWNS: return c[1:]
    return ''
def tail(t,i,n=60): return re.sub(r'\s+',' ',t[i:i+n]).strip()
# A teshura writes a man's life as prose: a paragraph about him, his name at the head of it, and
# then what he did and what was done to him, sentences away from his name. Reading a window round
# each word finds almost none of that. So the paragraph is taken whole, the man it is about is the
# name at its head, and what the paragraph says is said of him.
ROLE=r'(?:\u05d4\u05e9\u05d5\u05d7\u05d8|\u05d4\u05de\u05d5\u05d4\u05dc|\u05d4\u05e8\u05d1|\u05d4\u05de\u05dc\u05de\u05d3|\u05d4\u05de\u05e9\u05e4\u05d9\u05e2|\u05d4\u05d2\u05d1\u05d0\u05d9|\u05d4\u05d3\u05d9\u05d9\u05df)'
TTL_RX=re.compile(r'(?:\u05d4\u05e8\u05d4"\u05d7|\u05d4\u05e8\u05d4"\u05ea|\u05d4\u05e8\u05d4"\u05d2|\u05d4\u05e8\u05d1|\u05d4\u05e8\u05d9\'|\u05e8\u05d1\u05d9|\u05e8\'|\u05de\u05e8\u05ea|\u05d4\u05d7\u05e1\u05d9\u05d3|\u05d4\u05de\u05e9\u05e4\u05d9\u05e2|\u05d4\u05ea\u05de\u05d9\u05dd)\s')
def whois(par):
    """the man a paragraph is about: the first proper name in it, where one stands near its head"""
    m=TTL_RX.search(par[:260])
    if not m: return ''
    n=fwd(par[m.end():m.end()+90])
    return n if (ok(n) and len(n.split())>=2) else ''
def paras(t):
    for blk in re.split(r'\n\s*\n|\n(?=\s*[\u05d0-\u05ea]{0,3}\s*\u05e4\u05e8\u05e7)',t):
        blk=blk.strip()
        if 60<len(blk)<4000: yield blk

D=sys.argv[1]; res={}; tot=collections.Counter()
for f in sorted(os.listdir(D)):
    if not f.endswith('.txt'): continue
    t=clean(open(os.path.join(D,f),encoding='utf8',errors='replace').read())
    o={'jail':[],'learn':[],'live':[]}
    for par in paras(t):
        who=whois(par)
        if not who: continue
        for key,rx in (('jail',JAIL),('learn',LEARN),('live',LIVE)):
            for m in rx.finditer(par):
                if key=='jail':
                    # where a name stands right after the word, it is his arrest, not the paragraph's man
                    seg=par[m.end():m.end()+110]
                    seg=re.sub(r'^\s*'+ROLE+r'(?:\s+\u05d5'+ROLE+r')*\s*','',seg)
                    nm=fwd(seg)
                    o['jail'].append([nm if (ok(nm) and len(nm.split())>=2) else who,tail(par,m.start())[:60]])
                else:
                    q=town(tail(par,m.end(),46))
                    if q: o[key].append([who,q])
        for m in TT.finditer(par): o['learn'].append([who,'\u05ea\u05d5\u05de\u05db\u05d9 \u05ea\u05de\u05d9\u05de\u05d9\u05dd'])
    for k in o:
        s=[];seen=set()
        for x in o[k]:
            j=json.dumps(x,ensure_ascii=False)
            if j not in seen: seen.add(j); s.append(x)
        o[k]=s
    if any(o.values()):
        res[f[:-4]]=o
        for k,v in o.items(): tot[k]+=len(v)
print('booklets:',len(res),file=sys.stderr)
for k,c in tot.most_common(): print('  %-6s %6d'%(k,c),file=sys.stderr)
json.dump(res,sys.stdout,ensure_ascii=False)
