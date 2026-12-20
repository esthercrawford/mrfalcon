from PIL import Image,ImageDraw,ImageFont
from layout import *
from pathlib import Path
import sys
from shapely.geometry import MultiPoint
from shapely.ops import unary_union
im=Image.new('RGB',(1680,1060),'#f4f3ed');d=ImageDraw.Draw(im)
ink='#152e39';blue='#0f6771';gold='#a34019'
def txt(x,y,s,size,color=ink,b=0,anchor='lm'):
 d.text((x,y),s,fill=color,font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',size,b),anchor=anchor)
txt(55,52,'MR. FALCON     /     ELECTRONICS     +     VOICE',21,blue,1)
txt(52,113,'One wall plug. Wi-Fi voice. Two axes.',54,ink,1)
txt(1620,64,'A0    /    DESIGN REVIEW',21,gold,1,'rm')
txt(1620,110,'Dimensions in millimeters',21,ink,0,'rm')
for x in [45,855]:d.rounded_rectangle((x,178,x+780,941),24,'white')
txt(84,226,'01    Carrier board  ·  54 × 57',32,ink,1)
txt(893,226,'02    Inside the chest',32,ink,1)
txt(84,267,'Top view  /  modules lifted to reveal both copper layers',21)
txt(893,267,'Top view  /  combined heights, nose toward the top',21)
def xy(x,y,*k):return(157+10*x,311+10*y)
d.rectangle([xy(0,0),xy(54,57)],'#153849')
tracks,vias,_=json.load(open('routed.json'))
for k in [1,0]:
 for n,w,L in tracks:
  for a,b in zip(L,L[1:]):
   if a[2]==b[2]==k:d.line([xy(*a),xy(*b)],['#399a94','#496488'][k],max(2,int(w*10)))
for n,x,y in vias:d.circle(xy(x,y),3,'#afd4da')
for r,i,x,y,n,h,j in pads:
 d.circle(xy(x,y),j*5,'#ffc778' if i==1 else '#deca99');d.circle(xy(x,y),h*5,'#10222e')
for x,y,w,h,s in [(14.5,4,18,3,'ESP32-S3'),(38.8,15,12,3.4,'PITCH'),(38.8,43,12,3.4,'YAW'),(14,36,12,2.7,'AUDIO'),(14,47.6,18,2.7,'EYE BUS'),(14,14.5,16,2.7,'5 V   AUDIO'),(14,24.5,16,2.7,'3.3 V   EYES'),(14,34,16,2.6,'5 V   LOGIC')]:
 if s=='AUDIO':continue
 d.rounded_rectangle([xy(x-w/2,y-h/2),xy(x+w/2,y+h/2)],5,'#112536')
 txt(*xy(x,y),s,16,'white',1,'mm')
for x,y,s in [(707,473,'Nod'),(707,603,'Power'),(707,724,'Turn'),(146,701,'Audio'),(146,749,'Inputs'),(146,821,'Eyes')]:txt(x,y,s,18,ink,1,'lm' if x>600 else 'rm')
def pos(x,y):return(1250+x*3.32,518+y*3.32)
data=json.load(open(Path(sys.argv[1])/'work/prep/buildstudy/I/model.json'))
for k,n,_,_,v,f in sorted(data,key=lambda a:{"v445":0,"v443":0,"v27":1,"v78":2}.get(a[0],3)):
 if k not in ('v445','v443','v27','v78','v81','v89'):continue
 poly=MultiPoint([pos(*a[:2]) for a in v]).convex_hull
 d.polygon(list(poly.exterior.coords),fill={'v27':'#d4dfe1','v78':'#c7d4d6','v81':'#83999d','v89':'#92abae'}.get(k,'#eaf0ef'),outline='#aec1c3',width=2)
def rect(x,y,w,h,c):d.rectangle([pos(x,y),pos(x+w,y+h)],fill=c)
rect(39.6,-4,1.6,57,ink);rect(41.2,-4,14,57,blue);rect(52.4,-13,4.8,69,'#50b8a9')
rect(-14,-47,28,10,gold);rect(-54.6,15,13,18,gold);rect(-55.6,-5,14,18,'#de9455')
for x,y,s,X,Y in [(-46,24,'Mic',920,696),(-46,4,'Amp',920,550),(0,-42,'Speaker',1096,328),(49,25,'PCB',1553,692),(0,40,'Yaw motor',1130,787)]:
 a,b=pos(x,y);d.line([(a,b),(X,Y)],ink,2);d.circle((a,b),5,ink);tw=d.textlength(s,font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',20,1));d.rounded_rectangle((X-tw/2-9,Y-17,X+tw/2+9,Y+17),6,'white');txt(X,Y,s,20,ink,1,'mm')
txt(1245,876,'Speaker behind grille  ·  Controller beside the tray',20,blue,1,'mm')
txt(1245,911,'Projected CAD envelopes. Final brackets and cable paths pending.',19,ink,0,'mm')
txt(55,998,'PROTOTYPE    /    Hold fabrication until physical fit, power, radio and audio checks pass.',23,gold,1)
im.save('Falcon-layout.png');im.resize((840,530)).save('thumb.png')
