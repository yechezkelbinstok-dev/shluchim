import json,numpy as np,pickle,shapely
from shapely.geometry import shape
D=json.load(open('/home/user/shetachim/data/history-pale-provinces-1897.geojson'))
for f in D['features']:
    g=shape(f['geometry']); L=0;n=0
    for q in getattr(g,'geoms',[g]):
        c=np.array(q.exterior.coords); d=np.hypot(np.diff(c[:,0])*63,np.diff(c[:,1])*111); L+=d.sum(); n+=len(d)
    print(f['properties']['name'], n, 'pts', round(L/n,2),'km a point', [round(v,1) for v in g.bounds])
for d in ('1791-12-02','1792-01-09','1793-01-23','1793-07-23','1793-09-23','1795-10-24','1796-01-01','1807-06-09','1807-07-09','1812-01-26','1812-07-05','1914-04-17'):
    o=pickle.load(open(f'atlas/east/states/{d}.pkl','rb')); lv=max(o['fills']); print(d,[k for k,g in o['fills'][lv] if any(w in k for w in('Russia','Polish','Courland','Prussia','Ottoman','Moldav','Finland','Poland','Duchy of W'))])
