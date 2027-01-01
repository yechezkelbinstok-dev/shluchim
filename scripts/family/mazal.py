# the mazal tov lists of COLlive (collive.com/mazel-tov/page/N/) and Anash.org (anash.org/simchas/page/N/) -> data/mazal.json, for lchaim.py
#   python3 -I scripts/family/mazal.py PAGES.json     PAGES: {"anash/12": the page's text (markdown), "collive/300": ...}, the pages read one at a time:
#   COLlive turns away anyone who asks for five at once.
#   e: engagements {g:[given,family,town],k:[...],gf,kf (the fathers, where told),d,u}; b: births {g:[given,family,''],k:[given,her family,''],at,d,u}
import re,json,sys,collections
PG=json.load(open(sys.argv[1])); ROOT=__file__.rsplit('/scripts/',1)[0]
MON={m:i+1 for i,m in enumerate('January February March April May June July August September October November December'.split())}
RB=r"(?:r['’`׳]?|reb|rabbi|rav|harav|horav|hagaon|hr['’`]|dr\.?|mr\.?|hatomim)"
def cl(s):
    s=re.sub(r'\[[^\]]*\]\([^)]*\)','',(s or ''))          # (the share links Anash puts at the end of a notice: WhatsApp, Facebook, X, Gmail)
    s=re.sub(r'\[\s*(?:WhatsApp|Facebook|X|Twitter|Gmail|Telegram|Email|Print|Share)\s*\]','',s,flags=re.I)
    s=re.sub(r'\s*(?:WhatsApp|Facebook|Gmail|Telegram|Email|Print|Share)\s*$','',s,flags=re.I)
    return re.sub(r'\s+',' ',re.sub(r'\*\*|\\|​',' ',s.replace('\xa0',' ').replace('–','-').replace('—','-'))).strip(' ,.-:&')
def day(b): m=re.search(r'\b([A-Z][a-z]+) (\d+), (20\d\d)',b); return '%s-%02d-%02d'%(m[3],MON[m[1]],int(m[2])) if m and m[1] in MON else ''
def rb(s): return re.sub('^(?:'+RB+r'\s+)+(?=\S)','',s,flags=re.I)
def fa(s):
    s=cl(s)
    while 1:
        t=rb(re.sub(r"^(?:ben|bas|bat|b['’]|son of|daughter of)\s+",'',s,flags=re.I))
        if t==s: break
        s=t
    s=re.sub(r"\s*(?:a[\"'”׳]?h|z[\"'”]?l|hy[\"'”]?d|ob[\"'”]?m|\*|and mrs.*)\.?$",'',s,flags=re.I); return cl(s)
def side(s):
    """'Yossi Rosenblum (ben R' Shuey) - Caracas, Venezuela' -> given, family, town, father"""
    s=cl(s); f=''; m=re.search(r"\(\s*((?:ben|bas|bat|son of|daughter of)\b[^)]*)\)",s,re.I)
    if m: f=fa(m[1]); s=cl(s[:m.start()]+' '+s[m.end():])
    t=''; m=re.search(r'\(([^)]*)\)',s)
    if m: t=cl(m[1]); s=cl(s[:m.start()]+' '+s[m.end():])
    m=re.split(r'\s+-\s*|\s*-\s+',s,maxsplit=1); n=rb(cl(m[0])); t=cl(m[1]) if len(m)>1 and cl(m[1]) else t
    w=n.split(); k=2 if len(w)>2 and w[-2].lower() in('ben','bar','cohen','levi','de','von','van','abba') else 1
    if re.search(r'\d|https?:|night|tonight',t): t=re.split(r"\s*(?:tonight|https?:|\d)",t,flags=re.I)[0]
    return [' '.join(w[:-k]),' '.join(w[-k:]),cl(t)],f
END=re.compile(r"\**\s*(?:L['’`]?\s?C?h?aim|Le?c?haim|Shalom Zoch|Sholom Zoch|Wedding|Vort|Kiddush|Bris\b)[^\n]*",re.I)
E=[];B=[];st=collections.Counter()
def eng(r,d,u):
    p=re.split(r'\s+(?:to|and)\s+(?=\S)',r,maxsplit=1) if not re.search(r'\bto\b',r) else re.split(r'\s*\bto\b\s*',r,maxsplit=1)
    if len(p)<2: st['not read']+=1; return
    (g,gf),(k,kf)=side(p[0]),side(p[1])
    if not(g[0] and k[0]): st['not read']+=1; return
    E.append({'g':g,'k':k,**({'gf':gf} if gf else {}),**({'kf':kf} if kf else {}),'d':d,'u':u})
def birth(r,d,u):
    x=re.split(r'\bto\b',r,maxsplit=1)[-1] if re.search(r'\bto\b',r) else r; nee=re.search(r"\(?\s*(?:n[eé]e|maiden name)[:\s]+([^)\-,]+?)\s*(?:\)|(?=\s-\s)|,|$)",x,re.I) or re.search(r'\(([A-Z][a-z]+)\)',x)
    if not nee: st['birth, her family not told']+=1; return
    m=cl(nee[1]); x=x[:nee.start()]+' '+x[nee.end():]; x=re.sub(r'\([^)]*\)','',x)
    x=re.sub(r'\*\*\s*$','',x); p=re.split(r'\s+-\s*|\s*-\s+',cl(x),maxsplit=1); a=rb(cl(p[0])); y=re.split(r'\s+and\s+|\s*[&+]\s*',a,maxsplit=1,flags=re.I)
    if len(y)<2: st['not read']+=1; return
    h,w=y[0].split(),y[1].split(); at=cl(p[1]) if len(p)>1 else ''
    if len(w)>=2 and len(h)>=1: g,k,s=' '.join(h),' '.join(w[:-1]),w[-1]
    elif len(h)>=2 and len(w)==1: g,k,s=' '.join(h[:-1]),w[0],h[-1]
    else: st['not read']+=1; return
    k=re.sub(r'^mrs\.?\s+','',k,flags=re.I)
    if not k or not m or len(m.split())>3 or not g: st['not read']+=1; return
    B.append({'g':[g,s,''],'k':[k,m,''],'at':at,'d':d,'u':u})
