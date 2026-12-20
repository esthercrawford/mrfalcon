"""Local, single-user Mr Falcon demo. No audio, motor or serial access here."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json, os
from pathlib import Path
ROOT = Path(__file__).resolve().parent
FILES = {'/': ('index.html','text/html; charset=utf-8'), '/app.js': ('app.js','text/javascript'), '/falcon.png': ('falcon.png','image/png')}

def answer(q):
    from openai import OpenAI
    response = OpenAI(timeout=25, max_retries=0).responses.create(
        model=os.environ['FALCON_MODEL'], store=False,
        instructions='You are Mr Falcon, a friendly desk puppy. Answer briefly. You cannot see, hear or operate hardware.',
        input=q, max_output_tokens=400)
    if not response.output_text:
        raise ValueError()
    return response.output_text

class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args): pass
    def send(self,code,data,mime='application/json'):
        if isinstance(data,dict): data=json.dumps(data).encode()
        self.send_response(code)
        for name,value in [('Content-Type',mime),('Cache-Control','no-store'),('Content-Length',str(len(data))),
                           ('X-Frame-Options','DENY'),('X-Content-Type-Options','nosniff')]:
            self.send_header(name,value)
        self.end_headers()
        self.wfile.write(data)
    def host(self): return '127.0.0.1:'+str(self.server.server_port)
    def do_GET(self):
        if self.headers.get('Host')!=self.host() or self.path not in FILES: return self.send_error(404)
        path,mime=FILES[self.path]
        self.send(200,(ROOT/path).read_bytes(),mime)
    def do_POST(self):
        if (self.headers.get('Host')!=self.host() or self.headers.get('Origin')!='http://'+self.host()
                or self.path!='/ask' or self.headers.get_content_type()!='application/json'):
            return self.send_error(403)
        try:
            n=int(self.headers.get('Content-Length','0'))
            if not 1<=n<=8192: raise ValueError()
            q=json.loads(self.rfile.read(n))['q']
            if not isinstance(q,str) or not 1<=len(q.strip())<=600: raise ValueError()
        except (TypeError, ValueError, KeyError): return self.send(400,dict(error='Enter 1 to 600 characters.'))
        if not all(os.getenv(k) for k in ('OPENAI_API_KEY','FALCON_MODEL')):
            return self.send(503,dict(error='Optional chat is off. Configure the local server first.'))
        try: reply=answer(q.strip())
        except Exception: return self.send(502,dict(error='Check SDK, API access, network and model.'))
        self.send(200,dict(reply=reply))

if __name__=='__main__':
    with ThreadingHTTPServer(('127.0.0.1',8787),Handler) as server:
        print('Open http://127.0.0.1:8787/   •   Ctrl-C to stop')
        server.serve_forever()
