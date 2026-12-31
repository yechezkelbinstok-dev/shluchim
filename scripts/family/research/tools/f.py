# f.py "Yosef Vigan" "ביילא שוועלוב" "#123" ...: who on the tree is that; one line each, near spellings too.   -k also the children
import json,sys,re,collections,unicodedata,difflib
W='/tmp/claude-0/s/483723518809/scratchpad/w/'; FT=__import__('os').environ.get('FT') or 'cur'; D=json.load(open(W+FT+'.json')); P=D['p']; H=D['h']
ch=collections.defaultdict(list)
for i,x in enumerate(P):
    for q in set(x.get('p',[])):
        if q>=0: ch[q].append(i)
G=[['menachem','mendel','mendy'],['levi','levik'],['dovber','berel','ber','dov','berl'],['bentzion','bentzi','benzion'],['zalman','shneur','schneur','shneor','zalmy'],['shmuel','shmuly','shmuli','shmulik'],['yosef','yossel','yossi','yosel','joseph'],['yitzchok','yitzchak','yitzi','itche','isaac','yitschok','itzchak'],['avrohom','avraham','avremel','abraham','avram'],['moshe','moishe'],['chaim','chayim','haim'],['yehoshua','shea','heshel','sheya'],['yehuda','leib','leibel','aryeh','arye','yehudah','lev','leibe'],['yisroel','yisrael','israel','srulik'],['eliyahu','eli','elie','elya'],['meir','meyer'],['nochum','nachum'],['nisson','nissan','nisan','nissen'],['nosson','nota','nossen','notte'],['yaakov','yankel','yakov','jacob'],['aharon','aaron','ahron'],['mordechai','motel','mottel','motti'],['pinchas','pinchus'],['boruch','baruch'],['sholom','shalom','shulem'],['tzvi','zvi','hershel','hirsh','hirsch'],['yerachmiel','rachmiel'],['efraim','ephraim'],['zev','volf','wolf','velvel','zeev'],['chana','chanah','hannah','channah'],['sarah','sara','sorah'],['rivka','rivkah','rebecca'],['rochel','rachel'],['devorah','devora','dvora','dvorah'],['esther','ester'],['leah','lea'],['chaya','chayah'],['henya','henia'],['batsheva','basheva'],['basya','batya'],['miriam','miryam'],['yehudis','yehudit'],['tzivia','tzivya'],['shaina','sheina','shaindel','sheindel'],['feiga','faiga','fayga','feige'],['shterna','sterna'],['michoel','michael'],['michel','yechiel'],['chanoch','henoch','henich'],['shraga','feivel','feitel','feivish'],['yekusiel','kushe'],['naftoli','naftali'],['asher','usher'],['shimon','simon'],['eliezer','lazer','leizer','elazar'],['uri','ury'],['zelig','azriel'],['zushe','meshulam','zusya'],['shlomo','solomon'],['avigdor','vigdor'],['malka','malkah'],['bracha','brocha','brochah'],['freida','frida','frayda'],['gita','gitel','gittel'],['reuven','ruvain'],['peretz','perets']]
F={w:g[0] for g in G for w in g}
def low(w): return re.sub('[^a-z]','',unicodedata.normalize('NFD',w.lower()))
def nf(w): n=low(w); return F.get(n,n)
def sk(w):
    n=low(w)
    for a,b in(('sch','s'),('tch','c'),('sh','s'),('tz','z'),('ts','z'),('zh','z'),('ch','k'),('ck','k'),('ph','f'),('w','v'),('dt','t'),('gh','g'),('x','ks'),('q','k'),('c','k'),('p','b'),('t','d')): n=n.replace(a,b)
    r=re.sub('[aeiouy]','',n[1:]).replace('h',''); r=(n[:1] if n[:1] not in 'aeiouyh' else 'a')+r; return re.sub(r'(.)\1',r'\1',r)
def hs(w): w=re.sub(r"[\"'׳״\-]",'',w); w=w.translate(str.maketrans('ךםןףץ','כמנפצ')); return re.sub(r'(.)\1',r'\1',re.sub('[אהיוע]','',w.replace('וו','ב').replace('ב','ב').replace('ח','כ').replace('ק','כ').replace('ט','ת').replace('שׂ','ס').replace('ש','ס'))) or w
def s(i):
    if i is None or i<0: return '-'
    x=P[i]; return f"{'='+x['lb'] if x.get('lb') else '#'+str(i)} {x['n'][0] or '('+('wife' if x.get('x') else 'man')+')'}"
