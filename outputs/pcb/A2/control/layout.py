from common import *
width,height=54,57
for r,x,n in [('J1',1.8,'VIO VIO - LIGHT TAG YSTEP YDIR PSTEP PDIR BEAT - P_REQ - - DC CSL MOSI CLK RST CSR SYS5 GND'),('J2',27.2,'GND - - HY HP BCK WS MIC SPK - - - - - - - - Y_REQ - - GND GND')]:
 row(r,'Samtec SSW-122-01-G-S',x,1.83,n)
 body(r,x,28.5,2.54,55.88,8.51)
for i,s in enumerate('PY'):
 y=8.25+i*28
 for x,r,n in [(31.2,'J'+str(3+i*2),s+'EN - - - - - '+s+'STEP '+s+'DIR'),(46.44,'J'+str(4+i*2),'VM GND '+s+'A2 '+s+'A1 '+s+'B1 '+s+'B2 VIO GND')]:
  row(r,'Samtec SSW-108-01-G-S',x,y,n)
  body(r,x,y+8.89,2.54,20.32,8.51)
 r='M'+str(i+1);a=y+5.05-3.1*i
 row(r,'JST B4B-PH-K-S',51.45,a,' '.join(s+j for j in ['A2','A1','B1','B2']),0,2,.85,1.46)
 body(r,51.45,a+3,4.9,9.9,14)
 r='C'+str(i+1);a=2.95+28.25*i
 row(r,'Rubycon 25YXJ100M5X11 positive 1',41.25,a,'VM GND',2,0,.8,1.48)
 body(r,42.25,a,5.1,5.1,12.5)
 r='C'+str(i+3)
 row(r,'Kemet C315C104M5U5TA 100n',35.46,a,'GND VM',2.54,0,.8,1.4)
 body(r,36.73,a,4,3.5,6)
row('P1','JST B5B-PH-K-S',51.45,25.5,'VM GND SYS5 GND DISP3',0,2,.85,1.46)
body('P1',51.45,29.5,4.9,11.9,14)
hole('H1',8,13);hole('H2',8,32)
row('U1','TI SN74HC32N',14,10,'P_REQ OFF PEN Y_REQ OFF YEN GND')
for i,n in enumerate('- GND GND - GND GND VIO'.split()):
 x,y=21.62,25.24-i*2.54
 pads.append(('U1',8+i,x,y,n,1,1.55))
 if n!='-':nets[n].append((x,y))
body('U1',17.81,17.62,9.2,19.4,5)
row('C5','Kemet C315C104M5U5TA 100n',20,5,'VIO GND',2.54,0,.8,1.45)
body('C5',21.27,5,4,3.5,6)
for i,(a,b,x,y) in enumerate([('P_REQ','VIO',5,4),('Y_REQ','VIO',5,7),('OFF','VIO',5,20),('LIGHT','GND',5,23),('TAG','VIO',5,26),('HP','VIO',14,30),('HY','VIO',14,33),('MIC','GND',14,36)]):
 r='R'+str(i+1)
 row(r,'Yageo CFR-12JB-52-'+('100K' if i==7 else '10K'),x,y,a+' '+b,5.08,0,.75,1.4)
 body(r,x+2.54,y,6.6,2,2.8)
tail('W1','Eyes',6,51,'GND CLK MOSI DC RST DISP3 GND CSL CSR')
tail('W2','Microphone',6,40,'GND VIO BCK WS MIC')
tail('W3','Amplifier',17,40,'GND BCK WS SPK')
tail('W4','Tag light and NC home switches',6,45,'TAG GND LIGHT GND HY GND HP GND')
tail('W5','Physical arm loop',14,4,'OFF GND')
tail('W6','Supervisor sense',6,54.6,'P_REQ Y_REQ GND BEAT GND SYS5 GND')
tail('W7','Pitch sense',50,7,'VM VIO')
tail('W8','Yaw sense',50,49,'VM VIO')
export()
