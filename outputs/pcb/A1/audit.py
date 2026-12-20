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
expect(b,'K1','OPTO GND LAMPON LED12')
for i,n in enumerate(['AMP5','DISP3','SYS5'],1):expect(b,'U'+str(i),'VIN GND '+n)
expect(c,'U1','P_REQ OFF PEN Y_REQ OFF YEN GND - GND GND - GND GND VIO')
expect(c,'W5','OFF GND')
expect(c,'W2','GND VIO BCK WS MIC')
expect(c,'W3','GND BCK WS SPK')
expect(c,'J2','GND - - HY HP BCK WS MIC SPK - - - - - - - - Y_REQ')
expect(c,'J1','VIO VIO - LIGHT TAG YSTEP YDIR PSTEP PDIR - - P_REQ - - DC CSL MOSI CLK RST CSR SYS5 GND')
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
print('Ideal static logic only. ARM rising with stale low requests immediately enables motion. No restart inhibit.')
