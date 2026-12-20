from PIL import Image,ImageDraw,ImageFont
import json,struct,math
model=json.load(open('../../prep/buildstudy/I/model.json'))
paths=json.load(open('../better.json'))
print(list(paths),flush=True)
with open("cad","wb") as f:
 def write(fmt,*args):f.write(struct.pack('<'+fmt,*args))
 for k,n,c,g,v,t in model:
  write('ii3fii',int(k[1:]),g,*c,len(v),len(t));f.write(b''.join(struct.pack('<3f',*z)for z in v));f.write(b''.join(struct.pack('<3i',*z)for z in t))
 for k,(r,points) in paths.items():
  v=[];t=[]
  for pt in points:
   st=len(v)
   for i in range(7):
    a=math.pi*(i/6-.5)
    for j in range(10):
     b=j*.2*math.pi
     v.append([pt[0]+r*math.cos(a)*math.cos(b),pt[1]+r*math.cos(a)*math.sin(b),pt[2]+r*math.sin(a)])
     if i:
      u=st+i*10+j;w=st+i*10+(j+1)%10;t+=[[u-10,w-10,u],[w-10,w,u]]
  write('ii3fii',901,0,.1,.78,.68,len(v),len(t));f.write(b''.join(struct.pack('<3f',*z)for z in v));f.write(b''.join(struct.pack('<3i',*z)for z in t))
steps=[
('Meet Mr Falcon','A desk lamp with two axes of|motion. The shell hides a pair|of belt drives.','109 CAD bodies','Includes hardware references'),
('Inside the shell','The chest opens around the|drive. The face and rear cover|come away separately.','Exploded view','Separation is illustrative.'),
('Build the base','Fit the yaw motor before its|pulley. Bolt the deck to the|tray, then fit the upper plate.','4 × M2 motor screws','Check thread depth first.'),
('Support the head','The yoke turns on a vertical|shaft. A second belt tilts the|head on a horizontal shaft.','20 to 60 teeth','Gold marks the pulleys.'),
('Fit the eyes','Seat both displays from inside|the face. Install the straps|before mounting the head.','4 × M3 × 8','Keep pressure off the glass.'),
('Route the leads','The teal paths show space|for wires. Check the free loops|and plugs before closing.','17 wires through yaw','11 continue through pitch.'),
('Close the shell','Fit the crown screws while the|top is clear. Check access to|the rear cover. Add hair last.','2 × M3 × 16 at crown','Keep the trim removable.'),
('Poke poke','Two gentle dips, a smaller|second lift and a soft return|to center.','Motion preview','Motors remain disabled.')]
def font(s,b=False):return ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial'+(' Bold' if b else '')+'.ttf',s)
for i,(h,l,a,b)in enumerate(steps):
 im=Image.new('RGB',(1280,720),'#e6ebee');d=ImageDraw.Draw(im)
 d.rectangle((0,0,468,719),'#162f43')
 def txt(x,y,t,n,c='white',bold=False):
  fo=font(n,bold)
  if x<468:
   assert d.textlength(t,font=fo)+x<465,(t,d.textlength(t,font=fo))
  d.text((x,y),t,font=fo,fill=c)
 txt(44,50,'MR FALCON      /      CAD    I',18,'#a9c7d9',True)
 txt(44,172,'0%d    /    08'%(i+1),20,'#6edacf',True)
 txt(44,220,h,40,'#fff0d8',True)
 for j,x in enumerate(l.split('|')):txt(44,298+j*38,x,25,'#eef5fa')
 d.line((44,481,415,481),'#58758a',1)
 txt(44,509,a,22,'#ffbf78',True);txt(44,549,b,20,'#d2dfed')
 txt(44,663,'Engineering study   /   Bench checks pending',17,'#afc9dd')
 txt(500,38,'REVISION I STUDY   /   COLLAR + TAG SCHEMATIC',15,'#485c69',True)
 txt(500,668,'Illustrative separation   •   Assembly paths and fit require physical checks.',18,'#485c69')
 im.save('card%d.ppm'%i)
