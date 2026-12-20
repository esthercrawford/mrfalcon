import serial,serial.tools.list_ports as lp
p=next(p for p in lp.comports() if p.serial_number=='DEVICE_SERIAL')
with serial.Serial(p.device,115200,timeout=3) as s:
 data=s.read(1300)
 print(data[:280],data[-110:])
 if b'FENC1,' in data:open('outputs/Falcon-Backup/board2-test.txt','ab').write(data+b'\n')
