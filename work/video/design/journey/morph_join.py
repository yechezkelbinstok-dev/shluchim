# The join of two clips on maps of different projections (frierdiker_rebbe on w1813, conic, into rr1930 on m1929, Mercator):
# the next clip opens on the same picture ('carry': the camera turned into its map at the same kilometres to the pixel, north up,
# the same names on their sides) and holds still there. Over its first SECONDS this blends the last frame of the clip before
# into it: each point of the picture glides from where the first map has that place to where the second has it (up to 40 px
# at the corners, a few px near the middle), as the one map's look gives way to the other's. The date, the same in both, stays
# put: no glide under it (a soft-edged box at the top left). Run in WORK/design, after both clips are built (out/X_clip.json)
# and rendered:
#   python3 -I PATH/morph_join.py PREV NEXT prev.mp4 next.mp4 out.mp4 [SECONDS]
# out.mp4 is the next clip, its first frames blended, encoded as the film's clips are (x264 slow, crf 22, faststart)
import sys, json, math, subprocess, numpy as np, cv2
from pyproj import Transformer

prev, nxt, pv, nv, outp = sys.argv[1:6]; secs = float(sys.argv[6]) if len(sys.argv) > 6 else 1.5
SW, SH, FPS = 1920, 1080, 60; N = int(round(secs * FPS))
FR = {s['name']: s for s in json.load(open('frames.json'))}

def canvas(name):
    S = FR[name]; F = Transformer.from_crs('EPSG:4326', S['proj'], always_xy=True); I = Transformer.from_crs(S['proj'], 'EPSG:4326', always_xy=True)
    xc, yc = F.transform(*S['center']); k = S['k'] / 1000; W, H = S['W'], S['H']
    def to(lo, la): x, y = F.transform(lo, la); return W / 2 + (x - xc) * k, H / 2 - (y - yc) * k
    def fro(x, y): return I.transform((x - W / 2) / k + xc, yc - (y - H / 2) / k)
    return to, fro

def s2px(cam, X, Y):                                   # the picture to the map (journey.html's W2S, backwards)
    cx, cy, s, r = cam[:4] if len(cam) > 3 else (*cam, 0.0); X = X - SW / 2; Y = Y - SH / 2; c, sn = math.cos(r), math.sin(r)
    return cx + (c * X + sn * Y) / s, cy + (-sn * X + c * Y) / s

def px2s(cam, x, y):
    cx, cy, s, r = cam[:4] if len(cam) > 3 else (*cam, 0.0); dx, dy = x - cx, y - cy; c, sn = math.cos(r) * s, math.sin(r) * s
    return c * dx - sn * dy + SW / 2, sn * dx + c * dy + SH / 2

PA, PB = json.load(open(f'out/{prev}_clip.json')), json.load(open(f'out/{nxt}_clip.json'))
toA, _ = canvas(PA['canvas']); _, froB = canvas(PB['canvas']); camA = PA['frames']['cam'][-1]
gx, gy = np.meshgrid(np.linspace(0, SW - 1, 241), np.linspace(0, SH - 1, 136))
# (no glide under the date: the field eases to nothing over 140 px into a box round it, top left)
X, Y = np.meshgrid(np.arange(SW, dtype=np.float32), np.arange(SH, dtype=np.float32))
m = np.clip(np.maximum((X - 620) / 140, (Y - 170) / 140), 0, 1); m = (m * m * (3 - 2 * m)).astype(np.float32)

# (each name glides whole with the spot it stands for, its dot or a country's point: a name's letters stand a set number of px from
#  its dot on both maps, and bent with the map round them they stood doubled halfway through, Pskov, Memel, Dvinsk at the Riga
#  join. out/NEXT_joinboxes.json, from joinboxes.js: the names on the next clip's first frame, their spots and letter boxes)
try: BOXES = json.load(open(f'out/{nxt}_joinboxes.json'))
except FileNotFoundError: BOXES = []; print(f'(no out/{nxt}_joinboxes.json: CLIP={nxt} node joinboxes.js; names bend with the map)')

def field(camB):
    """where each pixel of the next clip's picture has its place on the clip before's picture, as an offset (px)"""
    bx, by = s2px(camB, gx, gy); lo, la = froB(bx, by); ax, ay = toA(np.asarray(lo), np.asarray(la)); sx, sy = px2s(camA, ax, ay)
    dx = cv2.resize((sx - gx).astype(np.float32), (SW, SH), interpolation=cv2.INTER_LINEAR)
    dy = cv2.resize((sy - gy).astype(np.float32), (SW, SH), interpolation=cv2.INTER_LINEAR)
    for q in BOXES:
        x0, y0, x1, y1 = q['bx']; cx_, cy_ = int(np.clip(round(q['x']), 0, SW - 1)), int(np.clip(round(q['y']), 0, SH - 1))
        w = np.clip(1 - np.maximum(np.maximum(x0 - 4 - X, X - x1 - 4), np.maximum(y0 - 4 - Y, Y - y1 - 4)) / 10, 0, 1); w = w * w * (3 - 2 * w)
        dx, dy = dx * (1 - w) + dx[cy_, cx_] * w, dy * (1 - w) + dy[cy_, cx_] * w
    return dx * m, dy * m

# (decoded and encoded with swscale's exact rounding and the renders' own colour space, BT.601, TV range, tagged so: with the
#  defaults every frame came back 2 levels darker, and the cut from the clip before showed, Dec 16)
FL = 'accurate_rnd+full_chroma_int+bitexact'
def decoder(path, extra=()):
    return subprocess.Popen(['ffmpeg', '-v', 'error', *extra, '-i', path, '-sws_flags', FL, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
def frame(p_):
    b = p_.stdout.read(SW * SH * 3); return np.frombuffer(b, np.uint8).reshape(SH, SW, 3) if len(b) == SW * SH * 3 else None
pa = decoder(pv, ('-sseof', '-0.5')); A = None
while (q := frame(pa)) is not None: A = q
pa.wait(); A = A.astype(np.float32)
dec = decoder(nv); enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{SW}x{SH}', '-r', str(FPS), '-i', '-',
    '-sws_flags', FL, '-vf', 'scale=out_color_matrix=bt601:out_range=tv', '-colorspace', 'bt470bg', '-color_range', 'tv', '-color_primaries', 'bt470bg',
    '-color_trc', 'smpte170m', '-c:v', 'libx264', '-preset', 'slow', '-crf', '22', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', outp], stdin=subprocess.PIPE)
f, worst, fd = 0, 0.0, None
while (B := frame(dec)) is not None:
    if f < N:
        camB = PB['frames']['cam'][f]
        if fd is None or camB != PB['frames']['cam'][f - 1]: fd = field(camB); worst = max(worst, float(np.hypot(*fd).max()))
        u = f / (N - 1); s = u * u * (3 - 2 * u); dx, dy = fd
        Aw = cv2.remap(A, X + s * dx, Y + s * dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        Bw = cv2.remap(B.astype(np.float32), X - (1 - s) * dx, Y - (1 - s) * dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        B = np.clip((1 - s) * Aw + s * Bw + 0.5, 0, 255).astype(np.uint8)
    enc.stdin.write(B.tobytes()); f += 1
enc.stdin.close(); enc.wait(); dec.wait()
print(f'{outp}: {f} frames, the first {N} blended from {prev}; the most a point glides: {worst:.1f} px')
