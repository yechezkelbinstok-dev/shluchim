# What the teshura booklets tell of a man's life, onto his profile.
#
# The booklets are a family's own telling, printed for a wedding, and they hold things no other
# source has: that a man sat in Siberia, that he learned in Tomchei Tmimim. data/teshuros-life.json
# holds the lines by the name the booklet gives them; who each one is on the tree is worked out
# here, at build time, because the tree is renumbered at every build.
#
# Reading a name out of a booklet's prose is rough work. The extractor runs on past the name into
# the sentence ("Yitzchok Goldberg I heard from my uncle"), so the prose is cut off the end. And
# Lubavitcher spelling wanders - Mendel Futerfas is פוטרפס in one booklet and פוטערפאס on the tree -
# so the vowel letters are dropped to let it match. On two words alone that bridge is too wide: it
# reads אברהם שמואל as אברהם שימל, who is another man, so two words must match letter for letter.
# Anything that lands on more than one man, or on nobody, is left alone. A fact on the wrong person
# is worse than no fact.
import json,collections,re,unicodedata,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../')
L=json.load(open(R+'data/teshuros-life.json'))
P=json.load(open(R+'web/data/family.json'))['p']
def hb(s):
    s=unicodedata.normalize('NFKC',s or '')
    s=re.sub(r'[\u0591-\u05C7]','',s); s=re.sub(r'[^\u05D0-\u05EA ]',' ',s)
    return re.sub(r'\s+',' ',s).strip()
FIN={'ך':'כ','ם':'מ','ן':'נ','ף':'פ','ץ':'צ'}
def skel(w): return re.sub(r'[אעוי]','',''.join(FIN.get(c,c) for c in w))
def key(ws): return ' '.join(skel(w) for w in ws)
STOP=set('שהיה שמעתי ענה עמו היה אשר אשת בן בר בית של את על כי הוא זה ימים דברים רשימות ידוע בכינויו'
         ' ברחבי ברית המועצות אחרי לפני שנת שנים בנו בני אבי אביו זקני הרב רב ר'.split())
NOTAMAN={'מלך המשיח','חי מושקא','חיה מושקא','אדמור הזקן','אדמור הריץ'}
LOOSE=collections.defaultdict(set); EXACT=collections.defaultdict(set)
for i,q in enumerate(P):
    h=hb((q.get('n') or ['',''])[1])
    if not h: continue
    EXACT[h].add(i)
    if len(h.split())>=2: LOOSE[key(h.split())].add(i)
def trim(ws):
    out=[]
    for w in ws:
        if w in STOP: break
        out.append(w)
        if len(out)==4: break
    return out
def find(raw):
    # Two words are not a name here: the tree holding exactly one Chaim Dovid says nothing about
    # which Chaim Dovid a booklet means, so three words are the least that will do.
    #
    # Nor is the spelling bridged any more. Dropping the vowel letters was meant to let פוטרפס meet
    # פוטערפאס, but it also brings חיים down to חמ, and so does חמו, and Schneur Zalman Chaim of
    # Tomchei Tmimim became a man named Hamo. Two names that differ by a letter in Hebrew are
    # usually two names, and no rule told them apart, so the letters have to match as they stand.
    # Fewer facts are taken this way and every one of them is the right man.
    w=trim(hb(raw).split())
    if not w or ' '.join(w) in NOTAMAN: return None,'not a man'
    if len(w)<3: return None,'too little name'
    for n in range(min(4,len(w)),2,-1):
        ids=EXACT.get(' '.join(w[:n]))
        if ids and len(ids)==1: return next(iter(ids)),'ok'
        if ids: return None,'several of the name'
    return None,'nobody of the name'
JAIL=['In the Soviet Union','בברית המועצות']
TT=['Tomchei Tmimim','תומכי תמימים']
RUS=('Russia','Soviet','Siberia','Samarkand','Tashkent','Lubavitch','Nevel','Vitebsk','Kharkov',
     'Moscow','Leningrad','Georgia','Kutaisi','Ukraine','Minsk','Rostov','Dnepropetrovsk','Kiev')
