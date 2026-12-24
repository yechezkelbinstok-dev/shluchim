import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import fronts as fr,json,numpy as np,cv2,atlas as at,pickle
G=fr.Grid(17,46.5,30.5,58.8,'east'); print(G.W,G.H)
TR={f['properties']['date']:f['geometry'] for f in json.load(open('jw/film/front_1915_days.geojson'))['features']}
def ras(g):
    m=np.zeros((G.H,G.W),np.uint8)
    for p in (g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]):
        cv2.fillPoly(m,[np.round(G.px(r)*16).astype(np.int32) for r in p],1,cv2.LINE_8,4)
    return m>0
D=at.D+'/east/states/'; o=pickle.load(open(D+'1914-04-17.pkl','rb')); lod=list(o['fills'])[0]; B=dict((k,g) for k,g in o['fills'][lod])
print(list(o['fills']), type(B['Russian Empire']), {k:type(g) for k,g in list(B.items())[:1]})
I=[]
for d in ('1915-04-26','1915-05-05','1915-05-20','1915-06-05','1915-06-20','1915-07-10','1915-08-12','1915-09-01','1915-10-01','1915-10-31'):
    m=np.where(ras(TR[min(TR,key=lambda k:abs(fr.day(k)-fr.day(d)))])[...,None],np.uint8([200,170,120]),np.uint8([255,255,255])).astype(np.uint8)
    for n,c in (('Russian Empire',(0,0,200)),('Austria',(0,120,0)),('Germany',(120,0,0))):
        g=B[n]
        import shapely
        for p in getattr(g,'geoms',[g]) if hasattr(g,'geom_type') else g:
            r=np.asarray(p.exterior.coords if hasattr(p,'exterior') else p[0])[:,:2]
            cv2.polylines(m,[np.round((r-(G.x0,G.y0))/fr.ST).astype(np.int32)],True,c,1)
    cv2.putText(m,d,(8,30),0,1,(0,0,0),2); I.append(cv2.resize(m,None,fx=.8,fy=.8,interpolation=cv2.INTER_AREA))
cv2.imwrite('names/tr.jpg',np.vstack([np.hstack(I[:5]),np.hstack(I[5:])]))
