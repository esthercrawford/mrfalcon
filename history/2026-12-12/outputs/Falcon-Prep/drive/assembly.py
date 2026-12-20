from PIL import Image, ImageDraw, ImageFont
import math
im=Image.new('RGB',(1200,1640),'#f3f5f7');d=ImageDraw.Draw(im)
ink='#17293a';teal='#007970';gold='#f4ab44';grey='#536577';metal='#c8d5df';white='white'
def txt(x,y,t,s=30,c=ink,b=False,a='lm'):
 f=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial'+(' Bold' if b else '')+'.ttf',s)
 d.text((x,y),t,font=f,fill=c,anchor=a)
def r(x,y,X,Y,c,rad=0,o=None,w=2):d.rounded_rectangle((x,y,X,Y),rad,c,o,w)
def circ(x,y,z,c,o=None,w=2):d.ellipse((x-z,y-z,x+z,y+z),c,o,w)
def line(p,c=ink,w=3):d.line(p,c,w,joint='curve')
def lead(p):
 line(p,teal,3);circ(*p[-1],6,teal,white)
def title(y,n,t):
 circ(78,y,28,teal);txt(78,y,str(n),30,white,True,'mm');txt(125,y,t,36,ink,True)
txt(48,50,'MR FALCON    /    DRIVE FIT TEST',25,teal,True)
txt(48,114,'How the belt drive fits together',56,ink,True)
for y,Y in [(175,645),(665,1150),(1170,1575)]:r(26,y,1174,Y,white,26)
title(226,1,'Look down at the recessed face')
x=441;X=819;y=444
x=454;X=764;y=452
r(280,280,887,624,ink,32)
r(331,337,577,567,grey,2)
for i,j in [(0,90),(0,-90),(90,0),(-90,0),(0,0)]:
 z=59 if i==j else 10
 r(x+i-z-8,y+j-z,x+i+z+8,y+j+z,white,z)
for z,c in [(67,ink),(65,metal),(57,grey),(54,metal),(36,grey),(31,metal),(20,white)]:circ(X,y,z,c)
txt(57,358,'4 slots',29,ink,True);txt(57,396,'for M2 screws',26,grey)
lead([(202,358),(265,358),(454,362)])
txt(57,492,'Motor shaft',28,ink,True);txt(57,529,'comes up',26,grey);txt(57,560,'from below',26,grey)
lead([(226,492),(272,492),(454,452)])
txt(914,365,'Bearing',29,ink,True);txt(914,406,'Fits in the',26,grey);txt(914,438,'round hole',26,grey)
lead([(908,465),(875,465),(811,442)])
title(716,2,'Side view through the center')
r(337,926,571,1098,ink,12);r(343,938,565,967,grey,5)
txt(454,1024,'MOTOR',28,white,True,'mm')
for a,b,h in [(280,390,885),(518,698,885),(830,887,885)]:r(a,h,b,926,ink)
for a,b in [(331,390),(518,577)]:r(a,883,b,905,white)
for a in (364,544):
 r(a-8,886,a+8,947,metal,2,grey);r(a-15,886,a+15,903,metal,3,grey)
r(400,912,508,926,grey)
for a in (698,785):r(a,885,a+45,926,metal,3,ink);circ(a+22,905,14,grey)
r(743,760,785,1101,metal,5,grey)
r(434,844,474,918,metal,1,grey)
r(410,856,498,901,gold,4,ink);r(697,768,831,811,gold,4,ink)
for a,z in [(454,65),(764,161)]:
 r(a-z,809,a+z,860,metal,3,ink)
 for h in (809,853):r(a-z,h,a+z,h+7,grey)
r(394,818,920,851,teal,4);txt(657,834,'BELT',22,white,True,'mm')
txt(55,801,'Small • 20T',29,ink,True);txt(55,841,'Hub down',27,grey)
lead([(213,845),(257,845),(300,874),(428,874)])
txt(947,774,'Large • 60T',29,ink,True);txt(947,811,'Hub up',27,grey)
lead([(939,780),(912,780),(815,787)])
txt(55,957,'Screws go',26,ink,True);txt(55,992,'down into',26,grey);txt(55,1026,'the motor',26,grey)
lead([(220,957),(259,957),(302,944),(364,895)])
txt(892,991,'5 mm rod',29,ink,True);txt(892,1031,'Support it',26,grey);txt(892,1063,'by hand',26,grey)
lead([(881,994),(836,994),(765,981)])
txt(57,1120,'The hub is the narrow collar with the little set screw, shown in gold.',27,grey)
title(1221,3,'Loop the belt around both pulleys first')
x,X,y=287,544,1406
r(143,1263,646,1549,ink,26)
pts=[]
for i in range(361):
 t=i*math.pi/180;u=math.cos(t);v=math.sin(t)
 a,z=(X,130) if u>=-86/257 else (x,44)
 pts.append((a+z*u,y+z*v))
for a,z in [(x,44),(X,130)]:
 circ(a,y,z,metal,grey,4)
 for i in range(round(z/2.18)):
  t=math.tau*i/round(z/2.18)
  line([(a+(z-k)*math.cos(t),y+(z-k)*math.sin(t)) for k in (0,10)],grey,4)
 circ(a,y,z-14,'#edf2f6',grey)
 if a==X:circ(a,y,55,gold,ink)
 circ(a,y,17 if a==X else 14,grey,ink)
line(pts,teal,13)
for j,s in enumerate(['Keep the teeth facing in.','Slide both pulleys onto','their shafts together.','','Line up the belt tracks.','Turn slowly by hand.','Stop if anything rubs.']):txt(725,1294+j*38,s,28,ink,j in (0,4))
txt(600,1607,'MOTOR UNPLUGGED   /   HAND FIT ONLY   /   SCHEMATIC',24,teal,True,'mm')
im.save('Drive-assembly.png')
im.resize((480,656)).save('/tmp/falconcheck.png')
