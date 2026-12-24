# ride.py CLIP FROM TO OUT.mp4 [workers]: a stretch of the film drawn whole here, 60 a second
import sys,os,subprocess,multiprocessing as mp,time; sys.path.insert(0,os.environ.get('ACODE','/home/user/shetachim/work/video/atlas')); import numpy as np,cv2,film
cv2.setNumThreads(1)      # (before the fork: its own threads do not come along, and the workers would wait for them for ever)
c,a,b,o=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; n=int(sys.argv[5]) if len(sys.argv)>5 else 4; t=time.time(); F=film.Film(c); b=min(b,len(F.date)); print('ready',round(time.time()-t),flush=True)
def go(a,b,p):
    cv2.setNumThreads(1); w=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','60','-i','-','-vf','scale=out_color_matrix=bt709','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-x264-params','keyint=600:ipratio=1.1:pbratio=1.1','-threads','1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',p],stdin=subprocess.PIPE)
    for f in range(a,b): w.stdin.write(np.ascontiguousarray(F.draw(f)[...,:3]).tobytes())
    w.stdin.close(); sys.exit(w.wait())
E=np.linspace(a,b,n+1).round().astype(int); P=[f'{o}.{i}.mp4' for i in range(n)]; J=[mp.get_context('fork').Process(target=go,args=(int(E[i]),int(E[i+1]),P[i])) for i in range(n)]; [j.start() for j in J]; [j.join() for j in J]; assert not any(j.exitcode for j in J)
open(o+'.txt','w').writelines(f"file '{p}'\n" for p in P); subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',o+'.txt','-c','copy','-movflags','+faststart',o],check=True); [os.remove(p) for p in P+[o+'.txt']]; print('done',b-a,'frames',round(time.time()-t),'s',flush=True)
