p='/home/user/shetachim/work/video/design/journey/nameplan2.py'; t=open(p).read()
ind = lambda s, n: '\n'.join((' ' * n + l) if l.strip() else l for l in s.split('\n'))
old='''                            if len(gB) and both[tC:tC + int(gB[0])].sum() <= 30: t = (int(tC) + int(gB[0]), int(tC)); break
                        if t is None: continue'''
new='''                            if len(gB) and both[tC:tC + int(gB[0])].sum() <= 30: t = (int(tC) + int(gB[0]), int(tC)); break
                        if t is None: t = glide(i2, i, lo2, hi2)
                        if t is None: continue'''
old, new = ind(old, 4), ind(new, 4)
assert t.count(old)==1, 1; t=t.replace(old,new)
old='''    def off(i):'''
new='''    GL = 48   # (journey.html's GLIDE: a name's move takes 48 frames, eased)
    GLC = {}
    def glide(i2, i, lo2, hi2):
        """(when neither a hand-over off the picture nor a slide past at opposite edges will do, the camera going from the
        one's land to the other's with both on the picture: the name glides from the one spot to the other ('moves'), as
        the Tchum HaMoshav goes along with the camera; at the frame the glide is shortest on the picture, where all the
        way it stays clear of the other names and inside its land, and the same text and size at both ends)"""
        if VAR[SP[i][1]] != VAR[SP[i2][1]]: return None
        k_ = (i2, i, lo2, hi2)
        if k_ in GLC: return GLC[k_]
        (x0, y0), (x1, y1) = SP[i2][0], SP[i][0]; HW, UP, DN = boxof(*VAR[SP[i][1]])
        X0, Y0 = scr(x0, y0); X1, Y1 = scr(x1, y1); res = None; bestd = 1e18
        wo, wn = SP[i2][4], SP[i][4]
        for tG in range(lo2, min(hi2, NF - GL), 3):
            if not inc[tG] or not wo[tG] or not wn[min(NF - 1, tG + GL)]: continue
            d = math.hypot(X1[tG] - X0[tG], Y1[tG] - Y0[tG])
            if d >= bestd: continue
            g = np.arange(tG, tG + GL); u = np.clip((g - tG) / GL, 0, 1); u = u * u * (3 - 2 * u)
            mx, my = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
            dx, dy = mx - cam[g, 0], my - cam[g, 1]
            SXg = 960 + sz[g] * (COS[g] * dx - SIN[g] * dy); SYg = 540 + sz[g] * (SIN[g] * dx + COS[g] * dy)
            # (inside its land: the middle and the two ends of the name)
            land = GS[nev[tG]]; hw = HW / sz[g]
            if not (shapely.contains_xy(land, mx, my).all() and shapely.contains_xy(land, mx - hw, my).all() and shapely.contains_xy(land, mx + hw, my).all()): continue
            # (clear of the other names on the picture)
            if len(OBn):
                rows = OBn[(OBn[:, 0] >= tG - STEPF) & (OBn[:, 0] < tG + GL)]
                if len(rows):
                    fo = np.clip(rows[:, 0].astype(int), tG, tG + GL - 1) - tG
                    if ((SXg[fo] - HW - 7.5 < rows[:, 3]) & (SXg[fo] + HW + 7.5 > rows[:, 1]) & (SYg[fo] - UP - 7.5 < rows[:, 4]) & (SYg[fo] + DN + 7.5 > rows[:, 2])).any(): continue
            bestd = d; res = ('g', tG)
        GLC[k_] = res
        return res
    def off(i):'''
old, new = ind(old, 4), ind(new, 4)
assert t.count(old)==1, 2; t=t.replace(old,new)
old='''            chain.reverse(); ents = []
            for (f, e, i, v), t in chain:
                if ents and ents[-1][0] == i: ents[-1][2] = e; continue
                if ents: ents[-1][3] = t[0]
                ents.append([i, t[1] if t is not None else F0, e, None])
            # what it covers (where each spot is whole on the picture and its stretch is shown) and the boxes it takes
            COV = np.zeros(NF, bool); obr = []
            for i, a, e, t in ents:
                xy, vi, runs, anyon, whole = SP[i]; z = t if t is not None else F1
                for f, ee, ok, val in runs:
                    if ok and f < z and ee > a: COV[max(f, a):min(ee, z)] |= whole[max(f, a):min(ee, z)]
                HW, UP, DN = boxof(*VAR[vi]); X, Y = scr(xy[0], xy[1])
                for f in range(a, z, STEPF):
                    if COV[f]: obr.append((f, X[f] - HW, Y[f] - UP, X[f] + HW, Y[f] + DN))'''
