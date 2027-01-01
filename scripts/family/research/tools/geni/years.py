# Tying Geni to our tree, and taking the years it has that we do not.
#
# Geni was walked outward from our own families, so its people are largely our people - but a name
# is no way to tell which is which, and this tree has taught that lesson twice over. So it goes in
# two steps.
#
# First, anchors: a Geni profile and a person on the tree whose full name stands alone on BOTH
# sides, in English or in Hebrew, and whose years agree. Roughly 2,900 of those.
#
# Then outward from each anchor, through parents, husbands, wives and children. If a man is
# anchored, his father on Geni and his father on the tree are the same father so long as the given
# name agrees and nothing contradicts; the same for a wife, the same for a child. A man whose
# father and wife both fall into place is the right man, which no name ever tells you on its own.
# That carries it from 2,900 to about 7,750, over eight rounds.
#
# Checked afterwards on the surnames, which were never used to match: they agree wherever the tree
# has one at all.
#
# The walk itself (some 23,000 profiles) is not in this repo and is not meant to be. Point SRC at
# it to run this again.
import json,collections,re,unicodedata,sys
S='/tmp/claude-0/s/933244837806/scratchpad/'
st=json.load(open(S+'geni/state.json')); W=st['who']; FAM=st['fam']
P=json.load(open('/home/user/shluchim/web/data/family.json'))['p']
def en(s):
    s=unicodedata.normalize('NFKD',s or '')
    s=re.sub(r'\([^)]*\)',' ',s)                    # (Levik) and the like
    s=re.sub(r'[^A-Za-z ]',' ',s).lower()
    return ' '.join(s.split())
def hb(s):
    s=unicodedata.normalize('NFKC',s or '')
    s=re.sub(r'[\u0591-\u05C7]','',s); s=re.sub(r'[^\u05D0-\u05EA ]',' ',s)
    return ' '.join(s.split())
# A tree Hebrew year covers two Gregorian ones, so a Geni year g fits a tree year h when h is g+3760
# or g+3761. Nothing here turns a Gregorian year into a Hebrew one: it only asks whether they agree.
def fits(h,g): return h is not None and g is not None and g+3760<=h<=g+3761
TE=collections.defaultdict(list); TH=collections.defaultdict(list)
for i,p in enumerate(P):
    a,b=(p.get('n') or ['',''])[0],(p.get('n') or ['',''])[1]
    if en(a): TE[en(a)].append(i)
    if hb(b): TH[hb(b)].append(i)
GE=collections.defaultdict(list); GH=collections.defaultdict(list)
for k,v in W.items():
    a=en((v.get('g') or '')+' '+(v.get('f') or '')); h=hb((v.get('hg') or '')+' '+(v.get('hf') or ''))
    if len(a.split())>=2: GE[a].append(k)
    if len(h.split())>=2: GH[h].append(k)
seed={}; why=collections.Counter()
for dic,tre in ((GE,TE),(GH,TH)):
    for nm,ks in dic.items():
        ids=tre.get(nm) or []
        if len(ks)!=1 or len(ids)!=1: why['not one on each side']+=1; continue
        k,i=ks[0],ids[0]
        v=W[k]; p=P[i]
        if v.get('b') and p.get('b') and not fits(p['b'],v['b']): why['the years disagree']+=1; continue
        if v.get('d') and p.get('d') and not fits(p['d'],v['d']): why['the years disagree']+=1; continue
        both=(v.get('b') and p.get('b')) or (v.get('d') and p.get('d'))
        if not both: why['no year on either to check']+=1; continue
        if k in seed and seed[k]!=i: why['two trees people']+=1; continue
        seed[k]=i; why['anchored']+=1
print('Geni profiles anchored to a person on the tree:',len(seed))
for k,v in why.most_common(): print('   %-28s %d'%(k,v))
json.dump(seed,open(S+'gseed.json','w'))
nm=lambda i:(P[i]['n'][0] or P[i]['n'][1] or '?')
print()
for k in list(seed)[:8]:
    i=seed[k]; v=W[k]
    print('   %-26s %s  geni %s/%s  tree %s/%s'%(nm(i)[:26],(v.get('g') or '')[:18],v.get('b'),v.get('d'),P[i].get('b'),P[i].get('d')))

# ---- outward from the anchors ----
S='/tmp/claude-0/s/933244837806/scratchpad/'
st=json.load(open(S+'geni/state.json')); W=st['who']; FAM=st['fam']
P=json.load(open('/home/user/shluchim/web/data/family.json'))['p']
seed={k:int(v) for k,v in json.load(open(S+'gseed.json')).items()}
def en(s):
    s=unicodedata.normalize('NFKD',s or ''); s=re.sub(r'\([^)]*\)',' ',s)
    return ' '.join(re.sub(r'[^A-Za-z ]',' ',s).lower().split())
def hb(s):
    s=unicodedata.normalize('NFKC',s or ''); s=re.sub(r'[\u0591-\u05C7]','',s)
    return ' '.join(re.sub(r'[^\u05D0-\u05EA ]',' ',s).split())
