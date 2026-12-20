from PIL import Image,ImageDraw,ImageFont
import json,csv
img=Image.new('RGB',(2400,1580),'#f4f5f6')
d=ImageDraw.Draw(img)
def label(x,y,s,z=24,col='#11283a',pos='la'):
 d.text((x,y),s,fill=col,font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',z),anchor=pos)
label(90,55,'MR. FALCON    /    A1     •     COMPONENT SIDE',45)
label(2310,60,'DESIGN REVIEW ONLY',32,'#ab3c21','ra')
for b,X,w,h in [('control',90,54,57),('power',1290,50,38)]:
 Y=235
 label(X,155,b.upper()+'     /     '+str(w)+' × '+str(h)+' mm',32)
 def pt(x,y):return X+x*19,Y+y*19
 d.rounded_rectangle((*pt(0,0),*pt(w,h)),10,fill='#143348')
 for r,(a,l,c,e,_) in json.load(open(b+'/bodies.json')).items():
  color='#267571' if r[0] in 'JPMW' else '#4a5873'
  d.rectangle((*pt(a,l),*pt(c,e)),fill=color,outline='#b6d4e0',width=2)
  # references overlaid below
 for row in csv.DictReader(open(b+'/Pins.csv')):
  x,y=pt(float(row['x_mm']),float(row['y_mm']))
  if row['Ref'].startswith('H'):continue
  r=7 if row['Pin']=='1' else 4
  d.ellipse((x-r,y-r,x+r,y+r),fill='#ffc068' if r==7 else '#b4dedf')
 for r,(a,l,c,e,_) in json.load(open(b+'/bodies.json')).items():
  x,y=pt((a+c)/2,(l+e)/2)
  if r.startswith('W'):y-=16
  if r=='W5' and b=='power':y-=10
  d.rounded_rectangle((x-15,y-9,x+15,y+9),3,fill='#102435')
  label(x,y,r,15,'white','mm')
for i,s in enumerate(['Gold dots mark pin 1. White text identifies BOM references.','J1 / J2    ESP32-S3                 J3 / J4    Pitch                 J5 / J6    Yaw','P1    Interboard power                  M1 / M2    Pitch and yaw motors','W labels are local to each board. See Harness.md for destinations.','Reference layout only. Use CAD for dimensions.']):
 label(1290,1020+60*i,s,26)
label(90,1420,'A1.1    /    External motor interlock required. No fabrication release.',32,'#ab3c21')
img.save('Assembly.png')
