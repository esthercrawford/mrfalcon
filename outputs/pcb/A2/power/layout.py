from common import *
width,height=50,38
for i,(x,n) in enumerate([(10,'AMP5'),(25,'DISP3'),(40,'SYS5')]):
 r='U'+str(i+1)
 row(r,'TRACO TSR 1-24'+('33' if i==1 else '50'),x-2.54,14,'VIN GND '+n,2.54,0,.9,1.6)
 body(r,x,12.25,12.2,8,10.6)
hole('H1',4,31);hole('H2',46,31)
row('P1','JST B5B-PH-K-S',33,4,'VM GND SYS5 GND DISP3',2,0,.85,1.46)
body('P1',37,4,11.9,5,14)
tail('W1','Protected fused inlet',10,22,'VIN GND VM GND')
tail('W2','Amp power',6,4,'AMP5 GND')
tail('W3','Light control',24,21,'LIGHT GND')
tail('W4','LDD-350LW input pair',36,21,'LAMPON GND')
tail('W5','Lamp protected feed',41,21,'LAMPVIN')
row('K1','Panasonic AQY212EH',27,28,'OPTO GND')
for i,n in enumerate(['LAMPON','LAMPVIN']):
 x,y=34.62,30.54-i*2.54
 pads.append(('K1',3+i,x,y,n,.95,1.55));nets[n].append((x,y))
body('K1',30.81,29.27,9.2,5.6,5)
for i,(a,b,y,val) in enumerate([('LIGHT','OPTO',27,'330R'),('LIGHT','GND',31,'100K')]):
 r='R'+str(i+1)
 row(r,'CFR-12JB-52-'+val,14,y,a+' '+b,5.08,0,.75,1.4)
 body(r,16.54,y,6.7,2.1,3)
export()
