# whynot.py CODEDIR PART NAME FRAME...: what stands in the way of a town's name on each of its sides at a frame of the part
import sys; sys.path.insert(0,sys.argv[1]); import names_plan as N,json,numpy as np
P=N.Part(int(sys.argv[2])); I=P.pack(sorted(range(len(P.items)),key=lambda i:P.items[i]['pr'])); J=json.load(open(sys.argv[1]+f'/names_plan/part{P.part}.json')); nm=sys.argv[3]; j=next(k for k,q in enumerate(I) if q['name']==nm)
def up(k,f):
    q=I[k]; r=J['lands'].get(str(q.get('i'))) if q['land'] else J['towns'].get(q['name']); return bool(r) and any(a<=f<b for a,b,*_ in r['on'])
for f in map(int,sys.argv[4:]):
    c,_,l=(f,0,0); m=int(np.argmin(abs(P.fr-f))); q=I[j]; print('frame',f,P.day[m],'at',round(q['X'][m]),round(q['Y'][m]),'ok',q['ok'][m],'here',q['here'][m],'w',P.w[j,m],'near',P.near[j,m],'sc',round(P.sc[P.fr[m]],2),'up',up(j,f),'side',J['towns'].get(nm,{}).get('side'))
    for e in range(P.ns[j]):
        b=q['B'][q['bi'][m],e]; p=(q['X'][m]+b[0],q['Y'][m]+b[1],q['X'][m]+b[2],q['Y'][m]+b[3]); H=[]
        for k,o in enumerate(I):
            if k==j or not o['on'][m] or not up(k,f): continue
            s=0 if o['land'] else J['towns'][o['name']]['side']; b2=o['B'][o['bi'][m],s]; z=(o['X'][m]+b2[0],o['Y'][m]+b2[1],o['X'][m]+b2[2],o['Y'][m]+b2[3])
            if N.hit(np.array(p),np.array(z),9.,3.): H.append(o['name'].replace('\n',' '))
            elif not o['land'] and N.hit(np.array(p),np.array([o['X'][m]-6,o['Y'][m]-6,o['X'][m]+6,o['Y'][m]+6]),2.,1.): H.append('dot '+o['name'])
        print('  side',e,[round(v) for v in p],'line %.2f'%P.ln[j,e,m],'cap' if N.hit(np.array(p),P.cap[m],8.,4.) else '','title' if N.hit(np.array(p),P.title[m],6.,4.) else '',H)