def fits(h,g): return h is None or g is None or g+3760<=h<=g+3761
KID=collections.defaultdict(list)
for i,p in enumerate(P):
    for z in (p.get('p') or []):
        if z is not None and z>=0: KID[z].append(i)
def same(k,i):
    """could this Geni profile and this person on the tree be one man"""
    v=W.get(k);
    if not v: return False
    if v.get('x',0)!=(1 if P[i].get('x') else 0): return False     # (not a man and a woman)
    if not fits(P[i].get('b'),v.get('b')) or not fits(P[i].get('d'),v.get('d')): return False
    ge,te=en(v.get('g')),en((P[i]['n'] or ['',''])[0])
    gh,th=hb(v.get('hg')),hb((P[i]['n'] or ['',''])[1])
    # the first given name has to be the same one, in one language or the other
    a=ge.split()[0] if ge else None; b=te.split()[0] if te else None
    if a and b and a==b: return True
    c=gh.split()[0] if gh else None; d=th.split()[0] if th else None
    return bool(c and d and c==d)
def gpar(k):
    f=FAM.get(k) or {}
    out=[]
    for pair in (f.get('p') or []): out+= [x for x in pair if x]
    return out
def gmate(k):
    f=FAM.get(k) or {}
    return [x for pair in (f.get('s') or []) for x in (pair[0] or [])]
def gkid(k):
    f=FAM.get(k) or {}
    return [x for pair in (f.get('s') or []) for x in (pair[1] or [])]
known=dict(seed); taken=set(known.values()); c=collections.Counter()
for rnd in range(8):
    new={}
    for k,i in list(known.items()):
        for gl,tl,lab in ((gpar(k),[z for z in (P[i].get('p') or []) if z is not None and z>=0],'a parent'),
                          (gmate(k),[z for z in (P[i].get('s') or []) if z is not None and z>=0],'a wife or husband'),
                          (gkid(k),KID.get(i,[]),'a child')):
            free_g=[x for x in gl if x not in known and x in W]
            free_t=[x for x in tl if x not in taken]
            for g in free_g:
                fit=[t for t in free_t if same(g,t)]
                if len(fit)==1 and sum(1 for x in free_g if same(x,fit[0]))==1:
                    new[g]=fit[0]; c[lab]+=1
    for g,t in new.items():
        if t in taken or g in known: continue
        known[g]=t; taken.add(t)
    if not new: break
    print('round %d: %d more'%(rnd+1,len(new)))
print()
print('anchored by name and year : %d'%len(seed))
print('added through the family  : %d  %s'%(len(known)-len(seed),dict(c)))
print('Geni profiles tied to the tree in all: %d'%len(known))
json.dump({k:int(v) for k,v in known.items()},open(S+'gmatch.json','w'))

# ---- the years the tree has not ----
S='/tmp/claude-0/s/933244837806/scratchpad/'
st=json.load(open(S+'geni/state.json')); W=st['who']
P=json.load(open('/home/user/shluchim/web/data/family.json'))['p']
M={k:int(v) for k,v in json.load(open(S+'gmatch.json')).items()}
nm=lambda i:(P[i]['n'][0] or P[i]['n'][1] or '')
def par(i):
    return [nm(z) for z in (P[i].get('p') or []) if z is not None and z>=0]
rows=[]; c=collections.Counter()
for k,i in sorted(M.items(),key=lambda x:x[1]):
    v=W[k]; b=v.get('b'); d=v.get('d')
    want_b=b and not P[i].get('b'); want_d=d and not P[i].get('d')
    if not (want_b or want_d): continue
    name=nm(i)
    if not name: c['no name to go by']+=1; continue
    ps=par(i)
    rows.append([name,ps[0] if ps else '',ps[1] if len(ps)>1 else '',
                 (b+3760) if want_b else None,(d+3760) if want_d else None,v.get('u') or k])
    c['kept']+=1
# a row only helps if name plus parents point at one person
key=collections.Counter((r[0],r[1],r[2]) for r in rows)
rows=[r for r in rows if key[(r[0],r[1],r[2])]==1]
out={'_about':'Years from Geni for people the tree has none for. Matched to Geni by name and year'
     ' first, then outward through parents, husbands, wives and children, which is far surer than a'
     ' name alone. Kept by name and the names of the parents, not by tree number, because the tree'
     ' is renumbered at every build. A Hebrew year covers two Gregorian ones and Geni gives only the'
     ' Gregorian year, so the Hebrew year here is the Gregorian plus 3760, which is what the years'
     ' already on the tree from this source use in 2,893 of 2,992 cases. Each row is [his name, his'
     ' father, his mother, born, passed away, the Geni profile].','y':rows}
json.dump(out,open('/home/user/shluchim/data/geni-years.json','w'),ensure_ascii=False,indent=1)
print('rows kept:',len(rows),dict(c))
print('   births:',sum(1 for r in rows if r[3]),' passings:',sum(1 for r in rows if r[4]))
print('   of them with no parent named:',sum(1 for r in rows if not r[1] and not r[2]))
