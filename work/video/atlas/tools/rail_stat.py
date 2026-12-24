import json,glob,collections
W={}
for p in glob.glob('*.json'):
    for r in json.load(open(p)): W[r[0]]=r
print(len(W),'ways', sum(len(r[5]) for r in W.values()),'points')
print('kinds',collections.Counter(r[4] for r in W.values()).most_common())
print('no start',sum(not r[2] for r in W.values()),'with end',sum(bool(r[3]) for r in W.values()))
def on(r,d): return (not r[2] or r[2][:len(d)]<=d) and (not r[3] or r[3]>d)
B={'latvia/lith':(21,54,28,58),'russia NW':(28,54,40,60),'russia S':(33,46,42,54),'poland':(15,49,24,54.5),'germany':(6,47,15,55),'italy':(7,40,18,46.6),'france':(-5,42,8,51),'spain/pt':(-10,37,3,44),'sweden':(11,55,20,60),'sinai/EY':(31,29,36,34),'US ne':(-78,38,-70,44),'US mid':(-92,36,-78,44)}
for k,(a,b,c,d) in B.items():
    o=[]
    for y in ('1915-10-01','1929-08-01','1940-06-01'):
        L=0
        for r in W.values():
            if on(r,y):
                q=r[5]
                x,yy=q[len(q)//2]
                if a<=x<=c and b<=yy<=d:
                    for (x1,y1),(x2,y2) in zip(q,q[1:]): L+=(((x2-x1)*111*0.62)**2+((y2-y1)*111)**2)**.5
        o.append(round(L))
    print(k,o,'km')
