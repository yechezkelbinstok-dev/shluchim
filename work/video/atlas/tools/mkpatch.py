import json,sys,numpy as np,shapely; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import tchum,prep_common as pc
from shapely.geometry import shape,mapping
pc.AREA='east'; G=tchum.gub(); PL=tchum.fill('1772-01-01','Poland','Polish-Lithuanian Commonwealth'); N=json.load(open('osmraion/n.json'))
need=['Велижский','Невельский','Себежский','Усвятский','Пустошкинский']; print([k for k in need if k not in N])
R=[tchum.ok(pc.pr(shape(N[k]).buffer(0))) for k in need if k in N]; m=G['Mogilev']
u=tchum.ok(shapely.union_all([m,*R]).buffer(.6).buffer(-.6)); add=u.difference(PL.buffer(.5)); add=[g.buffer(1.2).intersection(u) for g in getattr(add,'geoms',[add]) if g.area>150]; add=tchum.ok(shapely.union_all(add))   # (a little into Poland, so nothing is left between)
inv=pc.tr('east')[1]; add=shapely.simplify(add,.05); print(round(add.area),'km2',[(round(g.area),len(g.exterior.coords)) for g in getattr(add,'geoms',[add])])
P=[[[round(float(a),5),round(float(b),5)] for a,b in zip(*inv.transform(np.asarray(g.exterior.coords)[:,0]*1000,-np.asarray(g.exterior.coords)[:,1]*1000))] for g in getattr(add,'geoms',[add]) if g.area>100]
json.dump({'what':"Poland-Lithuania's land until 1772 that OpenHistoricalMap leaves to Russia (it follows today's Russia-Belarus border there): by Sebezh, Nevel, Usviaty, Velizh, Rudnia, Lubavitch, Khislavichi. Outlines: OpenHistoricalMap's Mogilev province and OpenStreetMap's districts (ODbL)",'polygons':P},open('/home/user/shetachim/work/video/atlas/poland1772.json','w'),separators=(',',':'))
