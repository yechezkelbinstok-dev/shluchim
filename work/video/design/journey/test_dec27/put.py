import json,os,sys; sys.path.insert(0,os.getcwd()); import prep_common as pc
S='/tmp/claude-0/s/744041121381/scratchpad/w/'; J=json.load(open(S+'part1_v5.json')); T=J['towns']
T['Mohilev ']=dict(side=1,stop=False,at=[float(v) for v in pc.ll2(30.34,53.90,'east')],size=[[0,'town']],on=[])
for f,a,b in (('r1.json',-99,1100),('r2.json',11700,12640)):
    R=json.load(open(S+f))
    for n,q in T.items():
        old=[r for r in q['on'] if r[0]<b and r[1]>a]; keep=[r for r in q['on'] if not(r[0]<b and r[1]>a)]
        for r in old:                                                  # (what of a span lies outside the scene stays)
            if r[0]<a-5: keep.append([r[0],a,*r[2:]])
            if r[1]>b+5: keep.append([b,*r[1:]])
        if n in R: keep.append([a,b,False,False,R[n]])
        q['on']=sorted(keep,key=lambda r:r[0])
    print(f,[n for n in R if n not in T])
json.dump(J,open('names_plan/part1.json','w'))
t=open('names.py').read(); a="R = [(a - o, b - o, q['side'], None, bool(x), bool(y)) for a, b, x, y in q['on'] if a < o + N and b > o]"
if a in t: t=t.replace(a,"R = [(r[0] - o, r[1] - o, r[4] if len(r) > 4 else q['side'], None, bool(r[2]), bool(r[3])) for r in q['on'] if r[0] < o + N and r[1] > o]      # (a fifth: the side it has in that scene)"); open('names.py','w').write(t)
