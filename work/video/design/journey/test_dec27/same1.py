# the approved first clip against the present code, in px on the picture
import numpy as np
S='/tmp/claude-0/s/744041121381/scratchpad/w/'; a,b=np.load(S+'st_v11.npz'),np.load(S+'st_c2.npz'); n=5400
p=np.hypot(*(a['ck'][:n]-b['ck'][:n]).T)*a['sc'][:n]; z=np.abs(np.log(a['sc'][:n]/b['sc'][:n]))*1100
print('first clip: camera moved by at most',round(float(p.max()),3),'px, zoom at the edge',round(float(z.max()),3),'px, from frame',int(np.flatnonzero(p>0)[0]) if (p>0).any() else '-','| way, dates the same:',np.array_equal(a['dist'][:n],b['dist'][:n]) and np.array_equal(a['date'][:n],b['date'][:n]))
