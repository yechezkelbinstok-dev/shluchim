# a planned glide replaced by a hand-over at the frame its old spot has left the picture: the name stays on the map until it is
# off the picture, and the next spot's name comes on from there (the owner, Dec 23: "goofy Russian empire jump")
import json, sys, numpy as np
c = sys.argv[1]; splits = [int(a) for a in sys.argv[2:]]          # frames: each glide (in order) becomes a hand-over there
J = '/home/user/shetachim/work/video/design/journey'
P = json.load(open(f'{J}/journeys/names/{c}.json'))
d = np.array(json.load(open(f'out/{c}_clip.json'))['frames']['date'], dtype=np.int64)
ds = lambda f: str(np.datetime64(int(d[f]), 'ms'))
out = []
for q in P:
    if not q[4]: out.append(q); continue
    name, lon, lat, frm, moves, until, st = q[:7]; extra = q[7:]
    pts = [(lon, lat)] + [(m[1], m[2]) for m in moves]; fs = splits[:len(moves)]; splits = splits[len(moves):]
    wins = st['showf']; bounds = [None] + fs + [None]
    for k, (lo, la) in enumerate(pts):
        a, b = bounds[k], bounds[k + 1]
        w = [[max(x, a if a is not None else x), min(y, b if b is not None else y)] for x, y in wins]
        w = [[x, y] for x, y in w if y > x]
        st2 = dict(st, showf=w, show=[[ds(x), ds(min(y, len(d) - 1))] for x, y in w])
        out.append([name, lo, la, frm if a is None else ds(a), [], until if b is None else ds(b), st2] + extra)
        print(name.replace('\n', ' '), lo, la, out[-1][3], out[-1][5], w)
assert not splits
json.dump(out, open(f'{J}/journeys/names/{c}.json', 'w'), indent=1, ensure_ascii=False)
