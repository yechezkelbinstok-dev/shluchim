# The map pass (layers.py map) on Modal: every missing piece at the same time, a core each; what is in MAPDIR already is left alone.
#   python3 modal_map.py data                                     the map data -> the volume film-atlas (only what is new or changed)
#   python3 modal_map.py map CODEDIR MAPDIR CLIP[:FROM-TO]...     draws the missing pieces of 500 frames and brings them here
#   python3 modal_map.py top CODEDIR MAPDIR OUTDIR CLIP...       names, dots, lines and captions over the kept map, piece by piece, then OUTDIR/CLIP.mp4 whole
#   python3 modal_map.py test CODEDIR OUT.mp4 CLIP FROM           one piece, to compare with one drawn here
# Signed in by /root/.modal.toml (never in the repo). The same Ubuntu, ffmpeg and library versions as the container here.
import sys, os, glob, time, subprocess, json; import modal
S = os.environ.get('ATLAS_DATA', '/tmp/claude-0/s/744041121381/scratchpad'); N = 500
USE = ['atlas/colour.npy', 'atlas/yisroel.json', 'atlas/rides/*', 'atlas/fronts/*.npz', 'atlas/fronts/flow_*.pkl', 'atlas/shade/*', 'atlas/last/*', 'atlas/world/*', 'atlas/world_shade/*', 'jw/design/frames.json', 'jw/design/out/*_clip.json', 'jw/design/out/[wm]????.json', 'jw/design/fonts/plex/*',
       *(f'atlas/{a}/{f}' for a in ('east', 'west') for f in ('land.pkl', 'lakes.pkl', 'rivers.pkl', 'tchum.pkl', 'land_size.pkl', 'lakes_size.pkl', 'states/*', 'along/*'))]
code = sys.argv[2] if modal.is_local() and len(sys.argv) > 2 else os.path.dirname(os.path.abspath(__file__))
image = (modal.Image.from_registry('ubuntu:24.04', add_python='3.13').apt_install('ffmpeg', 'libegl1', 'libgl1', 'libfontconfig1', 'libglib2.0-0')
         .pip_install('skia-python==144.1', 'numpy==2.5.3', 'scipy==1.18.1', 'shapely==2.2.0', 'opencv-python-headless==5.1.0.95', 'pyproj==3.8.0', 'pyshp==3.2.0', 'scikit-image==0.26.0', 'numba==0.68.1', 'pillow==13.0.0'))
if modal.is_local(): image = image.add_local_dir(code, '/code', ignore=['**/__pycache__', 'pages', '*.jpg', '*.png'])
app = modal.App('film-map'); vol = modal.Volume.from_name('film-atlas', create_if_missing=True)
@app.function(image=image, volumes={'/data': vol}, cpu=1.0, memory=3072, timeout=1500, max_containers=95, retries=1, serialized=True)
def piece(clip, a, b):
    import subprocess, os, time, glob; t = time.time(); os.makedirs('/tmp/out', exist_ok=True)
    r = subprocess.run(['python3', '/code/layers.py', 'map', '/tmp/out', '1', f'{clip}:{a}-{b}'], env={**os.environ, 'ATLAS_DATA': '/data'}, capture_output=True, text=True); p = f'/tmp/out/{clip}.{a:05d}.mp4'
    if r.returncode or not os.path.exists(p): raise RuntimeError((r.stdout + r.stderr)[-3000:])
    q = open(p, 'rb').read(); os.remove(p); return clip, a, q, round(time.time() - t)
@app.function(image=image, volumes={'/data': vol}, cpu=1.0, memory=3072, timeout=1500, max_containers=95, retries=1, serialized=True)
def over(clip, a, b, m):
    import subprocess, os, time; t = time.time(); os.makedirs('/tmp/m', exist_ok=True); k = f'/tmp/m/{clip}.{a:05d}.mp4'; o = f'/tmp/m/out{a}.mp4'; open(k, 'wb').write(m)
    r = subprocess.run(['python3', '/code/layers.py', 'top', '/tmp/m', clip, str(a), str(b), o, '1'], env={**os.environ, 'ATLAS_DATA': '/data'}, capture_output=True, text=True); os.remove(k)
    if r.returncode or not os.path.exists(o): raise RuntimeError((r.stdout + r.stderr)[-3000:])
    q = open(o, 'rb').read(); os.remove(o); return clip, a, q, round(time.time() - t)
