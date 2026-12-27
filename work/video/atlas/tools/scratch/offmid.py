# offmid.py PART LOOKS.pkl WAYS.npz [MIN]: the still views where a country's name stands far from the middle of what one sees of its land, worst first (seconds x how far, in shares of how far the land reaches from that middle)
import sys, subprocess, re, os
r = subprocess.run([sys.executable, os.path.dirname(os.path.abspath(__file__)) + '/views.py', *sys.argv[1:4], os.environ.get('SHARE', '.004')], capture_output=True, text=True).stdout; L = []
for l in r.split('\n'):
    m = re.match(r'(\S+) (-?\d+)-(-?\d+) (\d+)s \|(.*)', l)
    if not m: continue
    for q in m[5].split('|'):
        n = re.search(r'([^\d(!~]+?) (\d+)% \((-?\d+),(-?\d+)\) mid\((-?\d+),(-?\d+)\)', q)
        if n: x, y, a, b = map(int, n.groups()[2:]); w = (int(n[2]) / 100 * 1920 * 1080) ** .5; d = ((x - a) ** 2 + (y - b) ** 2) ** .5 / w; L.append((round(d, 2), int(m[4]), m[1], m[2], m[3], n[1].strip(), int(n[2]), (x, y), (a, b)))
for l in sorted(L, reverse=True):
    if l[0] >= float(sys.argv[4] if len(sys.argv) > 4 else .25): print(*l)
