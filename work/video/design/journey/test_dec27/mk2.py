import json
S='/tmp/claude-0/s/744041121381/scratchpad/w/'; W=json.load(open(S+'w1_clip1.json')); O=json.load(open(S+'o1_clip1.json')); T=W['towns']
for k in ('Prague','Anipoli','Krakow'): T.pop(k,None)
W['fix']={k:x[2] for k,v in O.items() for x in v if x[0]<=5400<x[1]}; W['free']=[]
T['Horodok']['look']=[['0','town'],['1772-12-15','hq'],['1777-03-01','chabad']]
T['Liozna']['look']=[['0','mid'],['1778-01-29','hq']]
T['Minsk']['look']=[['0','town'],['1775-06-01','chabad']]; T['Minsk']['stop']=1; T['Minsk']['must']=1
T['Shklov']['look']=[['0','town'],['1775-06-01','chabad']]
T['Mohilev ']['years']=['0','1775']                    # (in the far view of 1777 the Mohilev he comes to is the one on the Dniester: not two of the same name)
T['Mohilev']={'w':7,'look':[['0','known']],'stop':1,'must':1,'years':['1776','1779']}
for k in T: T[k].pop('frames',None)
json.dump(W,open(S+'w2.json','w'),ensure_ascii=False); print(W['fix'])
