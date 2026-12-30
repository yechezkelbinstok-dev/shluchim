import json
S='/tmp/claude-0/s/744041121381/scratchpad/w/'; W=json.load(open(S+'w2.json')); O=json.load(open(S+'o2.json')); T=W['towns']; B=10160
W['fix']={k:x[2] for k,v in O.items() for x in v if x[0]<=B<x[1]}; W['free']=[]; T['Horodok']['sides']=[0,1,2]; T['Polotzk']['sides']=[2,1]; T['Nevel']={}
for k in ('Mohilev','Mezritch','Polonne'): T.pop(k,None)
W['at']['Slavita']=[26.87,50.3]; W['at']['Slonim']=[25.32,53.09]
def t(n,look,w=6,**k): T[n]={'w':w,'look':[['0',look]],**k}
t('Slavita','mid',9,stop=1,must=1); t('Berditchev','chabad',9,must=1); t('Peterburg','mid',9,stop=1,must=1); t('Nevel','mid',7); t('Dvinsk','chabad',6); t('Zhitomir','chabad',4); t('Anipoli','chabad',4); t('Mohilev ','known',5); t('Slonim','known',4); t('Novardok','town',2); t('Koretz','known',2); t('Uman','town',2); t('Dubno','town',2); t('Kiev','town',2); t('Disna','chabad',3); t('Bychov','chabad',3)
T['Horodok']['look']=[['0','chabad']]; T['Liozna']['look']=[['0','hq']]; T['Minsk']['look']=[['0','chabad']]; T['Shklov']['look']=[['0','chabad']]
for k in T: T[k].pop('frames',None); T[k].pop('years',None) if k!='Mohilev ' else None
T['Mohilev '].pop('years',None); t('Warsaw','known',6); T.pop('Lissa',None)
for k in ('Koretz','Novardok','Nemirov','Uman','Dubno','Bychov'): T.pop(k,None)
json.dump(W,open(S+'w3.json','w'),ensure_ascii=False); print(W['fix'],len(T))
