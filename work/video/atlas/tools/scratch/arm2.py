import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film; from fronts import *
G,Z,L=years1939(); lm=land(G,'1939-08-30','Poland'); I=[]; F=film.Film('poland')
for f in range(int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])):
    q=F.date[f]/864e5; m=np.full((G.H,G.W,3),255,np.uint8); m[lm]=(200,225,235)
    for phi,who,over in held1939(Z,q): m[(phi>0)&lm]=(150,150,150) if who=='Germany' else (150,150,240)
    cv2.putText(m,str(f)+' '+str(np.datetime64(int(q*864e5),'ms'))[5:13],(8,30),0,1,(0,0,0),2); I.append(cv2.resize(m,(380,round(380*G.H/G.W)),interpolation=3))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+6]) for i in range(0,len(I)//6*6,6)]))
