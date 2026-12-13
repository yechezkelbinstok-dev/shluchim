# The war clips' zones (zones1939.py, zones1940.py) carried on past the fighting, to the border changes of dated_borders.py
# (the same days): out/zonesNNNN.bin -> out/zonesNNNN_d.bin and .json, which the clips use. Same format; new states for ground
# annexed on some day, so journey.html can let the occupier's colour and hatching go there that day (the clip's 'fade_out'),
# while the piece of the map takes its new holder's colour and the border lines change.
#   python3 -I zones_dated.py 1939 | 1940     (in WORK/design, after zones1939.py / zones1940.py)
# 1939 (states: 0 Poland, 1 Germany, 2 Soviet Union, 255 outside; new: 3 German ground annexed to the Reich 26 Oct, 4 Soviet
# ground handed to Lithuania 28 Oct, 5 Soviet ground annexed 2 Nov (Western Belarus; the rest, Western Ukraine, keeps 2 and goes
# 1 Nov), 6 German ground given to Slovakia 21 Nov). First the ground the occupiers swapped after the fighting, so that by
# then each holds exactly what the month map of 31 Oct 1939 gives it:
#   the Lublin region between the Vistula and the Bug: the Soviets' by the trace, given up for Lithuania by the treaty of
#   28 Sep. The order to pull back came on 2 Oct; the Germans were in Zamosc again on 8 Oct and in Chelm on the 8th-9th, the
#   last Soviet units gone 8-9 Oct (przewodnicyzamosc.pl, zamosconline.pl). Drawn: from 4 Oct at its west edge to midday on
#   9 Oct at the Bug, at an even pace.
#   Suwalki: Soviet from 21 Sep, German from 6 Oct (handed over formally on the 12th; dwutygodniksuwalski.pl). Drawn: 6-9 Oct,
#   from the East Prussian side.
#   the trace's German slivers on the Soviet side of the agreed line go with the Soviet ground next to them.
# 1940 (states: 0 France, 1 Germany, 2 Vichy France, 255 outside; new: 3 German ground in Alsace and Moselle, annexed 2 Aug,
# 4 Eupen-Malmedy, Belgian until the attack and annexed 18 May). (Not drawn: the Italians' zone, Menton and thin strips in the
# Alps, about 800 km2: the trace has none of it, and there is no shape of it to hand.)
import os, sys, json, datetime, numpy as np, cv2, scipy.ndimage as nd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyproj import Transformer
from shapely.geometry import shape
from shapely.ops import unary_union
YEAR = sys.argv[1]
def topo(path, obj):
    T = json.load(open(path)); sc, tr = T['transform']['scale'], T['transform']['translate']; arcs = []
    for a in T['arcs']:
        x = y = 0; pts = []
        for dx, dy in a: x += dx; y += dy; pts.append((x * sc[0] + tr[0], y * sc[1] + tr[1]))
        arcs.append(pts)
    def ring(ix):
        out = []
        for i in ix: p = arcs[i] if i >= 0 else arcs[~i][::-1]; out += p if not out else p[1:]
        return out
    feats = []
    for gm in T['objects'][obj]['geometries']:
        t = gm.get('type')
        if t == 'Polygon': g = {'type': 'Polygon', 'coordinates': [ring(r) for r in gm['arcs']]}
        elif t == 'MultiPolygon': g = {'type': 'MultiPolygon', 'coordinates': [[ring(r) for r in p] for p in gm['arcs']]}
        else: continue
        feats.append((gm.get('properties', {}), shape(g).buffer(0)))
    return feats
STAN = topo('../film/ww2_borders.topojson', 'borders')
CAN = {'Nazi Germany': 'Germany', 'Union of Soviet Socialist Republics': 'Soviet Union'}
held = lambda owner, month: unary_union([g for p, g in STAN if p['date'] == month and CAN.get(p['name'], p['name']) == owner])
name = 'zones' + YEAR
buf = open(f'out/{name}.bin', 'rb').read(); W, H, R1000, LAST = np.frombuffer(buf, np.int32, 4); N = W * H; o = 16
s0 = np.frombuffer(buf, np.uint8, N, o).copy(); o += N
et = np.frombuffer(buf, np.uint16, 3 * N, o).reshape(3, N).copy(); o += 6 * N
es = np.frombuffer(buf, np.uint8, 3 * N, o).reshape(3, N).copy()
meta = json.load(open(f'out/{name}.json')); R = R1000 / 1000; t0 = datetime.date.fromisoformat(meta['day0'])
day = lambda d: (datetime.date.fromisoformat(d) - t0).days
S = {s['name']: s for s in json.load(open('frames.json'))}['w1939pl' if YEAR == '1939' else 'w1940fr']
T = Transformer.from_crs('EPSG:4326', S['proj'], always_xy=True); xc, yc = T.transform(*S['center']); k = S['k'] / 1000
PY = -meta.get('off', [0, 0])[1]
def px(lo, la): x, y = T.transform(np.asarray(lo), np.asarray(la)); return np.stack([(S['W'] / 2 + (x - xc) * k) * R, (S['H'] / 2 - (y - yc) * k + PY) * R], -1)
def raster(g):
    m = np.zeros((H, W), np.uint8)
    for q in getattr(g, 'geoms', [g]):
        if q.geom_type != 'Polygon' or q.is_empty: continue
        cv2.fillPoly(m, [np.round(px(*np.array(q.exterior.coords).T)).astype(np.int32)], 1)
        for h in q.interiors: cv2.fillPoly(m, [np.round(px(*np.array(h.coords).T)).astype(np.int32)], 0)
    return m.astype(bool)
