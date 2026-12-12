# Render a journey clip (work/video/design/journey) on Modal: the frames are split into pieces, each piece rendered on its own
# machine (Chromium draws journey.html frame by frame, ffmpeg encodes with the same settings as render_journey.js), and the
# pieces are joined here into one video.
#   bash work/video/modal/setup_modal.sh                      (once per session)
#   cd WORK/design && python3 -I journey.py ru1915            (the clip file, as for a local render)
#   JW=WORK/design CLIP=ru1915 modal run work/video/modal/render_modal.py [--pieces 24]
# Writes WORK/design/out/CLIP.mp4. Only the files the clip needs are sent (journey.html, fonts, its maps, zones and clip file).
import os, json, shutil, subprocess, time, base64, modal

FPS = 60
STAGE = '/tmp/journey_stage'
if modal.is_local():                                     # gather the files the page loads into one folder, sent once
    JW, CLIP = os.environ['JW'], os.environ['CLIP']
    C = json.load(open(f'{JW}/out/{CLIP}_clip.json'))
    need = [f'{CLIP}_clip.json'] + [f'{L["canvas"]}{x}' for L in [C] + C.get('layers', []) for x in ('.json', '_base.png', '_wateralpha.png', '_feather.png')]
    if C.get('zones'): need.append(f'{C["zones"]["bin"]}.bin')
    shutil.rmtree(STAGE, ignore_errors=True); os.makedirs(f'{STAGE}/out')
    shutil.copy(f'{JW}/journey.html', STAGE); shutil.copytree(f'{JW}/fonts', f'{STAGE}/fonts')
    for n in need:
        if os.path.exists(f'{JW}/out/{n}'): shutil.copy(f'{JW}/out/{n}', f'{STAGE}/out/')

# Playwright's own image (Ubuntu, Chromium and everything it needs already in it; Playwright does not support Modal's
# newer Debian base), and ffmpeg
image = (modal.Image.from_registry('mcr.microsoft.com/playwright/python:v1.48.0-noble').apt_install('ffmpeg').pip_install('playwright==1.48.0')
         .add_local_dir(STAGE, remote_path='/assets'))
app = modal.App('journey-render', image=image)

@app.function(cpu=2.0, memory=4096, timeout=1800)
def piece(clip: str, a: int, z: int) -> bytes:
    from playwright.sync_api import sync_playwright
    out = f'/tmp/part_{a}.mp4'
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264',
                           '-preset', 'medium', '-crf', '16', '-x264-params', 'keyint=600:min-keyint=600:scenecut=0', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    # the page is served over http from inside the machine (this Chromium will not fetch file:// urls)
    import functools, http.server, threading
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(http.server.SimpleHTTPRequestHandler, directory='/assets'))
    srv.RequestHandlerClass.log_message = lambda *a: None; threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as pw:
        b = pw.chromium.launch(); p = b.new_page(viewport={'width': 1920, 'height': 1080})
        p.on('pageerror', lambda e: print('page error', e))
        p.goto(f'http://127.0.0.1:{srv.server_address[1]}/journey.html?clip={clip}'); p.wait_for_function('() => window.READY', timeout=180000)
        for f in range(a, z):
            url = p.evaluate("t => { window.draw(t); return document.getElementById('c').toDataURL('image/jpeg', 0.93); }", f / FPS)
            ff.stdin.write(base64.b64decode(url[url.index(',') + 1:]))
        b.close()
    ff.stdin.close(); ff.wait()
    return open(out, 'rb').read()

@app.local_entrypoint()
def main(pieces: int = 24):
    N = len(C['frames']['date']); t0 = time.time()
    cuts = [round(N * i / pieces) for i in range(pieces + 1)]
    print(f'{CLIP}: {N} frames in {pieces} pieces')
    parts = list(piece.starmap([(CLIP, cuts[i], cuts[i + 1]) for i in range(pieces)]))
    d = f'{JW}/out/modal_parts'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    for i, data in enumerate(parts): open(f'{d}/part{i:03d}.mp4', 'wb').write(data)
    open(f'{d}/parts.txt', 'w').write('\n'.join(f"file 'part{i:03d}.mp4'" for i in range(pieces)))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{d}/parts.txt', '-c', 'copy', '-movflags', '+faststart', f'{JW}/out/{CLIP}.mp4'], check=True)
    shutil.rmtree(d)
    print(f'done {JW}/out/{CLIP}.mp4 in {time.time() - t0:.0f} s')
