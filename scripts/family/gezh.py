# The gezh meter: how many doros a person's families have been Lubavitcher chassidim, unbroken.
#
# One number, not tiers. Every line counts for its share: a father's side is half, each grandparent
# a quarter, and so on, so one descent on one of eight sides doesn't read the same as eight.
# For each line the count stops at the first forebear who isn't known as a Lubavitcher chossid,
# which is what "unbroken" means. So the number is the doros back that the families held, on average
# across all the lines: 4 means roughly four doros on every side.
#
# Then the small things that go beyond merely being from anash: Tomchei Tmimim in Russia, standing
# up to the Soviets, being a mashpia, a chozer or a rov of anash, the old yishuv of Chevron and
# Tzfas, and the Rebbeim's own blood. Each is worth a fraction of a doiro and is counted by the same
# shares, so a great-grandfather's mesiras nefesh counts for a quarter of what a father's would.
#
#   python3 -I scripts/family/gezh.py [NAME ...]    -> data/gezh.json, and a line for each name asked
import json,os,sys,re,collections
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
P=json.load(open(R+'web/data/family.json'))['p']
D={}
for f in os.listdir(R+'web/data/people'):
    if f.endswith('.json'):
        for k,v in json.load(open(R+'web/data/people/'+f)).items(): D[int(k)]=v
def s(v): return json.dumps(v,ensure_ascii=False) if v is not None else ''
RUS=('Lubavitch','Nevel','Kremenchug','Vitebsk','Zhitomir','Samarkand','Poltava','Rostov','Warsaw','Otwock','Kutais','Charkov','Kharkov','Tashkent','Bukhara','Georgia','Russia','Soviet')
OLD=('Chevron','Hebron','Tzfas','Safed','Teveria','Tiberias')
ANASH=('Mashpia','Chozer','Rov of anash','Rav of anash','Beis Din Rabbonei Chabad','Vaad Rabbonei Lubavitch','Rabbonei Chabad','Mazkir','Machon Halacha Chabad')
CHB=('Chabad','Lubavitch','Tomchei Temimim','Oholei Torah','Oholei Yosef Yitzchok','Achei Temimim','Beis Rivkah','Bais Rivkah','Machon Chana','Hadar Hatorah','Kfar Chabad','Crown Heights','770','Merkos','Tzach','Tzeirei Agudas Chabad','Reshet')
# Whose chossid a man was. Being a chossid in Russia of the Rebbeim is the thing itself, so it is
# worth more than anything else counted here. The Frierdiker Rebbe's nesius began in Russia and
# ended in America, so it stands a little below them; being a chossid of the Rebbe is what everyone
# in Lubavitch is, so it counts for little.
RUSSIA={52,16,72,53,66}     # the Alter Rebbe, the Mitteler Rebbe, the Tzemach Tzedek, the Maharash, the Rashab
FRIER={83}
def marks(i):
    """what is known of this one person"""
    o=D.get(i) or {}; p=P[i]
    # The events are facts about him like any other field, and 39 men had their Tomchei Tmimim
    # written only there, so the meter never saw it.
    t=s(o.get('y'))+s(o.get('i'))+s(o.get('s'))+s(o.get('r'))+s(o.get('j'))+s(o.get('h'))+s(o.get('u'))+s(o.get('e'))
    places=s(o.get('l'))+s((o.get('b') or {}).get('p'))+s((o.get('d') or {}).get('p'))
    m=set()
    if 'Tomchei Temimim' in t or 'Tomchei Tmimim' in t: m.add('tt')
    if 'tt' in m and any(w in t or w in places for w in RUS): m.add('tt-russia')
    if (o.get('v') or {}).get('jail'): m.add('jail')
    if any(w in t for w in ANASH): m.add('anash-rov')
    if any(w in places for w in OLD) and (p.get('b') or 9999)<5680: m.add('old-yishuv')
    if o.get('z'): m.add('rebbeim')            # descends from a tzaddik by a line on the tree
    era=set((o.get('v') or {}).get('era') or [])     # whose chossid he was
    if era & RUSSIA: m.add('chossid-russia')
    elif era & FRIER: m.add('chossid-frierdiker')
    elif era: m.add('chossid')
    lub = ('tt' in m) or any(w in t for w in CHB) or ('Lubavitch' in places or 'Kfar Chabad' in places
           or 'Crown Heights' in places) or bool(p.get('u')) or 'jail' in m or 'anash-rov' in m \
           or bool(p.get('c')) or bool(p.get('a')) or bool((o.get('v') or {}).get('era'))
    return m,lub
