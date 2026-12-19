# Redraw a built map's borders from its own country fills (out/NAME.json), for maps whose border set is not in film.json
# (the WW2 maps: their sets came from the Stanford month maps). Same rules as merge_borders.py: a line where two countries
# meet, not along a coast. Two names for one country in the set (Germany / Nazi Germany, Spain / Francoist Spain ...) count
# as one country, so no line is drawn between them (those made the small double lines in the Vistula lagoon by Königsberg).
#   python3 -I borders_from_fills.py w1939 w1940 ...      (run in the folder with frames.json and out/)
# (dated_borders.py uses border_lines() for the borders after each change of the war years)
import json, sys
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
SAME = {'Nazi Germany': 'Germany', 'Union of Soviet Socialist Republics': 'Soviet Union', 'Francoist Spain': 'Spain',
        'Estado Novo': 'Portugal', 'Kingdom of Norway': 'Norway', 'Kingdom of Iceland': 'Iceland', 'French Third Republic': 'France',
        'Swiss Confederation': 'Switzerland', 'Kingdom of Italy': 'Italy',
        # (the German-held rump of Poland, from 26 Oct 1939: no line between it and the Soviet-held east until the Soviets
        # annex that, 1-2 Nov; till then the zones draw the line the two occupiers agreed)
        'General Government': 'Poland'}
def border_lines(F, k, fills=None):
    """the border lines of a built map (out/NAME.json loaded as F) from its country fills (or the given ones, in the same form);
    k: map pixels per km"""
    W, H = F['W'], F['H']; fills = F['fills'] if fills is None else fills
    poly = lambda rings: Polygon(rings[0], rings[1:]).buffer(0)
    # a piece of a country's shape that lies mostly on water is left out (the set has 'Nazi Germany' pieces on the
    # IJsselmeer and in the Vistula lagoon, which would get a border all round)
    landA = unary_union([poly(p) for p in F['land'] if len(p[0]) >= 3]); landU = landA
    lakesU = unary_union([poly(p) for p in F.get('lakes', []) if len(p[0]) >= 3])
    if not lakesU.is_empty: landU = landA.difference(lakesU)
    groups = {}
    for fl in fills:
        for p in fl['p']:
            if len(p[0]) < 3: continue
            g = poly(p)
            if g.area > 0 and g.intersection(landU).area >= 0.5 * g.area: groups.setdefault(SAME.get(fl['n'], fl['n']), []).append(g)
    # only where two countries meet: each country's outline where another country lies against it (so not round a lake
    # or an old shore that one country's shape keeps, like the Zuiderzee in the Netherlands')
    G = {g: unary_union(v) for g, v in groups.items() if v}; tol = max(0.6, 0.5 * k)
    # a small piece wholly inside another country (the set's 'Nazi Germany' on the IJsselmeer, inside the Netherlands) is
    # taken as part of it: no ring of border round it
    GB = {}                                                    # (each country's outline widened by tol, made once)
    def wide(h):
        if h not in GB: GB[h] = G[h].buffer(tol)
        return GB[h]
    moved = []
    for g in list(G):
        keep = []
        for q in groups[g]:
            inside = None
            if q.area / k / k < 8000:
                for h in G:
                    if h == g or G[h] is None or not q.intersects(G[h].envelope.buffer(tol)): continue
                    if q.boundary.intersection(wide(h)).length >= 0.9 * q.boundary.length: inside = h; break
            if inside: moved.append((inside, q))
            else: keep.append(q)
        if len(keep) < len(groups[g]): G[g] = unary_union(keep) if keep else None
    for h, q in moved: G[h] = G[h].union(q) if G.get(h) is not None else q
    G = {g: v for g, v in G.items() if v is not None and not v.is_empty}
    # (polygons only: a union that left a stray line or point is a collection, which has no outline)
    G = {g: unary_union([q for q in getattr(v, 'geoms', [v]) if q.geom_type in ('Polygon', 'MultiPolygon')]) for g, v in G.items()}
    G = {g: v for g, v in G.items() if not v.is_empty}
    lines = unary_union([G[g].boundary.intersection(unary_union([G[h] for h in G if h != g]).buffer(tol)) for g in G])
    coast = landA.boundary                                                          # (lakes kept: a border may run through one)
    lines = lines.difference(coast.buffer(6.7 * k)).intersection(box(-50, -50, W + 50, H + 50))   # 6.7 km: as merge_borders' 0.06 deg
    out = []
    for l in getattr(lines, 'geoms', [lines]):
        if l.geom_type == 'LineString' and len(l.coords) >= 2: out.append([[round(x, 1), round(y, 1)] for x, y in l.coords])
        elif l.geom_type == 'MultiLineString': out += [[[round(x, 1), round(y, 1)] for x, y in g.coords] for g in l.geoms if len(g.coords) >= 2]
    return out
if __name__ == '__main__':
    SPECS = {s['name']: s for s in json.load(open('frames.json'))}
    for n in sys.argv[1:]:
        F = json.load(open(f'out/{n}.json')); out = border_lines(F, SPECS[n]['k'])        # k: map pixels per km
        print(n, len(F['borders']), '->', len(out), 'border lines')
        F['borders'] = out; json.dump(F, open(f'out/{n}.json', 'w'), separators=(',', ':'), ensure_ascii=False)
