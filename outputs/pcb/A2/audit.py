"""Check exported KiCad netlists independently of routing. Logic model only."""
import sexpdata as s, csv, itertools, pathlib,json
def kids(item,key):return [v for v in item if type(v)==list and str(v[0])==key]
def field(item,key):return kids(item,key)[0][1]
def read(board):
 d={}
 for net in kids(kids(s.loads(open(board+'/circuit.net').read()),'nets')[0],'net'):
  name=field(net,'name').lstrip('/')
  for node in kids(net,'node'):
   key=field(node,'ref')+'.'+str(field(node,'pin'))
   assert key not in d
   d[key]=name
 for row in csv.DictReader(open(board+'/Pins.csv')):
  ref=row['Ref'];pin=row['Pin']
  if row['Net']!='-':assert d[ref+'.'+pin]==row['Net']
 for r,(a,b,x,y,h) in json.load(open(board+'/bodies.json')).items():
  for row in csv.DictReader(open(board+'/Pins.csv')):
   if row['Ref']==r:
    assert a<=float(row['x_mm'])<=x and b<=float(row['y_mm'])<=y,r
 assert 'ERC messages: 0' in open(board+'/erc.txt').read()
 report=open(board+'/drc.txt').read()
 for phrase in ('0 DRC violations','0 unconnected pads','0 Footprint errors'): 
  if phrase not in report:print(report[:400]);raise AssertionError(phrase)
 print(board,'pin table, pin centers inside body envelopes, native reports passed')
 return d
c=read('control');b=read('power')
def expect(d,r,seq):
 for i,n in enumerate(seq.split(),1):
  if n!='-':assert d[r+'.'+str(i)]==n,(r,i,n)
for d in (c,b):expect(d,'P1','VM GND SYS5 GND DISP3')
expect(b,'W1','VIN GND VM GND')
expect(b,'K1','OPTO GND LAMPON LAMPVIN')
for i,n in enumerate(['AMP5','DISP3','SYS5'],1):expect(b,'U'+str(i),'VIN GND '+n)
expect(c,'U1','P_REQ OFF PEN Y_REQ OFF YEN GND - GND GND - GND GND VIO')
expect(c,'W5','OFF GND')
expect(c,'W2','GND VIO BCK WS MIC')
expect(c,'W3','GND BCK WS SPK')
expect(c,'J2','GND - - HY HP BCK WS MIC SPK - - - - - - - - Y_REQ')
expect(c,'J1','VIO VIO - LIGHT TAG YSTEP YDIR PSTEP PDIR BEAT - P_REQ - - DC CSL MOSI CLK RST CSR SYS5 GND')
for i,n in enumerate(['P_REQ','Y_REQ','OFF'],1):expect(c,'R'+str(i),n+' VIO')
for j,axis in enumerate('PY'):
 expect(c,'J'+str(3+2*j),axis+'EN - - - - - '+axis+'STEP '+axis+'DIR')
 coils=' '.join(axis+i for i in ('A2','A1','B1','B2'))
 expect(c,'J'+str(4+2*j),'VM GND '+coils+' VIO GND')
 expect(c,'M'+str(1+j),coils)
print('Motor winding ordering, gate, power, audio, controller pin assignments match design intent')
for arm,p,y in itertools.product([0,1],repeat=3):
 levels={'OFF':1-arm,'P_REQ':p,'Y_REQ':y}
 active=[not(levels[c['U1.'+str(k)]] or levels[c['U1.'+str(k+1)]]) for k in [1,4]]
 assert active==[bool(arm and not p),bool(arm and not y)]
 print('ARM',arm,'P_REQ',p,'Y_REQ',y,'active',active)
p=read('pod')
expect(c,'W6','P_REQ Y_REQ GND BEAT GND SYS5 GND')
for r in ('W7','W8'):expect(c,r,'VM VIO')
expect(p,'J1','VP VY PR YR GND BEAT GND')
expect(p,'J2','VIOP VIOY SYS SUP GND')
expect(p,'J3','V5 ARM RESET GND OFF W5G S_OFF')
expect(p,'J4','VIN GND ARMED VM DUMP GND')
expect(p,'A1','- - - GND SAFE KICK START GO RUN LIVE ARM VGOOD ALLOW - - - - - VP VY PR YR RESET REF S_OFF - V5 - GND -')
expect(p,'K1','VM V5 ARMED DUMP SINK')
expect(p,'K2','ANODE CAT W5G OFF')
expect(p,'U1','GND BEAT V5 - CPUOK CT2 RT2 GND GND KICK ALLOW - ESPOK CT1 RT1 V5')
expect(p,'U2','CLEAR V5 START V5 RUN - GND nLIVE LIVE V5 GO V5 RUN V5')
expect(p,'D1','GND REF GND')
for arm,rails,esp,cpu,window,live in itertools.product((0,1),repeat=6):
 d=dict(ARM=arm,RAILS=rails,ESPOK=esp,CPUOK=cpu,VGOOD=window,nLIVE=not live)
 for part,j in [('U4',1),('U3',1),('U3',4),('U3',8),('U3',11)]:
  a,b,out=(p[part+'.'+str(i)] for i in ([j,j+1,j+2] if j<7 else [j+1,j+2,j]))
  d[out]=d[a] or d[b] if part=='U4' else d[a] and d[b]
 assert d['CLEAR']==bool(arm and rails and esp and cpu and (window or not live))
print('PASS 64 ideal permission cases, harness and coil net assignments')
for vm in [0,13,15.57]:
 vals=[]
 for a,b,r,v in itertools.product((.999,1.001),(.999,1.001),(.999,1.001),(4.8,5.2)):
  sense=(vm/(33*a)+v/(100*r))/(1/(33*a)+1/(10*b)+1/(100*r))
  vals.append(1023*sense/v)
 print(vm,'V, corner ADC counts',round(min(vals),1),round(max(vals),1))
