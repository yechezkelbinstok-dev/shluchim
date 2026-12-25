# joinp.py DIR CLIP...: the finished pieces of a clip as one file, nothing encoded again
import sys,os,subprocess; d=sys.argv[1]; L=dict(alter_rebbe=22377,mitteler_rebbe=4795,tzemach_tzedek=5176,maharash=1801,rashab=10320,frierdiker_rebbe=10613,rr1930=15881,poland=7090,france=6401,chicago=2859,paris=4400)
for c in sys.argv[2:]:
    P=[f'{d}/pieces/{c}.{k:05d}.mp4' for k in range(0,L[c],500)]; m=[p for p in P if not os.path.exists(p)]
    if m: print('missing',m); continue
    open(f'{d}/{c}.txt','w').writelines(f"file '{p}'\n" for p in P); subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',f'{d}/{c}.txt','-c','copy','-movflags','+faststart',f'{d}/{c}.mp4'],check=True); os.remove(f'{d}/{c}.txt'); print(c,'joined')
