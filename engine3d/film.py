import sys,base64,time
from playwright.sync_api import sync_playwright
# film.py sayfa.html still t1,t2.. | film.py sayfa.html ilk son (kare aralığı, son hariç)
import http.server,threading,functools,os
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=os.path.dirname(os.path.abspath(__file__))));threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--ignore-gpu-blocklist']+(['--use-angle=vulkan','--enable-features=Vulkan'] if os.environ.get('VK_ICD_FILENAMES') else ['--use-angle=swiftshader','--enable-unsafe-swiftshader']));g=b.new_page()
    g.on('console',lambda m:print('C',m.text[:300]) if m.type in('error','warning') and 'GPU stall' not in m.text else None);g.on('pageerror',lambda e:(print('E',e),os._exit(1)))
    g.goto(f'http://127.0.0.1:{sv.server_port}/{sys.argv[1]}');g.wait_for_function('window.ready',timeout=90000)
    print('çizici',g.evaluate("()=>{const c=document.createElement('canvas').getContext('webgl2');return c.getParameter(c.getExtension('WEBGL_debug_renderer_info').UNMASKED_RENDERER_WEBGL)}"))
    os.makedirs('f',exist_ok=True)
    L=[(float(x),f's{i}') for i,x in enumerate(sys.argv[3].split(','))] if sys.argv[2]=='still' else [(i/30,f'{i:04d}') for i in range(int(sys.argv[2]),int(sys.argv[3]))]
    t0=time.time()
    for t,n in L: open(f'f/{n}.jpg','wb').write(base64.b64decode(g.evaluate(f'seek({t})').split(',')[1]))
    print('sn/kare',(time.time()-t0)/len(L))
