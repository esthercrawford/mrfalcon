import time,serial
s=serial.Serial(None,115200,timeout=.6)
s.port='/dev/cu.usbDEVICE'
s.dtr=s.rts=False
with s,open('work/eye2/pairtest.log','w') as log:
 def wait(prefix,sec):
  end=time.monotonic()+sec
  while time.monotonic()<end:
   row=s.readline().strip()
   print(row,file=log,flush=True)
   if row.startswith(prefix): print(row,flush=True);return
  raise RuntimeError(prefix)
 wait(b'FALCON2 0 0.00 0.00 0 0 1',5)
 s.write(b'EYESHOW\n')
 wait(b'EYES1 START',3)
 wait(b'EYES1 DONE',20)
 s.write(b'EYEIDLE\nBLINK\n')
 wait(b'FLOOK1 0',2)
