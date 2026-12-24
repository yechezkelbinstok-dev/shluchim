# new stretches into a finished clip, cut at its keyframes: splice.py CLIPFILE NEWDIR N a-b a-b ...   (NEWDIR/a.mp4 holds frames a..b)
import sys,subprocess as sp,os,shutil
f,nd,N=sys.argv[1],sys.argv[2],int(sys.argv[3]); R=[tuple(map(int,q.split('-'))) for q in sys.argv[4:]]; L=[]; at=0; r=lambda *a:sp.run(['ffmpeg','-y','-v','error',*a],check=True)
cnt=lambda p:int(sp.run(['ffprobe','-v','error','-select_streams','v','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',p],capture_output=True,text=True).stdout.strip().strip(','))
K={round(float(q.split(',')[0])*60) for q in sp.run(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts_time,flags','-of','csv=p=0',f],capture_output=True,text=True).stdout.split() if 'K' in q}
for a,b in R: assert b>=N or b in K,('no keyframe at',b,'nearest',min(K,key=lambda k:abs(k-b)))
for a,b in R+[(N,N)]:
    if a>at: p=f'{nd}/keep{at}.mp4'; r('-ss',f'{(at+.25)/60:.6f}' if at else '0','-i',f,'-frames:v',str(a-at),'-c','copy','-avoid_negative_ts','make_zero',p); assert cnt(p)==a-at,(p,cnt(p),a-at); L.append(p)
    if b>a: p=f'{nd}/{a}.mp4'; assert cnt(p)==b-a,(p,cnt(p)); L.append(p)
    at=b
open(f'{nd}/list.txt','w').writelines(f"file '{os.path.abspath(p)}'\n" for p in L); r('-f','concat','-safe','0','-i',f'{nd}/list.txt','-c','copy','-movflags','+faststart',f'{nd}/out.mp4'); assert cnt(f'{nd}/out.mp4')==N; print('SPLICED',N)
