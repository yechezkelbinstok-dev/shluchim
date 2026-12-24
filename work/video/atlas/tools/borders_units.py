import sys, pickle, time; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); sys.argv=['x']
t=time.time()
import prep_world as P, shapely
U=P.units(); print(len(U), round(time.time()-t), 's', flush=True)
pickle.dump({k:shapely.to_wkb(v) for k,v in U.items()}, open('/tmp/claude-0/s/744041121381/scratchpad/dots/units_ll.pkl','wb')); print('UNITSOK')