MK={}
def mk(i):
    if i not in MK: MK[i]=marks(i)
    return MK[i]
# Someone whose child is anash and whose own parent is anash was anash too, whether or not anything
# was written of him. Without this the line breaks at every forebear nobody wrote about.
for i in range(len(P)): mk(i)
KID=collections.defaultdict(list)
for i,p in enumerate(P):
    for a in (p.get('p') or []):
        if a is not None and 0<=a<len(P): KID[a].append(i)
# And a father of anash was anash, whether or not anybody wrote of him: these families are on this
# tree because they are anash. It stops at the Alter Rebbe's own time, because before Chassidus
# Chabad there was nobody to be a Lubavitcher chossid, so the yichus from further back is yichus,
# not doros of anash.
START=5550
for _ in range(14):
    more=0
    for i in range(len(P)):
        if MK[i][1]: continue
        b=P[i].get('b')
        if b and b<START: continue
        if any(MK[k][1] for k in KID.get(i,())) or any(MK[k][1] for k in (P[i].get('p') or ()) if k is not None and k>=0):
            MK[i]=(MK[i][0],True); more+=1
    if not more: break
# There is beis harav and there is gezh, and they are two things, not one scale. Gezh is doros of
# being chassidim. Coming from the Rebbeim is yichus, and it counts for nothing here - not a little,
# nothing - because a family can be as gezh as they come with none of it, and descent from the
# Mitteler Rebbe does not make a family gezh. The profile says whom a man descends from on its own
# line, which is where that belongs.
# Being a chossid in Russia of the Rebbeim is what makes a line anash, and that is the whole base
# of the reading already, so paying much for it again counts one fact twice; and nearly everyone in
# Lubavitch then has it, so it dates a family rather than telling it apart. Sitting in Siberia and
# learning in the underground Tomchei Tmimim are the things beyond that - costly, rare and chosen -
# so they weigh the most.
WORTH={'jail':.9,'tt-russia':.7,'chossid-russia':.45,'old-yishuv':.4,'anash-rov':.4,
       'chossid-frierdiker':.3,'chossid':.1}
ONCE=set()
def score(i,deep=14):
    """how much of his ancestry is anash, how far it is traced, and the small things"""
    doros=0.0; extra=0.0; broke=0.0; traced=0.0; seen=set()
    front=[(i,1.0,0,frozenset())]
    while front:
        nxt=[]
        for n,w,g,done in front:
            for a in (P[n].get('p') or []):
                if a is None or a<0 or a>=len(P): continue
                key=(a,g)
                m,lub=mk(a)
                traced+=w/2
                ab=P[a].get('b')
                # A forebear from before Chassidus Chabad is where the line stops, because that is
                # where Chabad itself starts - there are only so many doros to be had. It used to be
                # counted as traced and not as anash, which made the Alter Rebbe and the Tzemach
                # Tzedek count against their own descendants: the Tzemach Tzedek read 0.00, both his
                # parents being born before the floor. A line that reaches back that far has gone as
                # far as it can go, so it counts for a doiro and ends there.
                if ab and ab<START: doros+=w/2; continue
                if lub:
                    doros+=w/2
                    for k in (m&WORTH.keys())-done: extra+=WORTH[k]*(w/2)
                    if g+1<deep: nxt.append((a,w/2,g+1,done|(m&ONCE)))
                else:
                    # a line that stops being anash: see whether it comes back further up
                    back=False; q=[(a,3)]
                    while q and not back:
                        z,left=q.pop()
                        if left<=0: continue
                        for y in (P[z].get('p') or []):
                            if y is None or y<0: continue
                            if mk(y)[1]: back=True; break
                            q.append((y,left-1))
                    if back: broke+=w/2
        front=nxt
    # A line that runs out of records is not a line that broke. What counts is how much of the
    # ancestry anybody can show is anash, and that is worth the same whether the family was written
    # down for four doros or for six; the doros still tell, but they stop telling much after a few.
    pure = doros/traced if traced else 0.0
    base = pure*5*(1-.6**doros)
    return base,extra,broke
