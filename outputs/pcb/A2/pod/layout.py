from common import *
width,height=118,93
pins={}
def comp(r,val,x,y,names,signals,xy,w,h,ox,oy,dr=.9,d=1.52):
 pins[r]=names.split()
 bom[r]=val
 assert len(pins[r])==len(signals.split())==len(xy),r
 for i,((dx,dy),n) in enumerate(zip(xy,signals.split()),1):
  a,b=round(x+dx,4),round(y+dy,4)
  pads.append((r,i,a,b,n,dr,d))
  if n!='-':nets[n].append((a,b))
 body(r,x+ox,y+oy,w,h,20)
def dip(r,val,x,y,names,s,m=7.62):
 k=len(s.split())//2
 comp(r,val,x,y,names,s,[(0,i*2.54) for i in range(k)]+[(m,i*2.54) for i in reversed(range(k))],m+2.6,2.54*k+(10 if k==15 else 2),m/2,1.27*(k-1),1,1.6)
def two(r,v,x,y,s,l=7.62,n='1 2'):
 comp(r,v,x,y,n,s,[(0,0),(l,0)],l+2,3.3,l/2,0)
def port(r,x,y,s):
 k=len(s.split())
 comp(r,'wire tails',x,y,s,s,[(i*2.54,0) for i in range(k)],k*2.54,3,1.27*(k-1),0,1.15,1.92)
for i,(x,y) in enumerate([(4,4),(114,4),(4,89),(114,89)],1):hole('H'+str(i),x,y)
dip('A1','Arduino Nano A000005',7,27,'TX RX RST GND D2 D3 D4 D5 D6 D7 D8 D9 D10 D11 D12 D13 3V3 REF A0 A1 A2 A3 A4 A5 A6 A7 5V RST GND VIN','- - - GND SAFE KICK START GO RUN LIVE ARM VGOOD ALLOW - - - - - VP VY PR YR RESET REF S_OFF - V5 - GND -',15.24)
dip('U1','CD74HCT123E',32,11,'A1 B1 CLR1 nQ1 Q2 C2 RC2 GND A2 B2 CLR2 nQ2 Q1 C1 RC1 VCC','GND BEAT V5 - CPUOK CT2 RT2 GND GND KICK ALLOW - ESPOK CT1 RT1 V5')
dip('U2','SN74HC74N',51,37,'CLR1 D1 CK1 PRE1 Q1 nQ1 GND nQ2 Q2 PRE2 CK2 D2 CLR2 VCC','CLEAR V5 START V5 RUN - GND nLIVE LIVE V5 GO V5 RUN V5')
andpin='A1 B1 Y1 A2 B2 Y2 GND Y3 A3 B3 Y4 A4 B4 VCC'
dip('U3','SN74HCT08N',32,37,andpin,'ESPOK CPUOK WD ARM RAILS POWEROK GND SAFE WD POWEROK CLEAR SAFE VMALLOW V5')
dip('U4','SN74HCT32N',51,11,andpin,'nLIVE VGOOD VMALLOW GND GND - GND - GND GND - GND GND V5')
cmp='OUT2 OUT1 VCC IN1- IN1+ IN2- IN2+ IN3- IN3+ IN4- IN4+ GND OUT4 OUT3'
dip('U5','LM339N',46,65,cmp,'RAILS RAILS VIN REF VIOP REF VIOY REF SYS REF SUP GND RAILS RAILS')
dip('U6','LM339N',66,65,cmp,'VGOOD VGOOD VIN LOW VP VP HIGH LOW VY VY HIGH GND VGOOD VGOOD')
for i,(x,y,s) in enumerate([(42,5,'V5'),(58,32,'V5'),(43,32,'V5'),(58,6,'V5'),(49,60,'VIN'),(67,60,'VIN'),(16,18,'V5')],1):
 two('C'+str(i),'100n 50V',x,y,s+' GND',2.54)
for i,y in enumerate([10,23],1):
 two('C'+str(i+7),'1u 5pct',43,10 if i==1 else 26,'CT%d RT%d'%(i,i),5.08)
 two('R'+str(i),'220k',19,8 if i==1 else 73,'RT%d V5'%i)
for i,(x,y,v,s) in enumerate([
 (10,4,'47k','BEAT GND'),(30,4,'47k','KICK GND'),(31,58,'47k','START GND'),(31,63,'47k','GO GND'),
 (31,68,'10k','ARM GND'),(31,73,'4k7','V5 RAILS'),(31,78,'4k7','V5 VGOOD'),
 (7,70.8,'100k','V5 VP'),(7,75,'100k','V5 VY'),(7,79,'100k','PR GND'),(18,79,'100k','YR GND'),(31,84.7,'10k','V5 RESET'),
 (61,84.7,'6k49','V5 LOW'),(72,84.7,'10k','LOW GND'),(83,84.7,'1k78','V5 HIGH'),(94,84.7,'10k','HIGH GND'),
 (82,54,'2k10','VIOP GND'),(82,59,'2k10','VIOY GND'),(82,64,'2k10','SYS GND'),(82,69,'2k10','SUP GND'),
 (100,65,'2k2','V5 REF'),(99,12,'47k','RUN GND'),(100,43,'47k','LIVE GND'),(100,49,'560','V5 ANODE')
 ],3):two('R'+str(i),v,x,y,s)
comp('D1','LM4040C25ILP',100,72,'TRIM K A','GND REF GND',[(0,0),(2.54,0),(5.08,0)],7,5,2.54,0)
comp('U7','TSR 1-2450',75,10,'IN GND OUT','VIN GND V5',[(0,0),(2.54,0),(5.08,0)],13,9,2.54,-1.75)
comp('K1','G5LE-1 DC5',84.7,23,'COM COIL NO NC COIL','VM V5 ARMED DUMP SINK',[(0,0),(-6,2),(-6,14.2),(6,14.2),(6,2)],17,23,0,8.7,1.3,2.5)
two('D2','1N4007',96,26,'V5 SINK',10.16,'K A')
for i,(y,s) in enumerate([(18,'GND RUN SINK'),(36,'GND LIVE CAT')],1):
 comp('Q'+str(i),'2N7000',99,y,'S G D',s,[(0,0),(2.54,0),(5.08,0)],8,5,2.54,0)
dip('K2','AQY212EH',81,46,'A K SW SW','ANODE CAT W5G OFF')
port('J1',11,89,'VP VY PR YR GND BEAT GND')
port('J2',46,89,'VIOP VIOY SYS SUP GND')
port('J3',85,89,'V5 ARM RESET GND OFF W5G S_OFF')
port('J4',91,5,'VIN GND ARMED VM DUMP GND')
two('R27','10k',19,13,'ALLOW GND')
two('R28','100k',4,18,'S_OFF GND')
export()