PEOPLE={}
def prof(i):
    n=i%128
    if n not in PEOPLE:
        f=R+'web/data/people/%d.json'%n
        PEOPLE[n]=[json.load(open(f,encoding='utf8')) if os.path.exists(f) else {},False]
    return PEOPLE[n]
c=collections.Counter(); DONE=[]
for kind in ('jail','learn'):
    for raw,b in L[kind]:
        i,why=find(raw)
        if i is None: c[kind+': '+why]+=1; continue
        # Tomchei Tmimim is a yeshiva for bochurim, so a woman there is a name that went astray.
        if kind=='learn' and P[i].get('x'): c['learn: a woman']+=1; continue
        pk=prof(i); q=pk[0].setdefault(str(i),{})
        t=json.dumps(q,ensure_ascii=False)
        if kind=='jail':
            # he has to have been of that world at all, or the name found the wrong man
            if not (any(w in t for w in RUS) or (q.get('v') or {}).get('era')
                    or (P[i].get('b') and 5600<=P[i]['b']<=5700)): c['jail: not of Russia']+=1; continue
            v=q.setdefault('v',{})
            if v.get('jail'): c['arrest: already said']+=1; continue
            v['jail']=list(JAIL); c['arrest: added']+=1; pk[1]=True
        else:
            if 'Tomchei' in t: c['Tomchei Tmimim: already said']+=1; continue
            q.setdefault('y',[]).append(list(TT)); c['Tomchei Tmimim: added']+=1; pk[1]=True
# The years the booklets give. A year only goes on a man the tree has none for, and only if it
# sits right with the rest of his family - a father is twelve to seventy years older than his son,
# and nobody lives past a hundred and ten. The booklets name a lot of famous men in passing, and the
# year beside a name is as often the year of the story being told as the year he was born, so a year
# that quarrels with his own family is the reading being wrong, not the family.
Y=json.load(open(R+'data/teshuros-dates.json'))
KIDS=collections.defaultdict(list)
for k,q in enumerate(P):
    for z in (q.get('p') or []):
        if z is not None and z>=0: KIDS[z].append(k)
def sits(i,kind,y):
    q=P[i]
    b,d=q.get('b'),q.get('d')
    if kind=='born':
        if d and not (0<d-y<=110): return False
        for z in (q.get('p') or []):
            if z is not None and z>=0 and P[z].get('b') and not (12<=y-P[z]['b']<=70): return False
        for z in KIDS.get(i,()):
            if P[z].get('b') and not (12<=P[z]['b']-y<=70): return False
    else:
        if b and not (0<y-b<=110): return False
        for z in KIDS.get(i,()):
            if P[z].get('b') and y<P[z]['b']: return False     # (he did not pass away before his child was born)
    return True
for kind in ('born','died'):
    f='b' if kind=='born' else 'd'
    for raw,y,b_,said in Y[kind]:
        i,why=find(raw)
        if i is None: c[kind+': '+why]+=1; continue
        if P[i].get(f): c[kind+': the tree has one']+=1; continue
        if not sits(i,kind,y): c[kind+': quarrels with his family']+=1; continue
        pk=prof(i); pk[0].setdefault(str(i),{})
        P[i][f]=y; c[kind+': added']+=1; pk[1]=True
        DONE.append([i,kind,y,b_])
for n,(o,hit) in PEOPLE.items():
    if hit: json.dump(o,open(R+'web/data/people/%d.json'%n,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
for k,v in sorted(c.items()): print('%-32s %d'%(k,v))
nm=lambda i:(P[i]['n'][0] or P[i]['n'][1] or '?')
for i,kind,y,b_ in DONE: print('   %-5s %-5d %-28s %s'%(kind,y,nm(i)[:28],b_[:34]))
if any(x[1] in ('born','died') for x in DONE):
    F=json.load(open(R+'web/data/family.json'))
    for i,kind,y,b_ in DONE:
        if kind in ('born','died'): F['p'][i]['b' if kind=='born' else 'd']=y
    json.dump(F,open(R+'web/data/family.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
