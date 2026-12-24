import json,sys,pickle,numpy as np,shapely; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import prep_common as pc
D='atlas/west/states/'; S=json.load(open(D+'states.json')); pc.AREA='west'
def fill(day,name,lod=3.2):
    n=next(k for a,b,k in S if a<=day<b); o=pickle.load(open(D+n+'.pkl','rb')); return shapely.make_valid(shapely.union_all([shapely.make_valid(shapely.Polygon(p[0],p[1:])) for k,g in o['fills'][lod] if k==name for p in g]))
try:
    a=fill('1939-10-20','Latvia').intersection(fill('1938-01-01','Poland')); g=[q for q in getattr(a,'geoms',[a]) if q.geom_type=='Polygon' and q.area>40]; inv=pc.tr('west')[1]
    out=[[[round(float(x),5),round(float(y),5)] for x,y in zip(*inv.transform(np.asarray(q.buffer(1).exterior.coords)[:,0]*1000,-np.asarray(q.buffer(1).exterior.coords)[:,1]*1000))] for q in g]
    print([(round(q.area),len(o),[round(min(p[i] for p in o),2) for i in(0,1)],[round(max(p[i] for p in o),2) for i in(0,1)]) for q,o in zip(g,out)]); json.dump({'what':"Latvia's corner south of Dvinsk (Griva, Demene, Skrudaliena), which OpenHistoricalMap gives to Poland from 1920 to October 1939; outline: its own Latvia of after that day (ODbL)",'polygons':out},open('/home/user/shetachim/work/video/atlas/latvia1920.json','w'),separators=(',',':'))
except Exception as e: print(repr(e)); 
for A in('east','west'):
    S=json.load(open(f'atlas/{A}/states/states.json')); print(A,S[0][0],S[-1][1],len([s for s in S if '1920-07'<s[1] and s[0]<'1939-10-06']))