FILM = json.load(open('../film/ww2_zone_borders.json'))
def rasterf(names, set_):
    m = np.zeros((H, W), np.uint8)
    for f in FILM['sets'][set_]['f']:
        if f['n'] not in names: continue
        for p in f['r']:
            cv2.fillPoly(m, [np.round(px(*np.array(p[0]).T)).astype(np.int32)], 1)
            for h in p[1:]: cv2.fillPoly(m, [np.round(px(*np.array(h).T)).astype(np.int32)], 0)
    return m.astype(bool)
km = 1 / (S['k'] * R)
def final():                                                # who holds each pixel once every change is in
    st = s0.copy()
    for j in range(3): m_ = es[j] != 255; st[m_] = es[j][m_]
    return st
def last_change_to(v):                                     # the time each pixel last became v (0 if never)
    t = np.zeros(N, np.uint16)
    for j in range(3): m_ = (es[j] == v); t[m_] = et[j][m_]
    return t
def add(mask, times, v):
    """one more change for each pixel of mask: to v at times (days); a pixel whose three changes are used has its last one
    replaced"""
    idx = np.flatnonzero(mask.reshape(-1)); used = (es[:, idx] != 255).sum(0); full = used >= 3
    if full.any(): print('   ', int(full.sum()), 'pixels had all three changes: the last replaced')
    j = np.minimum(used, 2); tt = np.maximum(1, np.round(np.asarray(times).reshape(-1)[idx] * 100)).astype(np.uint16)
    et[j, idx] = tt; es[j, idx] = v
def sweep(area, start, t_a, t_b):
    """times from t_a where area meets start to t_b at its far side, at an even pace"""
    # (the far side: the edge of area away from start. Measured to any edge, the ground along start was as near its far side as
    # its near one, so it all came out at the halfway time and turned in one frame: Eupen-Malmedy, the owner, Dec 13)
    dA = nd.distance_transform_edt(~start); dB = nd.distance_transform_edt(area | start)
    return t_a + (t_b - t_a) * dA / np.maximum(dA + dB, 1e-3)
def relabel(region, a, b):                                  # state a becomes b in region, at every step
    r = region.reshape(-1); s0[r & (s0 == a)] = b
    for j in range(3): m_ = r & (es[j] == a); es[j][m_] = b