def yr(x): return f" {x.get('b','')}–{x.get('d','')}" if x.get('b') or x.get('d') else ''
def show(i,kids=0):
    x=P[i]
    if 'to' in x:
        print(f'#{i} is now'+(' away' if x['to']<0 else ':')); return show(x['to'],kids) if x['to']>=0 else None
    p=x.get('p',[-1,-1]); m=f" née {x['m'][0]}" if x.get('m') else ''
    print(f"{'='+x['lb']+' ('+str(i)+')' if x.get('lb') else '#'+str(i)} {x['n'][0]} / {x['n'][1]}{m}{yr(x)}{'*' if x.get('a') else ''}{'@'+H.get(str(x['c'][0][0]),['?'])[0] if x.get('c') else ''} | f {s(p[0])} m {s(p[1])} | s {', '.join(s(q)+(' née '+P[q]['m'][0] if P[q].get('m') else '') for q in x.get('s',[]))} | k "+(', '.join(s(k)+yr(P[k]) for k in ch[i]) if kids else str(len(ch[i]))+': '+', '.join((P[k]['n'][0] or '?').split(' ')[0] for k in ch[i][:12])))
IX=None
def index():
    """word (Hebrew by its bones, English by its root and by sound) -> the people who have it; kept in w/fidx.pkl"""
    global IX
    if IX is not None: return IX
    import pickle,os
    q=W+'fidx_'+FT+'.pkl'
    if os.path.exists(q) and os.path.getmtime(q)>os.path.getmtime(W+FT+'.json'): IX=pickle.load(open(q,'rb')); return IX
    h=collections.defaultdict(set); e=collections.defaultdict(set); k=collections.defaultdict(set)
    for i,x in enumerate(P):
        for g,z in((1,h),(0,e)):
            v=(x['n'][g] or '').split()+([x['m'][g]] if x.get('m') and x['n'][g] else [])
            for y in v:
                if g: h[hs(y)].add(i)
                else: e[nf(y)].add(i); k[sk(y)].add(i)
    IX=(dict(h),dict(e),dict(k)); pickle.dump(IX,open(q,'wb')); return IX
def find(t):
    he=bool(re.search('[א-ת]',t)); w=[z for z in re.sub(r'\bnée\b','',t).split() if z]; h,e,k=index(); r=None
    for z in w:
        c=h.get(hs(z),set()) if he else e.get(nf(z),set())|k.get(sk(z),set())
        r=c if r is None else r&c
    return sorted(r or ())
NEW=json.load(open(W+'t/new.json')) if __import__('os').path.exists(W+'t/new.json') else []
def fnew(t):
    he=bool(re.search('[א-ת]',t)); w=[z for z in re.sub(r'\bnée\b','',t).split() if z]
    for q in NEW:
        v=(q['n'][1 if he else 0] or '').split()+([q['m'][1 if he else 0]] if q['m'] else [])
        if he: a=[hs(z) for z in w]; b={hs(z) for z in v}; ok=all(z in b for z in a)
        else: b1={nf(z) for z in v}; b2={sk(z) for z in v}; ok=all(nf(z) in b1 or sk(z) in b2 for z in w)
        if ok and w: print(f"  NEW ={q['l']} {q['n'][0]} / {q['n'][1]}{' née '+q['m'][0] if q['m'] else ''} {q['b'] or ''}–{q['d'] or ''} | f {q['f']} m {q['o']} | s {', '.join(q['s'])} | k {', '.join(q['k'])}")
if __name__=='__main__':
    a=sys.argv[1:]; k='-k' in a; mx=next((int(z[2:]) for z in a if re.fullmatch('-m[0-9]+',z)),14); a=[z for z in a if z!='-k' and not re.fullmatch('-m[0-9]+',z)]; seen=set()
    for t in a:
        l=[int(t[1:])] if re.fullmatch(r'#\d+',t) else find(t)
        if t[0]!='#': print(f'== {t}: {len(l)}')
        for i in l[:mx]:
            if i in seen: print(f'#{i} (above)'); continue
            seen.add(i); show(i,k)
