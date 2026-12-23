# Render clips on fly.io performance machines (the owner's account; Dec 23). Run in WORK/design, after the clips are built.
#   python3 PATH/fly_render.py run M NW OUTDIR CLIP [CLIP ...]
# makes M machines (performance-16x, 32 GB, region iad) on the app named in ~/.fly/app_name (made once, with shared IPs),
# for each clip ships the files its page needs (PUT /bundle), splits its frames into M ranges, renders them (NW workers a
# machine, render_range.js), fetches the parts and joins them into OUTDIR/CLIP_raw.mp4; destroys the machines at the end,
# whatever happens. The API token is read from ~/.fly/token and the machines' key from ~/.fly/render_key, both outside the
# repo: NEVER put either in the repo or print them. Each machine also stops itself when idle 20 min or after 4 hours.
import base64, glob, json, os, secrets, subprocess, sys, tarfile, threading, time, urllib.error, urllib.request

HOME = os.path.expanduser('~/.fly'); HERE = os.path.dirname(os.path.abspath(__file__))
TOKEN = open(f'{HOME}/token').read().strip()
KF = f'{HOME}/render_key'
if not os.path.exists(KF):
    with open(os.open(KF, os.O_WRONLY | os.O_CREAT, 0o600), 'w') as f: f.write(secrets.token_hex(24))
RKEY = open(KF).read().strip()
AF = f'{HOME}/app_name'
APP = open(AF).read().strip() if os.path.exists(AF) else None
API = 'https://api.machines.dev/v1'
IMAGE = 'mcr.microsoft.com/playwright:v1.63.0-noble'
UA = 'shetachim-map-build/1.0'