for key,t in PG.items():
    if key.startswith('anash'):
        for b in re.split(r'\n?#{3,6} ',t)[1:]:
            h,_,r=b.partition('\n')
            if h.strip()=='Mazal Tovs' or not r.strip(): continue
            d=day(r); r=re.sub(r'^.*?20\d\d\s*','',r,count=1,flags=re.S) if d else r
            m=re.match(r"\s*(?:R['’]|Rabbi)?\s*\*\*(.+?)\*\*\s*and\s*\*\*(.+?)\*\*\s*\(née (.+?)\)\s*\*\*(.+?)\*\*\s*(.*)$",r,re.S)
            if m: B.append({'g':[cl(m[1]),cl(m[4]),''],'k':[cl(m[2]),cl(m[3]),''],'at':cl(m[5]),'d':d,'u':'https://anash.org/simchas/'}); continue
            r=cl(END.sub('',re.sub(r'\s+',' ',r)))
            if re.search(r'\bbaby\b|\btwins?\b',r,re.I) or re.search(r'baby|twin|birth',h,re.I): birth(r,d,'https://anash.org/simchas/')
            else:
                # (after her town comes when and where the l'chaim is, with nothing between)
                r=re.split(r"\s+(?:(?:Sun|Mon|Tues?|Wed|Wednes|Thurs?|Fri)(?:day)?\b|Motz|Tonight|Tomorrow|Today)",r)[0]; r=re.split(r'\s+(?:in|at) (?=[A-Z0-9])',r)[0]; eng(r,d,'https://anash.org/simchas/')
    else:
        for b in re.split(r'\n(?=[A-Z][a-z]+ \d+, 20\d\d -)','\n'+t.replace('–','-'))[1:]:
            h=re.search(r'## \[(.*?)\]\((https://collive.com/mazel-tov/[^)]*)\)(.*)',b,re.S)
            if not h: continue
            r=re.split(r'\n\[!\[|\n\[Share\]|\n!\[',h[3])[0]; r=cl(END.sub('',r))
            if not r: continue
            if re.search(r'\bbaby\b|\btwins?\b|\btriplets',r,re.I) or re.match(r'(?:boy|girl) to',r,re.I): birth(r,day(b),h[2])
            else: eng(r,day(b),h[2])
# (what's there from pages read before stays: a run on new pages only adds)
try: _o=json.load(open(ROOT+'/data/mazal.json'))
except FileNotFoundError: _o={'e':[],'b':[]}
_k=lambda x:json.dumps([x.get('u'),x['g'][:2],x['k'][:2],x['d']],ensure_ascii=False)
for new,old in((E,_o['e']),(B,_o['b'])):
    h={_k(x):x for x in new}
    for x in old:   # (a page read again keeps the fathers its entries had from the other site)
        for w in('gf','kf'):
            if _k(x) in h and x.get(w) and not h[_k(x)].get(w): h[_k(x)][w]=x[w]
    new+=[x for x in old if _k(x) not in h]
E.sort(key=lambda x:x['d']); B.sort(key=lambda x:x['d'])
# (a town told where the father goes isn't a father; "Yosef & Yaffie" is Yosef; "Northbrook IL" is "Northbrook, IL")
for x in E:
    for z,w in(('g','gf'),('k','kf')):
        v=x.get(w)
        if v and re.search(r',\s*\S',v):
            del x[w]
            if not x[z][2]: x[z][2]=v
        elif v: x[w]=re.split(r'\s+(?:&|and)\s+',v)[0]
        x[z][2]=re.sub(r'(?<=[a-z]) ([A-Z]{2})$',r', \1',x[z][2])
# (one couple posted by two sites, one naming the fathers and one not, or a name spelled two ways: each entry has what the
# other tells; then the same names in one month are one entry)
_l=lambda x:re.sub(r'[^a-z]','',x.lower())
_day=lambda d:int(d[:4])*365+int(d[5:7])*30+int(d[8:10]) if d else 0
_by={}
for x in E: _by.setdefault((_l(x['k'][0]),_l(x['k'][1])),[]).append(x)
for L in _by.values():
    for x in L:
        for y in L:
            if x is y or abs(_day(x['d'])-_day(y['d']))>45 or not(_l(x['g'][0])==_l(y['g'][0]) or _l(x['g'][1])==_l(y['g'][1])): continue
            for w in ('gf','kf'):
                if y.get(w) and not x.get(w): x[w]=y[w]
seen=set(); E=[x for x in E if not((k:=json.dumps([x['g'],x['k'],x['d'][:7]]))in seen or seen.add(k))]
json.dump({'e':E,'b':B},open(ROOT+'/data/mazal.json','w'),ensure_ascii=False,separators=(',',':')); print(len(E),'engagements, with a father',sum(1 for x in E if x.get('gf') or x.get('kf')),'|',len(B),'births',dict(st))
