import sys,os,json,numpy as np,cv2; sys.path.insert(0,os.getcwd()); import film
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]
F=film.Film('rr1930'); T=json.load(open('names_plan/part2.json'))['towns']
print({k:v for k,v in T['Worcester'].items()}, T['Boston']['side'],T['Boston']['at'], T['Worcester']['at'])
def scr(f,p): t=F.cam[f,3]; d=(np.array(p)-F.ck[f])*F.sc[f]; return 960+np.cos(t)*d[0]-np.sin(t)*d[1],540+np.sin(t)*d[0]+np.cos(t)*d[1]
print('true', np.array(film.pc.ll2(-71.80,42.26,F.area)).ravel(), 'Boston true',np.array(film.pc.ll2(-71.06,42.36,F.area)).ravel())
O=[]
for f in (8200,8330,8420,8500,8600,8680,8800,8870):
    x,y=scr(f,T['Worcester']['at']); print(f,round(F.sc[f],2),round(x),round(y),'boston',[round(v) for v in scr(f,T['Boston']['at'])]); p=8000 if f<8500 else 8500
    v=cv2.VideoCapture(os.environ['S']+f'/ex_out2/pieces/rr1930.{p:05d}.mp4'); v.set(1,f-p); g=v.read()[1]; x,y=int(x),int(y); c=g[max(0,y-90):y+90,x-150:x+190]; c=cv2.resize(c,(1020,540),interpolation=3); cv2.circle(c,(450,min(270,3*y)),14,(0,0,255),1); cv2.putText(c,str(f),(8,530),0,.9,(0,0,255),2); O.append(c)
cv2.imwrite(os.environ['S']+'/w/a.jpg',np.vstack([np.hstack(O[i:i+2]) for i in (0,2,4,6)]),[1,88])