OUT={}
for i in range(len(P)):
    if not P[i].get('p'): continue
    d,e,b=score(i)
    if d<=0 and e<=0: continue
    OUT[i]=round(max(0.0,d+e-b*.5),2)
v=sorted(OUT.values())
TOP=v[-1] if v else 1.0
# Out of ten, for reading. The doros are the real measure; this is only that number set against the
# highest on the tree, so the top of the tree is ten and everyone else sits where they fall.
TEN={i:round(x/TOP*10,1) for i,x in OUT.items()}
# A joke the owner asked for. It is noted here, in the data, and nowhere the page can show: on his
# profile it reads like any other, which is the whole point of it.
JOKE={'Yechezkel Binstok':[100,'Not a real reading. The owner asked for it, to annoy a friend.']}
J={}
for nm,(val,why) in JOKE.items():
    for i,q in enumerate(P):
        if (q.get('n') or [''])[0]==nm: J[i]=[val,why]
json.dump({'_about':'gezh.py: the doros a family has been Lubavitcher chassidim, unbroken, each line'
           ' by its share. v: that number. ten: the same out of ten, against the highest on the tree.'
           ' joke: not readings at all. They are written onto the profile like any other, on purpose.',
           'top':TOP,'v':OUT,'ten':TEN,'joke':J},
          open(R+'data/gezh.json','w'),separators=(',',':'))
print('people with a reading:',len(OUT))
if v:
    q=lambda f: v[int(len(v)*f)]
    print('  doros : lowest %.2f  quarter %.2f  middle %.2f  three-quarters %.2f  top tenth %.2f  highest %.2f'%(v[0],q(.25),q(.5),q(.75),q(.9),v[-1]))
    print('  of ten: lowest %.1f  quarter %.1f  middle %.1f  three-quarters %.1f  top tenth %.1f  highest 10'%tuple(x/TOP*10 for x in (v[0],q(.25),q(.5),q(.75),q(.9))))
    if J: print('  the joke:',', '.join('%s %s'%((P[i]['n'][0]),J[i][0]) for i in J))
# onto the profiles, so the page has it without fetching anything more
WORDS=[(1.5,'not gezh','לא געזשע'),(3,'a bit gezh','קצת געזשע'),(4.5,'somewhat gezh','די געזשע'),
       (6,'gezh','געזשע'),(7.5,'very gezh','געזשע מאוד'),(9,'extremely gezh','געזשע ביותר'),
       (99,'gezh shebegezh','געזשע שבגעזשע')]
def word(x):
    for top,en,he in WORDS:
        if x<top: return [en,he]
    return [WORDS[-1][1],WORDS[-1][2]]
KIDOF=collections.defaultdict(list)
for i_,q_ in enumerate(P):
    for z_ in (q_.get('p') or ()):
        if z_ is not None and z_>=0: KIDOF[z_].append(i_)
