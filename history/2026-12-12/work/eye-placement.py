from PIL import Image,ImageDraw,ImageFont
im=Image.new('RGB',(1800,970),'#f0f5fa');d=ImageDraw.Draw(im)
ink='#132b42';teal='#006859';blue='#1c55aa'
def t(x,y,s,n=26,c=ink,b=True,a='mm'):
 d.text((x,y),s,font=ImageFont.truetype('Arial Bold.ttf' if b else 'Arial.ttf',n),fill=c,anchor=a)
def box(x,y,w,h,c,r=8):d.rounded_rectangle((x,y,x+w,y+h),r,c)
def dot(x,y,r,c):d.ellipse((x-r,y-r,x+r,y+r),c)
def X(i):return 1710-26*(i-1)
t(52,51,'Mr Falcon    /    One eye • placement only',42,ink,True,'lm')
t(52,106,'USB unplugged    •    No wires',26,blue,True,'lm')
box(40,305,1720,560,'white',22)
for y,col in [(330,blue),(382,'#c84b45'),(791,blue),(843,'#c84b45')]:
 d.line((78,y,1720,y),col,3)
 for i in range(63):
  if i%6!=0:box(X(i+1)-5,y+(13 if y in (330,791) else -23),10,10,'#c1ccd5',2)
box(66,577,1670,22,'#e5ebf2')
for i in range(1,64):
 x=X(i)
 if i%5==0 or i==1:t(x,407,str(i),19);t(x,768,str(i),19)
 for j,r in enumerate('abcdefghij'):
  y=445+j*26+(52 if j>=5 else 0)
  if i==1:t(1738,y,r,19)
  if i==63:t(69,y,r,19)
  box(x-6,y-6,12,12,'#8594a3',2)
  if (j==0 and 4<=i<=25) or (j==1 and 41<=i<=47):dot(x,y,10,'#91ebd3');box(x-5,y-5,10,10,teal,1)
x=X(25);end=X(4)
box(x-13,458,end-x+26,286,'#202936')
for y in (471,731):
 for i in range(4,26):dot(X(i),y,9,'#ffcb63');dot(X(i),y,4,ink)
for y in (519,610):box(x-51,y,102,72,'#bccbd6');box(x-49,y+8,14,56,'#52657a')
box(end-223,515,190,150,'#b3c3cc')
t(end-128,590,'ESP32-S3',26)
t(x+149,585,'Falcon 1',34,'white')
t(x+18,501,'GND',16,'white');t(end-15,501,'3V3',16,'white')
t(941,590,'USB  ←',23,blue)
t(1328,219,'Falcon 1   •   face up',34,blue)
t(1328,266,'b25 to b4    /    j25 to j4',29)
for i,s in [(25,'25'),(4,'4')]:
 xx=X(i);box(xx-17,390,34,33,blue);t(xx,407,s,21,'white')
cx=X(44)
box(cx-133,337,266,120,'#155294')
dot(cx,244,163,'#155294');dot(cx,244,153,'#101d2c')
t(cx,219,'Screen up',30,'white');t(cx,260,'Pins at bottom',21,'#c8e4ff')
for i in range(41,48):dot(X(i),445,9,'#ffcb63')
for i,s,off in [(47,'RST   a47',-106),(41,'a41   VCC',106)]:
 xx=X(i);d.line((xx,445,xx+off*.45,445),blue,4);box(xx+off-63,423,126,44,blue);t(xx+off,445,s,22,'white')
box(cx-182,603,364,102,'#f0f5fa');t(cx,624,'Eye   •   a47 to a41',29,blue)
t(cx,672,'Use all 7 holes in a row',24)
dot(85,916,11,'#ffcb63');t(110,916,'Pins under the boards',26,ink,True,'lm')
dot(556,916,11,teal);t(581,916,'Keep open for wires',26,ink,True,'lm')
t(1220,916,'Check that 1 is on the right  →',26,blue)
im.save('outputs/Falcon-One-Eye.png')
im.resize((900,485)).save('work/eye-preview.png')