kmr = km * np.cos(np.radians(52 if YEAR == '1939' else 47))
if YEAR == '1939':
    POL = rasterf(['Poland'], 'S1939-09')
    # Western Ukraine as in dated_borders.py: today's Ukraine, and what is Poland or Lithuania today south of 51.5 N (Przemysl,
    # Sanok); Western Belarus the rest
    from shapely.geometry import box
    _WA = topo('../film/world_all.json', 'areas')
    UKR = unary_union([g for p, g in _WA if p.get('country') == 'UKR'] + [box(-180, -90, 180, 51.5)]).difference(unary_union([g for p, g in _WA if p.get('country') == 'BLR']))
    reg = {'DE': raster(held('Germany', '1939-10-31')), 'GG': raster(held('General Government', '1939-10-31')), 'LT': raster(held('Lithuania', '1939-10-31')),
           'SUS': raster(held('Soviet Union', '1939-10-31').intersection(UKR)), 'SUN': raster(held('Soviet Union', '1939-10-31').difference(UKR))}
    reg['SK'] = raster(held('General Government', '1939-10-31').intersection(held('Slovakia', '1939-11-30')))
    # every pixel of Poland in one region (the strip where our Poland and the month map's miss each other: the nearest)
    lab = np.zeros((H, W), np.uint8); names = ['DE', 'GG', 'LT', 'SUS', 'SUN', 'SK']
    for i, n in enumerate(names, 1): lab[reg[n]] = i
    _, (iy, ix) = nd.distance_transform_edt(lab == 0, return_indices=True); lab = np.where(lab == 0, lab[iy, ix], lab)
    for i, n in enumerate(names, 1): reg[n] = (lab == i) & POL
    for n in names: print(f'{n}: {round(reg[n].sum() * kmr * kmr)} km2')
    st = final().reshape(H, W)
    print('Polish at the end:', round(((st == 0) & POL).sum() * kmr * kmr), 'km2')
    GERMAN = reg['DE'] | reg['GG'] | reg['SK']; SOVIET = reg['LT'] | reg['SUS'] | reg['SUN']
    # the Lublin region (and any Soviet ground left on the German side of the line but Suwalki)
    sov = POL & (st == 2) & (reg['GG'] | reg['SK']); print('Soviet ground to hand back, Lublin region:', round(sov.sum() * kmr * kmr), 'km2')
    add(sov, sweep(sov, POL & (st == 1) & GERMAN, day('1939-10-04'), day('1939-10-09') + 0.5), 1)
    suw = POL & (st == 2) & reg['DE']; print('Soviet ground to hand back, Suwalki:', round(suw.sum() * kmr * kmr), 'km2')
    if suw.any(): add(suw, sweep(suw, ~POL & ~SOVIET & (rasterf(['Germany', 'Nazi Germany'], 'S1939-09') | (POL & (st == 1) & GERMAN)), day('1939-10-06'), day('1939-10-09')), 1)
    # German slivers on the Soviet side: with the Soviet ground next to them (or a little after the Germans took them)
    ger = POL & (st == 1) & SOVIET; tS = last_change_to(2).reshape(H, W).astype(np.float32) / 100; tG = last_change_to(1).reshape(H, W).astype(np.float32) / 100
    if ger.any():
        lb, n_ = nd.label(ger); print('German slivers on the Soviet side:', n_, 'pieces,', round(ger.sum() * kmr * kmr), 'km2')
        _, (jy, jx) = nd.distance_transform_edt(~(POL & (st == 2) & SOVIET), return_indices=True)
        add(ger, np.maximum(tS[jy, jx], tG + 0.3), 2)
    st = final().reshape(H, W)
    bad = POL & ((GERMAN & (st != 1)) | (SOVIET & (st != 2))); print('left not as the month map has it:', round(bad.sum() * kmr * kmr), 'km2')
    relabel(reg['DE'], 1, 3); relabel(reg['SK'], 1, 6); relabel(reg['LT'], 2, 4); relabel(reg['SUN'], 2, 5)
    about = ('out/zones1939_d.bin: as zones1939.bin, carried on to the border changes (zones_dated.py): states 0 Poland, 1 Germany '
             '(the General Government), 2 Soviet Union (Western Ukraine, annexed 1 Nov), 3 Germany (annexed 26 Oct), 4 Soviet ground '
             'given to Lithuania 28 Oct, 5 Soviet Union (Western Belarus, annexed 2 Nov), 6 Germany (given to Slovakia 21 Nov), 255 outside')
else:
    FRA = rasterf(['France'], 'S1940-06')
    AM = raster(held('France', '1940-06-30').intersection(held('Germany', '1940-07-31'))) & FRA
    print('Alsace-Moselle', round(AM.sum() * kmr * kmr), 'km2'); relabel(AM, 1, 3)
    # Eupen-Malmedy: Germany's in the map of 31 May 1940 (so in zones1940.py Germany itself); Belgian until the attack, taken
    # on its first morning (10 May, from 4 to 10), annexed 18 May
    EM = raster(held('Belgium', '1940-04-30').intersection(held('Germany', '1940-05-31')))
    GER = rasterf(['Germany', 'Nazi Germany'], 'S1940-06') & ~EM
    print('Eupen-Malmedy', round(EM.sum() * kmr * kmr), 'km2'); e = EM.reshape(-1)
    s0[e] = 0; et[:, e] = 0; es[:, e] = 255; tt = sweep(EM, GER, day('1940-05-10') + 4 / 24, day('1940-05-10') + 10 / 24)
    add(EM, tt, 4)
    about = ('out/zones1940_d.bin: as zones1940.bin, carried on to the border changes (zones_dated.py): states 0 France, 1 Germany, '
             '2 Vichy France, 3 Germany (Alsace and Moselle, annexed 2 Aug 1940), 4 Germany (Eupen-Malmedy, annexed 18 May 1940), 255 outside')
LAST2 = max(int(LAST), int(np.ceil(et.max() / 100)) + 1)
with open(f'out/{name}_d.bin', 'wb') as fo:
    fo.write(np.array([W, H, R1000, LAST2], np.int32).tobytes()); fo.write(s0.tobytes()); fo.write(et.tobytes()); fo.write(es.tobytes())
json.dump(dict(meta, about=about), open(f'out/{name}_d.json', 'w'))
print('written', f'out/{name}_d.bin', 'last day', LAST2)
