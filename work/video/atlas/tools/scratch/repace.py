# repace.py: gives the war more time where a front would rush over the picture (measured on the drawn map, mapfronts.py): new civil_pace.json
import json,sys; sys.path.insert(0,sys.argv[1]); import film,numpy as np; from scipy.ndimage import gaussian_filter1d as g,maximum_filter1d as mx
film.at.Atlas=lambda a:None; film.co.PUSH=[]; film.FRONTS={}; film.Film.plan=lambda s:None
LIM,TOP=float(sys.argv[2]),2.6; p='/home/user/shetachim/work/video/atlas/civil_pace.json'; J=json.load(open(p)); day=lambda s: np.datetime64(s,'ms').astype(np.int64)/864e5
for c,files in (('rashab',(5950,7000,8100)),('frierdiker_rebbe',(1200,))):
    F=film.Film(c); R=np.vstack([np.load(f'{c}_{a}.npy') for a in files]); d=np.array([F.date[int(f)+2] for f in R[:,0]])/864e5; v=R[:,1].copy(); r=np.where(d<day('1917-11-06'),0,v)
    K=np.array([k for k,_ in J[c]]); D=np.array([day(x) for _,x in J[c]]); n=K[-1]+1; dk=np.interp(np.arange(n),K,D); vk=np.interp(dk,d,mx(r,5)); w=np.clip(vk/LIM,1,TOP); w=g(mx(w,13),9.); C=np.r_[0,np.cumsum(w)]; m=int(round(C[-1])); x=np.interp(np.linspace(0,C[-1],m),C,np.r_[dk,dk[-1]]); x=g(x,8.,mode='nearest'); print(c,n,'->',m,'frames; slowed',int((w>1.05).sum()))
    J[c]=[[int(k),str(np.datetime64(int(x[k]*864e5),'ms'))[:16]] for k in [*range(0,m-1,15),m-1]]
json.dump(J,open(p,'w'))
