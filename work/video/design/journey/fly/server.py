# The render server on a fly.io render machine (started by boot.sh). Every request must carry the header X-Key equal to the
# machine's RENDER_KEY (set when the machine is made; kept only on the machine and in the local orchestrator's key file).
#   PUT  /bundle                      a .tar.gz of the design folder's files a clip needs (unpacked to /work/design)
#   POST /render?clip=X&a=A&b=B&nw=N  renders frames A..B of clip X with N workers (render_range.js) to /out/X_A_B.mp4
#   GET  /status                      {"running": bool, "code": exit code or null, "out": file, "log": last lines}
#   GET  /result                      the finished file
import http.server, json, os, shutil, subprocess, tarfile, threading, time, urllib.parse

KEY = os.environ['RENDER_KEY']
WORK, OUT, APPD = os.environ.get('WORK_DIR', '/work'), os.environ.get('OUT_DIR', '/out'), os.environ.get('APP_DIR', '/app')
ST = {'proc': None, 'out': None, 'log': OUT + '/render.log', 'seen': time.time()}


class H(http.server.BaseHTTPRequestHandler):
    def ok(self):
        if self.headers.get('X-Key') == KEY:
            ST['seen'] = time.time(); return True
        self.send_response(403); self.end_headers(); return False

    def reply(self, code, obj):
        b = json.dumps(obj).encode()
        self.send_response(code); self.send_header('Content-Type', 'application/json'); self.send_header('Content-Length', str(len(b)))
        self.end_headers(); self.wfile.write(b)

    def running(self):
        return ST['proc'] is not None and ST['proc'].poll() is None

    def do_PUT(self):
        if not self.ok():
            return
        if self.running():
            return self.reply(409, {'error': 'busy'})
        n = int(self.headers['Content-Length'])
        os.makedirs(OUT, exist_ok=True)
        with open(OUT + '/bundle.tgz', 'wb') as f:
            while n > 0:
                c = self.rfile.read(min(n, 1 << 20))
                if not c:
                    break
                f.write(c); n -= len(c)
        shutil.rmtree(WORK, ignore_errors=True); os.makedirs(WORK)
        with tarfile.open(OUT + '/bundle.tgz') as t:
            t.extractall(WORK, filter='data')
        self.reply(200, {'ok': True})

    def do_POST(self):
        if not self.ok():
            return
        u = urllib.parse.urlparse(self.path); q = dict(urllib.parse.parse_qsl(u.query))
        if u.path != '/render':
            return self.reply(404, {})
        if self.running():
            return self.reply(409, {'error': 'busy'})
        os.makedirs(OUT, exist_ok=True)
        clip, a, b, nw = q['clip'], int(q['a']), int(q['b']), int(q.get('nw', 12))
        ST['out'] = f'{OUT}/{clip}_{a}_{b}.mp4'
        env = dict(os.environ, CLIP=clip, FA=str(a), FB=str(b))
        ST['proc'] = subprocess.Popen(['node', APPD + '/render_range.js', ST['out'], str(nw)], cwd=WORK + '/design', env=env,
                                      stdout=open(ST['log'], 'w'), stderr=subprocess.STDOUT)
        self.reply(202, {'out': ST['out']})

    def do_GET(self):
        if not self.ok():
            return
        u = urllib.parse.urlparse(self.path)
        if u.path == '/status':
            log = open(ST['log']).read()[-2000:] if os.path.exists(ST['log']) else ''
            p = ST['proc']
            return self.reply(200, {'running': self.running(), 'code': None if p is None else p.poll(), 'out': ST['out'], 'log': log})
        if u.path == '/result' and ST['out'] and os.path.exists(ST['out']) and not self.running():
            n = os.path.getsize(ST['out'])
            self.send_response(200); self.send_header('Content-Type', 'video/mp4'); self.send_header('Content-Length', str(n)); self.end_headers()
            with open(ST['out'], 'rb') as f:
                shutil.copyfileobj(f, self.wfile, 1 << 20)
            return
        self.reply(404, {})

    def log_message(self, *a):
        pass


# (a guard on the bill: idle 20 minutes, no render running and no request, the server exits and the machine stops (restart
#  policy 'no'), so a machine left behind by a lost session costs only its stopped disk)
T0 = time.time()


def guard():
    while True:
        time.sleep(30)
        busy = ST['proc'] is not None and ST['proc'].poll() is None
        if (not busy and time.time() - ST['seen'] > 1200) or time.time() - T0 > 4 * 3600:   # (and 4 hours at most, whatever)
            os._exit(0)


threading.Thread(target=guard, daemon=True).start()
http.server.ThreadingHTTPServer(('0.0.0.0', 8080), H).serve_forever()
