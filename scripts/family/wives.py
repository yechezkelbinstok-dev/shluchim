# after fixtree.py: a wife named only in the running text of her husband's article ("נשא את רעייתו מלכה למשפחת מנקין"),
# which the family sections (parse.py) don't have. Only first names women are known by here, only where the sentence is about
# himself; two different names in one article are left alone unless a second marriage is spoken of (then the first one named).
import pickle,collections,sys,json,re
from en import *
from spell import LASTX,TOWN
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'parse.py')).read().split('def name(')[0]) # (its index of the articles, and the years)
X,up,fam,mi,SPEC=pickle.load(open(S+'tree2.pkl','rb'))
def tp(i):
    while up[i]!=i: i=up[i]
    return i
live=[i for i in range(len(X)) if up[i]==i and not X[i].get('gone')]
F=collections.Counter(); M=collections.Counter(); F1=collections.Counter(); SN=collections.Counter()
for i in live:
    w=cl(X[i].get('he') or '').split()
    if len(w)<2: continue
    if X[i]['f']: F1[w[0]]+=1; [F.update([z]) for z in w[:-1]]
    else: [M.update([z]) for z in w[:-1]]
    SN[w[-1]]+=1
FEM={w for w in F if F[w]>=2 and F[w]>2*M[w] or F1[w]>=1 and F[w]>3*M[w] and SN[w]<=F[w]}|set('סאשא ליבא טעמא שרקא פראדל זלאטע בלומא דרייזא ציפא טשערנא שפרה מוסיא צירל אסייא גנעשא מניע הינדא טשארנא רייצא'.split())
FEM-={'של','הרב','מרת','לבית','בת','בתו','הבת','כהן','לוי','הרבנית','חסידי','על','את','עם','אם','טוב','מרים־','נולדה','גם','אשר','היא','עוד','זו','כל','ב','טבת','אייר','סיון','תמוז','אב','אלול','תשרי','חשון','כסלו','שבט','אדר','ניסן','והתחתן','התחתנה','תפארת'}
ALLF={w for w in M if M[w]>=2}|{w for w in F if F[w]>=2}
TR=re.compile(r"(?<![א-ת])(רעייתו|אשתו|זוגתו|נשא(?: לאישה| לאשה)? את|נשא לו לאישה את|התחתן עם|נישא עם|נישא ל|נשוי ל)(?= |,|:|-|–|[א-ת])")
SKIPW={'המשוררת','הציירת','הסופרת','רעייתו','אשתו','זוגתו','הרבנית','הצדקנית','מרת','המחנכת','השליחה','הגברת','העסקנית','החסידית','הראשונה','לרעייתו','לאשתו','לזוגתו','הרבנית־','למרת','לרבנית','-','–',':'}
OTHER=re.compile(r"(?<![א-ת])(בנו|בתו|אחיו|אחותו|חתנו|גיסו|נכדו|נכדתו|אביו|חמיו|סבו|דודו|בנם|בתם|אחיינו|בניו|תלמידו|ידידו|חברו)(?![א-ת])")
AR=re.compile(r'(?:בי?תו של |בתה של |בתם של |בת של |בת |בי?תו )(?:הרב הגאון |הגאון |החסיד |הנודע |הרב החסיד |השוחט |הרה"ח |הרה"ג |הגה"ח |המשפיע |)*(?:הרב |ר\' |רבי |ר׳ |הרה"ח |החסיד |)*')
art={X[i]['art']:i for i in live if X[i].get('art')}
text=lambda t:nq(open(idx[res(t)]).read()) if res(t) else ''
def flat(t):
    t=re.sub(r'\[\[(?:נישוא|חתונ)[^\]|]*\|([^\]]*)\]\]',r'\1',t); t=re.sub(r'\{\{הערה\|(?:1=)? ?(נפטרה[^{}|]{0,90})\}\}',r' (\1)',t)
    t=re.sub(r'<ref[^>]*/>|<!--.*?-->','',t,flags=re.S); t=re.sub(r'<ref[^>]*>.*?</ref>','',t,flags=re.S)
    while True:
        u=re.sub(r'\{\{[^{}]*\}\}','',t)
        if u==t: break
        t=u
    return re.sub(r"'''?|<[^>]+>|\{\{|\}\}",'',re.sub(r'\[\[(?:קובץ|תמונה|File|Image):.*?\]\]|\[https?:\S+ ?','',t))
