import json,sys,pickle,numpy as np,shapely; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import tchum,prep_common as pc
from shapely.geometry import shape; import skia,cv2
pc.AREA='east'; G=tchum.gub(); PL=tchum.fill('1772-01-01','Poland','Polish-Lithuanian Commonwealth'); N=json.load(open('osmraion/n.json')); V=tchum.ok(pc.pr(shape(N['Велижский']).buffer(0)))
R={k:tchum.ok(pc.pr(shape(v).buffer(0))) for k,v in N.items()}
for k,v in R.items(): print(k,'already in Poland 1772',round(v.intersection(PL).area/v.area,2))
m=G['Mogilev']; q=np.asarray(max(getattr(m,'geoms',[m]),key=lambda g:g.area).exterior.coords); print('Mogilev line',len(q),'points, km a point',round(shapely.length(shapely.LineString(q))/len(q),2))
add=tchum.ok(shapely.union_all([m,V]).difference(PL)); print('to add',[ (round(g.area),[round(x) for x in g.bounds]) for g in getattr(add,'geoms',[add]) if g.area>60])
S=json.load(open('atlas/east/states/states.json')); print('states before 1772-09-21:',len([s for s in S if s[0]<'1772-09-21']))
# picture
cx,cy=pc.ll2(31.4,54.7,'east'); k=2.6; im=np.full((1000,1000,3),245,np.uint8)
def dr(g,c,w):
    for p in getattr(g,'geoms',[g]):
        if p.geom_type!='Polygon': continue
        for r in (p.exterior,*p.interiors): a=(np.asarray(r.coords)-[cx,cy])*k+500; cv2.polylines(im,[np.int32(a*16)],True,c,w,cv2.LINE_AA,4)
dr(PL,(180,60,60),3); dr(m,(0,140,0),2); dr(V,(0,0,200),2)
P={f['properties']['name'].split()[0]:pc.pr(shape(f['geometry'])) for f in json.load(open('/home/user/shetachim/data/history-pale-provinces-1897.geojson'))['features']}; dr(P['Vitebskaya'],(160,160,160),2); dr(P['Mogilevskaya'],(160,160,160),2)
for n,x,y in (('Lubavitch',31.0,54.83),('Rudnia',31.09,54.94),('Velizh',31.19,55.60),('Khislavichi',32.15,54.18),('Liozna',30.80,55.02),('Liadi',31.17,54.6),('Krasne',31.43,54.56),('Nevel',29.92,56.02),('Smolensk',32.04,54.78),('Yanovitch',30.7,55.29),('Surazh',30.73,55.41),('Mstislavl',31.72,54.02)):
    a=(np.array(pc.ll2(x,y,'east')).ravel()-[cx,cy])*k+500; cv2.circle(im,(int(a[0]),int(a[1])),4,(0,0,0),-1); cv2.putText(im,n,(int(a[0])+6,int(a[1])+4),0,.5,(0,0,0),1,cv2.LINE_AA)
cv2.imwrite('names/pz.png',im)
