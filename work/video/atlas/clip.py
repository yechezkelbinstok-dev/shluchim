# A stretch of a clip as a film, 1920x1080 at 60 frames a second:   python3 clip.py CLIP FROM TO OUT.mp4 [workers]
# The clip is read and its names placed once; the workers each draw a run of frames straight into their own piece, joined at the end.
import sys, os, subprocess, multiprocessing as mp, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import numpy as np, cv2; import film
def part(F, a, b, p):
    cv2.setNumThreads(1); w = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1920x1080', '-r', '60', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-threads', '1', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-vf', 'scale=out_color_matrix=bt709', p], stdin=subprocess.PIPE)
    for f in range(a, b): w.stdin.write(np.ascontiguousarray(F.draw(f)[..., :3]).tobytes())
    w.stdin.close(); sys.exit(w.wait())
if __name__ == '__main__':
    c, a, b, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; n = int(sys.argv[5]) if len(sys.argv) > 5 else 4; t = time.time(); F = film.Film(c); b = min(b, len(F.date)); print('ready', round(time.time() - t), flush=True)
    E = np.linspace(a, b, n + 1).round().astype(int); P = [f'{out}.{i}.mp4' for i in range(n)]; W = [mp.get_context('fork').Process(target=part, args=(F, int(E[i]), int(E[i + 1]), P[i])) for i in range(n)]; [w.start() for w in W]; [w.join() for w in W]
    if any(w.exitcode for w in W): sys.exit('a piece failed: ' + str([w.exitcode for w in W]))
    open(out + '.txt', 'w').writelines(f"file '{os.path.abspath(p)}'\n" for p in P); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', out + '.txt', '-c', 'copy', '-movflags', '+faststart', out], check=True); [os.remove(p) for p in [*P, out + '.txt']]; print('DONE', b - a, 'frames', round(time.time() - t), 's', flush=True)
