# every state file: countries that lost or gained much land against the ones before the river rework
import pickle,json,sys,glob,os; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import countries as co, shapely
from multiprocessing import Pool
def A(f,l):
    o=pickle.load(open(f,'rb'))['fills'][l]; r={}
    for k,g in o: k=co.GROUP.get(k,k); r[k]=r.get(k,0)+sum(shapely.Polygon(p[0]).area-sum(shapely.Polygon(h).area for h in p[1:]) for p in g)
    return r
def one(q):
    a,n,l=q; f=f'atlas/{a}/states/{n}.pkl'; g=f'atlas/{a}/states_prev/{n}.pkl'
    if not os.path.exists(g): return (a,n,'no prev')
    x,y=A(f,l),A(g,l); b=[(k,round(y.get(k,0)),round(x.get(k,0))) for k in set(x)|set(y) if abs(x.get(k,0)-y.get(k,0))>max(1500,.03*max(x.get(k,0),y.get(k,0)))]
    return (a,n,b)
if __name__=='__main__':
    Q=[(a,n,l) for a,l in (('east',1.2),('west',.7)) for n in dict.fromkeys(k for _,_,k in json.load(open(f'atlas/{a}/states/states.json')))]; last=None
    for a,n,b in Pool(4).imap(one,Q,4):
        if b and b!=last: print(a,n,b,flush=True)
        last=b
