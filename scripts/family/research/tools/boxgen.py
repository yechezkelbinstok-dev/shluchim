# boxgen.py ROWS OV OUT PREFIX "HEADER": rows -> a fix file, looking everybody up on the tree (and among the people already made) first
# row:  N f|m|w NAME ; facts      N = tree number, ^ = the person the last row made, ^^ = the one that row was about, fN = N's father, mN = N's mother
import sys,re,json,os
sys.path.insert(0,'/tmp/claude-0/s/483723518809/scratchpad/tools')
os.environ['FT']='fam0'; import f as F
from f import P,ch,nf,sk,hs
RW,OVF,OUT,PX,HD=sys.argv[1:6]
def fam(i):
    p=P[i]; k=p.get('k',[1,1]); w=lambda t,c:' '.join(t.split()[-c:]) if c and len(t.split())>c else ''
    return w(p['n'][0],k[0]),w(p['n'][1],k[1])
def like(en,he,j):   # (the given name alike?)
    a=[hs(z) for z in he.split()]; b=[hs(z) for z in P[j]['n'][1].split()]; g=[nf(z) for z in en.split()]; h=[nf(z) for z in P[j]['n'][0].split()]
    return any(z in b[:3] for z in a) or any(z in h[:3] or sk(z) in {sk(y) for y in h[:3]} for z in g)
out=[]; warn=[]; lab={}; par={}; mum={}; last=None; base=None; made={}
def who(r): return r if isinstance(r,str) else f'#{r}'
def cands(en,he):
    e=en.replace('|',' ').strip(); h=he.replace('|',' ').strip()
    if '-' in e.split(): return [],[]
    s=set(F.find(e))|set(F.find(h)); n=[]
    for q in F.NEW:
        if q['l'].startswith(PX): continue
        v=(q['n'][1] or '').split(); w=(q['n'][0] or '').split(); b={hs(z) for z in v}; b1={nf(z) for z in w}; b2={sk(z) for z in w}
        if h and all(hs(z) in b for z in h.split()) or e and all(nf(z) in b1 or sk(z) in b2 for z in e.split()): n.append(q)
    return sorted(s),n
rows=[l.rstrip('\n') for l in open(RW,encoding='utf8') if l.strip() and not l.startswith('//')]
OV={}
if os.path.exists(OVF):
    for l in open(OVF,encoding='utf8'):
        if l.strip() and l[0]!='/': a,b=l.split('>'); OV[a.strip()]=b.strip()
used=set()
def ref(o): return int(o[1:]) if o[0]=='#' else o
def cw(k,nm,c,n): warn.append((k,nm,'CAND')); warn.extend(('   ',i) for i in c[:8]); warn.extend(('  N',q) for q in n[:6])
def father(x):
    if str(x) in par: return par[str(x)]
    z=P[x].get('p',[-1,-1])[0] if isinstance(x,int) else -1; return z if z>=0 else None
def mother(x):
    if str(x) in mum: return mum[str(x)]
    z=P[x].get('p',[-1,-1])[1] if isinstance(x,int) else -1; return z if z>=0 else None