def guess(i,far=4):
    # Roughly when he was born, from whoever near him has a year, a doiro taken as 28 years.
    seen={i}; q=[(i,0)]
    while q:
        a,g=q.pop(0)
        if g:
            bb,dd=P[a].get('b'),P[a].get('d')
            y=bb if bb else (dd-70 if dd else None)
            if y: return y-28*g
        if g>=far: continue
        for z in (P[a].get('p') or ()):
            if z is not None and z>=0 and z not in seen: seen.add(z); q.append((z,g-1))
        for z in KIDOF.get(a,()):
            if z not in seen: seen.add(z); q.append((z,g+1))
    return None
# Having no years of his own does not put a man in dor hashvii. Efraim Okunov of Mirgorod and Romen
# has none, and his son was born in 5672, so he was gone long before 5710. Where the years are
# missing the tree is asked instead: a doiro of 28 years up or down from whoever near him has one.
# The meter is for dor hashvii: those who lived in the Rebbe's nesius, and those born since. A man
# who passed away before it is of another dor, and nobody asks how gezh he was - there were only a
# few doros of Chassidus Chabad behind him to begin with - so he gets no meter at all.
DOR=next((q['r'][0] for q in P if q.get('r') and q['n'][0]=='The Rebbe'),5710)
REBBEIM=set()
for i_,q_ in enumerate(P):
    if q_.get('r'):
        REBBEIM.add(i_); REBBEIM.update(z for z in (q_.get('s') or ()) if z is not None and z>=0)
# Nobody weighs a Rebbe for gezh. It is not a thing you say about the Rebbe, and a meter on him, or
# on a Rebbetzin, reads as though he were being measured against his own chassidim. Neither gets one.
def recent(i):
    if i in REBBEIM: return False
    d=P[i].get('d')
    if d: return d>=DOR                 # (he lived to see it)
    b=P[i].get('b') or guess(i)
    return b is None or b>=DOR-30       # (a grown man when the nesius began; those who were not are gone)
import glob
done=0; SEEN=set()
for f in glob.glob(R+'web/data/people/*.json'):
    o=json.load(open(f,encoding='utf8')); hit=False
    for k in list(o):
        i=int(k)
        if i in TEN and recent(i):
            o[k]['gz']=[TEN[i],OUT[i]]+word(TEN[i]); hit=True
        elif 'gz' in o[k]: del o[k]['gz']; hit=True
        if i in J:
            o[k]['gz']=[10,J[i][0]]+word(99); hit=True    # (on the page it reads like any other)
        o[k].pop('gzj',None)
    if hit: json.dump(o,open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':')); done+=1
    SEEN.update(int(k) for k in o)
# A man with no profile of his own still stands on the tree with a card, so he gets his reading too:
# Dovid Okonov, born 5766, had none because nobody had written anything else about him.
fresh=collections.defaultdict(dict)
for i in TEN:
    if i in SEEN or not recent(i): continue
    fresh[i%128][str(i)]={'gz':[TEN[i],OUT[i]]+word(TEN[i])}
for n,add in fresh.items():
    f=R+'web/data/people/%d.json'%n
    o=json.load(open(f,encoding='utf8')) if os.path.exists(f) else {}
    o.update(add); json.dump(o,open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print('profiles given a reading:',done,'files;',sum(len(v) for v in fresh.values()),'who had no profile at all')

NAME={}
for i,p in enumerate(P):
    n=(p.get('n') or [''])[0]
    if n: NAME.setdefault(n.lower(),[]).append(i)
for want in sys.argv[1:]:
    hit=[i for n,l in NAME.items() if want.lower() in n for i in l]
    hit.sort(key=lambda i:-OUT.get(i,0))
    for i in hit[:6]:
        d,e,b=score(i)
        m=set()
        for a in (P[i].get('p') or []):
            if a is not None and a>=0: m|=mk(a)[0]
        print('  %-30s %5.2f   (anash %.2f, marks %.2f, broken %.2f)  %s'%((P[i]['n'][0])[:30],OUT.get(i,0),d,e,b,','.join(sorted(m&WORTH.keys()))))