new='''            chain.reverse(); ents = []   # each: [[spot, from], ...] (a glide to the next spot at its 'from'), its end
            for (f, e, i, v), t in chain:
                if ents and ents[-1]['segs'][-1][0] == i: ents[-1]['e'] = e; continue
                if t is not None and t[0] == 'g': ents[-1]['segs'].append([i, t[1]]); ents[-1]['e'] = e; continue
                if ents: ents[-1]['t'] = t[0]
                ents.append({'segs': [[i, t[1] if t is not None else F0]], 'e': e, 't': None})
            # what it covers (where each spot is whole on the picture and its stretch is shown) and the boxes it takes
            COV = np.zeros(NF, bool); obr = []
            for en in ents:
                z = en['t'] if en['t'] is not None else F1; en['show'] = SH = np.zeros(NF, bool)
                for k_, (i, a) in enumerate(en['segs']):
                    xy, vi, runs, anyon, whole = SP[i]; zz = en['segs'][k_ + 1][1] if k_ + 1 < len(en['segs']) else z
                    a0 = a + GL if k_ else a
                    if k_: SH[a:a0] = True; COV[a:a0] |= W8[a:a0] > 0   # (the glide: named all the way)
                    for f, ee, ok, val in runs:
                        if ok and f < zz and ee > a0: COV[max(f, a0):min(ee, zz)] |= whole[max(f, a0):min(ee, zz)]; SH[max(f, a0):min(ee, zz)] = True
                    HW, UP, DN = boxof(*VAR[vi]); X, Y = scr(xy[0], xy[1])
                    for f in range(a, zz, STEPF):
                        if COV[f]: obr.append((f, X[f] - HW, Y[f] - UP, X[f] + HW, Y[f] + DN))'''
assert t.count(old)==1, 3; t=t.replace(old,new)
old_start = "    for i, a, e, t in ents:\n        xy, vi = SP[i][0], SP[i][1]; text, size, ls = VAR[vi]; lo, la = ll(*xy)"
i0 = t.index(old_start); i1 = t.index("        ent_out.append(q)\n", i0) + len("        ent_out.append(q)\n")
new='''    for en in ents:
        i, a = en['segs'][0]; t_ = en['t']; xy, vi = SP[i][0], SP[i][1]; text, size, ls = VAR[vi]; lo, la = ll(*xy)
        sty = {} if (size, ls) in ((25, 10), (25, 3)) else {'size': size, 'ls': ls}
        # (the stretches chosen for it, each ending at a frame the date moves on, so the build finds that very frame)
        SH = en['show']; ed = np.flatnonzero(np.diff(np.r_[0, SH.astype(np.int8), 0])); spans = list(zip(ed[::2], ed[1::2]))
        wins = []
        for f, b_ in spans:
            while b_ < NF - 1 and not inc[b_]: b_ += 1
            wins.append([iso(f), iso(b_) if b_ < NF - 1 else iso(NF - 1)[:4] + '-12-31T23:59'])
        # (and as frames: a date inside a hold names the hold's first frame, so the build takes these, exact, when its
        #  frames are the same)
        sty['show'] = wins
        sty['showf'] = [[int(f), int(b_)] for f, b_ in spans]; sty['nf'] = int(NF)
        mv = [[iso(s), *[round(v_, 3) for v_ in ll(*SP[j][0])]] for j, s in en['segs'][1:]]
        q = [text, round(lo, 3), round(la, 3), iso(a) if a > 0 else iso(0)[:10] + 'T00:00', mv, iso(t_) if t_ is not None else None, sty, spec.get('hide', [])]
        print('   ', json.dumps(q, ensure_ascii=False), f'# {a / 60:.1f}-{(t_ if t_ is not None else F1) / 60:.1f}s')
        ent_out.append(q)
'''
t = t[:i0] + new + t[i1:]
open(p,'w').write(t)
print('patched')
