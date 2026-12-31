import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from en import *
import random
WRITE='--write' in sys.argv
O=json.load(open(S+'graph2.json')); M=json.load(open(S+'match.json')); MP=M['mp']; g={int(k):v for k,v in M['res'].items()}
def tp(i):
    while 'to' in O[i]: i=O[i]['to']
    return i
def split(n):
    w=cl(n).split()
    if len(w)<2: return cl(n),''
    if len(w)>=3 and w[-2] in('שם','בן','אבו','בר','די','דה','משי','הלוי','הכהן'): return ' '.join(w[:-2]),' '.join(w[-2:]).replace('הלוי ','').replace('הכהן ','')
    return ' '.join(w[:-1]),w[-1]
at={c['id']:c for f in G for c in f['properties']['centers']}
def person(m,c):
    return next(p for p in at[c]['personnel'] if f"{(p.get('firstName') or '').strip()} {(p.get('lastName') or '').strip()}".strip()==m['k'])
def rec(m,f): return next((person(m,c)[f] for c in m['ls'] if person(m,c).get(f)),None)
def fn(m): return toks(' '.join(HF.get(w,'') for w in m['k'].split()[:-1]))
# how many of one name there are in all of it: with a common one, a place alone doesn't tell
names=collections.Counter()
for o in O:
    if 'to' in o or o.get('f') or not o.get('he'): continue
    a,b=split(o['he'])
    if b: names[(min(skel(b)),tuple(sorted(min(x) for x in toks(a))))]+=1
def common(o):
    a,b=split(o['he']); return names[(min(skel(b)),tuple(sorted(min(x) for x in toks(a))))]
on={}   # graph person -> map person
for i,v in g.items(): on.setdefault(tp(v[2]),i)
skip=collections.Counter(); rows=[]
def strong(v): return any(w=='nee' or w=='father' or w.startswith('wife') for w in v[1])
HAND={'משתמש:מוישי גורליק/אברהם זרח סלווין':'אברהם זרח סלווין','גדעון מאנ"ש':'גדעון טביב','אברהם יחיאל':'אברהם יחיאל גרינגלס','יצחק גורביץ הייטס':'יצחק גורביץ',"טודרוס וג'קלין דרייפוס":'טודרוס דרייפוס','פנחס סודק בתיה סודק':'פנחס סודק','מנחם מענדל פלדמן מאלע פלדמן':'מנחם מענדל פלדמן','הצבאי רס"ר הרב יוסף זהבי':'יוסף זהבי','שלומי כהן אלורו':'שלומי אלורו'}
for o in O:
    if o.get('he') in HAND: o['he']=HAND[o['he']]
def father(o): return tp(o['pf']) if o.get('pf') is not None and O[tp(o['pf'])].get('he') else None
def house(i):
    m=MP[i]; ls=m['ls']; d=[c for c in ls if person(m,c).get('isDirector')]; return (d or ls)[0]
for i,m in enumerate(MP):
    if i in g and not m['fem']:
        v=g[i]; o=O[tp(v[2])]
        if not strong(v) and common(o)>=4: skip['common name, place only']+=1; continue
        F=father(o); child=o
    elif m['fem'] and m['sp'] in g:
        v=g[m['sp']]; h=O[tp(v[2])]
        if not strong(v) and common(h)>=4: skip['common name, place only']+=1; continue
        c=[O[tp(x)] for x in h['sp']]; c=[x for x in c if father(x) is not None]
        my=fn(m); nm=[x for x in c if x.get('he') and (compat(my,toks(x['he'])) or compat(my,toks(split(x['he'])[0])))]
        if not nm:
            nm=[x for x in c if not x.get('he')]
            # (unnamed there: only where he has one father-in-law, and no wife by another name)
            if len({father(x) for x in c})>1 or any(O[tp(x)].get('he') for x in h['sp']) or h.get('wife') and not any(compat(my,toks(w)) for w in h['wife']): nm=[]
        if len({father(x) for x in nm})!=1:
            if c: skip['wife unclear']+=1
            continue
        child=nm[0]; F=father(child)
    else: continue
    if F is None: skip['no father told']+=1; continue
    rows.append((i,child,F))
