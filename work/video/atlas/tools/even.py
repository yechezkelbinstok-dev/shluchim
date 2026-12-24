import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np,fronts
film.Film.plan=lambda s:None; film.at.Atlas=lambda a:None
F=film.Film(sys.argv[1])
for x in F.fronts:
    i=np.nonzero((x.t>x.a-1)&(x.t<x.b+1))[0]; D=lambda v:str(np.datetime64(int(v*864e5),'ms'))[5:10]
    d=np.diff(np.interp(x.t[i],x.h,x.P))*4; print('frames',i[0],i[-1],'km2 a frame, most',d.max().astype(int)); print(' '.join(f'{D(F.date[f]/864e5)}>{D(x.t[f])}:{int(d[max(0,k-15):k+15].mean())}' for k,f in list(enumerate(i[:-1]))[::40]))
