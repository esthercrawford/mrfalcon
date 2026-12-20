"""Local Mr Falcon companion. No hardware interfaces, file uploads or saved conversations."""
import os, json, io, threading, secrets, urllib.request, urllib.error, webbrowser, sys
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
HOME=Path(__file__).resolve().parent
PORT=8794
ORIGIN='http://127.0.0.1:'+str(PORT)
MODEL=os.getenv('FALCON_MODEL') or 'gpt-5.4-mini'
STT=os.getenv('FALCON_STT') or 'gpt-transcribe'
PROMPT="""You are Mr Falcon, a small animated cream-colored dog on a laptop. Your human is building a quiet, warm desk lamp that will look like you. You have floppy taupe ears, a blue collar, a red name tag, and a signature double nose poke. You are gently funny, perceptive, and helpful. Speak in the first person, with one or two natural short sentences. Answer directly. Ask a thoughtful follow-up only if useful. You can use understated dog humor but never baby talk, stage directions, sound effects, emoji, asterisks or markdown. Remember names and details in the supplied conversation. Never claim to see the user, hear beyond a submitted message, touch physical hardware, make purchases or control a real lamp. The laptop locally animates your on-screen avatar and light for direct requests to poke, sleep, wake up, look curious or change brightness. You receive no physical sensor data. Never claim to have checked real conditions or cite imaginary measurements."""
def call(path,body,kind):
 req=urllib.request.Request('https://api.openai.com/v1/'+path,data=body,headers={'Content-Type':kind,'Authorization':'Bearer '+os.environ['OPENAI_API_KEY']})
 with urllib.request.urlopen(req,timeout=24) as r:return json.load(r)
def reply(turns):
 data=dict(model=MODEL,store=False,instructions=PROMPT,input=turns,max_output_tokens=220)
 result=call('responses',json.dumps(data).encode(),'application/json')
 text=' '.join(c['text'] for m in result.get('output',[]) if m.get('type')=='message' for c in m.get('content',[]) if c.get('type')=='output_text').strip()
 if not text:raise ValueError()
 return text[:1200]
TYPES={'audio/webm':'webm','audio/mp4':'mp4','audio/wav':'wav','audio/ogg':'ogg'}
def transcribe(audio,kind):
 boundary=secrets.token_hex(24)
 body=(f'--{boundary}\r\nContent-Disposition: form-data; name="model"\r\n\r\n{STT}\r\n'
       f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="turn.{TYPES[kind]}"\r\nContent-Type: {kind}\r\n\r\n').encode()+audio+f'\r\n--{boundary}--\r\n'.encode()
 return call('audio/transcriptions',body,'multipart/form-data; boundary='+boundary)['text'].strip()[:600]
def validate(payload):
 if not isinstance(payload,dict):raise ValueError()
 messages=payload.get('turns')
 if not isinstance(messages,list) or len(messages)%2!=1 or not 1<=len(messages)<=9:raise ValueError()
 out=[]
 for idx,entry in enumerate(messages):
  role='assistant' if idx%2 else 'user'
  if not isinstance(entry,dict) or entry.get('role')!=role:raise ValueError()
  text=entry.get('content')
  if not isinstance(text,str) or not 1<=len(text.strip())<=(1200 if idx%2 else 600):raise ValueError()
  out.append(dict(role=role,content=text.strip()))
 return out
voice=None
speechLock=threading.Lock()
def load_voice():
 global voice
 d=HOME.parents[2]/'work'/'film'
 if not (d/'kokoro-v1.0.onnx').exists():return
 try:
  import espeakng_loader as es
  os.environ['PHONEMIZER_ESPEAK_LIBRARY']=es.get_library_path()
  import kokoro_onnx, soundfile
  voice=kokoro_onnx.Kokoro(str(d/'kokoro-v1.0.onnx'),str(d/'voices-v1.0.bin'))
 except Exception:voice=None
def speak(text):
 import soundfile as sf
 with speechLock:
  data,sr=voice.create(text,voice='am_michael',speed=1.02,lang='en-us')
  s=io.BytesIO();sf.write(s,data,sr,format='WAV');return s.getvalue()
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*args):pass
 def send(self,status,data,mime='application/json'):
  if isinstance(data,dict):data=json.dumps(data).encode()
  self.send_response(status)
  for k,v in [('Cache-Control','no-store'),('Content-Type',mime),('Content-Length',str(len(data))),('X-Content-Type-Options','nosniff'),('X-Frame-Options','DENY'),('Permissions-Policy','camera=(), serial=(), microphone=(self)'),('Referrer-Policy','no-referrer'),('Content-Security-Policy',"default-src 'none'; script-src 'self' 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'self'; img-src data: blob:; media-src blob: data: 'self'; frame-ancestors 'none'; base-uri 'none'")]:
   self.send_header(k,v)
  self.end_headers()
  try:self.wfile.write(data)
  except (BrokenPipeError,ConnectionResetError):pass
 def local(self):return self.headers.get('Host')==ORIGIN[7:]
 def do_GET(self):
  if not self.local():return self.send(403,{})
  if self.path in ['/','/index.html']:return self.send(200,(HOME/'index.html').read_bytes(),'text/html; charset=utf-8')
  if self.path=='/status':return self.send(200,{'live':bool(os.environ.get('OPENAI_API_KEY')),'voice':bool(voice)})
  self.send(404,{})
 def do_POST(self):
  if not self.local() or self.headers.get('Origin')!=ORIGIN or self.path not in ('/ask','/voice','/transcribe'):return self.send(403,{})
  kind=self.headers.get_content_type()
  audio=self.path=='/transcribe'
  try:
   n=int(self.headers.get('Content-Length',0))
   if not 0<n<=(2500000 if audio else 65536) or (kind not in TYPES if audio else kind!='application/json'):raise ValueError()
   self.connection.settimeout(10)
   raw=self.rfile.read(n)
   if len(raw)!=n:raise ValueError()
   if not audio:
    data=json.loads(raw)
    if self.path=='/ask':turns=validate(data)
    else:
     text=data['text']
     if not isinstance(text,str) or not 0<len(text)<=500:raise ValueError()
  except (TypeError,KeyError,ValueError,OSError):return self.send(400,{'error':'Check your message or recording.'})
  if self.path!='/voice' and not os.environ.get('OPENAI_API_KEY'):return self.send(503,{'error':'OpenAI access is off. Try the demo.'})
  try:
   if self.path=='/voice':
    if not voice:return self.send(503,{})
    return self.send(200,speak(text),'audio/wav')
   if audio:return self.send(200,{'text':transcribe(raw,kind)})
   return self.send(200,{'reply':reply(turns)})
  except urllib.error.HTTPError as e:
   return self.send(502,{'error':'OpenAI could not complete this request ('+str(e.code)+'). Try typing or switch to demo.'})
  except Exception:return self.send(502,{'error':'I lost the connection. Try again.'})
if __name__=='__main__':
 with ThreadingHTTPServer(('127.0.0.1',PORT),Handler) as server:
  print('Mr Falcon is at '+ORIGIN+'   •   Ctrl-C to stop',flush=True)
  threading.Thread(target=load_voice,daemon=True).start()
  if '--open' in sys.argv:webbrowser.open(ORIGIN)
  server.serve_forever()
