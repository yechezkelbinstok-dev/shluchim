import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import numpy as np,cv2,part3; cv2.setNumThreads(1)
P=part3.Part3(); im=lambda f: np.asarray(P.ground(f,P.mix(f))[0].makeImageSnapshot().toarray())[...,:3].astype(np.int16)
def hold(j,n=34):      # the camera standing at frame j's place while the details change, so that only the change itself is seen
    c=P.cam[j].copy(); P.details if 'det' in P._w else P.ground(j,P.mix(j)); K=P.cam.copy(); P.cam[j-n:j+n]=c; m=P.mix(j); a=None; w=0
    for f in range(j-n,j+n):
        F=np.asarray(P.ground(f,m)[0].makeImageSnapshot().toarray())[...,:3].astype(np.int16)
        if a is not None: w=max(w,int((np.abs(F-a).max(2)>24).sum()))
        a=F
    P.cam=K; return w
for j in map(int,sys.argv[1:]): print(j,'most px that change by more than 24 from one frame to the next:',hold(j),flush=True)