LK=re.compile(r'\[\[([^\]|]*)(?:\|([^\]]*))?\]\]')
def find(t,husb):
    out=[]
    for m in TR.finditer(t):
        ln=t.rfind('\n',0,m.start())+1; pre=t[ln:m.start()]; k=m.group(1)
        if pre.lstrip().startswith('*') and re.sub(r'[*:;\s]|מרת|הרבנית','',pre): continue
        if OTHER.search(pre[-60:].split('.')[-1]): continue
        # (someone else's wife: "the picture of Reb Levi Yitzchok, the Rebbe's father, came to his wife, Rebbetzin Chana" is no
        # wife of Moshe Groner's, whose article tells it; owner, Dec 31. The Rebbetzins are nobody else's)
        if re.match(r"[ ,]*\[\[(?:הרבנית (?:חנה|חיה מושקא|נחמה דינה|שטערנא שרה|רבקה)[\]|]|חנה שניאורסון|נחמה דינה שניאורסון|חיה מושקא שניאורסון)",t[m.end():]): continue
        if re.search(r"אבי הרבי|אבי אדמו|\(ר' [^()]*$",pre[-60:]): continue
        s=t[m.end():m.end()+260].split('\n')[0]; raw=s; s=LK.sub(lambda z:'\x01'+(z.group(2) or z.group(1))+'\x02',s)
        w=re.findall(r'[\x01]?[^\s,.;:()\x01\x02]+[\x02]?|[,.;:()]',s); j=0; nm=[]
        while j<len(w) and (w[j].strip('\x01\x02') in SKIPW or w[j] in ',:'and not nm): j+=1
        if k in('נישא ל','נשוי ל') and j<len(w) and cl(w[j].strip('\x01\x02')) not in FEM and False: continue
        while j<len(w) and len(nm)<3 and cl(w[j].strip('\x01\x02')) in FEM: nm.append(w[j].strip('\x01\x02')); j+=1
        # (the Rebbetzin, spoken of in someone else's article)
        if not nm or 'שניאורסון' in s[:60] and 'מושקא' in s[:40]: continue
        while len(nm)>1 and skel(cl(nm[-1]))&skel(husb): nm.pop()
        rest=s; pos=0
        for x in nm: pos=s.find(x,pos)+len(x)
        rest=s[pos:].lstrip('\x02'); nee=''; dad=None
        q=re.match(r'[ ,(]*(?:לבית(?: משפחת)?|למשפחת|ממשפחת|לבית הרב|בת משפחת) ([א-ת"\'׳״-]+)',rest.replace('\x01','').replace('\x02',''))
        if q and q.group(1) not in('הרב','ר\'','האדמו"ר'): nee=q.group(1)
        q=re.match(r'[^א-ת]*(?:\(?ע["״]ה\)?[ ,]*)?',rest); r2=rest[q.end():]
        q=AR.match(r2)
        if q:
            d=r2[q.end():]
            if d.startswith('\x01'):
                shown=d[1:d.find('\x02')]; lk=next((z for z in LK.finditer(raw) if (z.group(2) or z.group(1))==shown),None); dad=(shown,lk.group(1) if lk else None)
            else:
                g=[]; ma=0; fam_=0
                for z in re.findall(r"[א-ת\"'׳״־-]+|[^א-ת\s]",d):
                    if not re.match('[א-ת]',z): break
                    c=cl(z)
                    if z in("ר'",'הרב'): continue
                    # (her mother's name between her father's and the family's: בת משה ניסן וחיה שרה אזימוב)
                    if g and c[:1]=='ו' and c[1:] in FEM: ma=1; continue
                    if ma and c in FEM and not SN[c]>3*F[c]: continue
                    if c in ALLF and len(g)<4 and not ma and not(g and SN[c]>3*(M[c]+F[c])): g.append(z); continue
                    if g and (SN[c]>=1 or len(z)>3) and not z.startswith('ו') and c not in('מהעיר','משפיע','שהיה','אשר','ולאחר','רבה','רבו','נולדו','והתיישב','התיישב','שליח','החתונה'): g.append(z); fam_=1
                    break
                if len(g)>1 and fam_: dad=(' '.join(g),None)
        elif not nee:
            # (a family name right after hers that isn't his)
            q=re.match(r' ([א-ת"\'׳-]{3,})(?=[ ]*[,.(\n]|$)',rest.replace('\x01','').replace('\x02',''))
            if q and SN[cl(q.group(1))]>=2 and not skel(cl(q.group(1)))&skel(husb): nee=q.group(1)
        d=None; q=re.match(r"[^.\n]{0,45}?נפטרה[^.\n]{0,40}?((?:ה')?ת[א-ת]?[א-ת]?[\"״][א-ת])",rest)
        if q: d=year(q.group(1).replace('״','"'))
        elif re.match(r'[^.\n]{0,45}?(?:נפטרה|ע"ה|ז"ל|הי"ד)',rest): d=1
        out.append((k,' '.join(nm),nee,dad,d,t[max(0,m.start()-30):m.end()+70].replace('\n',' / ')))
    return out
c=collections.Counter(); show=[]; confl=[]; dbg=[]; same_=[]
kids=collections.defaultdict(set)
for i in live:
    for k in('pf','pm'):
        if X[i][k] is not None: kids[tp(X[i][k])].add(i)
