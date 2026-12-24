import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import rail,cv2,numpy as np
D='rail'
V={'ny':((-80,40,-70.5,43.5),'1930-02-08'),'fr':((1,43,8,49),'1940-06-10'),'be':((2,49,8,52),'1933-03-09'),'eg':((29,29.5,36,33.5),'1929-08-07')}
for n,(b,d) in V.items():
    k=np.cos(np.radians((b[1]+b[3])/2)); s=min(1400/((b[2]-b[0])*k),900/(b[3]-b[1])); I=np.full((int((b[3]-b[1])*s),int((b[2]-b[0])*k*s),3),255,np.uint8)
    for w in rail.ways(D):
        q=np.array(w[5]); 
        if q[:,0].max()<b[0] or q[:,0].min()>b[2] or q[:,1].max()<b[1] or q[:,1].min()>b[3]: continue
        on=(not w[2] or w[2]<=d) and (not w[3] or w[3]>d); c=(0,0,0) if on and w[2] else (0,140,0) if on else (60,60,230) if w[3] and w[3]<=d else (230,120,40)
        cv2.polylines(I,[np.stack([(q[:,0]-b[0])*k*s,(b[3]-q[:,1])*s],1).round().astype(np.int32)],False,c,1 if c!=(0,0,0) else 2,cv2.LINE_AA)
    cv2.imwrite(f'names/gap_{n}.png',I)
