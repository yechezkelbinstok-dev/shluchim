# every head shliach on the tree: a name in shetachim.json, sub.json, former-heads.json -> his number, and what he heads
# (owner, Dec 31: "isn't Berel Mochkin and Dovber son of peretz the same thing? Why not clearly linked", "same for every head shliach")
import json,re,unicodedata,collections
R='/home/user/shluchim/web/data/'
FORMS=[['menachem','mendel','mendy','menachemmendel'],['levi','levik'],['dovber','berel','berl','ber','dov','doverel'],['bentzion','bentzi','benzion','benjy'],['yekusiel','kuti'],['zalman','zalmy','shneur','schneur','shneor','zalmen'],['shmuel','shmuly','shmuli','shmulik','shmuelly'],
 ['yosef','yossel','yossi','yosel','yoske','joseph'],['yitzchok','yitzchak','yitzi','itche','itchke','isaac'],['avrohom','avraham','avremel','avremi','abraham','avrom'],['moshe','moishe','moses'],['chaim','chayim','haim'],['yehoshua','shea','sheya','heshy','joshua'],['yehuda','leib','leibel','yehudah'],
 ['yisroel','sruli','yisrael','israel','srulik'],['eliyahu','eli','elie'],['meir','meyer'],['nochum','nachum'],['nisson','nissan','nisan','nissen'],['nosson','nussi','nussen','nathan'],['yaakov','yankel','yankee','yakov','jacob','yanki'],['aharon','aaron','arele'],['mordechai','motti','motty','mottel','motel'],['yechezkel','chezky'],['meshulam','zushe','zusha','zusya','zushi'],
 ['shimon','shimkeh','shimke'],['pinchas','pinny','pini','pinye'],['aryeh','arie','arye'],['boruch','baruch'],['sholom','shalom'],['tzvi','zvi','hershel','hirsh','hershy','hirschel'],['simcha','simche'],['yerachmiel','rachmiel'],['efraim','ephraim'],['shlomo','solomon'],['asher','usher'],['zev','volf','velvel','zeev','wolf'],['refoel','rafael','refael','raphael'],['naftoli','naftali'],['ezriel','azriel'],['uriel','uri'],['daniel','danny'],['dovid','david'],['yonah','yona'],['chananya','elchonon','choni']]
_F={w:g[0] for g in FORMS for w in g}
def nf(w):
    n=re.sub('[^a-z]','',unicodedata.normalize('NFD',w.lower())); return _F.get(n,n)
SUR=[('sh','s'),('sch','s'),('tz','z'),('ts','z'),('ck','k'),('ch','k'),('ph','f'),('w','v'),('ie','i'),('ee','i'),('ey','y'),('oe','o'),('dt','t'),('gh','g')]
def sf(w):
    n=re.sub('[^a-z]','',unicodedata.normalize('NFD',w.lower()))
    for a,b in SUR: n=n.replace(a,b)
    n=re.sub(r'[aeiouy]','',n[1:]); n=w.lower()[0]+n; return re.sub(r'(.)\1',r'\1',n)
def parts(n):
    n0=n.lower().strip(); n=re.sub(r'\bSh[ao]lom\s+(?:Dov\s*)?(?:Ber\b|B\.|D\.)','Dovber',n,flags=re.I); w=[x for x in re.sub(r'^(?:Rabbi|Mrs?\.?|Dr\.?) ','',n).split() if x]
    g=[nf(x) for x in w[:-1] if len(re.sub('[^A-Za-z]','',x))>1]; return g+(['sholom'] if re.match('sh[ao]lom',n0) else []),sf(w[-1]) if w else ''
def names(h):
    m=re.match(r'Disputed\s*[—–-]?\s*(.*)',h or ''); h=m[1] if m else (h or ''); return [x.strip() for x in h.split(';') if x.strip()]
# whose name on the map's list isn't his own on the tree, or is another's too: his article, or his listing
BY_HAND={'West Coast|Shlomo Cunin':'~שלמה קונין','Southern Ohio|Sholom Ber Kalmanson':'~שלום דובער קלמנסון','Illinois|Shlomo Zalman Hecht':'~שלמה זלמן העכט','Morocco|Yehuda Leib Raskin':'~יהודה לייב רסקין','St. Louis|Yosef Landa':'~יוסף לנדא',
 'Netanya|Menachem Wolpe':'118128|Menachem Volpo','Arad|Yaakov Mendelson':'118136|Yaakov Moshe Mendelzohn','Saudi Arabia|Mendel Azimov':'extra-riyadh-azimov|Mendel Azimov','Tasmania|Yossi Gordon':'117749|Yossi Gordon'}
