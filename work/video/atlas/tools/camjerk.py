# where the camera's own move changes suddenly: how fast the picture goes by at its middle and corners, and how much that changes within a tenth of a second. python3 tools/camjerk.py [CODE_DIR]
import sys,os,json; A=sys.argv[1] if len(sys.argv)>1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,A); import cues,numpy as np
J=os.environ.get('CLIPS','/tmp/claude-0/s/744041121381/scratchpad/jw/design/out/')
def flow(C):
    c=np.array([(list(q)+[0])[:4] for q in C['frames']['cam']],float); s=c[:,2]; P=[(0,0),(-800,-430),(800,-430),(-800,430),(800,430)]; o=[]
    for x,y in P:                                           # a point of the ground under this place of the screen: where it is a frame later
        gx,gy=c[:-1,0]+x/s[:-1],c[:-1,1]+y/s[:-1]; o.append(np.stack([(gx-c[1:,0])*s[1:]-x,(gy-c[1:,1])*s[1:]-y],1)*60)
    return np.stack(o)                                      # px a second
if __name__=='__main__':
    for clip in 'alter_rebbe mitteler_rebbe tzemach_tzedek maharash rashab frierdiker_rebbe rr1930 poland france chicago paris'.split():
        C=json.load(open(f'{J}{clip}_clip.json')); cues.first(C,clip); v=flow(C); n=v.shape[1]; k=6; a=np.hypot(*(v[:,k:]-v[:,:-k]).transpose(2,0,1)).max(0); hit=np.nonzero(a>70)[0]; out=[]
        for f in hit:
            if out and f-out[-1][1]<30: out[-1][1]=f; out[-1][2]=max(out[-1][2],a[f])
            else: out.append([f,f,a[f]])
        print(clip,n+1,'|',', '.join(f'{x}-{y+k}: {z:.0f}' for x,y,z in out))
