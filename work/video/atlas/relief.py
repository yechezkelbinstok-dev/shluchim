# The mountains under Part 3's map (note 282): the land's shades from prep_relief.py's mosaics, on the map's own projection (north is up, so rows and columns are looked up apart).
# How strong: STRONG, by the level the picture is at (3 = the whole world, where the dots must stand out; 6 = a country; 13 = the streets of a city).
import os, json, math, numpy as np, cv2, numba as nb
from prep_world import E1, LON0, R
D = os.environ.get('ATLAS_DATA', '/tmp/claude-0/s/744041121381/scratchpad') + '/atlas/world_shade'
STRONG = ([2.9, 4.5, 6., 11., 13.], [.30, .45, .55, .55, .40]); TINT = .08
class Relief:
    def __init__(s): s.J = {int(k): v for k, v in json.load(open(f'{D}/shade.json')).items()}; s.M = {}; s.last = None
    def m(s, z, n):
        if (z, n) not in s.M: s.M[z, n] = np.load(f'{D}/{n}_{z}.npy', mmap_mode='r')
        return s.M[z, n]
    def level(s, z, lo, my, W, H):
        k = 2 ** z * 256; P = []
        for n, x0, y0, w, h in s.J[z]:
            px, py = (lo + 180) / 360 * k - x0 * 256 - .5, my * k - y0 * 256 - .5
            if n == 'w':                                               # (the whole world: round the 180th meridian it goes on from its other end)
                a, b = int(px[0]) - 3, int(px[-1]) + 5; c, d = max(0, int(py[0]) - 3), min(h, int(py[-1]) + 5); M = s.m(z, n)[c:d]; A = np.concatenate([M[:, a % w:] if a < 0 else M[:, a:min(b, w)], M[:, :max(0, b - w) if a >= 0 else b]], 1) if a < 0 or b > w else M[:, a:b]; v = None
            else:
                ex, ey = np.minimum(px, w - 1 - px), np.minimum(py, h - 1 - py)
                if ex.max() <= 0 or ey.max() <= 0: continue
                a, b, c, d = max(0, int(px[0]) - 3), min(w, max(8, int(px[-1]) + 5)), max(0, int(py[0]) - 3), min(h, max(8, int(py[-1]) + 5)); A = s.m(z, n)[c:d, a:b]; v = np.minimum(np.clip(ex / 90, 0, 1)[None], np.clip(ey / 90, 0, 1)[:, None]).astype(np.float32)
            g = np.broadcast_to(np.float32(px - a)[None], (H, W)), np.broadcast_to(np.float32(py - c)[:, None], (H, W)); im = cv2.remap(np.ascontiguousarray(A), np.ascontiguousarray(g[0]), np.ascontiguousarray(g[1]), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32) / 128
            if v is None or v.min() >= 1: return im
            P.append((im, v))
        r = s.level(z - 1, lo, my, W, H) if z - 1 in s.J else np.ones((H, W), np.float32)
        for im, v in P: r = r * (1 - v) + im * v
        return r
    def at(s, cx, cy, S, W, H):
        """how light each pixel of the land is (1 = flat)"""
        key = (round(cx, 3), round(cy, 3), round(S, 7), W, H)
        if s.last and s.last[0] == key: return s.last[1]
        lo = np.degrees((cx + (np.arange(W) + .5 - W / 2) / S) / R) + LON0; p = np.exp(-(cy + (np.arange(H) + .5 - H / 2) / S) / R); f = 2 * np.arctan(p) - np.pi / 2
        for _ in range(6): e = E1 * np.sin(f); f = 2 * np.arctan(p * ((1 + e) / (1 - e)) ** (E1 / 2)) - np.pi / 2
        f = np.clip(f, -1.48, 1.48); my = (1 - np.log(np.tan(f) + 1 / np.cos(f)) / math.pi) / 2; want = math.log2(2 * math.pi * R * S / 256) + .15; zs = sorted(s.J); z0 = min(max(math.floor(want), zs[0]), zs[-1]); z1 = min(z0 + 1, zs[-1]); u = min(1., max(0., want - z0))
        m = s.level(z0, lo, my, W, H) if u < .02 or z1 == z0 else s.level(z1, lo, my, W, H) if u > .98 else s.level(z0, lo, my, W, H) * np.float32(1 - u) + s.level(z1, lo, my, W, H) * np.float32(u)
        m = 1 + (m - 1) * np.float32(np.interp(want, *STRONG)); s.last = key, m; return m
@nb.njit(cache=True)
def lay(v, m, t):
    """the countries' colours (B, G, R, strength; in place), a little quieter, times the shades"""
    for y in range(v.shape[0]):
        for x in range(v.shape[1]):
            if v[y, x, 3] == 0: continue
            b, g, r = nb.float32(v[y, x, 0]), nb.float32(v[y, x, 1]), nb.float32(v[y, x, 2]); L = (nb.float32(.114) * b + nb.float32(.587) * g + nb.float32(.299) * r) * t; q = m[y, x]; u = nb.float32(1) - t; top = nb.float32(v[y, x, 3])
            v[y, x, 0] = np.uint8(min((b * u + L * nb.float32(.86)) * q, top)); v[y, x, 1] = np.uint8(min((g * u + L * nb.float32(.97)) * q, top)); v[y, x, 2] = np.uint8(min((r * u + L * nb.float32(1.03)) * q, top))
