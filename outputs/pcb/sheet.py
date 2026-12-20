from layout import *
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1550 1510" width="1550" height="1510"><rect width="1550" height="1510" fill="#f3f6f5"/><g font-family="Helvetica,Arial" fill="#19384a">']
def txt(x,y,t,z=16,col='#19384a'):s.append(f'<text x="{x}" y="{y}" font-size="{z}" fill="{col}">{t}</text>')
txt(45,58,'FALCON   /   A0   •   Electrical connections',36)
txt(45,96,'Identical signal names connect across blocks. NC means leave unconnected. Socket numbers count down from the antenna or adjustment end.',19)
def sym(x,y,title,refs):
 h=max(len([a for a in pads if a[0]==r]) for r in refs)*21+76
 s.append(f'<rect x="{x}" y="{y}" width="346" height="{h}" rx="10" fill="white"/>')
 txt(x+14,y+29,title,20)
 for i,r in enumerate(refs):
  for ref,p,_,_,n,_,_ in pads:
   if ref==r:
    a=x+14+i*165;b=y+43+p*21
    txt(a,b,f'{r}.{p}',14,'#456571');txt(a+62,b,'NC' if n=='-' else n,16,'#9c431d' if n in ['VM','VIN','AMP5','VIO','DISP3','SYS5','ESP5'] else '#006b68')
 return y+h+16
for j,col in enumerate([[('ESP32-S3',['J1','J2']),('Display harness',['H1']),('Audio harness',['A1']),('Local controls',['S1'])],[('Pitch driver',['J3','J4']),('Yaw driver',['J5','J6']),('Motor cables',['M1','M2']),('Wall harness',['P1']),('Service and arm',['LK1','LK2'])],[('5 V audio',['U1']),('3.3 V displays',['U2']),('5 V controller',['U3']),('Pitch bypass',['C1','C3']),('Yaw bypass',['C2','C4']),('Enable bias',['R1']),('Home pull-ups',['R2','R3']),('Lamp and tag bias',['R4','R5'])]]):
 y=135
 for title,refs in col:y=sym(45+j*367,y,title,refs)
for i,l in enumerate(['CONTROLLER GPIO','4    Lamp control only','5    Tag button','6 / 7    Yaw STEP / DIR','8    Common enable via LK2','15 / 16    Pitch STEP / DIR','1 / 2    Yaw / pitch home','','DISPLAY SPI','9    DC','10 / 14    Left / right CS','11 / 12    MOSI / clock','13    Display reset','','VOICE I²S','42 / 41    BCK / WS','40    MIC data in','39    SPK data out to amplifier','','POWER','VIN    Protected 12 V','VM    Switched motor 12 V','VIO    Controller 3.3 V','AMP5    Amplifier only','DISP3    Eyes only','SYS5    Controller via LK1','','REVIEW HOLD','Remove ESP32 from carrier','for USB work. No USB and','wall power together.','Both links open by default.','See design notes before use.']):txt(1163,167+i*32,l,18,ink if False else '#224750')
open('Connections.svg','w').write(''.join(s)+'</g></svg>')
