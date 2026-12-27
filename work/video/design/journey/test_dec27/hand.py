import json,numpy as np
A,B=11976,12760; J=json.load(open('names_plan/part1.json')); o=J['clips']['alter_rebbe']['from']; assert o==0
for n,v in J['towns'].items():
    q2=[]
    for q in v['on']:
        a,b=q[0],q[1]
        if 12200<a<B:
            if n=='Vilna': a=A-40
            elif b<=B+60: continue
            else: a=B+60
        q2.append([a,b,*q[2:]])
    v['on']=q2
L=J['lands']
for k,v in L.items():
    n=v['name']
    if n=='SWEDEN': v['on']=[[max(q[0],B+60) if 12200<q[0]<B else q[0],*q[1:]] for q in v['on']]
    if n=='T’CHUM HAMOSHAV' or n=='T’CHUM\nHAMOSHAV': v['on']=[[q[0],B,True,False] if q[1]==12246 else q for q in v['on']]
json.dump(J,open('names_plan/part1.json','w'))
z=np.load('names_plan/ways1.npz'); D={k:z[k] for k in z.files}; fr=D['fr']; m=(fr>=A-60)&(fr<=B+60)
for w,p in (('RUSSIAN EMPIRE|1745-01-01',(569.5, -607.1)),('T’CHUM~HAMOSHAV|1791-12-23',None)):
    k=[q for q in D if q[1:]==w or q[1:]==w.replace('~',' ')]; print(w,k)
    if p is None: p=(-31.0, -286.4)
    for q in k:
        if q[0]=='w': D[q][m]=p
        if q[0]=='u': D[q][m]=True
np.savez_compressed('names_plan/ways1.npz',**D)