def title(F):
    j=on.get(F); f=O[F]
    if j is not None: return ('Rabbi','הרב') if person(MP[j],MP[j]['ls'][0]).get('title','').startswith('Rabbi') else ('Reb','ר׳')
    d=' '.join(f.get('desc') or [])
    return ('Rabbi','הרב') if f.get('art') and re.search(r'(?<![א-ת])(?:ה?שליח|משלוחי|משפיע|רבה של|רב |ראש ישיב|ר"מ|דיין|מד"א|משגיח|רב ה)',d) else ('Reb','ר׳')
out=[]; weird=[]; nees=[]; ok=0; diff=[]
unify=collections.defaultdict(list)
for i,child,F in rows:
    m=MP[i]; f=O[F]; cur=rec(m,'father'); curH=rec(m,'fatherHe')
    a,b=split(f['he']); last=m['k'].split()[-1] if not m['fem'] else (rec(m,'nee') or '')
    pref=[person(m,m['ls'][0]).get('lastName')] if not m['fem'] else [rec(m,'nee')]
    if m['fem'] and pref[0] and b:
        nh=rec(m,'neeHe') or HL.get(pref[0]) or neeL.get(pref[0])
        if nh and not skel(nh)&skel(b): diff.append((m['k'],'née',pref[0],'but father',f['he'])); continue
    if not b:
        if m['fem']:
            if not pref[0]: skip['father with no last name']+=1; continue
            b=rec(m,'neeHe') or HL.get(pref[0]) or neeL.get(pref[0]); 
            if not b: continue
        else: b=HL.get(pref[0])
    if cur: 
        ok+=1; unify[F].append((i,cur,curH)); 
        if m['fem'] and not rec(m,'nee'): nees.append((i,F,b,cur))
        continue
    e,k1=efirst(a); l,k2=elast(b,[p for p in pref if p]); j=on.get(F)
    if j is not None and MP[j]['k'].split()[-1] and not strong(g[j]) and common(f)>=4: j=None
    if not(k1 and k2): weird.append((m['k'],f['he'],e+' '+l)); continue
    t=title(F)
    if j is not None: name=MP[j]['k'].replace('\u200e','')
    else: name=e+' '+l
    he=re.sub(r"\s+",' ',re.sub(r"\(.*?\)",'',f['he'] if split(f['he'])[1] else f['he']+' '+b)).replace("'",'׳').replace('"','״')
    fw=child.get('fw') or []
    fa=f.get('art')
    src=next(((x,k) for x,k in fw if x==fa and k in('son','dau','sil')),None) or next(((x,k) for x,k in fw if k in('fat','fil')),None) or next(((x,k) for x,k in fw if k in('son','dau','sil')),None) or (fw[0] if fw else None)
    if not src: skip['no source']+=1; continue
    say={'son':': his son','dau':': his daughter','sil':': his son-in-law','bro':': his brother','sis':': his sister'}.get(src[1],'')
    r={'person':m['k']}
    if m['sp'] is not None: r['spouse']=MP[m['sp']]['k']
    r['centers']=m['ls']; r['father']=f'{t[0]} {name}'; r['fatherHe']=f'{t[1]} {he}'
    if j is not None: r['fatherCenter']=house(j)
    r['source']=f'Chabadpedia, "{src[0]}" (copy of 24 Dec 2026){say}'
    out.append((i,r,F))
    if m['fem'] and not rec(m,'nee'): nees.append((i,F,b,name))
print('agree',ok,'| new fathers',len(out),'| née too',len(nees),'| skipped',dict(skip),'| odd spelling',len(weird),'| née differs',len(diff))
for x in weird: print('  odd',x)
for x in diff[:40]: print('  née?',x)
random.seed(int(next((a for a in sys.argv[1:] if a.isdigit()),'1')))
for i,r,F in random.sample(out,min(25,len(out))): print(json.dumps(r,ensure_ascii=False)[:330], g.get(i,g.get(MP[i]['sp']))[1])
json.dump({'out':[(i,r,F) for i,r,F in out],'nees':nees,'on':{str(k):v for k,v in on.items()},'unify':{str(k):v for k,v in unify.items()},'rows':[(i,O.index(c) if 0 else c['i'],F) for i,c,F in rows]},open(S+'apply.json','w'),ensure_ascii=False)
