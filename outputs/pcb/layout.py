from collections import defaultdict
from math import dist
import csv,json
pads=[];bom={};nets=defaultdict(list)
def row(ref,desc,x,y,labels,dx=0,dy=2.54,dr=1,d=1.55):
 bom[ref]=desc
 for i,n in enumerate(labels.split()):
  a,b=round(x+i*dx,4),round(y+i*dy,4)
  pads.append((ref,i+1,a,b,n,dr,d))
  if n!='-':nets[n].append((a,b))
for ref,x,L in [('J1',1.8,'VIO VIO - LAMP TAG YSTEP YDIR PSTEP PDIR - - EN8 - - DC CSL MOSI CLK RST CSR ESP5 GND'),('J2',27.2,'GND - - HY HP BCK WS MIC SPK - - - - - - - - - - - GND GND')]:
 row(ref,'ESP32 S3 socket 1x22 raised 11.2 mm candidate',x,1.83,L)
for i,s in enumerate('PY'):
 y=7.6+i*28
 row('J'+str(3+i*2),'BTT '+s+' control socket 1x8',31.2,y,'EN - - - - - '+s+'STEP '+s+'DIR')
 row('J'+str(4+i*2),'BTT '+s+' power socket 1x8',46.44,y,'VM GND '+s+'A2 '+s+'A1 '+s+'B1 '+s+'B2 VIO GND')
 row('M'+str(i+1),'JST B4B-PH-K-S motor '+s,51.45,y+5.7-3.1*i,' '.join(s+j for j in ['A2','A1','B1','B2']),0,2,.85,1.48)
 row('C'+str(i+1),'100u 25V radial D5 H11 max positive first',41.25,2.95+i*28,'VM GND',2,0,.8,1.48)
 row('C'+str(3+i),'100n 50V X7R axial spacing 2.54',38,2.95+i*28,'VM GND',-2.54,0,.8,1.4)
row('P1','JST B5B-PH-K-S from protected harness',51.45,25.5,'VM GND VIN GND -',0,2,.85,1.46)
for i,n in enumerate(['AMP5','DISP3','SYS5']):
 row('U'+str(i+1),'Traco TSR 1-24'+('33' if i==1 else '50'),8.5,11+10*i,'VIN GND '+n,2.54,0,.9,1.6)
def wire(r,t,x,y,n): row(r,t+' solder tail, inline latch',x,y,n,2,0,.85,1.45)
wire('H1','Eyes',6,51,'GND CLK MOSI DC RST DISP3 GND CSL CSR')
wire('A1','Audio',6,39,'GND VIO BCK WS MIC SPK GND AMP5')
wire('S1','Tag, lamp control, homes',6,44,'TAG GND LAMP GND HY GND HP GND')
row('LK1','5V removable link, open for USB',8,55,'SYS5 ESP5',2.54,0)
row('LK2','arm link normally open',34,55.5,'EN8 EN',2.54,0)
for i,(a,b,x,y) in enumerate([('EN','VIO',39,55.5),('HP','VIO',20,8),('HY','VIO',20,12),('LAMP','GND',20,24),('TAG','VIO',20,29)]):
 row('R'+str(i+1),('2.2k' if i==0 else '10k')+' axial 1/8W',x,y,a+' '+b,5.08,0,.75,1.4)
for file,rows in [('Pins.csv',[['Ref','Pin','x_mm','y_mm','Net','Drill','Pad']]+pads),('BOM.csv',[['Ref','Description']]+list(bom.items()))]:
 with open(file,'w') as f:csv.writer(f).writerows(rows)
