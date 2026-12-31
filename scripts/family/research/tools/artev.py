import json,re,os,sys
P=json.load(open('/home/user/shluchim/web/data/family.json')); H=P['h']; P=P['p']; F='/home/user/shluchim/work/family/'
C=json.load(open(F+'cards.json')); lo,hi=map(float,sys.argv[1:3])
q=lambda s:re.sub('["\'׳״\u200f\u200e\\[\\]]','',s)
T=[]
R='/home/user/chabadpedia/articles/'
for d in os.listdir(R):
    for f in os.listdir(R+d): T.append((f[:-5],q(open(R+d+'/'+f,encoding='utf8',errors='ignore').read()).replace('-',' ')))
def gv(i): k=(P[i].get('k') or [1,1])[1]; w=q(P[i]['n'][1]).split(); return w[:-k] if k and len(w)>k else w,(w[-k:] if k else [])
for p,i,j in C:
    if not lo<=p<hi: continue
    x=P[i]; g,s=gv(j); g2,s2=gv(i); S=set(q(z) for z in s+s2)
    tw={q(H[str(c[0])][1]) for c in x['c'] if str(c[0]) in H}; tw={t for t in tw if t}
    wf={q(P[w]['m'][1]).split()[-1] for w in x.get('s') or [] if P[w].get('m') and P[w]['m'][1:] and P[w]['m'][1]}|{gv(P[w]['p'][0])[1][0] for w in x.get('s') or [] if P[w].get('p') and P[w]['p'][0]>=0 and gv(P[w]['p'][0])[1]}
    G=set(g+g2)-{'דב','בער','מנחם','הלוי','הכהן'} or set(g+g2)
    hit=[]
    for a,t in T:
        for u in S:
            if u not in t: continue
            for m in re.finditer(r'(?<![א-ת])'+re.escape(u)+r'(?![א-ת])',t):
                b=t[max(0,m.start()-45):m.end()+75]; pre=t[max(0,m.start()-28):m.start()].split()[-3:]
                if not any(z in pre for z in G): continue
                l=t.rfind('\n',0,m.start())+1; e=t.find('\n',m.end()); ln=t[max(l,m.start()-60):min(e if e>0 else len(t),m.end()+110)]
                k=[z for z in tw|wf if len(z)>2 and re.search(r'(?<![א-ת])[בלמוה]?'+re.escape(z)+r'(?![א-ת])',ln)]
                if k and a not in [h[0] for h in hit]: hit.append((a,ln.strip(),k))
    print(f"{p:.2f} #{i} {x['n'][0]} [{'/'.join(sorted(tw))}] ~{'/'.join(wf)} -> #{j} {P[j]['n'][0]} < {P[P[j]['p'][0]]['n'][0] if P[j]['p'][0]>=0 else ''}")
    for a,l,k in hit[:3]: print('      ',a,'|',l[:170],'|',','.join(k))