def files(): return sorted({p for g in USE for p in glob.glob(f'{S}/{g}') if os.path.isfile(p)})
if __name__ == '__main__':
    t = time.time()
    if sys.argv[1] == 'data':
        there = {}; F = files()
        for e in vol.iterdir('/', recursive=True):
            if e.type == modal.volume.FileEntryType.FILE: there[e.path.lstrip('/')] = e.size, e.mtime
        Q = [p for p in F if there.get(os.path.relpath(p, S), (-1, 0))[0] != os.path.getsize(p) or os.path.getmtime(p) > there[os.path.relpath(p, S)][1] or '--all' in sys.argv]; print(len(F), 'files,', len(Q), 'to send,', round(sum(map(os.path.getsize, Q)) / 1e6), 'MB', flush=True)
        for i in range(0, len(Q), 60):
            with vol.batch_upload(force=True) as u: [u.put_file(p, '/' + os.path.relpath(p, S)) for p in Q[i:i + 60]]
            print(min(i + 60, len(Q)), round(time.time() - t), 's', flush=True)
    elif sys.argv[1] == 'test':
        with modal.enable_output(), app.run(): c, a, q, s = piece.remote(sys.argv[4], int(sys.argv[5]), int(sys.argv[5]) + N)
        open(sys.argv[3], 'wb').write(q); print(c, a, len(q), 'bytes', s, 's there;', round(time.time() - t), 's in all')
    elif sys.argv[1] == 'top':
        sys.path.insert(0, code); import film; from concurrent.futures import ThreadPoolExecutor; m, d = sys.argv[3:5]; os.makedirs(d + '/pieces', exist_ok=True); LEN = {}; Q = []; n = T = 0
        for c in sys.argv[5:]:
            c, _, r = c.partition(':'); L = LEN[c] = len(film.Film(c).date); a, b = map(int, r.split('-')) if r else (0, L); Q += [(c, k, min(L, k + N)) for k in range(a // N * N, min(b, L), N) if not os.path.exists(f'{d}/pieces/{c}.{k:05d}.mp4')]
        print(len(Q), 'pieces', flush=True)
        def go(q):
            try:
                b = open(f'{m}/{q[0]}.{q[1]:05d}.mp4', 'rb').read()
                for w in (420, 420, 1400):                             # (one that hangs on a slow machine is asked for again on another)
                    h = over.spawn(*q, b)
                    try: c, a, x, s = h.get(timeout=w); break
                    except (TimeoutError, modal.exception.TimeoutError):
                        print('asked for again', q, flush=True); h.cancel()
                        if w == 1400: raise
            except Exception as e: print('FAILED', q, str(e)[-600:], flush=True); return 0
            p = f'{d}/pieces/{c}.{a:05d}.mp4'; open(p + '.new', 'wb').write(x); os.rename(p + '.new', p); print(time.strftime('%H:%M:%S'), os.path.basename(p), s, 's', flush=True); return s
        with app.run(), ThreadPoolExecutor(64) as X: T = list(X.map(go, Q))
        for c, L in LEN.items():
            P = [f'{d}/pieces/{c}.{k:05d}.mp4' for k in range(0, L, N)]
            if not all(map(os.path.exists, P)): print('not whole', c, flush=True); continue
            if not os.environ.get('JOIN'): continue      # (the pieces stay as they are: a later change draws only its own again)
            open(f'{d}/{c}.txt', 'w').writelines(f"file '{p}'\n" for p in P); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{d}/{c}.txt', '-c', 'copy', '-movflags', '+faststart', f'{d}/{c}.mp4'], check=True); os.remove(f'{d}/{c}.txt'); [os.remove(p) for p in P]
        print('MODALDONE', sum(s > 0 for s in T), 'of', len(Q), round(time.time() - t), 's;', sum(T), 'core-seconds', flush=True)
    else:
        os.environ['MAPONLY'] = '1'; sys.path.insert(0, code); import film   # (the film's own length: the clip's plus its pauses)
        d = sys.argv[3]; os.makedirs(d, exist_ok=True); Q = []
        for c in sys.argv[4:]:
            c, _, r = c.partition(':'); L = len(film.Film(c).date); a, b = map(int, r.split('-')) if r else (0, L); Q += [(c, k, min(L, k + N)) for k in range(a // N * N, min(b, L), N) if not os.path.exists(f'{d}/{c}.{k:05d}.mp4')]
        print(len(Q), 'pieces', flush=True); n = T = 0
        with app.run():
            for r in piece.starmap(Q, order_outputs=False, return_exceptions=True):
                if isinstance(r, Exception): print('FAILED', str(r)[-600:], flush=True); continue
                c, a, q, s = r; p = f'{d}/{c}.{a:05d}.mp4'; n += 1; T += s
                if not os.path.exists(p): open(p + '.new', 'wb').write(q); os.rename(p + '.new', p)
                print(time.strftime('%H:%M:%S'), n, os.path.basename(p), s, 's', flush=True)
        print('MODALDONE', n, 'of', len(Q), round(time.time() - t), 's;', T, 'core-seconds', flush=True)
