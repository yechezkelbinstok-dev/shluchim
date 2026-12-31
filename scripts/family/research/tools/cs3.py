# evidence for pairs i,j: posts of either couple, and article lines with his name (or his wife's) and the family name anywhere in the corpus
import json,sys,re,pickle
sys.path.insert(0,'/tmp/claude-0/s/934799549803/scratchpad')
D='/home/user/shluchim/'; F=json.load(open(D+'web/data/family.json')); P=F['p']; H=F['h']
T=pickle.load(open('/tmp/claude-0/s/934799549803/scratchpad/corpus.pkl','rb'))
A=json.load(open(D+'data/lchaims.json')); M=json.load(open(D+'data/mazal.json')); L=A+M['e']
B=''.join('\n\x01'+t+'\n'+x for t,x in T)
s=lambda z:' '.join(str(v) for v in z)
ln=[(e['d'],f"{s(e['g'])} [{e.get('gf','')}] + {s(e['k'])} [{e.get('kf','')}]") for e in L]
def nm(i): p=P[i]; return f"{p['n'][0]}"+(f" née {p['m'][0]}" if p.get('m') else '')
def one(i):
    p=P[i]; k=[j for j,o in enumerate(P) if i in (o.get('p') or [])]
    return f"#{i} {nm(i)} <{' & '.join(nm(q) for q in p.get('p') or [] if q>=0)} ={', '.join(nm(q) for q in p.get('s') or [])} >{len(k)}:{','.join((P[z]['n'][0] or '?').split()[0] for z in k[:5])} [{'/'.join(dict.fromkeys(H[str(c[0])][0] for c in p.get('c') or []))}] {p.get('b') or ''}"
for a in open(sys.argv[1]).read().split():
    i,j=map(int,a.split('=')); print('\n'+one(i)+'\n'+one(j))
    seen=0
    f=nm(i).split(' née')[0].split()[-1]; g=[(P[i]['n'][0] or '?').split()[0]]+[(P[q]['n'][0] or '?').split()[0] for q in P[i].get('s') or []]; ff=re.split(r'\s',nm(j).split(' née')[0])[-1]
    for d,x in ln:
        if re.search(r'\b('+re.escape(f)+'|'+re.escape(ff)+r')\b',x) and sum(bool(re.search(r'\b'+re.escape(w)+r'\b',x)) for w in g)>=min(2,len(g)):
            print('  P',d,x[:170]); seen+=1
            if seen>3: break
    hb=set(); seen=0
    for q in (i,j):
        h=(P[q]['n'][1] or '').split()
        if len(h)<2: continue
        for m in re.finditer(re.escape(h[-1]),B):
            st=B.rfind('\n',0,m.start())+1; en=B.find('\n',m.end()); z=B[max(st,m.start()-70):min(en,m.end()+70)]
            if h[0] in z and '|' not in z and z not in hb and re.search('חתנ|בנו|בתו|שליח|שלוח|משלוחי|רעיי|אשת|אחיו|נשוי|נשא',z):
                hb.add(z); t=B.rfind('\x01',0,m.start()); print('  W',B[t+1:B.find('\n',t)][:22],':',z.strip()); seen+=1
                if seen>=(4 if q==i else 7): break
