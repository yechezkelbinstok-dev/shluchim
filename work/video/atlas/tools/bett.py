import pickle,sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import snap, prep_common as pc
n,g,d,a=pickle.load(open('/tmp/claude-0/s/744041121381/scratchpad/bet.pkl','rb')); pc.AREA=a
N,G,km,h=snap.better(n,g,d,a); print(km,h,[(k,round(x.area),round(y.area)) for k,x,y in zip(n,g,G) if x.area>1500 and abs(x.area-y.area)>.01*x.area])
