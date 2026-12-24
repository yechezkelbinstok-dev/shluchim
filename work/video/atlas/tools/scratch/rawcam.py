import sys,json; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import cues,numpy as np
J='/tmp/claude-0/s/744041121381/scratchpad/jw/design/out/'; c=sys.argv[1]; C=json.load(open(J+c+'_clip.json')); cues.first(C,c); F=C['frames']; d=np.array(F['date'],float).astype('datetime64[ms]'); a,b=[int(np.searchsorted(d,np.datetime64(x))) for x in sys.argv[2:4]]; print(len(d),a,b)
for k in range(a,b,int(sys.argv[4])): print(k,str(d[k])[:13],np.round(F['cam'][k],2).tolist(),round(F['dist'][k],1))
for o in C.get('others') or []: print({k:v for k,v in o.items() if k not in('segs',)},[(s['fa'],s['fb']) for s in o['segs']])
[print(q['f0'],q['f1'],q['text']) for q in C['captions'] if a-200<q['f0']<b+200]
