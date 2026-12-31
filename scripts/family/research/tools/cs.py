# the line of the father's article for each "TOWN" match
import re,json,pickle,sys
d=json.load(open('/home/user/shluchim/web/data/family.json')); P=d['p']; T=dict(pickle.load(open('/tmp/claude-0/s/934799549803/scratchpad/corpus.pkl','rb')))
for l in open(sys.argv[1]):
    m=re.match(r'(\w+) (\d+) #(\d+) .*?\|\|  #(\d+)',l)
    if not m: continue
    i,j=int(m[3]),int(m[4]); print('\n'+l.strip()[:230])
    fam=(P[i]['n'][1] or '').split()[-1]; fj=(P[j]['n'][1] or '').split()[-1]
    for q in set((P[j].get('p') or [])+(P[i].get('p') or [])+(P[j].get('s') or [])+[j]):
        if q is None or q<0 or not P[q].get('a'): continue
        s=T.get(P[q]['a']) or ''
        for h in list(re.finditer('|'.join({re.escape(fam),re.escape(fj)}),s))[:40]:
            z=re.sub(r'\s+',' ',s[max(0,h.start()-70):h.end()+60])
            if (P[j]['n'][1] or ' ').split()[0] in z: print('    ',P[q]['a'],':',z); break
