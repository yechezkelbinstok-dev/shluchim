# pieces.py OLD NEW: which 500-frame pieces of the map have another camera now (from /dev/shm/OLD_CLIP.npy and NEW_CLIP.npy)
import sys,numpy as np
o=[]
for c in 'alter_rebbe mitteler_rebbe tzemach_tzedek maharash rashab frierdiker_rebbe rr1930 poland france chicago paris'.split():
    a,b=np.load(f'/dev/shm/{sys.argv[1]}_{c}.npy'),np.load(f'/dev/shm/{sys.argv[2]}_{c}.npy'); d=(np.hypot(a[3]-b[3],a[4]-b[4])*b[1]>.05)|(np.abs(a[1]/b[1]-1)>1e-5); k=sorted(set((np.nonzero(d)[0]//500).tolist()))
    o+=[(c,i*500) for i in k]
run=[]
for c,i in o:
    if run and run[-1][0]==c and run[-1][2]==i: run[-1][2]=i+500
    else: run.append([c,i,i+500])
print(len(o)); print(' '.join(f'{c}:{a}-{b}' for c,a,b in run)); open('/dev/shm/pieces.txt','w').write('\n'.join(f'{c}.{i:05d}.mp4' for c,i in o))
