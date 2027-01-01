# One person standing on the tree twice.
#
# A first pass that flagged any two of one name who shared a relative gave 637 pairs, and most were
# nothing: a man named for his grandfather shares the grandfather's child, who is his own father.
# Reuven Helman b5630 and Reuven Helman b5687 are two people, not one. So anyone up or down the
# line from him is passed over, and what is left is held apart by how good the evidence is.
import json,re,collections,os,sys
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../../')
P=json.load(open(W+'web/data/family.json'))['p']
def bones(n):
    t=re.sub(r'[^A-Za-z ]','',n or '').lower().split()
    return ' '.join(t) if len(t)>1 else ''
KID=collections.defaultdict(set)
for i,p in enumerate(P):
    for z in (p.get('p') or []):
        if z is not None and z>=0: KID[z].add(i)
def line(i,up,n=4):
    out=set(); q=[(i,0)]
    while q:
        a,d=q.pop()
        if d>=n: continue
        for z in ((P[a].get('p') or []) if up else KID.get(a,())):
            if z is None or z<0 or z in out: continue
            out.add(z); q.append((z,d+1))
    return out
BY=collections.defaultdict(list)
for i,p in enumerate(P):
    b=bones((p.get('n') or [''])[0])
    if b: BY[b].append(i)
hard=[]; bare=[]
for k,ids in BY.items():
    if len(ids)<2: continue
    for a in range(len(ids)):
        for b in range(a+1,len(ids)):
            i,j=ids[a],ids[b]
            if j in line(i,1) or j in line(i,0): continue
            pi={z for z in (P[i].get('p') or []) if z is not None and z>=0}
            pj={z for z in (P[j].get('p') or []) if z is not None and z>=0}
            si,sj=set(P[i].get('s') or []),set(P[j].get('s') or [])
            ci,cj=KID.get(i,set()),KID.get(j,set())
            if (pi and pi==pj) or (si&sj) or (ci&cj): hard.append([i,j,'same parents' if pi==pj else ('a wife in common' if si&sj else 'a child in common')])
            elif not (pi or si or ci) or not (pj or sj or cj): bare.append([i,j])
nm=lambda i:(P[i]['n'][0] or P[i]['n'][1] or '?')
out={'_about':'Likely the same person twice. hard: parents, a wife or a child in common, and neither'
     ' is up or down the other\'s line. bare: one of the two has no family at all beside someone of'
     ' his name who has, which is how a name off the map or a mazal tov notice lands a second time.',
     'hard':[[i,j,nm(i),why] for i,j,why in hard],'bare':[[i,j,nm(i)] for i,j in bare]}
json.dump(out,open(W+'scripts/family/research/doubles-found.json','w'),ensure_ascii=False,indent=1)
print('one person twice, on strong evidence:',len(hard))
for i,j,why in hard: print('   %-28s #%-6d / #%-6d   %s'%(nm(i)[:28],i,j,why))
print('a bare name beside a real person of that name:',len(bare))
c=collections.Counter(nm(i).split()[-1] for i,j in bare)
print('   the families it happens to most:',c.most_common(10))
