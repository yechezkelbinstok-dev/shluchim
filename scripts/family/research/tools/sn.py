# sons whose family name is not their father's (a son-in-law put in as a son?), families of the last hundred years
import json,re,collections
d=json.load(open('/home/user/shluchim/web/data/family.json')); P=d['p']
def fam(i):
    n=P[i]['n']; return ((n[0] or '').split() or [''])[-1],((n[1] or '').split() or [''])[-1]
def sk(h): return re.sub('[אהויע׳״"\']','',h.replace('ם','מ').replace('ן','נ').replace('ץ','צ').replace('ך','כ').replace('ף','פ'))
def se(e): return re.sub('[aeiouyhc]','',e.lower().replace('tz','z').replace('ts','z').replace('w','v').replace('ck','k'))
out=[]
for i,p in enumerate(P):
    if p.get('x'): continue
    f=next((q for q in (p.get('p') or []) if q is not None and not P[q].get('x')),None)
    if f is None: continue
    a,b=fam(i),fam(f)
    if a[0]==b[0] or a[1]==b[1] or sk(a[1])==sk(b[1]) or se(a[0])==se(b[0]): continue
    out.append((i,f,a,b))
print(len(out))
yr=lambda x: re.findall(r'5[67]\d\d',str(P[x].get('b') or '')+' '+str(P[x].get('d') or ''))
for i,f,a,b in out:
    y=(yr(i)+yr(f)+['0'])[0]
    print('#%d %s [%s%s] < #%d %s [%s%s] | w %s | %s'%(i,P[i]['n'][0],y if yr(i) else '','A' if P[i].get('a') else '',f,P[f]['n'][0],yr(f)[0] if yr(f) else '','A' if P[f].get('a') else '',','.join(P[s]['n'][0]+(' née '+P[s]['m'][0] if P[s].get('m') else '') for s in P[i].get('s') or []),P[i]['n'][1]+' < '+P[f]['n'][1]))
