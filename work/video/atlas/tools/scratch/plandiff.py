import json,sys
a=json.load(open(sys.argv[1])); b=json.load(open(sys.argv[2])); lo,hi=map(int,sys.argv[3:5]); n=0
cut=lambda v:[(max(lo,x[0]),min(hi,x[1])) for x in v['on'] if x[1]>lo and x[0]<hi]
for g in('towns','lands'):
    for k in {*a[g],*b[g]}:
        u,w=a[g].get(k),b[g].get(k); cu,cw=(cut(u) if u else []),(cut(w) if w else [])
        if (cu or cw) and (cu!=cw or (u or {}).get('side')!=(w or {}).get('side')): n+=1; print((w or u).get('name',k).replace('\n',' '),(u or {}).get('side'),(w or {}).get('side'),cu[:4],cw[:4])
print(n,'differ')
