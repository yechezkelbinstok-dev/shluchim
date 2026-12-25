# hyb.py K_TINT K_RELIEF OUTPREFIX FRAME...: stills of Part 3 with soft mountains under the country colours (a test; Part 3's own code is not touched)
import sys, json, math; A = '/home/user/shetachim/work/video/atlas'; H = '/tmp/claude-0/s/744041121381/scratchpad/hyb'; sys.path.insert(0, A)
import numpy as np, cv2, skia, part3, world as w
from prep_world import E1, LON0, R
KT, KR = map(float, sys.argv[1:3]); J = {int(k): v[0] for k, v in json.load(open(H + '/shade/shade.json')).items()}; M_ = {z: np.load(f'{H}/shade/{q[0]}_{z}.npy', mmap_mode='r') for z, q in J.items()}
def relief(cx, cy, sc, W, H_):
    X = cx + (np.arange(W) + .5 - W / 2) / sc; Y = cy + (np.arange(H_) + .5 - H_ / 2) / sc; lo = np.degrees(X / R) + LON0; lo = (lo + 180) % 360 - 180
    psi = -Y / R; f = 2 * np.arctan(np.exp(psi)) - np.pi / 2
    for _ in range(6): e = E1 * np.sin(f); f = 2 * np.arctan(np.exp(psi) * ((1 + e) / (1 - e)) ** (E1 / 2)) - np.pi / 2
    want = math.log2(2 * math.pi * R * sc / 256) + .15
    def one(z):
        n, x0, y0, wd, ht = J[z]; k = 2 ** z * 256; px = (lo + 180) / 360 * k - x0 * 256 - .5; py = (1 - np.log(np.tan(f) + 1 / np.cos(f)) / math.pi) / 2 * k - y0 * 256 - .5
        a, b, c, d = max(0, int(px.min()) - 3), min(wd, int(px.max()) + 4), max(0, int(py.min()) - 3), min(ht, int(py.max()) + 4); g = np.meshgrid(np.float32(px - a), np.float32(py - c)); return cv2.remap(np.asarray(M_[z][c:d, a:b]), *g, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32) / 128
    zs = sorted(J); z0 = max([z for z in zs if z <= want] or [zs[0]]); z1 = min([z for z in zs if z > want] or [z0]); u = min(1, max(0, (want - z0) / max(1, z1 - z0))); return one(z0) * (1 - u) + one(z1) * u
old = w.World.base
def base(s, cx, cy, sc, mix, W=1920, H=1080, up=1, l=None):
    f, M = old(s, cx, cy, sc, mix, W, H, up, l)
    if KR <= 0 or up != 1: return f, M
    l = s.lod(cx, cy, sc, W, H) if l is None else l; q = skia.Surface.MakeRaster(skia.ImageInfo.Make(W, H, skia.kAlpha_8_ColorType, skia.kPremul_AlphaType)); c = q.getCanvas(); c.clear(0); c.concat(M); c.drawPath(w.path(s.land[l]) if not isinstance(s.land[l], skia.Path) else s.land[l], skia.Paint(AntiAlias=True, Color=0xFF000000))
    for A_, p in s.lakes[l]:
        if A_ * sc * sc > 26: c.drawPath(w.path([p]), skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kDstOut, Color=0xFF000000))
    a = np.frombuffer(q.makeImageSnapshot().tobytes(), np.uint8).reshape(H, -1)[:, :W].astype(np.float32)[..., None] / 255
    m = relief(cx, cy, sc, W, H); m = 1 + (m - 1) * KR; v = f.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3].astype(np.float32) / 255
    g = v @ np.float32([.114, .587, .299]); t = v * (1 - KT) + g[..., None] * np.float32([.86, .97, 1.03]) * KT; o = t * m[..., None]; v = v * (1 - a) + o * a      # (the colour a little quieter, toward the ground's own, so that the shades show)
    z = np.dstack([np.clip(v * 255, 0, 255).astype(np.uint8), np.full((H, W), 255, np.uint8)]); c = f.getCanvas(); c.save(); c.resetMatrix(); c.drawImage(skia.Image.fromarray(np.ascontiguousarray(z), colorType=skia.kBGRA_8888_ColorType), 0, 0, skia.SamplingOptions(), skia.Paint(BlendMode=skia.BlendMode.kSrc)); c.restore()
    if s.states[l] and sc < 2: c.save(); c.concat(M); c.drawPath(w.lpath(s.states[l]), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, Color=skia.ColorSetARGB(95, 70, 62, 58), StrokeWidth=1.25 / sc, StrokeJoin=skia.Paint.kRound_Join)); c.restore()      # (the state lines over the shades)
    return f, M
w.World.base = base; P = part3.Part3()
for f in sys.argv[4:]: cv2.imwrite(f'{sys.argv[3]}{f}.png', np.ascontiguousarray(P.draw(int(f)).toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3]))
