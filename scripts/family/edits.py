#!/usr/bin/env python3
"""Going over the changes made by hand on the tree itself (owner, Dec 31: "it shouldn't just be thrown by the wayside that it was
manually inputted ... certain accountability taken later on for a bunch of manual entries").
Every change stays in web/data/tree-edits.json as it was made: when, by the page's own names of people, what stood there before (was),
and which names the page filled in by itself (auto). What came of going over it is kept apart, in edits-reviewed.json.

  python3 edits.py                 those not gone over yet, with what looks off about each
  python3 edits.py all             every one, gone over or not
  python3 edits.py ok ID.. [-- note]      gone over, and right
  python3 edits.py fix ID g= f= hg= hf= m= hm= b= d= l=English|Hebrew [-- why]   put right (his own stays as he wrote it; the build takes the fix)
Then build the tree again (run.sh)."""
import json,os,sys,re,datetime,collections
H=os.path.dirname(os.path.abspath(__file__)); ED=os.path.join(H,'../../web/data/tree-edits.json'); RV=os.path.join(H,'edits-reviewed.json'); FAM=os.path.join(H,'../../web/data/family.json')
E=json.load(open(ED,encoding='utf8'))['edits']; R=json.load(open(RV,encoding='utf8')) if os.path.exists(RV) else {}; BY={e['id']:e for e in E}; UN={e.get('what') for e in E if e['do']=='undo'}
def save(): json.dump(R,open(RV,'w',encoding='utf8'),ensure_ascii=False,indent=1); print('written',len(R))
a=sys.argv[1:]; note=''
if '--' in a: note=' '.join(a[a.index('--')+1:]); a=a[:a.index('--')]
today=datetime.date.today().isoformat()
if a[:1]==['ok']:
    for i in a[1:]: assert i in BY,i; R[i]={**R.get(i,{}),'ok':today,**({'note':note} if note else {})}
    save(); sys.exit()
if a[:1]==['fix']:
    i=a[1]; e=BY[i]; s=e.get('set') or e; n=list(s.get('n') or (e.get('was') or {}).get('n') and ['','','',''] or ['']*4); fx={}; old=(R.get(i) or {}).get('fix') or {}; n=old.get('n') or n; m=list(old.get('m') or s.get('m') or ['',''])
    for z in a[2:]:
        k,v=z.split('=',1)
        if k in('g','f','hg','hf'):
            if not any(n): sys.exit('that change names nobody: give a line in fixes.txt instead')
            n[('g','f','hg','hf').index(k)]=v; fx['n']=n
        elif k in('m','hm'): m[k=='hm']=v; fx['m']=m
        elif k in('b','d'): fx[k]=int(v) if v else None
        elif k=='l': fx[k]=(v.split('|')+[''])[:2] if v else None
        else: sys.exit('what is '+k)
    R[i]={**R.get(i,{}),'ok':today,'fix':{**old,**fx},**({'note':note} if note else {})}; save(); sys.exit()
D=json.load(open(FAM)); P=D['p']; built=D.get('e') or {}; kids=collections.defaultdict(list)
for i,p in enumerate(P):
    for q in p.get('p') or []:
        if q>=0: kids[q].append(i)
bare=lambda s:' '.join(re.sub('[^a-zא-ת]','',w) for w in s.lower().split()); names=collections.defaultdict(list)
for i,p in enumerate(P):
    w=bare(p['n'][0]).split()
    if len(w)>1: names[w[0],w[-1]].append(i)
who=lambda i:f"#{i} {P[i]['n'][0]}"+(f" née {P[i]['m'][0]}" if P[i].get('m') else '')+(f", {'bas' if P[i].get('x') else 'ben'} {P[P[i]['p'][0]]['n'][0]}" if P[i].get('p') and P[i]['p'][0]>=0 else '')+(f", {P[i]['b']}" if P[i].get('b') else '')
def off(e):
    o=[]; s=e.get('set') or e; n=s.get('n')
    if e.get('auto'): o.append('filled in by the page, look at the spelling: '+', '.join({'g':'first name','f':'family name','hg':'first name in Hebrew','hf':'family name in Hebrew','hm':'née in Hebrew','m':'née'}[k] for k in e['auto'])+(f" ({' '.join(z for z in n[2:] if z)})" if n else ''))
    if n and not any(n): o.append('no name: a link only')
    elif n:
        if not (n[0] and n[2]): o.append('a name in one language only')
        w=bare(' '.join(n[:2])).split(); mine=built.get(e['id'],-1); l=[i for i in names.get((w[0],w[-1]),[]) if i!=mine] if e['do']=='add' and len(w)>1 else []
        if l: o.append('others by that name, one of them maybe the same: '+'; '.join(map(who,l[:6])))
    i=built.get(e['id'],-1)
    if e['id'] in built and i>=0:
        p=P[i]
        for q in p.get('p') or []:
            if q>=0 and p.get('b') and P[q].get('b') and not 15<=p['b']-P[q]['b']<=65: o.append(f"born {p['b']}, and {P[q]['n'][0]} in {P[q]['b']}")
        if p.get('b') and (p.get('d') or 0)>1 and not 0<=p['d']-p['b']<=110: o.append(f"{p['b']}-{p['d']}")
        f=bare(p['n'][0]).split()
        t=collections.Counter(f[0]==bare(P[k]['n'][0]).split()[0] for q in p.get('p') or [] if q>=0 for k in set(kids[q]) if k!=i and P[k]['n'][0] and f)
        if t[True]: o.append('a brother or sister of the same first name')
    if e['id'] not in built: o.append('not built in yet, or no longer fits the tree')
    if e['do'] in('set','less','drop','uncouple','join') and e.get('was'): o.append('was: '+json.dumps({k:v for k,v in e['was'].items() if e['do']!='set' or k in s},ensure_ascii=False))
    return o
l=[e for e in E if e['do']!='undo' and e['id'] not in UN and (a[:1]==['all'] or 'ok' not in R.get(e['id'],{}))]
for e in l:
    print(f"{e['id']}  {e['t']}  {e['do']} {e.get('rel','')}  {e.get('label','')}",{k:v for k,v in (e.get('set') or e).items() if k in('n','m','b','bd','d','dd','l','q')} or ''); r=R.get(e['id'])
    if r: print('    gone over:',json.dumps(r,ensure_ascii=False))
    for z in off(e): print('    -',z)
print(len(l),'to go over' if a[:1]!=['all'] else 'in all',', taken back by himself',len(UN))
