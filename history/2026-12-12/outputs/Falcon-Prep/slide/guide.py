from PIL import Image,ImageDraw,ImageFont
I=Image.new('RGB',(1440,810),'#f1f5f8')
d=ImageDraw.Draw(I)
def label(x,y,t,n=26,color='#182d42'):
 d.text((x,y),t,fill=color,font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',n),anchor='mm')
for i,t in enumerate(['1   Seat the bearing','2   Slide down','3   Check the latch']):
 X=245+475*i
 d.rounded_rectangle((X-226,18,X+226,792),26,fill='white')
 label(X,64,t,31)
 Y=476 if i==1 else 385
 def pts(x,y):return(X+10*x,Y-10*y)
 def rect(x,y,w,h,r,c):d.rounded_rectangle((*pts(x-w/2,y+h/2),*pts(x+w/2,y-h/2)),10*r,fill=c)
 gray='#364456';rail='#19293c';blue='#008782';light='#37b8ac';gold='#f4ae2d'
 rect(0,-21,18,7,0,gray);rect(0,-1.5,36,33,3,gray)
 def bearing():
  for r,c in [(8.1,rail),(8,'#a3b0be'),(7.4,'#56606b'),(7,'#d9dfe5'),(5,'#505961'),(4.6,'#a3acb8'),(4,'#f1f4f7'),(2.6,rail),(2.45,'white')]:rect(0,0,r*2,r*2,r,c)
 bearing()
 if i:
  Y-=207 if i==1 else 0
  rect(0,.6,24.5,24,0,light);rect(0,.6,20.9,24,0,blue)
  rect(4.6,13.5,26,3,0,blue);rect(16.8,3.6,1.6,21.8,0,blue)
  d.polygon([pts(x,y) for x,y in [(16.3,-7),(16.3,-3),(14.75,-3),(14.75,-4.1)]],gold)
  rect(17.8,-5,3,5,1,gold)
  if i==1:
   rect(0,0,14.6,14.6,7.3,'white')
   d.line([pts(0,4.5),pts(0,-3)],fill=blue,width=10)
   d.polygon([pts(-2.2,-2),pts(2.2,-2),pts(0,-5)],blue)
   Y+=207
  else:
   bearing()
   d.ellipse((*pts(-8.2,8.2),*pts(8.2,-8.2)),outline=blue,width=10)
 rect(-12.95,-.05,5.1,23.1,0,rail)
 rect(12.95,4.45,5.1,14.1,0,rail);rect(12.95,-9.5,5.1,4.2,0,rail)
 rect(0,-12.4,24,2,0,rail)
 if i==2:
  d.ellipse((X+133,Y+12,X+212,Y+91),outline=gold,width=4)
  d.line((X+164,Y+91,X+140,Y+178),fill=gold,width=4)
  label(X+142,Y+195,'Latch',23,'#815000')
 label(X,751,['Base tab points down','Wide end stays on top','Hook sits in the gap'][i],24)
I.save('Slide-guide.png')
I.resize((720,405)).save('/tmp/falcon-slide-review.png')
