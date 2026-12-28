# What the names of Parts 1 and 2 go by (names_plan.py plans them for a whole part at once; film.py draws them), and a clip's share of the plan.
import os, json, numpy as np, town_years as TY
A = os.path.dirname(os.path.abspath(__file__)); STEP, FADE, TURN = 6, 72, 24                                   # frames between looks; frames a name takes to come or to go; frames one name of a land takes to become the next
# The owner, Dec 24: "Are they really all towns that mattered to Lubavitch/Chassidim or very important Jewish towns at the time???" They were not: about sixty had come
# along with the base map. Gone over one by one (tools/towns_ved.py counts each in Vedaata's text, and Chabadpedia's pages of towns): OUT is off the film; ONLY (town_years.py) is there just for its own time, with the source for each.
OUT = set('''Maloyaroslavets Gzhatsk Kaluga Tula Voronezh Belgorod Bryansk Roslavl Tver Yaroslavl Cherkassy Memel Tilsit Stettin Breslau Dresden Mitau Reval Zaslav Lutzk Ostroh Kremenitz Chudnov
    Krichev Kobrin Nesvizh Bar Tulchin Rechitza Mozyr Amtchislav Borodino Leipzig'''.split()) | {'Novgorod', 'Reykjavik', 'St. John’s', 'Helsinki'} | {'Novgorod-Seversky', 'Velikiye Luki', 'Sergiev Posad'} | TY.NONE
HIDE = {'Otvotsk': '1935-07-01'}                                        # not on the map before he moves there
THERE = {'Cairo'}                                                                            # towns he only changed trains in: named while he is there all the same (on the way back from Eretz Yisroel, August 1929). NOT Gander and Shannon: the owner never asked for them (note 276)
FIRST = {'Lubavitch', 'Liadi', 'Horodok', 'Kopust', 'Bobruisk'}         # of the towns of the same size, these come before the others
YISROEL = set('Tzfas|Chevron|Tel Aviv|Meron|Teveria|Kever Rochel|Petach Tikva|Mikveh Yisroel|Yaffo|Rechovos|Motza|Migdal Eder|Bnei Brak|Lod|Chaifa|Akko|Shechem|Yericho|Aza|Be’er Sheva|Beis She’an|Rishon LeTzion|Beis Lechem'.split('|'))
SET = {(1, 'Liadi'): 7, (1, 'Riga'): 6, (1, 'Yekaterinoslav'): 5, (2, 'Riga'): 4, (2, 'Dvinsk'): 3, (2, 'Kever Rochel'): 5, (2, 'Motza'): 3}                                                                # (part, town): a side given by hand
FLIP = {(2, 'Riga'): (17781, 6)}                                          # (part, town): till this frame, while the town is out of the picture (he is in Otvotsk), its name is on that side: Riga as at the end of Part 1, with LATVIA on its right; later above the dotted way to Sweden
def clip(F):
    """a clip's share of the plan: F.P town -> [(from, to, side, look, comes slowly?, goes slowly?)] in the clip's own frames, F.PC the same for the countries, F.TS town -> [(frame, look)]"""
    import film; part = 1 if F.clip in film.PARTS[:6] else 2; p = json.load(open(f'{A}/names_plan/part{part}.json')); c = p['clips'].get(F.clip)
    assert c and c['n'] == len(F.date), f'{F.clip}: the names were planned for another timing: python3 names_plan.py {part}'
    o = c['from']; N = c['n']; F.P, F.PC, F.TS, F.lost = {}, {}, {}, []; at = {t[0]: i for i, t in enumerate(F.T)}
    for n, q in p['towns'].items():
        R = [(r[0] - o, r[1] - o, r[4] if len(r) > 4 else q['side'], None, bool(r[2]), bool(r[3])) for r in q['on'] if r[0] < o + N and r[1] > o]      # (a fifth: the side it has in that scene)
        if (part, n) in FLIP: g, e = FLIP[part, n]; R = [r for a, b, s, l, x, y in R for r in ([(a, b, s, l, x, y)] if a + o >= g else [(a, b, e, l, x, y)] if b + o <= g else [(a, g - o, e, l, x, False), (g - o, b, s, l, False, y)]) if r[0] < N and r[1] > 0]
        if not R: continue
        if n not in at: F.T.append((n, *q['at'], 'town', 9)); at[n] = len(F.T) - 1
        z = [(f - o, k) for f, k in q['size']]; F.TS[at[n]] = z; look = lambda f: [k for g, k in z if g <= max(f, z[0][0])][-1]; F.P[at[n]] = [(a, b, e, look(max(a, 0)) + '+' * bool(q['stop']), x, y) for a, b, e, _, x, y in R]
    for i, r in p['lands'].items():
        R = [(a - o, b - o, 0, 'land', x, y) for a, b, x, y in r['on'] if a < o + N and b > o]
        if R: assert F.N[int(i)][2] == r['name'], 'the list of countries has changed: plan the names again'; F.PC[int(i)] = R
def better(S, I, side, rounds, t0):
    """the sides gone over again: another side for a name that takes the place of others, kept if the names together stand better"""
    import time; rng = np.random.default_rng(1); up, sc = S.go(side); best = float(sc.sum()); n = len(I); T = np.nonzero((S.ns > 1) & (S.want < 0))[0]; full = np.array([float((S.w[i] * (S.on[i] & S.ok[i])).sum()) / 10 for i in range(n)]); k = 0; last = 0
    while k < rounds:
        k += 1; s2 = side.copy(); lost = np.maximum(0, full - sc); g = int(rng.choice(n, p=(lost + .5) / (lost + .5).sum()))
        if rng.random() < .45 and S.ns[g] > 1 and S.want[g] < 0: i = g
        else:                                                         # (one that stands near it, and was set down before it)
            c = [j for j in T if j != g and (S.on[j] & S.on[g] & (np.abs(S.X[j] - S.X[g]) < 330) & (np.abs(S.Y[j] - S.Y[g]) < 90))[::7].any()]
            if not c: continue
            i = int(rng.choice(c))
        s2[i] = rng.choice([e for e in range(S.ns[i]) if e != side[i]]); u2, c2 = S.go(s2); v = float(c2.sum()) - penalty(s2, sc=c2)
        if v > best - penalty(side, sc=sc) + 1e-6: side[:] = s2; up, sc = u2, c2; best = float(c2.sum()); last = k
        if k % 200 == 0: print(k, round(best, 1), 'last better', last, round(time.time() - t0), 's', flush=True)
    return up, sc
def penalty(side, sc): return float((np.abs(sc) * np.array([0, .03, .05, .06, .07, .08, .10, .11])[side] * .35).sum())
