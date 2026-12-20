import json,threading,unittest,os
from http.client import HTTPConnection
from unittest.mock import patch
import server
class Check(unittest.TestCase):
    def test_local(self):
        with server.ThreadingHTTPServer(('127.0.0.1',0),server.Handler) as s:
            threading.Thread(target=s.serve_forever,daemon=True).start()
            try:
                def req(path='/',q=None,origin=None):
                    c=HTTPConnection(*s.server_address)
                    c.request('GET' if q is None else 'POST',path,None if q is None else json.dumps({'q':q}),
                              {'Content-Type':'application/json','Origin':origin or 'http://127.0.0.1:'+str(s.server_port)})
                    r=c.getresponse()
                    return r.status,r.read()
                for path in server.FILES: self.assertEqual(req(path)[0],200)
                self.assertEqual(req('/server.py')[0],404)
                self.assertEqual(req('/ask','hi','https://example.org')[0],403)
                self.assertEqual(req('/ask',' '*50)[0],400)
                with patch.dict(os.environ,{},clear=True):
                    self.assertEqual(req('/ask','hi')[0],503)
                    os.environ.update(OPENAI_API_KEY='fake',FALCON_MODEL='fake')
                    with patch.object(server,'answer',return_value='Woof') as fn:
                        self.assertEqual(json.loads(req('/ask','hi')[1]),{'reply':'Woof'})
                        fn.assert_called_once_with('hi')
            finally:s.shutdown()
if __name__=='__main__':unittest.main()
