import json,sys,os,subprocess,hashlib,urllib.parse,collections,threading,time
S='/tmp/claude-0/s/483723518809/scratchpad/'; SKIP={'teshura.com','chabadpedia.co.il','derher.org','jemcentral.org','myencounterblog.com','google.com','drive.google.com','daat.ac.il','hageula.com','yomanim.com'}
T=json.load(open(S+(sys.argv[1] if len(sys.argv)>1 else 'chp-teshuros.json'))); Q=collections.defaultdict(list); IX=S+'index.jsonl'; done=set()
if os.path.exists(IX): done={json.loads(l)['u'] for l in open(IX)}
for u,a in T.items():
    h=urllib.parse.urlparse(u).netloc.replace('www.','')
    if h in SKIP or u in done: continue
    Q['.'.join(h.split('.')[-3 if h.endswith(('.il','.uk')) else -2:])].append((u,a))
L=threading.Lock()
def run(h,q):
    for u,a in q:
        k=hashlib.md5(u.encode()).hexdigest()[:10]; f=f'{S}pdf/{k}.pdf'; v=urllib.parse.quote(urllib.parse.unquote(u),safe=":/?=&%'(),")
        r=subprocess.run(['curl','-sSL','-m','120','-o',f,'-w','%{http_code} %{size_download}',v],capture_output=True,text=True).stdout
        n=0; ok=os.path.exists(f) and open(f,'rb').read(5)==b'%PDF-'
        if ok:
            subprocess.run(['pdftotext','-layout',f,f'{S}txt/{k}.txt'],capture_output=True,timeout=120); n=len(open(f'{S}txt/{k}.txt',errors='replace').read())
        with L: open(IX,'a').write(json.dumps({'u':u,'k':k,'a':a,'r':r,'ok':ok,'n':n},ensure_ascii=False)+'\n')
        time.sleep(1)
th=[threading.Thread(target=run,args=x) for x in Q.items()]; print({h:len(q) for h,q in Q.items()},flush=True)
[t.start() for t in th]; [t.join() for t in th]; print('done')