def call(method, url, body=None, headers=None, timeout=120, raw=False):
    h = {'Authorization': TOKEN, 'User-Agent': UA, **(headers or {})}
    data = None
    if body is not None and not raw:
        data = json.dumps(body).encode(); h['Content-Type'] = 'application/json'
    elif raw:
        data = body
    req = urllib.request.Request(url, data=data, method=method, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            t = r.read(); return r.status, (json.loads(t) if t[:1] in (b'{', b'[') else t)
    except urllib.error.HTTPError as e:
        t = e.read(); return e.code, t[:500]


def gql(q, v):
    s, r = call('POST', 'https://api.fly.io/graphql', {'query': q, 'variables': v}); return r


def ensure_app():
    global APP
    if APP is None:
        APP = 'shetachim-render-' + secrets.token_hex(3)
        with open(AF, 'w') as f: f.write(APP)
    s, r = call('GET', f'{API}/apps/{APP}')
    if s == 404:
        s, r = call('POST', f'{API}/apps', {'app_name': APP, 'org_slug': 'personal'}); print('app', APP, s, r if s >= 300 else '')
        if s >= 300: sys.exit('could not make the app')
    r = gql('query($a:String!){app(name:$a){ipAddresses{nodes{address type}}}}', {'a': APP})
    have = {n['type'] for n in r['data']['app']['ipAddresses']['nodes']}
    for t in ('shared_v4', 'v6'):
        if t not in have:
            r2 = gql('mutation($i:AllocateIPAddressInput!){allocateIpAddress(input:$i){ipAddress{address type}}}', {'i': {'appId': APP, 'type': t}})
            print('ip', t, 'ok' if not r2.get('errors') else r2['errors'])


def machine_config():
    files = [{'guest_path': f'/app/{n}', 'raw_value': base64.b64encode(open(f'{HERE}/{n}', 'rb').read()).decode()}
             for n in ('boot.sh', 'server.py', 'render_range.js')]
    return {'image': IMAGE, 'guest': {'cpu_kind': 'performance', 'cpus': 16, 'memory_mb': 32768},
            'env': {'RENDER_KEY': RKEY}, 'files': files, 'init': {'entrypoint': ['bash', '/app/boot.sh']},
            'restart': {'policy': 'no'},
            'services': [{'protocol': 'tcp', 'internal_port': 8080, 'autostop': 'off', 'autostart': False,
                          'ports': [{'port': 443, 'handlers': ['tls', 'http']}, {'port': 80, 'handlers': ['http']}]}]}


def up(m):
    ids = []
    for i in range(m):
        s, r = call('POST', f'{API}/apps/{APP}/machines', {'name': f'render{i}', 'region': 'iad', 'config': machine_config()})
        if s >= 300:
            print('machine', i, s, r); break
        ids.append(r['id']); print('machine', r['id'], r.get('state'))
    return ids


def down(ids):
    for mid in ids:
        s, r = call('DELETE', f'{API}/apps/{APP}/machines/{mid}?force=true'); print('destroyed', mid, s)


def mreq(mid, method, path, body=None, timeout=600, out=None):
    h = {'X-Key': RKEY, 'fly-force-instance-id': mid, 'User-Agent': UA}
    url = f'https://{APP}.fly.dev{path}'
    for k in range(6):
        try:
            req = urllib.request.Request(url, data=body, method=method, headers=h)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                if out:
                    with open(out + '.part', 'wb') as f:
                        while (c := r.read(1 << 20)): f.write(c)
                    os.replace(out + '.part', out); return r.status, None
                t = r.read(); return r.status, (json.loads(t) if t[:1] == b'{' else t)
        except urllib.error.HTTPError as e:
            if e.code in (403, 404, 409): return e.code, e.read()[:300]
            err = e
        except Exception as e:
            err = e
        time.sleep(10 * (k + 1))
    raise RuntimeError(f'{mid} {method} {path}: {err}')


def ready(mid, limit=900):
    t0 = time.time()
    while time.time() - t0 < limit:
        try:
            s, r = mreq(mid, 'GET', '/status', timeout=20)
            if s == 200: return True
        except Exception:
            pass
        time.sleep(15)
    return False


def bundle(clip):
    C = json.load(open(f'out/{clip}_clip.json'))
    cvs = [C['canvas']] + [L.get('canvas') for L in C.get('layers', []) if L.get('canvas')]
    fs = ['journey.html', f'out/{clip}_clip.json'] + glob.glob('fonts/plex/*')
    for cv in cvs: fs += [f'out/{cv}.json'] + glob.glob(f'out/{cv}_*.png')
    fs = sorted(set(f for f in fs if os.path.exists(f)))
    p = f'/tmp/bundle_{clip}.tgz'
    with tarfile.open(p, 'w:gz') as t:
        for f in fs: t.add(f, arcname='design/' + f)
    return p, len(C['frames']['date'])


def render(ids, clip, nw, outdir):
    p, nf = bundle(clip); data = open(p, 'rb').read(); m = len(ids)
    rng = [(nf * i // m, nf * (i + 1) // m) for i in range(m)]
    print(clip, nf, 'frames', len(data) // 1000000, 'MB bundle', rng, flush=True)
    def go(mid, a, b):
        s, r = mreq(mid, 'PUT', '/bundle', data, timeout=900); assert s == 200, (mid, s, r)
        s, r = mreq(mid, 'POST', f'/render?clip={clip}&a={a}&b={b}&nw={nw}'); assert s == 202, (mid, s, r)
    th = [threading.Thread(target=go, args=(mid, a, b)) for mid, (a, b) in zip(ids, rng)]
    [t.start() for t in th]; [t.join() for t in th]
    t0 = time.time(); left = set(ids)
    while left:
        time.sleep(30)
        for mid in sorted(left):
            s, r = mreq(mid, 'GET', '/status', timeout=60)
            if s != 200: continue
            last = [l for l in r['log'].splitlines() if l.strip()][-1:] if r['log'] else []
            if not r['running']:
                if r['code'] != 0: raise RuntimeError(f'{mid} failed: {r["log"][-800:]}')
                left.discard(mid)
            print(f'  {int(time.time() - t0)} s {mid}', 'done' if not r['running'] else last, flush=True)
    parts = []
    for mid, (a, b) in zip(ids, rng):
        f = f'{outdir}/{clip}_{a}_{b}.mp4'; mreq(mid, 'GET', '/result', timeout=1800, out=f); parts.append(f)
    with open(f'{outdir}/{clip}_parts.txt', 'w') as f: f.write(''.join(f"file '{q}'\n" for q in parts))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{outdir}/{clip}_parts.txt', '-c', 'copy',
                    '-movflags', '+faststart', f'{outdir}/{clip}_raw.mp4'], check=True)
    print(clip, 'joined', f'{outdir}/{clip}_raw.mp4', int(time.time() - t0), 's', flush=True)


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'run':
        m, nw, outdir, clips = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5:]
        ensure_app(); ids = up(m)
        try:
            if not ids: sys.exit('no machines')
            ok = [mid for mid in ids if ready(mid)]; print('ready', ok, flush=True)
            if not ok: sys.exit('no machine came up')
            for c in clips: render(ok, c, nw, outdir)
        finally:
            down(ids)
    elif cmd == 'down':   # destroy every machine of the app (a clean-up after a lost session)
        ensure_app(); s, r = call('GET', f'{API}/apps/{APP}/machines'); down([q['id'] for q in r] if s == 200 else [])
    elif cmd == 'list':
        s, r = call('GET', f'{API}/apps/{APP}/machines') if APP else (0, [])
        print([(q['id'], q['state'], q['config']['guest']) for q in r] if s == 200 else (s, r))
