import json,pickle,sys,numpy as np,cv2,shapely; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import prep_common as pc
from shapely.ops import polygonize,unary_union
R='/tmp/claude-0/s/744041121381/scratchpad/raion/'; S='/tmp/claude-0/s/744041121381/scratchpad/atlas/'
def rel(e):
    L=[shapely.LineString([(q['lon'],q['lat']) for q in m['geometry'] if q]) for m in e['members'] if m['type']=='way' and m.get('geometry') and m.get('role') in ('outer','') and len(m['geometry'])>1]
    return unary_union(list(polygonize(unary_union(L))))
E={e['id']:e for k in ('by1','by2','ru') for e in json.load(open(R+k+'.json'))['elements']}
def pic(box,ids,out,day='1929-01-01',w=1300,extra=()):
    a=np.array(pc.ll2(box[0],box[3],'east'),float).ravel(); b=np.array(pc.ll2(box[2],box[1],'east'),float).ravel(); s=w/(b-a)[0]; im=np.full((int((b-a)[1]*s),w,3),245,np.uint8)
    P=lambda c:np.round((np.asarray(c)-a)*s*16).astype(np.int32)
    for i,col in ids.items():
        g=pc.pr(rel(E[i]),'east')
        for p in getattr(g,'geoms',[g]):
            if p.geom_type=='Polygon': cv2.fillPoly(im,[P(p.exterior.coords)],col,shift=4); cv2.polylines(im,[P(p.exterior.coords)],True,(120,120,120),1,16,4)
        c=(np.array([g.centroid.x,g.centroid.y])-a)*s; cv2.putText(im,E[i]['tags'].get('name:en',E[i]['tags']['name'])[:12].encode('ascii','ignore').decode(),tuple(int(v) for v in c-[30,0]),0,.45,(0,0,0),1,16)
    J=json.load(open(S+'east/states/states.json')); n=next(q[2] for q in J if q[0]<=day<=q[1]); v=pickle.load(open(f'{S}east/states/{n}.pkl','rb'))['lines'][5.5]
    for l in v:
        l=np.asarray(l[-1] if isinstance(l,tuple) else l,float); cv2.polylines(im,[P(l)],False,(0,0,220),2,16,4)
    for l in extra: cv2.polylines(im,[P(l)],False,(200,0,200),2,16,4)
    cv2.imwrite(out,im); print(im.shape)
if __name__=='__main__':
    W={k:(200,235,235) for k in (70690,70691,70701,70703,70707,70716,70719,70568,70566,70565,70752,71128,71130,71117,71121,71124,71125,70751,71119)}
    O={k:(205,235,205) for k in (70684,70671,70669,70679,70542,59190,70563,70561,71132,71134,71133,71149,71147,70680)}
    pic((26.0,51.7,28.7,56.0),{**W,**O},R+'by.jpg')
    V={e:(200,235,235) for e in (956297,956298,353812,352454,351246,354089,350459)}; O={e:(205,235,205) for e in (956300,956302,956303,957271,956301,393977)}
    pic((26.9,56.4,28.9,59.6),{**V,**O},R+'ru.jpg')