import difflib
def heads(P,M,log=None):
    """-> {number: [[kind, id, [English, Hebrew], [from, to]], ...]}, kind: shetach, sub, former"""
    S=json.load(open(R+'shetachim.json'))['shetachim']; HE=json.load(open(R+'he.json'))['shetachim']; F=json.load(open(R+'former-heads.json')); B=json.load(open(R+'sub.json'))['features']
    at=collections.defaultdict(list)
    for k,v in M.items():
        if '|' in k and k[:7]!='former:': c,n=k.split('|',1); at[c].append((n,v[0]))
    allm=[(n,v[0]) for k,v in M.items() if '|' in k and k[:7]!='former:' for n in [k.split('|',1)[1]]]
    def same(a,b):
        (g,s),(q,t)=parts(a),parts(b); u=lambda z:re.sub('[^a-z]','',z.split()[-1].lower()); return bool(s and s==t and set(g)&set(q) and difflib.SequenceMatcher(None,u(a),u(b)).ratio()>.6)
    C={str(c['id']):c for f in json.load(open(R+'centers.geojson'))['features'] for c in f['properties'].get('centers') or []}
    BYA={p['a']:i for i,p in enumerate(P) if p.get('a')}
    def wives(n,caps):   # (whom he's listed with there)
        out=[]
        for c in caps:
            ps=(C.get(str(c)) or {}).get('personnel') or []
            if any(same(f"{p.get('firstName') or ''} {p.get('lastName') or '?'}",n) and not re.match('Mrs',p.get('title') or '') for p in ps): out+=[set(parts(f"{p.get('firstName') or ''} {p.get('lastName') or '?'}")[0]) for p in ps if re.match('Mrs',p.get('title') or '')]
        return out
    def theirs(i,n,caps):
        w=wives(n,caps); return not w or any(set(parts(P[j]['n'][0]+' x')[0])&z for j in P[i].get('s') or [] if P[j]['n'][0] for z in w)
    def who(n,caps,place='',old=0):
        k=BY_HAND.get(place+'|'+n)
        if k: return (BYA.get(k[1:]) if k[0]=='~' else (M.get(k) or [None])[0]),'hand'
        got={i for c in caps for m,i in at.get(str(c),()) if P[i].get('x')!=1 and same(m,n)}
        if len(got)==1: return got.pop(),'at'
        got={i for m,i in allm if P[i].get('x')!=1 and not (P[i].get('d')) and same(m,n)}
        if len(got)==1 and theirs(list(got)[0],n,caps if not old else ()): return got.pop(),'map'
        if not old: return None,sorted(got)[:9]
        many=got; got={i for i,p in enumerate(P) if p.get('x')!=1 and p['n'][0] and same(p['n'][0],n) and (p.get('b') or p.get('d') or 9999)>5600}
        art={i for i in got if P[i].get('a')}
        if len(art)==1: return art.pop(),'article'
        if len(got)==1: return got.pop(),'tree'
        return None,sorted(got or many)[:9]
    out=collections.defaultdict(list); mp={}
    for s in S:
        caps=[x.get('centerId') for x in s.get('capitals') or ([s['capital']] if s.get('capital') else [])]; nm=[s['name'],(HE.get(s['id']) or {}).get('name') or '']
        for n in names(s.get('headShliach')):
            i,how=who(n,caps,s['name'])
            if log is not None: log.append(('shetach',s['name'],n,i,how))
            if i is not None: out[i].append(['shetach',s['id'],nm,None]); mp.setdefault(s['id'],[]).append(i)
        for f in F.get(s['id'],()):
            i,how=who(f['name'],caps,s['name'],1)
            if log is not None: log.append(('former',s['name'],f['name'],i,how))
            if i is not None: M[f"former:{s['id']}|{f['name']}"]=[i]; out[i].append(['former',s['id'],nm,[f.get('from') or '',f.get('to') or '']])
    done=set()
    for z in B:
        z=z['properties']
        if not z.get('head') or z['id'] in done: continue
        done.add(z['id'])
        for n in names(z['head']):
            i,how=who(n,[z.get('capital')],z['name'])
            if log is not None: log.append(('sub',z['name'],n,i,how))
            if i is not None: out[i].append(['local' if z.get('local') else 'within' if z.get('within') else 'sub',z['id'],[z['name'],z.get('nameHe') or ''],None])
    return out
if __name__=='__main__':
    D=json.load(open(R+'family.json')); M=json.load(open(R+'family-map.json')); L=[]; o=heads(D['p'],M,L)
    print(len(L),collections.Counter(z[4] if isinstance(z[4],str) else 'none' for z in L))
    for z in L:
        if z[4]!='at': print(z[0],'|',z[1],'|',z[2],'|',z[4],'|',(z[3],D['p'][z[3]]['n'],D['p'][z[3]].get('b'),D['p'][z[3]].get('d')) if z[3] is not None else '')
