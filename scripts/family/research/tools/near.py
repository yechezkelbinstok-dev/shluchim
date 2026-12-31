# couples with a card against couples without one: both first names alike, family names near in spelling but not the same sound key
import sys,difflib; sys.path.insert(0,'/home/user/shluchim/scripts/family')
from lchaim import *
def d(i):
    ph=[nm(q) for q in P[i].get('p') or [] if q>=0]
    return f"#{i} {nm(i)}"+(f" née {P[i]['m'][0]}" if P[i].get('m') else '')+(' <'+ph[0] if ph else '')
tn=lambda i:'/'.join(H.get(str(c[0]),['?'])[0] for c in P[i].get('c') or [])
hw=lambda i:((P[i]['n'][1] or '?').split() or ['?'])[-1]
ew=lambda i:(P[i]['n'][0] or '?').split()[-1].lower()
sq=lambda s:re.sub(r'(.)\1','\\1',s.replace('w','v').replace('tz','z').replace('ts','z').replace('sky','ski').replace('ch','h').replace('kh','h').replace('ph','f').replace('y','i').replace('ei','i').replace('ck','k').replace('c','k').replace('q','k'))
def sim(i,j):
    return max(difflib.SequenceMatcher(None,sq(ew(i)),sq(ew(j))).ratio(),difflib.SequenceMatcher(None,re.sub('[יוא]','',hw(i)),re.sub('[יוא]','',hw(j))).ratio()-.05)
A=[(i,s) for i,x in enumerate(P) if not x.get('x') and GV[i] for s in x.get('s') or [] if GV[s] and (x.get('c') or P[s].get('c'))]
B=[(i,s) for i,x in enumerate(P) if not x.get('x') and GV[i] for s in x.get('s') or [] if GV[s] and not(x.get('c') or P[s].get('c'))]
g=collections.defaultdict(list)
for i,s in B: g[ew(i)[:1]].append((i,s)); g['h'+hw(i)[:1]].append((i,s))
out=[]
for i,s in A:
    for j,t in {*g[ew(i)[:1]],*g['h'+hw(i)[:1]]}:
        if not(any(ok(a,b) for a in GV[i] for b in GV[j]) and any(ok(a,b) for a in GV[s] for b in GV[t])): continue
        r=sim(i,j)
        if r<.62: continue
        a1,a2=age(i),age(j)
        if a1 and a2 and abs(a1-a2)>14: continue
        if P[i].get('a') and P[j].get('a'): continue
        if P[s].get('m') and P[t].get('m') and max(difflib.SequenceMatcher(None,sq(P[s]['m'][0].lower()),sq(P[t]['m'][0].lower())).ratio(),0)<.6: continue
        pi,pj=[z for z in P[i].get('p') or [] if z>=0],[z for z in P[j].get('p') or [] if z>=0]
        if pi and pj and pi[0]!=pj[0] and GV[pi[0]] and GV[pj[0]] and not any(ok(a,b) for a in GV[pi[0]] for b in GV[pj[0]]): continue
        out.append((r+(.3 if P[s].get('m') and P[t].get('m') else 0),i,s,j,t))
for r,i,s,j,t in sorted(out,reverse=True): print(f"{r:.2f} {d(i)} = {d(s)} [{tn(i) or tn(s)}] || {d(j)} = {d(t)}")
print(len(out))
