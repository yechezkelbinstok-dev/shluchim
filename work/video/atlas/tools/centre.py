# how far each country's name stands from the middle of its own land: python3 tools/centre.py  (the middle: the place where the name has the most room on every side)
import sys,os,json,pickle; A=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,A)
import numpy as np,cv2,atlas as at,prep_common as pc,countries as co
from scipy.ndimage import distance_transform_edt as edt
D=f'{at.D}/east/states/'; J=json.load(open(D+'states.json')); mem={}
def land(day):
    k=next((k for a,b,k in J if a<=day<b),None)
    if k not in mem: mem.clear(); mem[k]=pickle.load(open(D+k+'.pkl','rb'))['fills'][2.6]
    return mem[k]
def middle(lon,lat,txt,sz,ls,day):
    """(whose land the spot is in, the middle's lon/lat, km off along x and y, room on the left and on the right of the name in km at its line, how good the spot is of the best)"""
    X,Y=(float(v) for v in np.ravel(pc.ll2(lon,lat,'east'))); L=txt.split('\n'); asp=max(len(v)*(sz*.62+ls) for v in L)/(len(L)*sz*1.35); best=None
    for who,g in land(day):
        m=None
        P=[np.asarray(p[0],float) for p in g]
        if not P: continue
        q=[r for r in P if cv2.pointPolygonTest(r.astype(np.float32).reshape(-1,1,2),(X,Y),False)>=0]
        if q: best=(who,g,q[0]); break
    if not best: return None
    who,g,R=best; same=[p for k,h in land(day) if co.GROUP.get(k,k)==co.GROUP.get(who,who) for p in h]; x0,y0=R.min(0)-20; x1,y1=R.max(0)+20; st=max(2.,max(x1-x0,y1-y0)/500); W,H=int((x1-x0)/st)+1,int((y1-y0)/st)+1; m=np.zeros((H,W),np.uint8)
    for p in same: cv2.fillPoly(m,[np.round((np.asarray(r,float)-(x0,y0))/st*16).astype(np.int32) for r in p],1,cv2.LINE_8,4)
    k=max(1.,asp*.75); s=cv2.resize(m,(max(8,int(W/k)),H),interpolation=cv2.INTER_AREA); d=edt(np.pad(s>0,1))[1:-1,1:-1]; j,i=np.unravel_index(d.argmax(),d.shape); cx,cy=(i+.5)*W/s.shape[1]*st+x0,(j+.5)*st+y0
    px,py=int((X-x0)/st),int((Y-y0)/st); row=m[py]; l=px
    while l>0 and row[l]: l-=1
    r=px
    while r<W-1 and row[r]: r+=1
    here=d[min(d.shape[0]-1,py),min(d.shape[1]-1,int(px/W*d.shape[1]))]
    lo,la=pc.xy2ll(cx,cy,'east') if hasattr(pc,'xy2ll') else (0,0)
    return who,(cx,cy),(X-cx,Y-cy),(px-l)*st,(r-px)*st,float(here/d.max())
if __name__=='__main__':
    for a,b,t,lo,la,sz,ls,*al in co.NAMES:
        for day in sorted({max(a,'1745-06-01'),b if b<'1947' else '1946-01-01'}):
            day=str(np.datetime64(day[:10])+(5 if day==a else -5 if day==b else 0)); r=middle(lo,la,t,sz,ls,day)
            if r: print(f"{t!r:26} {day} {lo},{la} in {r[0][:22]:22} off {r[2][0]:+.0f},{r[2][1]:+.0f} km  left {r[3]:.0f} right {r[4]:.0f}  room {r[5]:.2f}{' '+al[0] if al else ''}")
            else: print(repr(t),day,'in no land')
def spots(days):
    """every name up on these days"""
    for day in days:
        for a,b,t,lo,la,sz,ls,*al in co.NAMES:
            if a<=day<b:
                r=middle(lo,la,t,sz,ls,day)
                if r: print(f"{day} {t!r:24} {lo},{la} in {r[0][:18]:18} off {r[2][0]:+.0f},{r[2][1]:+.0f}  left {r[3]:.0f} right {r[4]:.0f} -> middle of its line {(r[4]-r[3])/2:+.0f}  room {r[5]:.2f}")
