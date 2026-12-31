import json
S='/tmp/claude-0/s/744041121381/scratchpad/w/'; W=json.load(open(S+'w3.json')); O=json.load(open(S+'o3.json')); T=W['towns']; B=14526
W['fix']={k:x[2] for k,v in O.items() for x in v if x[0]<=B<=x[1]+4 and k=='Peterburg'}; W['free']=[]
def t(n,look,w=6,**k): T[n]={'w':w,'look':look if isinstance(look,list) else [['0',look]],**k}
for k in ('Warsaw','Slavita','Berditchev','Mezhibuzh','Brody','Lemberg','Lublin','Zhitomir','Anipoli','Kiev','Tchernobyl','Brisk','Pinsk','Homel'): T.pop(k,None)
t('Liozna',[['0','hq'],['1801-07-25','chabad']],9,stop=1,must=1); t('Liadi',[['0','chabad'],['1801-07-25','hq']],9,stop=1,must=1,years=['1801-01-01','9'])
for k in T: T[k].pop('frames',None); T[k].pop('like',None)
[T.pop(k) for k in ('Disna','Orsha','Mohilev ')]; [T[k].pop('sides',None) for k in T]; T['Polotzk'].update(must=1); W['show']=[]; W['near']=[['Liozna','Lubavitch'],['Liadi','Lubavitch']]; T['Liadi']['sides']=[0]; T['Lubavitch']['sides']=[0]; T['Liozna']['sides']=[0]
json.dump(W,open(S+'w4.json','w'),ensure_ascii=False); print(W['fix'],len(T),list(T))
