# The film in two layers, so that a change to names, dots, lines or captions does not draw the map again.
#   python3 layers.py map MAPDIR WORKERS CLIP[:FROM-TO]...        the map alone (land, borders, fronts), in pieces of 500 frames: MAPDIR/CLIP.00000.mp4
#   python3 layers.py top MAPDIR CLIP FROM TO OUT.mp4 [workers]   everything that stands on it, drawn over the kept map
# A piece already there is left alone: to draw a stretch of the map again (new borders, camera or timing), delete its pieces.
import sys, os, subprocess, multiprocessing as mp, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); N = 500
if sys.argv[1:2] == ['map']: os.environ['MAPONLY'] = '1'
import numpy as np, cv2, film; cv2.setNumThreads(1)      # (before the fork: threads do not come along, and the workers would wait for them for ever)
W, H = 1920, 1080; RAW = ['-f', 'rawvideo', '-pix_fmt', 'bgr24']; TAG = ['-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709']; FL = 'flags=accurate_rnd+full_chroma_int+full_chroma_inp'
def enc(p, *how): return subprocess.Popen(['ffmpeg', '-y', '-v', 'error', *RAW, '-s', f'{W}x{H}', '-r', '60', '-i', '-', *how, '-threads', '1', *TAG, '-f', 'mp4', p], stdin=subprocess.PIPE)
def one(q):
    global F; f, a, b, p = q; cv2.setNumThreads(1); w = enc(p + '.part', '-vf', f'scale=out_color_matrix=bt709:{FL}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '6', '-x264-params', 'ipratio=1.05:pbratio=1.05', '-pix_fmt', 'yuv444p')
    for i in range(a, b): w.stdin.write(np.ascontiguousarray(F.draw(i, 'map')[..., :3]).tobytes())
    w.stdin.close(); assert w.wait() == 0; os.rename(p + '.part', p); return p
def kept(d, clip, a, b):
    """the frames a to b of the kept map, one by one"""
    for k in range(a // N, (b - 1) // N + 1):
        x, y = max(a, k * N), min(b, k * N + N); r = subprocess.Popen(['ffmpeg', '-v', 'error', '-threads', '1', '-i', f'{d}/{clip}.{k * N:05d}.mp4', '-vf', f'trim=start_frame={x - k * N}:end_frame={y - k * N},scale=in_color_matrix=bt709:{FL}', '-fps_mode', 'passthrough', *RAW, '-'], stdout=subprocess.PIPE)
        for _ in range(x, y): q = r.stdout.read(W * H * 3); assert len(q) == W * H * 3, f'{clip} {k * N}: the kept map is short'; yield np.frombuffer(q, np.uint8).reshape(H, W, 3)
        r.stdout.close(); r.wait()
def top(F, d, a, b, p):
    cv2.setNumThreads(1); w = enc(p, '-vf', 'scale=out_color_matrix=bt709', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-x264-params', 'keyint=300:ipratio=1.1:pbratio=1.1', '-pix_fmt', 'yuv420p')
    for f, u in zip(range(a, b), kept(d, F.clip, a, b)): w.stdin.write(np.ascontiguousarray(F.draw(f, under=u)).tobytes())
    w.stdin.close(); sys.exit(w.wait())
if __name__ == '__main__':
    t = time.time()
    if sys.argv[1] == 'map':
        d, n = sys.argv[2], int(sys.argv[3]); os.makedirs(d, exist_ok=True)
        for c in sys.argv[4:]:
            c, _, r = c.partition(':'); F = film.Film(c); L = len(F.date); a, b = map(int, r.split('-')) if r else (0, L)
            Q = [(c, k, min(L, k + N), f'{d}/{c}.{k:05d}.mp4') for k in range(a // N * N, min(b, L), N) if not os.path.exists(f'{d}/{c}.{k:05d}.mp4')]
            with mp.get_context('fork').Pool(n, maxtasksperchild=1) as P:
                for p in P.imap_unordered(one, Q, 1): print(time.strftime('%H:%M:%S'), os.path.basename(p), flush=True)
            print('MAP', c, L, 'frames', round(time.time() - t), 's', flush=True)
    else:
        d, c, a, b, out = sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]; n = int(sys.argv[7]) if len(sys.argv) > 7 else 4; F = film.Film(c); b = min(b, len(F.date)); print('ready', round(time.time() - t), flush=True)
        E = np.linspace(a, b, n + 1).round().astype(int); P = [f'{out}.{i}.mp4' for i in range(n)]; J = [mp.get_context('fork').Process(target=top, args=(F, d, int(E[i]), int(E[i + 1]), P[i])) for i in range(n)]; [w.start() for w in J]; [w.join() for w in J]
        if any(w.exitcode for w in J): sys.exit('a piece failed: ' + str([w.exitcode for w in J]))
        open(out + '.txt', 'w').writelines(f"file '{os.path.abspath(p)}'\n" for p in P); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', out + '.txt', '-c', 'copy', '-movflags', '+faststart', out], check=True); [os.remove(p) for p in [*P, out + '.txt']]; print('DONE', b - a, 'frames', round(time.time() - t), 's', flush=True)
