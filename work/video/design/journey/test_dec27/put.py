# the answers of pack.py into names_plan: which towns a scene has, and the side of each
import json,os,sys; sys.path.insert(0,os.getcwd()); import prep_common as pc
S='/tmp/claude-0/s/744041121381/scratchpad/w/'
def put(part,src,scenes,area,shift=0):
    J=json.load(open(S+src)); T=J['towns']
    for r,sc,a,b in scenes:
        R=json.load(open(S+r)); C=json.load(open(S+sc)); out=set(sys.argv[1:])
        for n in R:
            if n in out: continue
            if n not in T: T[n]=dict(side=R[n],stop=False,at=[float(v) for v in pc.ll2(*C['at'][n],area)],size=[[0,'town']],on=[]); print('new',n,T[n]['at'])
        for n,q in T.items():
            old=[x for x in q['on'] if x[0]<b and x[1]>a]
            if n not in R and (part==2 or not old): continue          # (in Part 2 the others stay as they are)
            keep=[x for x in q['on'] if not(x[0]<b and x[1]>a)]
            for x in old:
                if x[0]<a-5: keep.append([x[0],a,*x[2:]])
                if x[1]>b+5: keep.append([b,*x[1:]])
            if n in R and n not in out: keep.append([a,b,False,False,R[n]])
            q['on']=sorted(keep,key=lambda x:x[0])
    if part==1:                                                    # how big and dark a name is in a scene: by how much the town mattered in that year
        for r,sc,a,b in scenes:
            for n,(k,_,_) in json.load(open(S+sc))['towns'].items():
                z=T[n]['size']; k=k.rstrip('+'); at=lambda f:[v for g,v in z if g<=max(f,z[0][0])][-1]; f0=max(a,0)
                T[n]['size']=sorted([x for x in z if x[0]<f0]+[[f0,k],[b,at(b)]]+[x for x in z if x[0]>b],key=lambda x:x[0])
    json.dump(J,open(f'names_plan/part{part}.json','w'))
put(1,'part1_v5.json',[('r1d.json','sc1d.json',-99,1100),('r2d.json','sc2d.json',11700,12640)],'east')
put(2,'part2_v6.json',[('r3b.json','sc3.json',8100,8900)],'west')
