# children of the live tree who lost their father in the new one
import json,collections
O=json.load(open('mz/final.json'))['p']; N=json.load(open('/home/user/shluchim/web/data/family.json'))['p']; M={int(a):b for a,b in json.load(open('yz/o2n.json')).items()}
no=lambda i:O[i]['n'][0]+f'#{i}'; nn=lambda i:N[i]['n'][0]+f'#{i}'
def par(P,i): q=(P[i].get('p') or [-1,-1])[0]; return q if q is not None else -1
c=0
key=collections.defaultdict(list)
for i,x in enumerate(N): key[x['n'][0]].append(i)
for i in range(len(O)):
    if par(O,i)<0: continue
    j=M.get(i); f=M.get(par(O,i))
    if j is None:
        c_=[k for k in key[O[i]['n'][0]] if f is not None and par(N,k)==f]
        if len(c_)==1: continue
        print('GONE',no(i),'<',no(par(O,i)),'=',[no(s) for s in O[i].get('s',[])],'| now',[nn(k)+' < '+(nn(par(N,k)) if par(N,k)>=0 else '-') for k in key[O[i]['n'][0]][:4]]); c+=1
    elif f is not None and par(N,j)!=f: print('MOVED',no(i),'<',no(par(O,i)),'=',[no(s) for s in O[i].get('s',[])],'| now',nn(j),'<',nn(par(N,j)) if par(N,j)>=0 else '-'); c+=1
print(c)
