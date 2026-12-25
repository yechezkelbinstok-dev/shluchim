import cv2,numpy as np,os
S='/tmp/claude-0/s/744041121381/scratchpad'; P=lambda c: next(p for p in (f'{S}/rev19/{c}.mp4',f'{S}/rev18/{c}.mp4') if os.path.exists(p))
def fr(c,i): v=cv2.VideoCapture(P(c)); n=int(v.get(7)); v.set(1,i if i>=0 else n+i); return v.read()[1].astype(np.float32)
for A in (['alter_rebbe','mitteler_rebbe','tzemach_tzedek','maharash','rashab','frierdiker_rebbe'],['rr1930','poland','france','chicago','paris']):
    for a,b in zip(A,A[1:]): x,y=fr(a,-1),fr(b,0); d=np.abs(x-y).max(2); q=cv2.blur(d,(16,16)); print(a,'->',b,'mean %.2f most %.0f at'%(d.mean(),q.max()),np.unravel_index(q.argmax(),q.shape)[::-1])
