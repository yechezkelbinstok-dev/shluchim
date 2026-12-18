# python3 -I capspeed.py CLIP ... : the captions on for less than they take to read (over 3.6 words a second), and how much longer each needs for 3.3
import json,sys,datetime
for clip in sys.argv[1:]:
    c=json.load(open(f'out/{clip}_clip.json')); D=c['frames']['date']
    for cp in c['captions']:
        n=len(cp['text'].split()); s=(cp['f1']-cp['f0'])/60
        if s>0 and n/s>3.6:
            d0=datetime.datetime.fromtimestamp(D[cp['f0']]/1000,datetime.UTC).strftime('%Y-%m-%dT%H:%M')
            print(f"{clip} {cp['f0']/60:.1f}s {d0} {n}w {s:.1f}s {n/s:.2f}w/s need {n/3.3-s:+.1f}s :: {cp['text'][:70]}")
