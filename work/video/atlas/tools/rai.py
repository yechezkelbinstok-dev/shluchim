import json,numpy as np,shapely
from shapely.geometry import shape; from shapely.ops import polygonize,unary_union
P=[shape(f['geometry']).buffer(0) for f in json.load(open('/home/user/shetachim/data/history-pale-provinces-1897.geojson'))['features'] if f['properties']['name'].split()[0] in('Mogilevskaya','Vitebskaya')]; U=unary_union(P)
o=json.load(open('ohm/gub/geom.json'))['elements']; g=[e for e in o if e['id']==2692561][0]; M=unary_union(list(polygonize(unary_union([shapely.LineString([(q['lon'],q['lat']) for q in m['geometry']]) for m in g['members'] if m['type']=='way' and m.get('geometry')]))))
for n,x,y in (('Lubavitch',31.0,54.83),('Rudnia',31.09,54.94),('Velizh',31.19,55.60),('Khislavichi',32.15,54.18),('Monastyrshchina',31.84,54.35),('Shumyachi',32.42,53.86),('Liozna',30.80,55.02),('Liadi',31.17,54.6),('Krasny',31.43,54.56),('Nevel',29.92,56.02),('Sebezh',28.48,56.28)): p=shapely.Point(x,y); print(n,'1897 map',U.contains(p),'OHM Mogilev',M.contains(p))
for k,v in json.load(open('osmraion/n.json')).items(): r=shape(v).buffer(0); print(k,'in the 1897 provinces',round(r.intersection(U).area/r.area,2),[round(x,2) for x in r.bounds])