for l in rows:
    m=re.match(r'(\^\^?|[fm]*\d+) ([fmw:]) ([^;]*?)(?:\s?;\s(.*))?$',l)
    if not m: print('??',l); continue
    r,v,nm,fs=m.groups(); fs=' ; '+fs if fs else ''; née=None
    q=re.search(r'\s+née\s+(.+)$',nm)
    if q: née=q[1]; nm=nm[:q.start()]
    en,he=nm.split('/',1) if '/' in nm else (nm,'')
    if r=='^': x=last
    elif r=='^^': x=base
    else:
        x=int(r.lstrip('fm'))
        for c in reversed(re.match('[fm]*',r)[0]): x=father(x) if c=='f' else mother(x)
        if x is None: print('?? no such parent',l); last=base=None; continue
    if x is None: print('?? nobody before',l); continue
    if v==':': out.append(f'{who(x)} :{fs}'); last=x; continue
    k=f'{who(x)} {v}'; s=re.sub('^'+PX,'',str(x)) if isinstance(x,str) else str(x); L=PX+re.sub(r'\W','',s)+v
    nt=f' née {née}' if née else ''; o=OV.get(k); used.add(k)
    if o=='-': last,base=None,x; continue
    if v=='f':
        if o and o!='new': out.append(f'{who(x)} of {o} -'); par[str(x)]=ref(o); last,base=ref(o),x; continue
        if father(x) is not None:
            z=father(x)
            if isinstance(z,str) or like(en.split('|')[0],he.split('|')[0],z): 
                if fs: out.append(f'{who(z)} :{fs}')
                last,base=z,x; warn.append((k,nm,'is there',z)); continue
            warn.append((k,nm,'HAS FATHER',z))
        c,n=cands(en,he)
        if (c or n) and o!='new': cw(k,nm,c,n)
        out.append(f'{who(x)} dad {nm}{fs} ={L}'); par[str(x)]=L; last,base=L,x; made[L]=(en,he)
    elif v=='m':
        fa=father(x); ws=[]; sur=('-','-')
        if isinstance(fa,int): ws=P[fa].get('s',[]); a=fam(fa); sur=a if a[0] else sur
        elif isinstance(fa,str) and fa in made: e,h=made[fa]; sur=(e.split('|')[1],h.split('|')[1])
        elif fa is None and isinstance(x,int) and not P[x].get('x'): a=fam(x); sur=a if a[0] else sur
        full=nm if nm=='?/?' else f'{en}|{sur[0]}/{he}|{sur[1]}'
        if o and o!='new':
            out.append(f'{who(x)} of {who(fa) if fa is not None else "-"} {o}'); mum[str(x)]=ref(o); last,base=ref(o),x
            if fs: out.append(f'{o} :{fs}')
            continue
        z=mother(x)
        if z is not None and o!='new':
            if isinstance(z,int) and not P[z]['n'][0] and nm!='?/?': out.append(f'#{z} name {full}{nt}{fs}')
            elif nm!='?/?' and isinstance(z,int) and not like(en,he,z): warn.append((k,nm,'HAS MOTHER',z))
            last,base=z,x; continue
        z=[w for w in ws if P[w]['n'][0] and nm!='?/?' and like(en,he,w)]; e=[w for w in ws if not P[w]['n'][0]]
        if z and o!='new': out.append(f'{who(x)} of #{fa} #{z[0]}'); out.append(f'#{z[0]} :{fs}') if fs else None; warn.append((k,nm+nt,'= wife',z[0])); mum[str(x)]=z[0]; last,base=z[0],x; continue
        if len(e)==1 and len(ws)==1 and o!='new': out.append(f'#{e[0]} name {full}{nt}{fs}') if nm!='?/?' else None; out.append(f'{who(x)} of #{fa} #{e[0]}'); warn.append((k,nm+nt,'= nameless wife',e[0])); mum[str(x)]=e[0]; last,base=e[0],x; continue
        if ws and o!='new': warn.append((k,nm+nt,'OTHER WIVES',*ws))
        kk=(str(fa),hs(he.split()[0]))
        if fa is not None and kk in lab: out.append(f'{who(x)} of {who(fa)} {lab[kk]}'); mum[str(x)]=lab[kk]; last,base=lab[kk],x; continue
        if née and nm!='?/?' and o!='new':
            c,n=cands(f'{en} {née.split("/")[0]}',f'{he} {née.split("/")[1]}')
            if c or n: cw(k,nm+nt,c,n)
        out.append(f'{who(x)} mom {full}{nt}{fs} ={L}'); lab[kk]=L; mum[str(x)]=L; last,base=L,x; made[L]=(en+'|'+sur[0],he+'|'+sur[1])
    else:
        ws=P[x].get('s',[]) if isinstance(x,int) else []; z=[w for w in ws if P[w]['n'][0] and like(en,he,w)]; e=[w for w in ws if not P[w]['n'][0]]; a=fam(x) if isinstance(x,int) else made[x] and tuple(t.split('|')[1] for t in made[x]); a=a if a[0] else ('-','-')
        full=nm if nm=='?/?' else f'{en}|{a[0]}/{he}|{a[1]}'
        if o and o!='new': out.append(f'{who(x)} couple {o}'); last,base=ref(o),x; continue
        if z and o!='new': warn.append((k,nm+nt,'HAS HER',z[0])); last,base=z[0],x; continue
        if len(e)==1 and nm!='?/?' and o!='new': out.append(f'#{e[0]} name {full}{nt}{fs}'); warn.append((k,nm+nt,'= nameless wife',e[0])); last,base=e[0],x; continue
        kk=(str(x),hs(he.split()[0]))
        if kk in lab: last,base=lab[kk],x; continue
        if ws and o!='new': warn.append((k,nm+nt,'OTHER WIVES',*ws))
        if née and nm!='?/?' and o!='new':
            c,n=cands(f'{en} {née.split("/")[0]}',f'{he} {née.split("/")[1]}')
            if c or n: cw(k,nm+nt,c,n)
        out.append(f'{who(x)} wife {full}{nt}{fs} ={L}'); lab[kk]=L; last,base=L,x; made[L]=(en+'|'+a[0],he+'|'+a[1])
hand=OUT[:-4]+'.add'   # (lines written by hand, kept)
if os.path.exists(hand): out+=[l.rstrip('\n') for l in open(hand,encoding='utf8') if l.strip()]
open(OUT,'w',encoding='utf8').write(f'== {HD}\n'+'\n'.join(out)+'\n')
quiet='-q' in sys.argv
for w in warn:
    if quiet: break
    if w[0]=='   ': F.show(w[1])
    elif w[0]=='  N': q=w[1]; print(f"  NEW ={q['l']} {q['n'][0]} / {q['n'][1]} {q['b'] or ''}–{q['d'] or ''} | f {q['f']} | s {', '.join(q['s'])} | k {', '.join(q['k'])}")
    else:
        print('>>',*[z for z in w if not (isinstance(z,int) and z>0)])
        for z in w[2:]:
            if isinstance(z,int): F.show(z)
for k in OV:
    if k not in used: print('ov not used:',k)
print(len(out),'lines')
