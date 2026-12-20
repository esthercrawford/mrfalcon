import time,serial
s=serial.Serial(None,115200,timeout=.25)
s.port='/dev/cu.usbDEVICE'
s.dtr=s.rts=False
def cue(cmd,d):
 s.write((cmd+'\n').encode())
 end=time.monotonic()+d
 rows=[]
 while time.monotonic()<end:
  r=s.readline().strip()
  if r==b'ERR':raise RuntimeError(cmd)
  if r.startswith(b'FLOOK1'): rows.append(r)
 return rows
with s:
 assert cue('STATUS',3)
 try:
  cue('FACE',.7)
  for n,name,count in [(7,'Curious',4),(1,'Listening',3),(2,'Wonder',5),(3,'Talking',4),(4,'Double poke',6),(5,'Sleep',3),(6,'Wake',2),(7,'Curious',3)]:
   for _ in range(count):
    rows=cue('LOOK '+str(n),.82)
    assert rows and rows[-1].endswith((' '+str(n)).encode()),rows
   print(name,rows[-1],flush=True)
 finally:
  cue('FACE',.4)
  print('idle',cue('EYEIDLE',.5))
