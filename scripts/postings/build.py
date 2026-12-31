# python3 -s scripts/postings/build.py [-v]  -> web/data/postings.json, for the profiles on the map (web/index.html, POST)
#   {"p": {listing "center id|First Last": [the year he came, 1 where it isn't certain, before the house was there: 1 to
#     the town, 2 thereabouts, [[place, place in Hebrew, from, to], ...] his earlier postings]}}
# A wife has her husband's (the page looks him up). The sources and their order: match.py's header.
import json,re,sys,collections
import match as M
from chabadpedia import P as C, HE
# A shliach the founding years (or the houses that are gone, data/growth-closed.json) name at a house he has since left,
# who is on the map elsewhere: read by hand, of 75 of the same name, those with nobody else of it
MOVED={"Moishe Traxler|Houston":[("Austin",1980,0)],"Shmuel Naparstek|Lakewood":[("Marina del Rey",1987,2002)],"Aryeh Dudowitz|Chicago":[("Munster",1995,2003)],
 "Elie Estrin|Surfside":[("Seattle",2004,0)],"Osher Krichevsky|London":[("Omsk",2001,2018)],"Zev Vagner|Moscow":[("Tula",2012,2015)],"Dovid Mondshine|Moscow":[("Kherson",1992,0)],
 "Shaya Gourarie|Fredericksburg":[("Worthing",2022,2024)],"Meier Fischer|Togliatti":[("Nizhny Novgorod",2001,0)],"Menachem Mendel Goldstein|Auckland":[("Christchurch",2008,2011)],
 "Hirsch Rabiski|North York":[("Ladispoli",1984,1991)],"Azriel Chaikin|Kiev":[("Copenhagen",1958,1968),("Brussels",1968,0)],"Mordechai Bigio|San Andrés":[("Medellín",2016,0)]}
HE.update({"Austin":"אוסטין","Marina del Rey":"מרינה דל ריי","Munster":"מאנסטר","Omsk":"אומסק","Tula":"טולה","Worthing":"וורת'ינג","Nizhny Novgorod":"ניז'ני נובגורוד","Christchurch":"קרייסטצ'רץ'","Ladispoli":"לדיספולי","Copenhagen":"קופנהגן","Brussels":"בריסל","Medellín":"מדיין"})
fam=json.load(open(M.R+'web/data/family-map.json')); FY=json.load(open(M.R+'data/founding-years.json'))['centers']
F,R=M.founders(),M.merkos(); V='-v' in sys.argv
O={}; n=collections.Counter(); used=set(); log=collections.defaultdict(list)
for i,men in M.MEN.items():
    cy=M.year_of((FY.get(i) or {}).get('year'))
    for k,p in enumerate(men):
        name=f"{p.get('firstName') or ''} {p.get('lastName') or ''}".strip(); pid=f"{i}|{name}"
        if p.get('husband'): continue
        fm=fam.get(pid); art=fm[3] if fm and len(fm)>3 else 0
        c=C.get(art) if art else None
        y=0; near=0; src=''; f=F.get((i,k))
        if f: y=f[0]; near=int(f[2]!='high'); src='f'
        # (his article says when he came to the town, the founding years when he began at the house)
        if c and c[0]:
            if f and abs(f[0]-c[0])>1: log['the house and the article'].append((pid,*f[:4],c[0]))
            y=c[0]; near=0; src='c'
        if not y and p.get('lastName'):
            s=M.norm(''.join(x for x in p['lastName'] if x.isascii() and x.isalpha()))
            W=[M.norm(w) for q in men if q.get('husband')==name for w in re.findall(r"[A-Za-z']+",q.get('firstName') or '')]
            rs=[r for r in R.get(s,()) if M.km(r['pt'],M.PT[i])<25 and M.is_(p,r['name'].split()[:-1],r['name'].split()[-1])>=2]
            # (his wife's name on the card and in the record: a namesake where they have none in common)
            if W and any(r['wife'] for r in rs):
                a=len(rs); rs=[r for r in rs if not r['wife'] or any(M.one(x,z) or z in x or x in z for x in W for z in r['wife'])]
                if len(rs)<a and not rs: log['another wife'].append((pid,W))
            rs={r['y'] for r in rs}
            twin=sum(1 for q in men if q is not p and not q.get('husband') and M.is_(q,p['firstName'].split(),p['lastName'])>=2) if p.get('firstName') else 0
            if len(rs)==1 and not twin: y=rs.pop(); near=1; src='m'
        e=list(c[1]) if c else []
        e+=MOVED.get(f"{name}|{M.CN[i].get('city')}",[]); used|={f"{name}|{M.CN[i].get('city')}"}
        # (a posting he left when he came here, by its own words or by the year)
        e=[(pl,a,b) for pl,a,b in e if not(y and a and a>y)]
        # (a year no later than the start of an earlier posting is that posting's, not when he came here)
        if y and any(st and y<=st for pl,st,b in e): log['the year is an earlier posting\'s'].append((pid,y,src,e)); y=near=0; src=''
        # (there before the house was: 1 by his article, 2 by the record, whose town may be the next one)
        first=(1 if src=='c' else 2) if y and cy and y<cy-1 and src!='f' else 0
        if y or e: O[pid]=[y,near,first]+([[[pl,HE[pl],a,b] for pl,a,b in e]] if e else []); n[src if y else '-']+=1; n['earlier']+=bool(e); n['before the house']+=first>0
print(dict(n),'men with no year',sum(1 for v in M.MEN.values() for p in v if not p.get('husband'))-sum(1 for v in O.values() if v[0]),'| not on the map:',set(MOVED)-used)
for k,v in log.items(): print(k,len(v)); [print('  ',*x) for x in (v if V else [])]
for v in O.values():
    while len(v)==3 and v[-1]==0: v.pop()
json.dump({'p':O},open(M.R+'web/data/postings.json','w'),ensure_ascii=False,separators=(',',':'))
