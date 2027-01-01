# ancestors.json -> scripts/family/yichus.txt, in the build's own language
import json,re,collections
d=json.load(open('ancestors.json')); WAY=json.load(open('ways.json')); PPL=d['people']; UP={k:v for k,v in d['up'].items()}
LAT=re.compile(r"[^A-Za-z0-9 .'()\-]"); HEB=re.compile(r"[^\u05d0-\u05ea\u05f3\u05f4\"' ()\-]")
def en(s): return re.sub(r'\s+',' ',LAT.sub(' ',s or '')).strip(' .-')   # (the name as Geni has it: nothing taken out of it, so "of Horodok" stays "of Horodok")
def he(s): return re.sub(r'\s+',' ',HEB.sub(' ',s or '')).strip(' -')
def nm(q,keep=0):
    g,f,hg,hf,m,hm=en(q['g']),en(q['f']),he(q['hg']),he(q['hf']),en(q['m']),he(q['hm'])
    if f and f==m: m=hm=''          # (a woman whose maiden name is already her name)
    t=f'{g}|{f}/{hg}|{hf}' if f or hf else f'{g}/{hg}'
    if not (g or f or hg or hf): return None
    return t+(f' née {m}/{hm}' if q['x'] and (m or hm) else '')
# the same checks the build makes (check.py): a lifetime that cannot be, a parent too young or too old, a child born after the father died
for q in PPL.values():
    if q['b'] and q['d'] and not 0<=q['d']-q['b']<=112: q['b']=q['d']=None
OURS=json.load(open('ours.json'))   # (the years our own tree has for the ones who get parents, as Jewish years)
def yr(a):
    if a.isdigit():
        z=OURS.get(a) or [None,None,'','']; return (z[0]-3760 if z[0] else None,z[1]-3760 if z[1] else None)
    q=PPL.get(a); return (q['b'],q['d']) if q else (None,None)
cut2=0
for a,l in list(UP.items()):
    b_=yr(a)[0]
    o=[]
    for x in l:
        pb,pd=yr(x)
        if b_ and pb and not 14<=b_-pb<=75: cut2+=1; continue
        if b_ and pd and b_>pd+1: cut2+=1; continue
        o.append(x)
    UP[a]=o
UP={a:l for a,l in UP.items() if l}
print('links the build would call impossible, dropped',cut2)
# the ones worth keeping: a name, or a link in a chain that goes on above
have={k for k,q in PPL.items() if nm(q)}
keep=set(have)
for _ in range(60):
    more={a for a,l in UP.items() if not a.isdigit() and a in keep for x in l if x in PPL and x not in keep and (x in have or UP.get(x))}
    if not more: break
    keep|=more
drop=set(PPL)-keep
UP={a:[x for x in l if x in keep or x.isdigit()] for a,l in UP.items() if a.isdigit() or a in keep}
UP={a:l for a,l in UP.items() if l}
print('ancestors kept',len(keep),'| nameless ends dropped',len(drop))
# the father a line joins on to keeps our own spelling of the family name, so nobody here is re-spelled Landau for Landa
SUR={}
for a,l in UP.items():
    if not a.isdigit(): continue
    z=OURS.get(a) or [None,None,'','']
    if not (z[2] or z[3]): continue
    for x in l:
        q=PPL.get(x)
        if q: SUR[x]=(z[2],z[3])   # (the mother too: on our tree she goes by her husband's family name, and her maiden name stays Geni's)
# and on up the line, for as long as the family name is plainly the same one spelt another way
ek=lambda w:re.sub(r'(.)\1+',r'\1',re.sub(r'[^a-z]','',(w or '').lower()).replace('ck','k').replace('sch','s').replace('sh','s').replace('tz','z').replace('w','v'))
hk=lambda w:re.sub(r'(.)\1+',r'\1',re.sub(r'[^\u05d0-\u05ea]','',w or '').replace('\u05d0','').replace('\u05d5','').replace('\u05d9',''))
def like(q,e,h):
    return (ek(q['f']) and ek(q['f'])==ek(e)) or (hk(q['hf']) and hk(q['hf'])==hk(h))
more=1
while more:
    more=0
    for a,l in UP.items():
        if a not in SUR: continue
        e,h=SUR[a]
        for x in l:
            q=PPL.get(x)
            if q and x not in SUR and like(q,e,h): SUR[x]=(e,h); more=1
print('family names pinned to ours',len(SUR))
out=['// Yichus from Geni (the app "Lubavitch Family Tree"), climbing up only: every one of these is a parent of somebody the tree already had.',
 '// Nobody sideways, and no children besides the line itself. Left out: entries with no real name at the end of a line, impossible years,',
 '// holes that Geni marks itself, and anything new from before about 1450. The years are Geni\'s civil ones turned into Jewish years without a day,',
 '// so a year can be out by one. u1 and u2 are the two unknown generations on the Alter Rebbe\'s father\'s line.',
 '== Geni']
lab=lambda a:('u'+a[1:] if a[0]=='U' else 'g'+a[1:]) if not a.isdigit() else None
for a in sorted(keep):
    q=PPL[a]
    if a in SUR:
        q=dict(q); q['f'],q['hf']=SUR[a]
    n=nm(q) or '?'
    fs=[f"b {q['b']+3760}" if q['b'] and q['b']>1 else '',f"d {q['d']+3760}" if q['d'] and q['d']>1 else '']
    out.append(' ; '.join([f"new {'woman' if q['x'] else 'man'} {n}"]+[z for z in fs if z])+f" ={lab(a)}")
n=0
for a,l in sorted(UP.items()):
    r=f"[{WAY[a]}]" if a.isdigit() else lab(a)
    if a.isdigit() and a not in WAY: continue
    f_=[x for x in l if not PPL.get(x,{}).get('x')]; m_=[x for x in l if PPL.get(x,{}).get('x')]
    p=[lab(f_[0]) if f_ else '-',lab(m_[0]) if m_ else '-']
    if p==['-','-']: continue
    out.append(f"{r} of {p[0]} {p[1]}"); n+=1
open('/home/user/shluchim/scripts/family/yichus.txt','w',encoding='utf8').write('\n'.join(out)+'\n')
print('lines',len(out),'| links',n)
