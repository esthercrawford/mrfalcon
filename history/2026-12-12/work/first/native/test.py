import serial,time
with serial.Serial('/dev/cu.usbDEVICE',115200,timeout=1) as s,open('work/first/native/results.txt','w') as log:
 s.reset_input_buffer()
 s.readline()
 assert s.readline().startswith(b'FALCON2 0 0.00 0.00 0 0 0 ')
 try:
  for cmd,t in [('LEFT',2),('CENTER',2),('POKE',5.9),('LIGHT 35',.65),('STOP',1)]:
   s.write((cmd+'\n').encode());end=time.monotonic()+t
   rows=[]
   while time.monotonic()<end:
    line=s.readline().decode().strip()
    print(cmd,line,file=log)
    assert line.startswith('FALCON2 '),line
    row=list(map(float,line.split()[1:]));assert row[4:6]==[0,0]
    rows.append(row)
   print(cmd,len(rows),rows[-1],min(r[2] for r in rows),max(r[2] for r in rows))
 finally:s.write(b'STOP\n')