for i in live:
    x=X[i]
    if x['f'] or not x.get('art') or i in SPEC: continue
    sp={tp(y) for y in x['sp']}; blank=[y for y in sp if not X[y]['mp'] and not X[y].get('art') and (not X[y].get('he') or re.search(r'ת[א-ת]?[א-ת]?["״][א-ת]|נפטרה',X[y]['he']))]
    if len(sp)>len(blank) or len(blank)>1: continue
    T=flat(text(x['art'])); hs=cl(x.get('he') or '').split()[-1:] or ['']
    got=[g for g in find(T,hs[0]) if toks(g[1])] if T else []
    if not got: c['none']+=1; continue
    first=got[0]; names=[toks(g[1]) for g in got]
    if not all(compat(names[0],n) for n in names):
        if not re.search('בשנית|זיווג שני|זיווגו השני|הראשונה|השני[יה]ה?(?![א-ת])|בזיו"ש|שלישית',T): c['two names']+=1; confl.append((x['art'],[g[1] for g in got])); continue
        c['second marriage']+=1; got=[g for g,n in zip(got,names) if compat(names[0],n)]
    nm=max((g[1] for g in got),key=len); nee=next((g[2] for g in got if g[2]),''); dad=next((g[3] for g in got if g[3]),None); d=max([g[4] or 0 for g in got])
    # her father, where his article is linked: his own daughter of that name, or one more
    pf=None
    if dad and dad[1]:
        t=dad[1].split('#')[0].strip(); t=t if t in art else res(t) if res(t) in art else None
        if t: pf=art[t]
    if dad and not nee: nee=cl(dad[0]).split()[-1] if len(cl(dad[0]).split())>1 else ''
    if pf is not None and (pf==i or X[pf]['f']): pf=None
    if dad and dad[1]: c['father linked']+=1; dbg.append((x['art'],nm,dad,pf is not None,[X[k].get('he') for k in kids.get(pf,())if X[k]['f']]))
    if blank: y=blank[0]; c['named']+=1
    else:
        y=None
        if pf is not None:
            # (her father's article has her as this man's wife, he being another entry there: one man)
            hh=[(k,h) for k in kids[pf] if X[k]['f'] for h in {tp(v) for v in X[k]['sp']} if h!=i and not(X[h]['mp'] and x['mp']) and not X[h].get('art') and X[h].get('he') and compat(toks(' '.join(cl(X[h]['he']).split()[:-1])),toks(' '.join(cl(x['he']).split()[:-1]))) and skel(cl(X[h]['he']).split()[-1])&skel(hs[0])]
            if len(hh)==1:
                k,h=hh[0]; up[h]=i; x['mp']=x['mp']+[m for m in X[h]['mp'] if m not in x['mp']]; x['sp']|=X[h]['sp']; X[k]['sp'].add(i); y=k; c['her father had them both']+=1; same_.append((x['art'],X[h]['he'],X[k].get('he')))
                for q in('pf','pm'):
                    if x[q] is None: x[q]=X[h][q]
        if pf is not None and y is None:
            z=[k for k in kids[pf] if X[k]['f'] and X[k].get('he') and compat(toks(' '.join(cl(X[k]['he']).split()[:-1]) or X[k]['he']),toks(nm)) and toks(nm)]
            if len(z)==1 and not X[z[0]]['sp']: y=z[0]; c['her father had her']+=1
            elif z: pf=None; c['her father has her, married']+=1
        if y is None: X.append({'pf':pf,'pm':None,'sp':set(),'f':1,'mp':[],'he':'','art':None,'b':None,'d':None,'desc':''}); up.append(len(up)); y=len(up)-1; c['new']+=1; c['with a father']+=pf is not None
        X[y]['sp'].add(i); x['sp'].add(y)
    if not X[y].get('he') or y in blank or len(X[y]['he'].split())<2: X[y]['he']=f"{nm} {hs[0]}".strip(); X[y]['first']=nm
    X[y]['w']=1   # (out of the running text: the English box outranks it, both.py)
    # (not a place, "of Posen", nor a word that isn't a name)
    if dad and dad[0].endswith('האמצעי'): pf=X[y]['pf']=next(k for k,v in SPEC.items() if v[0]=='The Mitteler Rebbe'); nee=''
    if nee and (nee in('לבית','מאניא','מיכלא','זיסל') or nee[0]=='מ' and nee not in LASTX and cl(nee) in TOWN or nee=='משיטיווע'): nee=''
    if nee and not skel(cl(nee))&skel(hs[0]): X[y]['née']=nee
    if d and not X[y].get('d'): X[y]['d']=d
    show.append((x['art'],nm,nee,dad,d,first[5]))
pickle.dump((X,up,fam,mi,SPEC),open(S+'tree2.pkl','wb'))
if __name__=='__main__':
    print(dict(c)); print('TWO',confl[:60]); print('SAME',same_); print('FIRST',collections.Counter(cl(s[1]).split()[0] for s in show).most_common()[::-1])
    for s in show: print(' | '.join(map(str,s)))
